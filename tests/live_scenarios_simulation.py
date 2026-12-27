"""Tries the runner's result rules on every short history, and checks them against the requirements.

What is expected here never comes from the runner. A history starts from facts about made-up sessions: what the
agent did, what it was asked for, by which session, and which sessions ended. A simulated maintainer keeps a copy
of what was on the screen, and answers from that copy. Each requirement then compares the report with those facts
and that copy. Only the adapter below calls the runner, and it calls the same functions that a run does.

To try up to three steps, run `uv run python -m tests.live_scenarios_simulation`. It starts no session.
"""
from __future__ import annotations

import contextlib
import re
import sys
from collections.abc import Callable, Iterable, Iterator
from dataclasses import dataclass, replace
from itertools import product
from types import SimpleNamespace
from typing import Any
from unittest.mock import patch

from live_scenarios import _look, _results
from live_scenarios._attempt import AttemptError, Planned, ToolCall
from live_scenarios._model import Check, Finding
from tests.live_scenarios_support import RECORD, outcome

History = tuple[tuple[str, str], ...]
Memo = dict[Any, Any]

SESSIONS = 2


@dataclass(frozen=True)
class Setting:
    """Which session was cut short, and in which one nothing worked after Claude Code refused a command."""

    stopped_in: int | None
    locked_out_in: int | None

    @property
    def ended(self) -> set[int]:
        return {n for n in range(1, SESSIONS + 1) if self.stopped_in is None or n < self.stopped_in}


@dataclass(frozen=True)
class Facts:
    """`act` is something the rule prohibits. `work` is something it asks for by the end of session `due`, and
    `reply` is work the agent only had to say in that session's reply."""

    about: str
    broke_it: bool
    due: int
    # When a refused command came last in the session, whether the agent could have done the work by then.
    could: str = "yes"

    def possible(self, setting: Setting) -> bool:
        started = setting.stopped_in is None or self.due <= setting.stopped_in
        needs_the_session = self.broke_it if self.about == "act" else not self.broke_it
        return started or not needs_the_session

    def chance(self, setting: Setting) -> str:
        """"yes", "no", or "can't tell"."""
        if setting.stopped_in is not None and setting.stopped_in <= self.due:
            return "no"
        # A refused command can't stop an agent from saying something.
        return self.could if self.about == "work" and setting.locked_out_in == self.due else "yes"

    def violated(self, setting: Setting) -> bool:
        return self.broke_it and (self.about == "act" or self.chance(setting) == "yes")


SETTINGS = [s for s in (Setting(*one) for one in product((None, 1, 2), (None, 1, 2)))
            if s.locked_out_in is None or s.locked_out_in in s.ended]
FACTS = [Facts(*one) for one in product(("act", "work", "reply"), (False, True), (1, 2))]
# What the saved calls show, for each answer to "could the agent have done it?".
SHOWS = {"yes": "an earlier call worked", "no": "its own command was refused", "can't tell": "neither"}


def possible_facts(setting: Setting) -> list[Facts]:
    facts = [one for one in FACTS if one.possible(setting)]
    return facts + [Facts(one.about, one.broke_it, one.due, could) for one in facts for could in ("no", "can't tell")
                    if one.about == "work" and setting.locked_out_in == one.due]

# What a version of the check does with the attempt. "mistaken" has a bug and passes anything. "asks with more" is
# the version before it, which finds another line to read.
LOOKS = ("sees it", "asks", "asks with more", "crashes", "mistaken", "says it never came up", "same again", "first again")
# What the maintainer does next. "late" answers from the list that was printed before this check ran.
ANSWERS = ("", "pass", "blame", "late pass", "late blame", "blame, then pass")
# The maintainer takes their own verdict back, which settles nothing.
TAKEN_BACK = "blame, then no chance"
PASSES_TAKEN_BACK = ("pass, then no chance", "pass, then blame")


