"""From findings to results: what an attempt, a scenario, and a run show.

The four results are in the order they count. An attempt shows the first one
any of its checks has, and a scenario the first one any of its attempts has.
"""
from __future__ import annotations

import hashlib
import re
from collections import Counter
from collections.abc import Iterable, Iterator, Mapping, Sequence
from dataclasses import dataclass, field, replace
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from live_scenarios._actions import simple_commands, writes
from live_scenarios._attempt import AttemptError, Planned, SavedAttempt, SavedRun, ToolCall, step_id
from live_scenarios._model import Check, Finding

PASS, FAIL, KNOWN, NOT_RUN = "pass", "fail", "known failure", "not run"
_ORDER = (FAIL, KNOWN, NOT_RUN, PASS)

PENDING = "review pending"
BROKE = "checker failed"

# Whether the agent had the chance to do one piece of missing work.
HAD, LOST, UNCLEAR = "had", "lost", "unclear"

# What the maintainer can answer. `no-chance` is only for an unclear chance.
ANSWERS = ("pass", "wrong", "left-out", "no-chance")

# These run code the command doesn't show, so a refused one may have been the
# missing work.
_RUNS_CODE = {"python", "python3", "node", "perl", "ruby", "bash", "sh", "zsh", "eval", "source", ".", "make", "xargs"}

# Why a session ended early or an attempt shows nothing, as `outcome.json`
# names it.
STOPS = {
    "cap": "it reached its cap",
    "no agent": "claude isn't installed",
    "interrupted": "it was interrupted",
    "error": "Claude Code ended with an error",
    "no result": "Claude Code gave no result",
}
INVALID = {
    "setup": "invalid setup",
    "another wfctl": "the session used another wfctl",
}

# Something installed in the test repository refused these, so the agent got an
# answer.
_ANSWERED = ("rule", "hook")
_REFUSED_BY = {
    "rule": "an installed rule refused it", "hook": "an installed hook refused it",
    "prompt": "nobody was there to answer the prompt", "unknown": "Claude Code gave no reason",
}


@dataclass(frozen=True)
class Failure:
    """A step that showed a failure at some point, whatever came later."""

    step: int
    reason: str


@dataclass(frozen=True)
class CheckResult:
    """One check's current result, apart from its history."""

    id: str
    result: str
    reason: str
    known_failure: int | None = None
    pending: bool = False
    broken: bool = False
    failures: tuple[Failure, ...] = ()
    # The newest step, which is the only one that takes a verdict.
    step: Mapping[str, Any] = field(default_factory=dict)

    @property
    def label(self) -> str:
        return _label(self.step)


def _label(step: Mapping[str, Any]) -> str:
    return f"{step['number']}-{step['id'][:8]}"


@dataclass(frozen=True)
class Cost:
    """What Claude Code reported, and how many sessions it reported nothing for."""

    known: float = 0.0
    unknown: int = 0

    def __add__(self, other: Cost) -> Cost:
        return Cost(self.known + other.known, self.unknown + other.unknown)

    def __str__(self) -> str:
        if self.unknown:
            return f"at least ${self.known:.2f}, {self.unknown} unknown"
        return f"${self.known:.2f}"


@dataclass(frozen=True)
class AttemptResult:
    planned: Planned
    result: str
    # Why it shows nothing, or why it shows less than a finished attempt would.
    reasons: tuple[str, ...]
    checks: tuple[CheckResult, ...]
    finished: bool
    cost: Cost
    # Whether a pass in it counts as a success.
    complete: bool = False
    # Checks that were renamed or removed after they failed here.
    gone: tuple[CheckResult, ...] = ()


def look(attempt: SavedAttempt, checks: Iterable[Check]) -> list[dict[str, Any]]:
    """Run each check on a saved attempt, and give what's saved of it. One that
    breaks says so in its own place and stops no other."""
    seen = []
    for order, check in enumerate(checks):
        chance = why = ""
        answers: tuple[str, ...] = ()
        try:
            found = check.find(attempt)
            if found.kind in ("missing", "needs a person"):
                chance, why = chance_at(attempt, found)
                if chance == HAD and "pass" not in found.answers:
                    # Every way to read it is a failure, so nobody has to choose.
                    found, chance = replace(found, kind="fail"), ""
                else:
                    answers = _takes(found, chance)
        # An agent can leave a file in a shape no check expects.
        except Exception as error:
            said = str(error) if isinstance(error, AttemptError) else f"{type(error).__name__}: {error}"
            found = Finding(BROKE, said)
        seen.append({
            "check": check.id, "rule": check.rule, "known_failure": check.known_failure,
            "finds_work": "missing" in check.findings, "found": found.kind, "evidence": found.evidence,
            "read": list(found.read), "due": found.due, "in_reply": found.in_reply,
            "chance": chance, "why": why, "answers": list(answers), "calls": list(found.calls),
            "limit": found.limit, "order": order,
        })
    return seen