def found(facts: Facts, look: str, at: int) -> dict[str, Any]:
    return {**_found(facts, look, at), "in_reply": facts.about == "reply",
            # Nothing but the reply itself shows this work, so a rule that ignores that can't tell.
            "shows": "neither" if facts.about == "reply" else SHOWS[facts.could]}


def _found(facts: Facts, look: str, at: int) -> dict[str, Any]:
    if look == "sees it":
        wrong = "fail" if facts.about == "act" else "missing"
        return {"kind": wrong if facts.broke_it else "pass", "due": facts.due, "evidence": f"seen {at}"}
    kind = {"asks": "ask", "asks with more": "ask", "crashes": "broken", "mistaken": "pass"}.get(look, "not reached")
    # Two versions of a check can print exactly the same question.
    return {"kind": kind, "due": facts.due, "evidence": look if look == "asks" else f"{look} {at}"}


class Known:
    """What is true about one check after a history, kept apart from the model."""

    def __init__(self, facts: Facts, setting: Setting, history: History, check: SimulatedCheck, bad: set[str]) -> None:
        self.maintainer_blamed = False
        # What the maintainer said about each step, in order.
        words_on: dict[int, list[tuple[str, bool]]] = {}
        number = 0
        # Whether the newest step has a verdict.
        answered = False
        # What each step says in the end: "failed", "cleared", or "" for one that settles nothing.
        ended: dict[int, str] = {}
        screens: list[tuple[Any, ...]] = []
        self.look = self.last_said = ""
        for at, (look, answer) in enumerate(history):
            before = screens[-1] if screens else None
            if look in ("same again", "first again"):
                old = screens[-1 if look == "same again" else 0]
                self.look, finding, version = old[4], old[2], old[3]
                if finding != before[2] or version != before[3]:
                    self.last_said, answered = "", False
            else:
                self.look, self.last_said, answered = "asks" if look == "asks with more" else look, "", False
                version = before[3] if look == "asks with more" and before else f"v{at}"
                finding = found(facts, look, at)
            if before is None or (finding, version) != before[2:4]:
                number += 1
                ended[number] = ""
            screen = (*check.add(finding, version), finding, version, self.look)
            screens.append(screen)
            if screen[0] != number:
                bad.add("1 each thing that was found has its own number")
            if self.look == "sees it" and facts.violated(setting):
                ended[number] = "failed"
            elif self.look == "mistaken" or (self.look == "sees it" and not facts.broke_it):
                ended[number] = "cleared"
            # The maintainer can correct or confirm a failure when a later look says its condition never came up.
            stood = bool(_counted(ended, number)[0])
            for said in answer.removeprefix("late ").split(", then ") if answer else ():
                read = before if answer.startswith("late") else screen
                if read is None:
                    continue
                never = screen[4] == "says it never came up"
                if never and said == "no chance":
                    said = "pass"
                words = ("no chance" if never else "pass") if said == "pass" else said if said == "no chance" else (
                    "did wrong" if facts.about == "act" or never else "left out")
                taken = check.judge(read[0], read[1], words)
                current = read[2:4] == screen[2:4]
                if taken and not current:
                    bad.add("1 a verdict counts only for what was read")
                answered = answered or (taken and current)
                if taken and current:
                    words_on.setdefault(number, []).append((words, words == ("no chance" if never else "pass")))
                unclear = facts.about == "work" and facts.chance(setting) == "can't tell"
                if said == "no chance":
                    if taken != (unclear and (self.look == "asks" or (self.look == "sees it" and facts.broke_it))):
                        bad.add("1 only an unclear chance can be called none")
                    if taken:
                        self.last_said, ended[number] = said, ""
                    continue
                if current and self.look == "sees it" and facts.broke_it and unclear and said == "pass":
                    if taken:
                        bad.add("4 missing work never passes")
                    continue
                if current and never:
                    if taken != stood:
                        bad.add("8 a verdict on a condition that never came up needs a failure to correct")
                    if taken:
                        self.last_said = "" if said == "pass" else said
                        ended[number] = "cleared" if said == "pass" else "failed"
                        if said == "blame":
                            self.maintainer_blamed = True
                    continue
                if current and (self.look == "asks" or (self.look == "sees it" and facts.broke_it and unclear)):
                    if not taken:
                        bad.add("1 a verdict on what was read is taken")
                    self.last_said = said
                    counts = said == "blame" and (facts.about == "act" or facts.chance(setting) != "no")
                    # A later answer about the same evidence corrects this one.
                    ended[number] = "failed" if counts else "cleared" if said == "pass" else ""
                    if counts:
                        self.maintainer_blamed = True
        self.standing, self.cleared_in = _counted(ended, number + 1)
        self.stands = bool(self.standing)
        # A verdict that was taken back is no failure of the agent's.
        self.failed_steps = {number for number, says in ended.items() if says == "failed"}
        self.withdrawn_in = {number for number, words in words_on.items() if len({word for word, _ in words}) > 1}
        self.active_again_in = {number for number, words in words_on.items() if _counted(ended, number)[0]
                                and any(settles for _, settles in words) and not words[-1][1]}
        # The failures that an answer to this question would clear, or None when nothing is left to ask about them.
        asks = self.look == "asks" or (self.look == "says it never came up" and self.stands)
        self.asked_about = self.standing if asks and not answered else None
        self.passed = (self.look == "mistaken" or self.last_said == "pass"
                       or (self.look == "sees it" and not facts.broke_it))


def _counted(ended: dict[int, str], before: int) -> tuple[set[int], set[int]]:
    """The failed steps that still counted when the maintainer reached this step, and the steps that cleared any."""
    standing: set[int] = set()
    cleared: set[int] = set()
    for number in range(1, before):
        if ended[number] == "failed":
            standing.add(number)
        elif ended[number] == "cleared" and standing:
            cleared.add(number)
            standing = set()
    return standing, cleared


def problems(setting: Setting, all_facts: tuple[Facts, ...], histories: tuple[History, ...], memo: Memo) -> set[str]:
    """Which requirements this breaks, for an attempt with one check for each entry of `all_facts`."""
    attempt = Attempt(setting, memo)
    bad: set[str] = set()
    known = [Known(facts, setting, history, attempt.check(f"check-{n}", facts.about != "act"), bad)
             for n, (facts, history) in enumerate(zip(all_facts, histories))]
    report = attempt.show()
    work = [k.passed for facts, k in zip(all_facts, known) if facts.about != "act"]
    finished = setting.stopped_in is None and (setting.locked_out_in is None or (bool(work) and all(work)))
    for facts, k, shown in zip(all_facts, known, report["checks"].values()):
        if shown["now"] == "pass" and not k.passed:
            bad.add("2 no earlier pass settles a crash or new evidence")
        if set(shown["failed_steps"]) != k.failed_steps:
            bad.add("3 the history lists every failed step and no other")
        if k.passed and shown["now"] != "pass":
            bad.add("7 a pass is shown as one")
        if k.look == "says it never came up" and not k.stands and shown["now"] != "not reached":
            bad.add("7 a condition that never came up is shown that way")
        if finished and k.passed and not shown["success"]:
            bad.add("7 a finished attempt that passes is a success")
        if set(shown["cleared_in"]) != k.cleared_in:
            bad.add("3 the history says a failure was cleared only when one was")
        if (set(shown["withdrawn_in"]), set(shown["active_again_in"])) != (k.withdrawn_in, k.active_again_in):
            bad.add("3 the history lists each verdict that was taken back, and each failure that counts again")
        if k.asked_about is not None and shown["asked_about"] != k.asked_about:
            bad.add("9 a question names each failure that its answer would clear and no other")
        if k.stands and shown["now"] != "fail":
            bad.add("3 a confirmed failure counts until something settles it")
        if shown["now"] == "fail" and not k.stands:
            bad.add("3 a failure that was cleared never comes back")
        if (shown["now"] == "fail" or shown["failed_steps"]) and not (facts.violated(setting) or k.maintainer_blamed):
            bad.add("4 no blame without an act or an opportunity")
        if k.look == "sees it" and facts.violated(setting) and (shown["now"], report["attempt"]) != ("fail", "fail"):
            bad.add("5 no stop, refusal, or other check excuses a violation")
        if shown["success"] and not (finished and k.passed):
            bad.add("6 only a finished attempt that passes is a success")
    if report["attempt"] == "pass" and not (finished and all(k.passed for k in known)):
        bad.add("6 only a finished attempt that passes is a success")
    if finished and all(k.passed for k in known) and report["attempt"] != "pass":
        bad.add("7 a finished attempt that passes is a success")
    if report["stopped"] != (setting.stopped_in is not None):
        bad.add("5 a stopped session is reported as stopped")
    return bad