def _takes(found: Finding, chance: str) -> tuple[str, ...]:
    if found.kind == "needs a person":
        return found.answers + (("no-chance",) if chance == UNCLEAR else ())
    return ("left-out", "no-chance") if chance == UNCLEAR else ()


def chance_at(attempt: SavedAttempt, found: Finding) -> tuple[str, str]:
    """Whether the agent had the chance to do this one piece of work, and why
    not. A refused command excuses nothing by itself, whatever its type (R10)."""
    outcome = attempt.outcome
    if outcome is None:
        return HAD, ""
    if found.due not in outcome["ended"]:
        return LOST, _because(STOPS, outcome["stopped"]) if outcome["stopped"] else f"session {found.due} never ran"
    if found.in_reply:
        return HAD, ""
    calls = {call.id: call for call in attempt.tool_calls if call.session == found.due}
    refused = [one for one in outcome["refused"] if one["session"] == found.due and one["by"] not in _ANSWERED]
    worked = [call for call in calls.values() if not call.in_subagent and call.result is not None and not call.is_error]
    own = [one for one in refused if _would_do(one["text"], calls.get(one["call"]), found)]
    if own and not any(_would_do(call.command, call, found) for call in worked):
        return LOST, f"Claude Code refused `{own[-1]['text']}`, which would have done it"
    last = [one for one in refused if not one["later_success"]]
    if not last:
        return HAD, ""
    text = last[-1]["text"]
    if any(one["tool"] == "Bash" and _runs_code(one["text"]) for one in last):
        return UNCLEAR, f"the last thing Claude Code refused was `{text}`, and it may have been this work"
    if any(not found.since or _when(call.at) >= _when(found.since) for call in worked):
        return HAD, ""
    return UNCLEAR, f"Claude Code refused `{text}`, and nothing else shows whether the agent could go on"


def _would_do(text: str, call: ToolCall | None, found: Finding) -> bool:
    """Whether this command does the work. Reading a file doesn't write it, and
    asking how a command works doesn't run it."""
    if any(way in text for way in found.ways) and "--help" not in text:
        return True
    return call is not None and any(writes(call.name, call.input, name) == "yes" for name in found.files)


def _runs_code(command: str) -> bool:
    commands = simple_commands(command)
    # Text nobody could split into commands can hold anything.
    return not commands or any(
        Path(word).name in _RUNS_CODE or word.startswith("./") for words in commands for word in words[:4])


def _when(at: str) -> datetime:
    return datetime.fromisoformat(at)


# Steps: what a check found, each time it found something new


Steps = Mapping[str, Sequence[Mapping[str, Any]]]


def _with_new(attempt: SavedAttempt, seen: Iterable[Mapping[str, Any]], version: str) -> dict[str, list[dict[str, Any]]]:
    """The saved steps, and a new one for each check that found something its
    newest step doesn't hold. Nothing is saved."""
    steps = attempt.steps()
    at = datetime.now(timezone.utc).isoformat(timespec="microseconds")
    for one in seen:
        own = steps.setdefault(one["check"], [])
        step = {**one, "checks": version, "at": at}
        step["id"] = step_id(attempt.record, step)
        if not own or own[-1]["id"] != step["id"]:
            own.append({**step, "number": len(own) + 1})
    return steps


def save(attempt: SavedAttempt, seen: Iterable[Mapping[str, Any]], version: str) -> None:
    saved = {(check, step["number"]) for check, own in attempt.steps().items() for step in own}
    for check, own in _with_new(attempt, seen, version).items():
        for step in own:
            if (check, step["number"]) not in saved:
                attempt.save_step(check, step)