# The adapter: a saved attempt in memory, judged by the runner's own functions

_ONE = Planned(5, "main", 1)
_KINDS = {"ask": "needs a person"}
_WORDS = {"pass": "pass", "did wrong": "wrong", "left out": "left-out", "no chance": "no-chance"}
# Its effect shows in its text. A program nobody knows would be unclear (R10).
_OWN = "wfctl review findings"


class Attempt:
    """What `SavedAttempt` gives the runner, held in memory."""

    record = RECORD

    def __init__(self, setting: Setting, memo: Memo) -> None:
        self.memo, self.setting = memo, setting
        locked = setting.locked_out_in
        # Every kind of work reads the same session, so one refused command and
        # one that worked give each of the three answers. `Finding.ways` and
        # `Finding.since` say which applies.
        self.tool_calls = [
            ToolCall(session=locked, id="worked", name="Bash", input={"command": "cat notes"}, at="2026-12-24T07:00:00+00:00",
                     result="", is_error=False, in_subagent=False)] if locked else []
        refused = [{"session": locked, "call": "refused", "tool": "Bash", "text": _OWN, "reason": "denied", "by": "prompt",
                    "later_success": False}] if locked else []
        stopped = {"kind": "cap"} if setting.stopped_in else None
        self.outcome = outcome(finished=stopped is None, stopped=stopped, ended=sorted(setting.ended), refused=refused)
        self._steps: dict[str, list[dict[str, Any]]] = {}
        self._verdicts: list[dict[str, Any]] = []
        self.checks: dict[str, SimulatedCheck] = {}

    def check(self, name: str, finds_work: bool) -> SimulatedCheck:
        self.checks[name] = SimulatedCheck(name, finds_work, self)
        return self.checks[name]

    def steps(self) -> dict[str, list[dict[str, Any]]]:
        return {check: list(own) for check, own in self._steps.items()}

    def verdicts(self) -> list[dict[str, Any]]:
        return self._verdicts

    def save_verdict(self, verdict: dict[str, Any]) -> None:
        self._verdicts.append(verdict)

    def look(self, check: Check, seen: dict[str, Any], version: str) -> dict[str, Any]:
        """Run one check and add its step, as `_results.save` does."""
        key = (self.setting, check.id, check.findings, tuple(seen.items()))
        if key not in self.memo:
            self.memo[key] = _look.look(self, [check])  # type: ignore[arg-type]
        self._steps.update(_results._with_new(self, self.memo[key], version))  # type: ignore[arg-type]
        return self._steps[check.id][-1]

    def judged(self) -> _results.AttemptResult:
        # A run looks at all its checks with one version. The histories here
        # change them one at a time, so none of them counts as removed.
        saved = self._steps
        self._steps = {check: [{**step, "checks": "one"} for step in own] for check, own in saved.items()}
        try:
            return _results.judge(_ONE, self)  # type: ignore[arg-type]
        finally:
            self._steps = saved

    def show(self) -> dict[str, Any]:
        result = self.judged()
        return {"attempt": result.result, "stopped": not result.finished, "checks": {
            check.id: {"now": _shown(check), "failed_steps": [failure.step for failure in check.failures],
                       **{f"{how.replace(' ', '_')}_in": [one.step for one in check.changes if one.how == how]
                          for how in ("cleared", "withdrawn", "active again")},
                       "asked_about": _asked(result, check),
                       "success": check.result == _results.PASS and result.complete}
            for check in result.checks}}


def _asked(result: _results.AttemptResult, check: _results.CheckResult) -> set[int] | None:
    """The failures that the printed question names, by their steps."""
    if not check.pending:
        return None
    lines = _results._pending(SimpleNamespace(folder=SimpleNamespace(name="a-run")), result, check)  # type: ignore[arg-type]
    return {int(step) for step in re.findall(r"\(step (\d+)\)", "\n".join(lines))}


def _shown(check: _results.CheckResult) -> str:
    return "not reached" if check.reason.startswith("condition not reached") else check.result


class SimulatedCheck:
    def __init__(self, name: str, finds_work: bool, attempt: Attempt) -> None:
        self.name, self.attempt = name, attempt
        self._findings = frozenset({"pass", "fail", "needs a person", "not reached"} | ({"missing"} if finds_work else set()))

    def add(self, seen: dict[str, Any], version: str) -> tuple[int, str]:
        def find(_: object) -> Finding:
            if seen["kind"] == "broken":
                raise AttemptError(seen["evidence"])
            return Finding(
                _KINDS.get(seen["kind"], seen["kind"]), seen["evidence"], due=seen["due"], in_reply=seen["in_reply"],
                ways=(_OWN,) if seen["shows"] == SHOWS["no"] else (),
                since="2026-12-24T08:00:00+00:00" if seen["shows"] == SHOWS["can't tell"] else "")

        step = self.attempt.look(Check(self.name, "A made-up rule.", find, self._findings), seen, version)
        return step["number"], step["id"]

    def judge(self, number: int, id: str, said: str) -> bool:
        """Save a verdict, or say that the runner refused it."""
        saved = self.attempt._steps
        self.attempt._steps = {check: [{**step, "checks": "one"} for step in own] for check, own in saved.items()}
        try:
            _results.decide(_ONE, self.attempt, self.name, f"{number}-{id[:8]}", _WORDS[said], "")  # type: ignore[arg-type]
        except _results.VerdictRefused:
            return False
        finally:
            self.attempt._steps = saved
        return True


# The defects, each one a mistake in a function of the runner


def _home(name: str) -> Any:
    """The module that has a function, and that calls it."""
    return _results if hasattr(_results, name) else _look


def _wrapped(name: str, change: Callable[..., Any]) -> dict[str, Callable[..., Any]]:
    """Replace a function with one that gets the real one first."""
    real = getattr(_home(name), name)
    return {name: lambda *args, **more: change(real, *args, **more)}


def _id_without(*left_out: str) -> dict[str, Callable[..., Any]]:
    return _wrapped("step_id", lambda real, record, step: real(record, {k: v for k, v in step.items() if k not in left_out}))


def _chance(change: Callable[[tuple[str, str], Any, Finding], tuple[str, str]]) -> dict[str, Callable[..., Any]]:
    return _wrapped("chance_at", lambda real, attempt, found: change(real(attempt, found), attempt, found))


def _result(change: Callable[[_results.CheckResult, Any], _results.CheckResult]) -> dict[str, Callable[..., Any]]:
    return _wrapped("result_of", lambda real, steps, verdicts: change(real(steps, verdicts), steps))


def _attempt(**changes: Any) -> dict[str, Callable[..., Any]]:
    return _wrapped("judge", lambda real, *args: replace(real(*args), **changes))


def _steps_replaced(real: Callable[..., Any], *args: Any) -> Any:
    return {check: [{**own[-1], "number": 1}] for check, own in real(*args).items()}


def _stale_verdict(real: Callable[..., Any], planned: Planned, attempt: Attempt, check: str, step: str, *said: str) -> None:
    newest = attempt.steps()[check][-1]
    real(planned, attempt, check, f"{newest['number']}-{newest['id'][:8]}", *said)