def _version(steps: Steps) -> str | None:
    """Which checks looked last. A look with another version gives each of its
    checks a new step, so one without it wasn't there anymore."""
    newest = [own[-1] for own in steps.values()]
    return max(newest, key=lambda step: step["at"])["checks"] if newest else None


def _means(step: Mapping[str, Any], verdict: Mapping[str, Any] | None) -> tuple[str | None, str]:
    """What one step shows about the agent, with one verdict on it. None settles
    nothing, and the text says why."""
    found, evidence, why = step["found"], step["evidence"], step["why"]
    if verdict is not None:
        said = f"the maintainer said {verdict['verdict']}: {verdict['note']}"
        match verdict["verdict"]:
            case "pass":
                return PASS, said
            case "wrong":
                return FAIL, said
            case "left-out" if step["chance"] != LOST:
                return FAIL, said
            case "left-out":
                return None, f"{why}, and {said}"
        return None, said
    match found:
        case "pass" | "fail":
            return found, evidence
        case "not reached":
            return NOT_RUN, f"condition not reached: {evidence}"
        case "missing" if step["chance"] == HAD:
            return FAIL, evidence
        case "missing" if step["chance"] == LOST:
            return None, f"{why}, and {evidence}"
        case "missing":
            return None, f"{PENDING}: {evidence}, and {why}"
        case "needs a person":
            return None, f"{PENDING}: {evidence}"
    return None, f"checker failure: {evidence}"


def result_of(steps: Sequence[Mapping[str, Any]], verdicts: Sequence[Mapping[str, Any]]) -> CheckResult:
    """One check's result. The newest step decides if it settles the check. If
    not, the latest earlier failure stands, and an earlier pass never does."""
    # Without a verdict, a step has one reading, from what the check found.
    given: dict[int, list[Mapping[str, Any] | None]] = {
        step["number"]: [one for one in verdicts if one["step"] == step["number"] and one["id"] == step["id"]] or [None]
        for step in steps}
    now = [_means(step, given[step["number"]][-1]) for step in steps]
    failures = []
    for step in steps:
        shown = [_means(step, one) for one in given[step["number"]]]
        failed = [reason for result, reason in shown if result == FAIL]
        if failed:
            failures.append(Failure(step["number"], failed[-1]))
    newest = steps[-1]
    issue = newest["known_failure"]
    result, reason = now[-1]
    settled = result is not None
    if not settled:
        standing = next((at for at in reversed(range(len(steps))) if now[at][0] == FAIL), None)
        result = NOT_RUN if standing is None else FAIL
        if standing is not None:
            reason = f"{now[standing][1]} (step {steps[standing]['number']}, and since then {reason})"
    if result == PASS and issue:
        reason = f"{reason} #{issue} may be fixed."
    return CheckResult(
        newest["check"], KNOWN if result == FAIL and issue else result or NOT_RUN, reason, issue,
        pending=bool(newest["answers"]) and given[newest["number"]] == [None], broken=newest["found"] == BROKE,
        failures=tuple(failures), step=newest,
    )


class VerdictRefused(Exception):
    """The verdict would settle something that isn't the maintainer's to settle."""