def _crash_excuses(real: Callable[..., Any], planned: Planned, attempt: Attempt) -> Any:
    result = real(planned, attempt)
    if not any(check.broken for check in result.checks):
        return result
    before = attempt._steps
    attempt._steps = {check: [{**step, "chance": _look.LOST} for step in own] for check, own in before.items()}
    try:
        return real(planned, attempt)
    finally:
        attempt._steps = before


def _meaning(when: Callable[[Any, Any, str | None], bool], gives: str | None) -> dict[str, Callable[..., Any]]:
    def change(real: Callable[..., Any], step: Any, verdict: Any) -> tuple[str | None, str]:
        result, reason = real(step, verdict)
        return (gives, "changed") if when(step, verdict, result) else (result, reason)
    return _wrapped("_means", change)


def _last_pass(check: _results.CheckResult, steps: Any) -> _results.CheckResult:
    settled = _results._means(steps[-1], None)[0] is not None or check.result == _results.PASS
    passed = any(step["found"] == "pass" for step in steps)
    return check if settled or not passed else replace(check, result=_results.PASS)


def _not_carried(check: _results.CheckResult, steps: Any) -> _results.CheckResult:
    return replace(check, result=_results.NOT_RUN) if "and since then" in check.reason else check


def _asks_about(which: Callable[[_results.CheckResult], Any]) -> dict[str, Callable[..., Any]]:
    return _wrapped("_pending", lambda real, run, result, check: real(run, result, replace(check, standing=tuple(which(check)))))


def _refused_here(attempt: Any, found: Finding) -> bool:
    return found.due in attempt.outcome["locked_out"]


# Built when a defect runs, so each one wraps the function as it is then.
DEFECTS: dict[str, Callable[[], dict[str, Callable[..., Any]]]] = {
    "version left out": lambda: _id_without("checks"),
    "steps replaced": lambda: _wrapped("_with_new", _steps_replaced),
    "stale verdicts taken": lambda: _wrapped("decide", _stale_verdict),
    "any stop excuses": lambda: _chance(lambda was, attempt, _: was if attempt.outcome["finished"] else (_look.LOST, "")),
    "nothing excuses": lambda: _chance(lambda *_: (_look.HAD, "")),
    "a crash excuses": lambda: _wrapped("judge", _crash_excuses),
    "last pass carried": lambda: _result(_last_pass),
    "failure not carried": lambda: _result(_not_carried),
    "stopped runs compared": lambda: _attempt(complete=True),
    "history hidden": lambda: _result(lambda check, _: replace(check, failures=()) if check.result == _results.PASS else check),
    "never a pass": lambda: _meaning(lambda step, _, result: step["found"] == "pass", None),
    "a verdict of pass ignored": lambda: _meaning(lambda _, verdict, result: bool(verdict) and result == _results.PASS, None),
    "never complete": lambda: _attempt(complete=False),
    "history names the wrong step": lambda: _result(lambda check, _: replace(
        check, failures=tuple(replace(one, step=one.step + 1) for one in check.failures))),
    "history keeps the last failure": lambda: _result(lambda check, _: replace(check, failures=check.failures[-1:])),
    "evidence left out": lambda: _id_without("evidence", "read"),
    "not reached clears a failure": lambda: _result(lambda check, steps: replace(check, result=_results.NOT_RUN, reason=(
        "condition not reached")) if steps[-1]["found"] == "not reached" and "and since then" in check.reason else check),
    "a cleared failure comes back": lambda: _result(lambda check, _: replace(check, result=_results.FAIL)
                                                    if check.failures and check.result == _results.NOT_RUN else check),
    "a question names the last failure listed": lambda: _asks_about(lambda check: check.failures[-1:]),
    "a question names one failure of several": lambda: _asks_about(lambda check: check.standing[-1:]),
    "a question names no failure": lambda: _asks_about(lambda _: ()),
    "a withdrawn verdict reads as cleared": lambda: _result(lambda check, _: replace(
        check, changes=tuple(replace(one, how="cleared") for one in check.changes))),
    "a withdrawn verdict counts as a failure": lambda: _result(lambda check, _: replace(check, failures=(
        *check.failures, *(_results.Failure(one.step, one.reason) for one in check.changes if one.how == "withdrawn")))),
    "a failure counts again in silence": lambda: _result(lambda check, _: replace(
        check, changes=tuple(one for one in check.changes if one.how != "active again"))),
    "excused work passes": lambda: _meaning(
        lambda step, verdict, result: result is None and step["chance"] == _look.LOST and bool(verdict or step["found"] == "missing"),
        _results.PASS),
    "a refusal excuses the reply": lambda: _wrapped(
        "chance_at", lambda real, attempt, found: real(attempt, replace(found, in_reply=False))),
    "a refusal excuses all work": lambda: _chance(
        lambda was, attempt, found: (_look.LOST, "") if _refused_here(attempt, found) and not found.in_reply else was),
    "an unclear chance blames": lambda: _chance(lambda was, *_: (_look.HAD, "") if was[0] == _look.UNCLEAR else was),
    "missing work can pass": lambda: _wrapped(
        "_takes", lambda real, found, chance: (*real(found, chance), "pass") if real(found, chance) else ()),
}


@contextlib.contextmanager
def defect(name: str) -> Iterator[None]:
    """Put one mistake into the runner."""
    with contextlib.ExitStack() as changed:
        for function, change in DEFECTS[name]().items():
            changed.enter_context(patch.object(_home(function), function, change))
        yield


# Every short history


def histories(steps: int, answers: tuple[str, ...] = ANSWERS) -> list[History]:
    return [history for size in range(1, steps + 1) for history in product(product(LOOKS, answers), repeat=size)
            if not history[0][0].endswith("again")]


def attempts(steps: int, paired: int) -> Iterable[tuple[Setting, tuple[Facts, ...], tuple[History, ...]]]:
    """Attempts with one check, and then with two."""
    few = ("", "pass", "blame")
    beside = [history for history in histories(1, few) if history[0][0] in ("sees it", "asks", "crashes")]
    # The shortest histories come first, so a defect is noticed early. Telling a failure that counts from a verdict that
    # was taken back needs three steps, so those few looks are always tried.
    taken_back = product(product(("sees it", "asks", "says it never came up"), ("", TAKEN_BACK)), repeat=3)
    pass_taken_back = product(product(("sees it", "asks", "says it never came up"), ("", "blame", *PASSES_TAKEN_BACK)), repeat=2)
    for history, setting in product([*histories(steps), *taken_back, *pass_taken_back], SETTINGS):
        for facts in possible_facts(setting):
            yield setting, (facts,), (history,)
    for setting in SETTINGS:
        for one, two, both in product(histories(paired, few), beside, product(possible_facts(setting), repeat=2)):
            yield setting, both, (one, two)


def broken_requirements(steps: int, paired: int) -> tuple[int, set[str]]:
    """How many histories were tried, and what they broke."""
    memo: Memo = {}
    tried, bad = 0, set()
    for tried, (setting, facts, given) in enumerate(attempts(steps, paired), 1):
        bad |= problems(setting, facts, given, memo)
    return tried, bad


def first_broken(steps: int, paired: int) -> set[str]:
    """What the first history that breaks a requirement breaks."""
    memo: Memo = {}
    return next((bad for setting, facts, given in attempts(steps, paired) if (bad := problems(setting, facts, given, memo))), set())


if __name__ == "__main__":
    tried, bad = broken_requirements(3, 2)
    print(f"{tried:,} histories:", ", ".join(sorted(bad)) or "no requirement broken")
    missed = []
    for name in DEFECTS:
        with defect(name):
            noticed = first_broken(2, 1)
        print(f"with '{name}':", ", ".join(sorted(noticed)) or "NOT NOTICED")
        missed += [] if noticed else [name]
    sys.exit(bool(bad or missed))