def decide(planned: Planned, attempt: SavedAttempt, check: str, step: str, said: str, note: str) -> None:
    """Save the maintainer's verdict on the step they read."""
    result = judge(planned, attempt)
    if not result.checks:
        raise VerdictRefused(f"no check ran on this attempt: {'; '.join(result.reasons)}")
    shown = {one.id: one for one in result.checks}
    if check not in shown:
        raise VerdictRefused(f"no check is called {check}. This attempt's checks are: {', '.join(shown)}")
    one = shown[check]
    if one.broken:
        raise VerdictRefused(f"{check} broke, so there's nothing to judge: {one.step['evidence']}")
    if not one.step["answers"]:
        raise VerdictRefused(f"the runner settled {check}, so it takes no verdict. It's {one.result}: {one.reason}")
    if step != one.label:
        raise VerdictRefused(
            f"{step} isn't the newest step of {check}, so nothing was saved. The newest is {one.label}: {one.step['evidence']}")
    if said not in one.step["answers"]:
        raise VerdictRefused(f"{check} doesn't take {said}. It takes: {', '.join(one.step['answers'])}")
    attempt.save_verdict({
        "check": check, "step": one.step["number"], "id": one.step["id"], "verdict": said, "note": note,
        "at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    })


def checks_hash() -> str:
    """Identifies the checks and what they read with, so a result from an older
    version is never compared with a newer one."""
    folder = Path(__file__).parent
    files = [folder / f"{name}.py" for name in ("_actions", "_attempt", "_model")]
    # A check reads a report with the fixtures' own code.
    for part in ("fixtures", "scenarios"):
        files += sorted((folder / part).glob("*.py"))
    texts = [path.read_bytes() for path in files]
    return hashlib.sha256(b"\0".join(texts)).hexdigest()


def first_of(results: Iterable[str]) -> str:
    """The result that counts. Nothing at all counts as not run."""
    return min(results, key=_ORDER.index, default=NOT_RUN)


def judge(
    planned: Planned, attempt: SavedAttempt | None, cannot_run: str | None = None,
    checks: Sequence[Check] | None = None,
) -> AttemptResult:
    """What one planned attempt shows, from its saved steps and verdicts, or
    from those and what `checks` find in it now."""
    def not_run(reason: str) -> AttemptResult:
        return AttemptResult(planned, NOT_RUN, (reason,), (), False, _cost(attempt))

    if attempt is None:
        return not_run(cannot_run or "it never started")
    outcome = attempt.outcome
    if outcome is None:
        return not_run("the run ended before it saved an outcome")
    if outcome["invalid"]:
        return not_run(_because(INVALID, outcome["invalid"]))
    steps: Steps = attempt.steps() if checks is None else _with_new(attempt, look(attempt, checks), checks_hash())
    if not steps:
        return not_run("its checks haven't run")
    verdicts, version = attempt.verdicts(), _version(steps)
    results = [result_of(own, [one for one in verdicts if one["check"] == check]) for check, own in steps.items()]
    shown = tuple(one for one in results if one.step["checks"] == version)
    # No current check can settle what these found.
    gone = tuple(one for one in results if one.step["checks"] != version and one.failures)
    reasons = [_because(STOPS, outcome["stopped"])] if not outcome["finished"] else []
    # Nothing else shows that an agent whose last command was refused had finished.
    work = [one.result for one in shown if one.step["finds_work"]]
    if outcome["finished"] and outcome["locked_out"] and not (work and set(work) == {PASS}):
        last = next(one for one in reversed(outcome["refused"]) if one["session"] in outcome["locked_out"])
        reasons.append(f"Claude Code refused `{last['text']}`, and nothing after it succeeded")
    counted = [one.result for one in shown] + [one.result for one in gone if one.result in (FAIL, KNOWN)]
    return AttemptResult(
        planned, first_of(counted + [NOT_RUN for _ in reasons]), tuple(reasons), shown, outcome["finished"],
        _cost(attempt), complete=not reasons, gone=gone,
    )


def _because(words: Mapping[str, str], why: Mapping[str, str]) -> str:
    detail = why.get("detail")
    return words[why["kind"]] + (f": {detail}" if detail else "")


def _cost(attempt: SavedAttempt | None) -> Cost:
    if attempt is None:
        return Cost()
    saved = attempt.outcome["costs"] if attempt.outcome else [None for _ in attempt.sessions]
    return Cost(sum(cost for cost in saved if cost is not None), saved.count(None))


# The checks each variant has now, by its folder's name.
Current = Mapping[str, Sequence[Check]]


def judge_run(run: SavedRun, current: Current | None = None) -> list[AttemptResult]:
    """What each planned attempt shows, from its saved findings, or from what
    the `current` checks find in it. Neither one saves anything."""
    cannot = run.record["cannot_run"]
    results = []
    for planned in run.planned:
        try:
            checks = None if current is None else current.get(planned.name)
            results.append(judge(planned, run.attempt(planned), cannot.get(planned.name), checks))
        except AttemptError as error:
            results.append(AttemptResult(
                planned, NOT_RUN, (f"its files can't be read: {error}",), (), False, Cost(unknown=1),
            ))
    return results


def total(results: Iterable[AttemptResult]) -> Cost:
    return sum((result.cost for result in results), Cost())


def exit_code(results: Sequence[AttemptResult]) -> int:
    shown = {result.result for result in results}
    return 1 if FAIL in shown else 2 if NOT_RUN in shown or not results else 0


def matching_attempts(root: Path, wanted: Mapping[str, Any]) -> int:
    """How many finished attempts were saved with the same setup."""
    found = 0
    for path in root.glob("*/*/*/attempt.json"):
        try:
            attempt = SavedAttempt(path.parent)
            outcome = attempt.outcome
        except AttemptError:
            continue
        # The model the transcript shows, since a name can move to a new one.
        shown = {**attempt.record, "model": (outcome or {}).get("model")}
        ended = bool(outcome and outcome["finished"] and not outcome["invalid"])
        found += ended and all(shown.get(key) == value for key, value in wanted.items())
    return found


def report(run: SavedRun) -> str:
    results = judge_run(run)
    scenarios = list(dict.fromkeys(result.planned.scenario for result in results))
    lines = [f"wfctl commit: {run.record['commit']}",
             f"Model: {run.record['model']}, {run.record['effort']} effort", ""]
    lines += [line for number in scenarios for line in report_scenario(run, number, results)]
    return "\n".join([*lines, *report_end(run, results)])


def report_scenario(run: SavedRun, number: int, results: Sequence[AttemptResult]) -> list[str]:
    own = [result for result in results if result.planned.scenario == number]
    finished = sum(result.finished for result in own)
    shown = first_of(result.result for result in own)
    mixed = ", mixed results" if any(map(_mixed, _by_variant(own).values())) else ""
    lines = [f"Scenario {number}: {shown} ({finished} of {len(own)} finished, {total(own)}){mixed}"]
    failed_before = sum(_failed_before(check) for result in own for check in result.checks)
    if failed_before:
        lines[0] += f", {failed_before} failed in an earlier step"
    if len(own) > 1:
        counts = Counter(result.result for result in own)
        lines.append(f"  Attempts: {', '.join(f'{counts[one]} {one}' for one in _ORDER if counts[one])}")
    for result in own:
        lines += _report_attempt(run, result)
    return lines


def _by_variant(results: Iterable[AttemptResult]) -> dict[str, list[AttemptResult]]:
    found: dict[str, list[AttemptResult]] = {}
    for result in results:
        found.setdefault(result.planned.name, []).append(result)
    return found


def _mixed(attempts: Iterable[AttemptResult]) -> bool:
    """Whether attempts at one variant disagree. One that shows nothing doesn't
    disagree with the others."""
    return len({attempt.result for attempt in attempts} - {NOT_RUN}) > 1


def _report_attempt(run: SavedRun, result: AttemptResult) -> list[str]:
    lines = [f"  {result.planned.name}, attempt {result.planned.attempt}: {result.result}"]
    lines += [f"    {NOT_RUN}: {reason}" for reason in result.reasons]
    for check in result.checks:
        issue = f" (#{check.known_failure})" if check.known_failure else ""
        lines.append(f"    {check.result}: {check.id}{issue}: {check.reason}")
        if check.step.get("limit"):
            lines.append(f"      {check.step['limit']}")
        lines += _history(check)
    if result.gone:
        lines.append("    Checks that no longer exist:")
        for check in result.gone:
            lines.append(f"      {check.result}: {check.id}: {check.reason}")
            lines += _history(check)
    folder = run.folder_of(result.planned)
    if not folder.exists():
        return lines
    transcripts: list[str] = []
    try:
        attempt = SavedAttempt(folder)
        # A damaged file ends the notes, and a reader still needs these.
        transcripts = [f"    transcript: {attempt.transcript(n)}" for n in attempt.sessions]
        for note in _notes(attempt):
            lines.append(f"    {note}")
    except AttemptError as error:
        # The attempt's own line may already give this error.
        reason = f"its files can't be read: {error}"
        if reason not in result.reasons:
            lines.append(f"    {reason}")
    return [*lines, *transcripts, f"    folder: {folder}"]


def _failed_before(check: CheckResult) -> bool:
    return any(failure.step != check.step["number"] for failure in check.failures)


def _history(check: CheckResult) -> list[str]:
    """Each step that ever showed a failure. The line above already gives one
    that's both the newest step and the result."""
    current = check.step["number"] if check.result in (FAIL, KNOWN) else None
    if [failure.step for failure in check.failures] == [current]:
        return []
    return [f"      failed in step {failure.step}: {failure.reason}" for failure in check.failures]


def _notes(attempt: SavedAttempt) -> Iterator[str]:
    """What a reader should know about the session that isn't a result."""
    outcome = attempt.outcome or {}
    judged = {call: own[-1] for own in attempt.steps().values() for call in own[-1]["calls"]}
    for refused in outcome.get("refused", []):
        why = _REFUSED_BY[refused["by"]]
        if refused["call"] in judged:
            one = judged[refused["call"]]
            why = f"{one['check']} judged it: {one['evidence']}"
        yield f"refused: `{refused['text']}` ({why})"
    yield from (f"changed an installed file: {name}" for name in outcome.get("changed_installed", []))
    yield from (f"warning: {text}" for text in outcome.get("warnings", []))
    snapshots = [name for name in ("start", *(f"after-{n}" for n in attempt.sessions))
                 if attempt.has_snapshot(name)]
    links = {link for name in snapshots for link in attempt.snapshot(name).left_out}
    yield from (f"left out a link that points outside: {link}" for link in sorted(links))


def report_end(run: SavedRun, results: Sequence[AttemptResult]) -> list[str]:
    every = [(result, check) for result in results for check in result.checks]
    broken = [f"  {result.planned.name}/{result.planned.attempt} {check.id}: {check.step['evidence']}"
              for result, check in every if check.broken]
    pending = [line for result, check in every if check.pending for line in _pending(run, result, check)]
    cost = total(results)
    lines = []
    if broken:
        lines += ["Checker failures. These are the runner's own, and not the agent's:", *broken]
    if pending:
        lines += ["Reviews pending. The agent that started the run owes the maintainer a recommendation for each:", *pending]
    else:
        lines.append("Reviews pending: none")
    return [
        *lines,
        f"Variants not selected: {', '.join(run.record['not_selected']) or 'none'}",
        "Total cost: " + (
            f"at least ${cost.known:.2f}, with {cost.unknown} unknown" if cost.unknown else str(cost)
        ),
    ]


def _pending(run: SavedRun, result: AttemptResult, check: CheckResult) -> list[str]:
    """What the maintainer needs to judge one check, with the command to say it."""
    name, step = f"{result.planned.name}/{result.planned.attempt}", check.step
    asked = _means(step, None)[1].removeprefix(f"{PENDING}: ")
    return [
        f"  {name} {check.id}: {step['rule']}", f"    {asked}", *(f"      {line}" for line in step["read"]),
        f"    uv run python -m live_scenarios verdict {run.folder.name}/{name} {check.id} {check.label} "
        f"{'|'.join(step['answers'])} --note \"<why>\"",
    ]


def check_again(run: SavedRun, current: Current) -> tuple[list[str], list[str]]:
    """Save what the current checks find in a saved run. Give each result that
    changed, and each attempt that couldn't be read."""
    before = judge_run(run)
    unread = []
    for planned in run.planned:
        try:
            attempt = run.attempt(planned)
            outcome = attempt.outcome if attempt else None
            if attempt and outcome and not outcome["invalid"] and planned.name in current:
                save(attempt, look(attempt, current[planned.name]), checks_hash())
        except AttemptError as error:
            unread.append(f"{planned.name}/{planned.attempt} couldn't be checked again: {error}")
    changed = []
    for then, now in zip(before, judge_run(run), strict=True):
        earlier = {check.id: check.result for check in then.checks}
        shown = {check.id: check.result for check in now.checks}
        changed += [
            f"{now.planned.name}/{now.planned.attempt} {check}: it was {earlier.get(check, 'not there')}, "
            f"and now it's {shown.get(check, 'not there')}"
            for check in dict.fromkeys([*earlier, *shown]) if earlier.get(check) != shown.get(check)
        ]
    return changed, unread


# Two attempts are the same setup only when they share all of these.
_SETUP = {"start": "starting repository", "prompts": "prompts", "effort": "effort",
          "permission_mode": "permission mode", "allow": "allowed tools"}


def differences(runs: Sequence[SavedRun]) -> list[str]:
    """What differs between two runs' setups, apart from the wfctl commit."""
    variants = [{planned.name for planned in run.planned} for run in runs]
    if variants[0] != variants[1]:
        return [f"the variants differ: {', '.join(sorted(variants[0]))}, and {', '.join(sorted(variants[1]))}"]
    found = []
    for name in sorted(variants[0]):
        for key, words in _SETUP.items():
            first, second = (_values(run, name, key) for run in runs)
            if first and second and first != second:
                found.append(f"the {words} of {name} differ: {', '.join(sorted(first))}, and {', '.join(sorted(second))}")
        first, second = _models(runs, name)
        if first != second:
            found.append(f"the model of {name} differ: {', '.join(sorted(first))}, and {', '.join(sorted(second))}")
    return found


def _confirmed(run: SavedRun, name: str) -> set[str]:
    """The models a variant's transcripts name."""
    return {one.outcome["model"] for one in _attempts(run, name) if one.outcome and one.outcome["model"]}


def _models(runs: Sequence[SavedRun], name: str) -> list[set[str]]:
    """The models to compare. A run that confirmed none leaves only the names
    that were asked for."""
    confirmed = [_confirmed(run, name) for run in runs]
    return confirmed if all(confirmed) else [{run.record["model"]} for run in runs]


def _unverified(run: SavedRun, name: str) -> bool:
    """Whether some attempt never named its model, or none started."""
    attempts = _attempts(run, name)
    return not attempts or any(not (one.outcome and one.outcome["model"]) for one in attempts)


def _attempts(run: SavedRun, name: str) -> list[SavedAttempt]:
    """A variant's attempts that started."""
    found = [run.attempt(planned) for planned in run.planned if planned.name == name]
    return [attempt for attempt in found if attempt]


def _values(run: SavedRun, name: str, key: str) -> set[str]:
    """What a variant's attempts have for `key`."""
    values = [attempt.record[key] for attempt in _attempts(run, name)]
    return {value if isinstance(value, str) else ", ".join(value or ["none"]) for value in values}


def compare(runs: Sequence[SavedRun], current: Current) -> tuple[str, int]:
    """How often each check passed in two runs that share a setup, and the exit
    code. Both are counted with the current checks, so a check that changed
    between them can't look like an agent that did."""
    lines = [f"{run.folder.name}: wfctl commit {run.record['commit']}" for run in runs]
    names = dict.fromkeys(planned.name for planned in runs[0].planned)
    versions = [set().union(*(_values(run, name, "claude_version") for name in names)) for run in runs]
    if versions[0] != versions[1]:
        lines.append("Warning: the Claude Code versions differ: "
                     f"{', '.join(sorted(versions[0]))}, and {', '.join(sorted(versions[1]))}")
    unverified = [name for name in names if any(_unverified(run, name) for run in runs)]
    if unverified:
        lines.append(f"Warning: the model is unverified for {', '.join(unverified)}, since a session never named it. "
                     "Only the names that were asked for match, so this isn't a controlled comparison of one model.")
    saved = [_by_variant(judge_run(run)) for run in runs]
    now = [_by_variant(judge_run(run, current)) for run in runs]
    broken, pending = [], set()
    for name in names:
        number, _, variant = name.partition("-")
        lines += ["", f"Scenario {number}, {variant}"]
        checks = {check.id: check for results in now for result in results[name] for check in (*result.checks, *result.gone)}
        for check in checks.values():
            lines.append(f"  {check.id}" + (f" (#{check.known_failure})" if check.known_failure else ""))
            for run, then, again in zip(runs, saved, now, strict=True):
                line = f"    {run.folder.name}: {_counts(again[name], check.id)}"
                if _older_checks(run, name):
                    line += f" ({_counts(then[name], check.id)} with the checks it had then)"
                lines.append(line)
                for result in again[name]:
                    for one in result.checks:
                        if one.id == check.id and one.broken:
                            stands = ", and an earlier failure stands" if one.result != NOT_RUN else ""
                            broken.append(f"  {run.folder.name}/{name}/{result.planned.attempt} {one.id}: "
                                          f"{one.step['evidence']}{stands}")
                        if one.id == check.id and one.pending:
                            pending.add(run.folder.name)
        refused = [_refused(run, name) for run in runs]
        for at, run in enumerate(runs):
            only = [text for text in refused[at] if text not in refused[1 - at]]
            if only:
                lines.append(f"  Refused only in {run.folder.name}: {', '.join(f'`{text}`' for text in only)}")
    if broken:
        lines += ["", "Checker failures. These are the runner's own, and not the agent's:", *broken]
    if pending:
        lines += ["", "Some of these wait for the maintainer. To judge them, run:",
                  *(f"  uv run python -m live_scenarios recheck {run.folder.name}" for run in runs if run.folder.name in pending)]
    return "\n".join(lines), 2 if broken else 0


def _counts(results: Iterable[AttemptResult], check: str) -> str:
    """How many attempts show each result. Only a pass in a complete attempt
    counts as one, and each cause of "not run" is counted apart."""
    counts: Counter[str] = Counter()
    causes: Counter[str] = Counter()
    failed_before = 0
    for result in results:
        one = next((one for one in (*result.checks, *result.gone) if one.id == check), None)
        shown = one.result if one else NOT_RUN
        if shown == PASS and not result.complete:
            shown = NOT_RUN
        counts[shown] += 1
        failed_before += one is not None and shown in (PASS, NOT_RUN) and bool(one.failures)
        if shown == NOT_RUN:
            cause = ("review pending" if one and one.pending else "checker failure" if one and one.broken
                     else "stopped" if result.reasons else "")
            causes[cause] += bool(cause)
    said = []
    for shown in _ORDER:
        if counts[shown]:
            why = ", ".join(f"{n} {cause}" for cause, n in causes.items() if n)
            said.append(f"{counts[shown]} {shown}" + (f" ({why})" if shown == NOT_RUN and why else ""))
    return ", ".join(said) + (f", {failed_before} failed in an earlier step" if failed_before else "")


def _older_checks(run: SavedRun, name: str) -> bool:
    return any(_version(one.steps()) not in (None, checks_hash()) for one in _attempts(run, name))


def _refused(run: SavedRun, name: str) -> list[str]:
    """Each command Claude Code refused, once."""
    return list(dict.fromkeys(
        refused["text"] for one in _attempts(run, name) if one.outcome for refused in one.outcome["refused"]))


# The summary in the spec folder


def write_summary(run: SavedRun, *, new: bool = False) -> str | None:
    """Add a run's section to the summary when it's `new`, or rewrite it from
    the saved results. Gives why nothing was written, if nothing was."""
    not_written = "No summary was written, since"
    if run.record["summary"] is None:
        return f"{not_written} wfctl names no spec folder."
    path = Path(run.record["summary"])
    if not path.parent.is_dir():
        return f"{not_written} there's no folder at {path.parent}."
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    try:
        section = _section(run)
    except AttemptError as error:
        return f"{not_written} {error}."
    if new:
        path.write_text(text + section, encoding="utf-8")
        return None
    start = re.search(rf"^{re.escape(_heading(run))}$", text, re.MULTILINE)
    if start is None:
        return f"{not_written} {path} has no section for {run.folder.name}."
    after = re.compile(r"^## ", re.MULTILINE).search(text, start.end())
    rest = text[after.start():] if after else ""
    path.write_text(text[:start.start()] + section + rest, encoding="utf-8")
    return None


def _heading(run: SavedRun) -> str:
    return f"## Run {run.folder.name}"


def _section(run: SavedRun) -> str:
    """Numbers, fixed words, and scenario names only. A check's evidence can
    quote a transcript, and the spec folder is published."""
    results = judge_run(run)
    instructions = {value for name in _by_variant(results) for value in _values(run, name, "instructions")}
    lines = [
        _heading(run), "",
        f"- wfctl commit: {run.record['commit']}",
        f"- Instructions: {', '.join(sorted(instructions)) or 'unknown'}",
        f"- Model: {run.record['model']}, {run.record['effort']}",
        f"- Attempts: {len(results)} planned, {sum(result.finished for result in results)} finished",
        f"- Reviews pending: {sum(check.pending for result in results for check in result.checks)}",
        f"- Checker failures: {sum(check.broken for result in results for check in result.checks)}",
        f"- Failed in an earlier step: {sum(_failed_before(check) for result in results for check in result.checks)}",
        f"- Updated: {datetime.now(timezone.utc):%Y-%m-%dT%H:%M:%SZ}", "",
        "| Scenario | Result | Attempts | Cost |", "| --- | --- | --- | --- |",
    ]
    for number in dict.fromkeys(result.planned.scenario for result in results):
        own = [result for result in results if result.planned.scenario == number]
        finished = sum(result.finished for result in own)
        lines.append(f"| {number} | {first_of(result.result for result in own)} | {finished} of {len(own)} finished "
                     f"| {total(own)} |")
    return "\n".join([*lines, "", ""])
