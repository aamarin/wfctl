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

from live_scenarios import _record
from live_scenarios._attempt import AttemptError, Planned, SavedAttempt, SavedRun, step_id
from live_scenarios._look import BROKE, HAD, LOST, STOPS, UNCLEAR, because, look, shown as shown_call
from live_scenarios._model import Check

PASS, FAIL, KNOWN, NOT_RUN = "pass", "fail", "known failure", "not run"
_ORDER = (FAIL, KNOWN, NOT_RUN, PASS)

PENDING = "review pending"
# The other reasons that one look leaves a check open.
NEVER_CAME_UP = "condition not reached"
NO_CHANCE = "no chance"
CHECK_BROKE = "checker failure"

# Where a result comes from.
CHECKED_HERE = "checked again here"
CHANGED = "evidence changed"
NEVER_ENDED = "it started and never ended"
STILL_GOING = "it's still going"
NO_QUOTE = "the quoted evidence isn't on this machine"

# What the maintainer can answer, and an agent can recommend. `no-chance` is only
# for an unclear chance, or for a failure whose condition a later look never saw.
ANSWERS = ("pass", "wrong", "left-out", "no-chance")

INVALID = {
    "setup": "invalid setup",
    "another wfctl": "nothing proves that it used only the tested wfctl",
}

NOT_WHOLE = {
    _record.NOT_SET_UP: "its first session couldn't be set up",
    _record.BROKE_OFF: "part of its evidence was lost",
    _record.NOT_WRITTEN: "its evidence couldn't be written",
}

_REFUSED_BY = {
    "rule": "an installed rule refused it", "hook": "an installed hook refused it",
    "prompt": "nobody was there to answer the prompt", "unknown": "Claude Code gave no reason",
}


@dataclass(frozen=True)
class Failure:
    """A step whose check found a failure, whatever later steps show."""

    step: int
    reason: str


@dataclass(frozen=True)
class Cleared:
    """A step whose check passed, and so settled every failure before it."""

    step: int
    reason: str


@dataclass(frozen=True)
class Recommendation:
    """An answer that an agent suggests to the maintainer for one step. Any
    program here can save one, so it's shown and never counted."""

    step: int
    answer: str
    note: str

    def __str__(self) -> str:
        return f"recommended for step {self.step}: {self.answer}: {self.note}"


@dataclass(frozen=True)
class CheckResult:
    """One check's current result, apart from its history."""

    id: str
    result: str
    reason: str
    known_failure: int | None = None
    # Why the newest step settles nothing, if it doesn't.
    open: str = ""
    pending: bool = False
    broken: bool = False
    # The history.
    failures: tuple[Failure, ...] = ()
    cleared: tuple[Cleared, ...] = ()
    recommended: tuple[Recommendation, ...] = ()
    # The failures that still count. Only `result_of` can tell, so nothing else
    # works it out from the history.
    standing: tuple[Failure, ...] = ()
    # What the maintainer can answer about the newest step.
    answers: tuple[str, ...] = ()
    # The newest step, which is the only one that takes a recommendation.
    step: Mapping[str, Any] = field(default_factory=dict)

    @property
    def label(self) -> str:
        return _label(self.step)

    @property
    def earlier(self) -> tuple[Failure, ...]:
        """The failures that an older step found, whether or not they still count."""
        return tuple(one for one in self.failures if one.step != self.step["number"])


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


def _said(result: str, cause: str) -> str:
    return f"{result} ({cause})" if result == NOT_RUN and cause else result


@dataclass(frozen=True)
class Verdict:
    """What one check settles about one attempt, and what it leaves open. A
    report's result and exit code and every number in a comparison come from
    these, so the two can't disagree about what counts."""

    id: str
    result: str
    # Why it isn't settled, or what the newest step still asks beside a failure.
    cause: str = ""
    known_failure: int | None = None
    # The maintainer still has to decide something.
    waiting: bool = False
    broken: bool = False
    earlier: tuple[Failure, ...] = ()
    # The check was removed after it failed here.
    gone: bool = False

    def __str__(self) -> str:
        return _said(self.result, self.cause)

    @property
    def settled(self) -> bool:
        return self.result != NOT_RUN

    @property
    def brief(self) -> bool:
        """Whether a count can say all of it. Anything else that's set can't be
        counted, and that includes a field somebody adds later."""
        cause = "" if self.settled else self.cause
        return self == Verdict(
            self.id, self.result, cause, self.known_failure, waiting=cause == PENDING, broken=cause == CHECK_BROKE)


@dataclass(frozen=True)
class AttemptResult:
    planned: Planned
    # Why it shows nothing, or why it shows less than a finished attempt would.
    reasons: tuple[str, ...]
    # What each check says about the attempt, whether or not it counts.
    observed: tuple[CheckResult, ...]
    finished: bool
    cost: Cost
    # Checks that were renamed or removed after they failed here.
    observed_gone: tuple[CheckResult, ...] = ()
    # Whether it's evidence about the tested commit. If not, nothing counts it
    # and it takes no recommendation, and the report still shows what was observed.
    valid: bool = True
    # Where the result comes from, when it isn't only from a check that just ran.
    source: str = ""
    # Whether the result comes from the record alone.
    recorded: bool = False
    # How many of its checks this version doesn't know. One could have failed.
    unknown: int = 0

    @property
    def complete(self) -> bool:
        """Whether a pass in it counts as a success."""
        return not self.reasons

    @property
    def result(self) -> str:
        """The first result in order of any check that counts. A removed check
        can only add a failure."""
        return first_of(one.result for one in self.verdicts if not one.gone or one.result in (FAIL, KNOWN))

    @property
    def verdicts(self) -> tuple[Verdict, ...]:
        """What each check that counts settles, which a report and a comparison
        both read. A pass settles nothing in an attempt that isn't complete."""
        found = []
        for one, gone in [*((one, False) for one in self.checks), *((one, True) for one in self.gone)]:
            result, cause = (NOT_RUN, self.cause) if one.result == PASS and not self.complete else (one.result, one.open)
            found.append(Verdict(one.id, result, cause, one.known_failure, one.pending, one.broken, one.earlier, gone))
        return tuple(found)

    def verdict(self, check: str) -> Verdict:
        return next((one for one in self.verdicts if one.id == check), Verdict(check, NOT_RUN, self.cause))

    @property
    def cause(self) -> str:
        """Why a check shows nothing here, if the check itself doesn't say."""
        return ("invalid" if not self.valid else "no result" if self.recorded and not self.observed
                else "unknown check" if self.unknown else "stopped" if self.reasons else "no result")

    @property
    def brief(self) -> bool:
        return self.complete and all(one.brief for one in self.verdicts)

    @property
    def checks(self) -> tuple[CheckResult, ...]:
        """The checks that count."""
        return self.observed if self.valid else ()

    @property
    def gone(self) -> tuple[CheckResult, ...]:
        """The removed checks that count, which are the ones that failed. A
        recommendation on one is only shown."""
        return tuple(one for one in self.observed_gone if one.failures) if self.valid else ()


# Steps: what a check found, each time it found something new


Steps = Mapping[str, Sequence[Mapping[str, Any]]]


def _with_new(
    steps: Steps, attempt: SavedAttempt, seen: Iterable[Mapping[str, Any]], version: str,
) -> dict[str, list[dict[str, Any]]]:
    """These steps, and a new one for each check that found something its newest
    step doesn't hold. Nothing is saved, and each new one says so."""
    found = {check: [dict(step) for step in own] for check, own in steps.items()}
    at = datetime.now(timezone.utc).isoformat(timespec="microseconds")
    for one in seen:
        own = found.setdefault(one["check"], [])
        step = {**one, "checks": version, "at": at}
        step["id"] = step_id(attempt.record, step)
        if not own or own[-1]["id"] != step["id"]:
            own.append({**step, "number": len(own) + 1, "unsaved": True})
        elif own[-1]["evidence"] == NO_QUOTE:
            # The check just found the quote that the deleted file had, so it's saved again.
            own[-1] = {**step, **{name: own[-1][name] for name in ("number", "at", "order")}, "unsaved": True}
    return found


def save(attempt: SavedAttempt, seen: Iterable[Mapping[str, Any]], version: str) -> None:
    _save_new(attempt, _with_new(attempt.steps(), attempt, seen, version))


def _save_new(attempt: SavedAttempt, steps: Steps) -> None:
    for check, own in steps.items():
        for step in own:
            if step.get("unsaved"):
                attempt.save_step(check, {name: value for name, value in step.items() if name != "unsaved"})


# What a step holds that the record can't, since it can quote the session.
_QUOTED = ("evidence", "why", "rule", "read", "limit", "calls")
_CHANCES = {LOST: "the agent had no chance to do it", UNCLEAR: "it isn't clear whether the agent had the chance"}


def _saved_steps(attempt: SavedAttempt | None, kept: Mapping[str, Any] | None) -> tuple[Steps, int]:
    """Each check's steps, and how many checks this version doesn't know. The
    record gives every result, and the files give only the quotes."""
    if kept is None or kept["reason"] is not None:
        return attempt.steps() if attempt else {}, 0
    quotes = attempt.quotes() if attempt else {}
    steps: dict[str, list[dict[str, Any]]] = {}
    unknown = set()
    for found in kept["findings"]:
        if found["check"] not in _record.CHECKS:
            unknown.add(found["check"])
            continue
        quoted = quotes.get(found["id"], {
            "evidence": NO_QUOTE, "why": _CHANCES.get(found["chance"], ""), "rule": NO_QUOTE, "read": [], "limit": "", "calls": []})
        steps.setdefault(found["check"], []).append({
            **{name: quoted[name] for name in _QUOTED},
            **{name: value for name, value in found.items() if name not in ("place", "looked_at", "runner_commit")},
            "order": found["place"], "at": found["looked_at"],
        })
    return dict(sorted(steps.items(), key=lambda own: own[1][-1]["order"])), len(unknown)


def _up_to(steps: Steps, version: str) -> Steps:
    """Each check's steps up to the last look of this version. A check it didn't
    have keeps what was found before that, since an earlier failure still counts."""
    last = max((step["at"] for own in steps.values() for step in own if step["checks"] == version), default="")
    cut = {check: [step for step in own if step["at"] <= last] for check, own in steps.items()}
    return {check: own for check, own in cut.items() if own}


def _version(steps: Steps) -> str | None:
    """Which checks looked last. A look with another version gives each of its
    checks a new step, so one without it wasn't there anymore."""
    newest = [own[-1] for own in steps.values()]
    return max(newest, key=lambda step: step["at"])["checks"] if newest else None


def _listed(failures: Iterable[Failure]) -> str:
    return "; ".join(f"{failure.reason} (step {failure.step})" for failure in failures)


def _means(step: Mapping[str, Any]) -> tuple[str | None, str, str]:
    """What one step shows about the agent, why it settles nothing, if it
    doesn't, and the text that says so."""
    found, evidence, why = step["found"], step["evidence"], step["why"]
    match found:
        case "pass" | "fail":
            return found, "", evidence
        case "not reached":
            return NOT_RUN, NEVER_CAME_UP, f"{NEVER_CAME_UP}: {evidence}"
        case "missing" if step["chance"] == HAD:
            return FAIL, "", evidence
        case "missing" if step["chance"] == LOST:
            return None, NO_CHANCE, f"{why}, and {evidence}"
        case "missing":
            return None, PENDING, f"{PENDING}: {evidence}, and {why}"
        case "needs a person":
            return None, PENDING, f"{PENDING}: {evidence}"
    return None, CHECK_BROKE, f"{CHECK_BROKE}: {evidence}"


def result_of(steps: Sequence[Mapping[str, Any]], recommendations: Sequence[Mapping[str, Any]]) -> CheckResult:
    """One check's result for one saved attempt. A failure counts until the
    check finds a pass, and then only a new failure counts. A recommendation is
    carried along for the report, and decides nothing."""
    failures: list[Failure] = []
    cleared: list[Cleared] = []
    recommended: list[Recommendation] = []
    standing: tuple[Failure, ...] = ()
    for step in steps:
        number = step["number"]
        result, cause, reason = _means(step)
        recommended += [Recommendation(number, one["recommendation"], one["note"]) for one in recommendations
                        if one["step"] == number and one["id"] == step["id"]]
        if result == FAIL:
            failures.append(Failure(number, reason))
            standing = (*standing, failures[-1])
        elif result == PASS and standing:
            cleared.append(Cleared(number, reason))
            standing = ()
    newest, issue = steps[-1], steps[-1]["known_failure"]
    # That its condition never came up doesn't show that a failure was wrong, so
    # only the maintainer can say whether it was.
    never = newest["found"] == "not reached"
    answers = ("wrong", "no-chance") if never and standing else tuple(newest["answers"])
    if standing and standing[-1].step != newest["number"]:
        result, since = FAIL, f"{reason}, which doesn't clear it" if never else reason
        reason = f"{standing[-1].reason} (step {standing[-1].step}, and since then {since})"
    if result == PASS and issue:
        reason = f"{reason} #{issue} may be fixed."
    return CheckResult(
        newest["check"], KNOWN if result == FAIL and issue else result or NOT_RUN, reason, issue,
        open=cause, pending=bool(answers), broken=newest["found"] == BROKE, failures=tuple(failures), cleared=tuple(cleared),
        recommended=tuple(recommended), standing=standing, answers=answers, step=newest,
    )


def _quote_gone(check: CheckResult) -> bool:
    """Whether a quote that the question is about isn't here. If the newest step
    never came to its condition, the question is about the earlier failures."""
    return check.step["evidence"] == NO_QUOTE or (
        check.step["found"] == "not reached" and any(failure.reason == NO_QUOTE for failure in check.standing))


class RecommendationRefused(Exception):
    """There's no question here that it could be about."""

    def __init__(self, why: str) -> None:
        # It can quote what the agent under test wrote.
        super().__init__(*_printed([why]))


def recommend(result: AttemptResult, attempt: SavedAttempt, check: str, step: str, answer: str, note: str) -> None:
    """Save what an agent suggests to the maintainer about the step it read."""
    if result.recorded:
        raise RecommendationRefused(f"this attempt takes no recommendation: {result.source}, and nobody can read what the check read")
    if not result.checks:
        raise RecommendationRefused(f"this attempt takes no recommendation: {'; '.join(result.reasons)}")
    shown = {one.id: one for one in result.checks}
    if check not in shown:
        raise RecommendationRefused(f"no check is called {check}. This attempt's checks are: {', '.join(shown)}")
    one = shown[check]
    if _quote_gone(one):
        raise RecommendationRefused(f"this attempt takes no recommendation about {check}: {NO_QUOTE}")
    if one.broken:
        raise RecommendationRefused(f"{check} broke, so there's nothing to judge: {one.step['evidence']}")
    if not one.answers:
        raise RecommendationRefused(
            f"the runner settled {check}, so it takes no recommendation. It's {one.result}: {one.reason}")
    if step != one.label:
        raise RecommendationRefused(
            f"{step} isn't the newest step of {check}, so nothing was saved. The newest is {one.label}: {one.step['evidence']}")
    if answer not in one.answers:
        raise RecommendationRefused(f"{check} doesn't take {answer}. It takes: {', '.join(one.answers)}")
    attempt.save_recommendation({
        "check": check, "step": one.step["number"], "id": one.step["id"], "recommendation": answer, "note": note,
        "at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    })


def checks_hash() -> str:
    """Identifies the checks and what makes a step from them, so a result from an older
    version is never compared with a newer one."""
    folder = Path(__file__).parent
    files = [folder / f"{name}.py" for name in ("_actions", "_attempt", "_look", "_model", "_starts")]
    # A check reads a report with the fixtures' own code.
    for part in ("fixtures", "scenarios"):
        files += sorted((folder / part).glob("*.py"))
    texts = [path.read_bytes() for path in files]
    return hashlib.sha256(b"\0".join(texts)).hexdigest()


def first_of(results: Iterable[str]) -> str:
    """The result that counts. Nothing at all counts as not run."""
    return min(results, key=_ORDER.index, default=NOT_RUN)


@dataclass(frozen=True)
class _Ended:
    """How an attempt ended, from its outcome or from the record."""

    finished: bool
    cost: Cost
    invalid: str = ""
    stopped: str = ""
    # The refused command after which nothing succeeded.
    refused: str = ""


def _from_outcome(outcome: Mapping[str, Any]) -> _Ended:
    refused = ""
    if outcome["locked_out"]:
        last = next(one for one in reversed(outcome["refused"]) if one["session"] in outcome["locked_out"])
        refused = f"`{shown_call(last)}`"
    return _Ended(
        outcome["finished"], _sum(outcome["costs"]), refused=refused,
        invalid=because(INVALID, outcome["invalid"]) if outcome["invalid"] else "",
        stopped=because(STOPS, outcome["stopped"]) if outcome["stopped"] else "")


def _from_record(kept: Mapping[str, Any]) -> _Ended:
    return _Ended(
        kept["finished"], _sum(kept["costs"]), refused="its last command" if kept["locked_out"] else "",
        invalid=INVALID[kept["invalid"]] if kept["invalid"] else "", stopped=STOPS[kept["stopped"]] if kept["stopped"] else "")


def judge(
    planned: Planned, attempt: SavedAttempt | None, cannot_run: str | None = None,
    checks: Sequence[Check] | None = None, kept: Mapping[str, Any] | None = None, *,
    changed: bool = False, version: str | None = None, going: bool = False, no_checks: bool = False,
) -> AttemptResult:
    """What one planned attempt shows. `kept` is what the run's record says of
    it. With `checks`, evidence that matches the record is judged by what they
    find in it now. Evidence that's gone or `changed` leaves the recorded result,
    and so does a `version` of the checks, which gives the result it had then.
    With `no_checks`, the variant has no current ones, so nothing looked again."""
    def not_run(reason: str, cost: Cost | None = None, source: str = "") -> AttemptResult:
        return AttemptResult(planned, (reason,), (), False, cost or _cost(attempt), source=source, recorded=bool(source))

    if kept is not None and kept["ended"] is None:
        return not_run(STILL_GOING if going else NEVER_ENDED, Cost(unknown=1))
    if kept is not None and kept["reason"] in NOT_WHOLE:
        return not_run(f"it started, and {NOT_WHOLE[kept['reason']]}", _sum(kept["costs"]))
    recorded = kept is not None and (attempt is None or changed or version is not None)
    source = _source(kept, changed, version) if kept and (recorded or no_checks) else CHECKED_HERE if kept and checks is not None else ""
    if recorded and kept:
        if kept["reason"] is not None:
            return not_run("a value in its evidence broke one of the record's rules, so only its cost was recorded",
                           _sum(kept["costs"]), source)
        ended = _from_record(kept)
    elif attempt is None:
        return not_run(cannot_run or (STILL_GOING if going else "it never started"))
    elif attempt.outcome is None:
        return not_run("the run ended before it saved an outcome")
    else:
        ended = _from_outcome(attempt.outcome)
    valid = not ended.invalid
    steps, unknown = _saved_steps(attempt, kept)
    if version is not None:
        steps = _up_to(steps, version)
    elif attempt is not None and not recorded and checks is not None:
        steps = _with_new(steps, attempt, look(attempt, checks), checks_hash())
    if valid and not steps and not unknown:
        return not_run("it has no result from these checks" if version else "its checks haven't run", ended.cost, source)
    recommended = _recommended(attempt, kept)
    newest = _version(steps)
    results = [result_of(own, [one for one in recommended if one["check"] == check]) for check, own in steps.items()]
    shown = tuple(one for one in results if one.step["checks"] == newest)
    # No current check can settle what these found.
    gone = tuple(one for one in results if one.step["checks"] != newest and (one.failures or one.recommended))
    reasons = [text for text in (ended.invalid, ended.stopped) if text]
    if unknown:
        reasons.append(f"this version doesn't know {unknown} of its checks, so the report leaves {'it' if unknown == 1 else 'them'} out")
    # Nothing else shows that an agent whose last command was refused had finished.
    work = [one.result for one in shown if one.step["finds_work"]]
    finished = valid and ended.finished
    if finished and ended.refused and not (work and set(work) == {PASS}):
        reasons.append(f"Claude Code refused {ended.refused}, and nothing after it succeeded")
    return AttemptResult(
        planned, tuple(reasons), shown, finished, ended.cost, observed_gone=gone, valid=valid, source=source, recorded=recorded,
        unknown=unknown,
    )


def _recommended(attempt: SavedAttempt | None, kept: Mapping[str, Any] | None) -> list[dict[str, Any]]:
    try:
        return attempt.recommendations() if attempt else []
    except AttemptError:
        # A recommendation counts for nothing, so a damaged file changes no result.
        if kept is None:
            raise
        return []


def _source(kept: Mapping[str, Any], changed: bool, version: str | None) -> str:
    """When a recorded result was given, and by which checks."""
    own = [one for one in kept["findings"] if version in (None, one["checks"])]
    newest = max(own, key=lambda one: one["looked_at"], default=None)
    at = f"recorded {(newest['looked_at'] if newest else kept['ended'])[:10]}"
    if changed:
        return f"{CHANGED}, {at}"
    return f"{at}, checks {newest['runner_commit'][:12]}" if newest else at


def _cost(attempt: SavedAttempt | None) -> Cost:
    if attempt is None:
        return Cost()
    return _sum(attempt.outcome["costs"] if attempt.outcome else [None for _ in attempt.sessions])


def _sum(costs: Sequence[float | None]) -> Cost:
    # The same limits as the record's, so the total stays when the evidence goes.
    costs = _record.rounded(costs)
    return Cost(sum(cost for cost in costs if cost is not None), costs.count(None))


# The checks each variant has now, by its folder's name.
Current = Mapping[str, Sequence[Check]]


def _evidence(run: SavedRun, planned: Planned, kept: Mapping[str, Any] | None) -> tuple[SavedAttempt | None, bool]:
    """An attempt's saved files, and whether they changed since the record was
    written. Files that can't be read did."""
    whole = kept is not None and kept["digest"] is not None
    try:
        attempt = run.attempt(planned)
        return attempt, bool(whole and attempt and kept and attempt.digest() != kept["digest"])
    except (OSError, AttemptError):
        # Without a digest, the record already says why there's no result.
        if kept is None:
            raise
        return None, whole


def judge_run(
    run: SavedRun, current: Current | None = None, *, versions: Mapping[str, str] | None = None, going: bool = False,
) -> list[AttemptResult]:
    """What each planned attempt shows, from its record, or from what the
    `current` checks find in its evidence. `versions` has the checks to go back
    to for some variants. Nothing is saved."""
    cannot = run.record["cannot_run"]
    record = _record.load(run.folder)
    results = []
    for planned in run.planned:
        try:
            kept = _record.attempt_of(record, planned) if record else None
            attempt, changed = _evidence(run, planned, kept)
            checks = None if current is None else current.get(planned.name)
            results.append(judge(
                planned, attempt, cannot.get(planned.name), checks, kept, changed=changed,
                version=(versions or {}).get(planned.name), going=going, no_checks=current is not None and checks is None))
        except AttemptError as error:
            results.append(AttemptResult(
                planned, (f"its files can't be read: {error}",), (), False, Cost(unknown=1),
            ))
    return results


def total(results: Iterable[AttemptResult]) -> Cost:
    return sum((result.cost for result in results), Cost())


def exit_code(results: Sequence[AttemptResult], *, unknown: int = 0) -> int:
    """A broken check or one that waits for a person gives 2 here and not through
    its result, since a known failure counts before "not run" and would hide it."""
    shown = {result.result for result in results}
    unsettled = any(one.broken or one.waiting for result in results for one in result.verdicts if not one.gone)
    return 1 if FAIL in shown else 2 if NOT_RUN in shown or unsettled or unknown or not results else 0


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


def report(run: SavedRun, results: Sequence[AttemptResult] | None = None) -> str:
    results = judge_run(run) if results is None else results
    scenarios = list(dict.fromkeys(result.planned.scenario for result in results))
    lines = [f"wfctl commit: {run.record['commit']}",
             f"Model: {run.record['model']}, {run.record['effort']} effort", ""]
    lines += [line for number in scenarios for line in report_scenario(run, number, results)]
    return "\n".join([*lines, *report_end(run, results)])


def _printed(lines: Iterable[str]) -> list[str]:
    """Each line with nothing in it that starts another one or moves the cursor.
    Evidence and notes can quote what an agent wrote, and a line break there
    would print the agent's text where the runner's own results go."""
    return ["".join(one if one.isprintable() else " " for one in line) for line in lines]


def report_scenario(run: SavedRun, number: int, results: Sequence[AttemptResult]) -> list[str]:
    own = [result for result in results if result.planned.scenario == number]
    finished = sum(result.finished for result in own)
    shown = first_of(result.result for result in own)
    mixed = ", mixed results" if any(map(_mixed, _by_variant(own).values())) else ""
    lines = [f"Scenario {number}: {shown} ({finished} of {len(own)} finished, {total(own)}){mixed}"]
    failed_before = sum(bool(check.earlier) for result in own for check in result.checks)
    if failed_before:
        lines[0] += f", {failed_before} failed in an earlier step"
    if len(own) > 1:
        counts = Counter(result.result for result in own)
        lines.append(f"  Attempts: {', '.join(f'{counts[one]} {one}' for one in _ORDER if counts[one])}")
    for result in own:
        lines += _report_attempt(run, result)
    return _printed(lines)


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
    lines = _shown(result)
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


def _shown(result: AttemptResult, run: str = "") -> list[str]:
    """What an attempt shows, without its files. A comparison prints this too, so
    the two can't say different things."""
    lines = [f"  {run}{result.planned.name}, attempt {result.planned.attempt}: {result.result}"
             + (f" ({result.source})" if result.source else "")]
    lines += [f"    {NOT_RUN}: {reason}" for reason in result.reasons]
    if not result.valid and (result.observed or result.observed_gone):
        lines.append("    What its checks saw, which doesn't count and takes no recommendation:")
    indent = "    " if result.valid else "      "
    lines += [f"{indent}{line}" for check in result.observed for line in _report_check(check, result.valid)]
    if result.observed_gone:
        lines.append(f"{indent}Checks that no longer exist:")
        lines += [f"{indent}  {line}" for check in result.observed_gone for line in _report_check(check, result.valid)]
    return lines


def _report_check(check: CheckResult, valid: bool) -> list[str]:
    """One check's current result, and under it every earlier failure."""
    issue = f" (#{check.known_failure})" if check.known_failure else ""
    # "Reviews pending" asks for a judgment and shows what to read. An attempt
    # that doesn't count isn't in it.
    unjudged = check.pending and not valid
    reason = re.sub(rf"(^|and since then ){PENDING}: ", r"\1nobody judged it: ", check.reason) if unjudged else check.reason
    lines = [f"{check.result}: {check.id}{issue}: {reason}"]
    if check.step.get("limit"):
        lines.append(f"  {check.step['limit']}")
    lines += [f"  {line}" for line in check.step["read"]] if unjudged else []
    return lines + _history(check)


def _history(check: CheckResult) -> list[str]:
    """Each step that showed a failure or cleared one, and each recommendation.
    The line above already gives the newest step's own reading."""
    newest = check.step["number"]
    lines: list[tuple[int, str]] = []
    if check.earlier:
        lines += [(one.step, f"  failed in step {one.step}: {one.reason}") for one in check.failures]
    lines += [(one.step, f"  cleared in step {one.step}: {one.reason}") for one in check.cleared if one.step != newest]
    lines += [(one.step, f"  {one}") for one in check.recommended]
    return [line for _, line in sorted(lines, key=lambda one: one[0])]


def _notes(attempt: SavedAttempt) -> Iterator[str]:
    """What a reader should know about the session that isn't a result."""
    outcome = attempt.outcome or {}
    judged = {call: own[-1] for own in attempt.steps().values() for call in own[-1]["calls"]}
    for refused in outcome.get("refused", []):
        why = _REFUSED_BY[refused["by"]]
        if refused["call"] in judged:
            one = judged[refused["call"]]
            why = f"{one['check']} judged it: {one['evidence']}"
        yield f"refused: `{shown_call(refused)}` ({why})"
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
    asked = [check for _, check in every if check.answers]
    cost = total(results)
    lines = []
    if broken:
        lines += ["Checker failures. These are the runner's own, and not the agent's:", *broken]
    if pending:
        lines += ["Reviews pending. Each one waits for the maintainer's decision, which the runner can't record yet. The agent that "
                  "started the run owes the maintainer a recommendation for each, and it changes no result:", *pending]
    else:
        lines.append("Reviews pending: none")
    return _printed([
        *lines,
        f"Checks that needed a person: {len(asked)} of {len(every)}",
        *([f"Variants not selected: {', '.join(run.record['not_selected']) or 'none'}"]
          if run.record["not_selected"] is not None else []),
        *([f"Variants this version doesn't know, which this report leaves out: {run.record['unknown']}"]
          if run.record.get("unknown") else []),
        "Total cost: " + (
            f"at least ${cost.known:.2f}, with {cost.unknown} unknown" if cost.unknown else str(cost)
        ),
    ])


def _pending(run: SavedRun, result: AttemptResult, check: CheckResult) -> list[str]:
    """What the maintainer needs to judge one check, what was recommended, and
    the command an agent recommends with."""
    name, step = f"{result.planned.name}/{result.planned.attempt}", check.step
    asked = _means(step)[2].removeprefix(f"{PENDING}: ")
    counted = _listed(check.standing)
    beside = []
    # The answer is about every one of these, so the maintainer has to see them all.
    if step["found"] == "not reached":
        mistakes = "was this failure a mistake" if len(check.standing) == 1 else "were these failures mistakes"
        asked = f"{mistakes}? {counted}. Since then, {asked}"
    elif counted:
        beside = [f"    {'an earlier failure still counts' if len(check.standing) == 1 else 'earlier failures still count'}: {counted}"]
    # Nobody can read a quote that's gone, and only a current check can find it again.
    if result.recorded or _quote_gone(check):
        last = "    Nobody can answer it here, since the evidence is changed or isn't on this machine."
    elif step.get("unsaved"):
        last = f"    To save this result first: uv run python -m live_scenarios recheck {run.folder.name}"
    else:
        last = (f"    uv run python -m live_scenarios recommend {run.folder.name}/{name} {check.id} {check.label} "
                f"{'|'.join(check.answers)} --note \"<why>\"")
    return [
        f"  {name} {check.id}: {step['rule']}", f"    {asked}", *(f"      {line}" for line in step["read"]), *beside,
        *(f"    {one}" for one in check.recommended if one.step == step["number"]), last,
    ]


def check_again(run: SavedRun, current: Current, runner_commit: str) -> tuple[list[str], list[str]]:
    """Save what the current checks find in a saved run. Give each result that
    changed, and each attempt that couldn't be checked."""
    before, record = judge_run(run), _record.load(run.folder)
    unread = []
    for planned in run.planned:
        name = f"{planned.name}/{planned.attempt}"
        try:
            if planned.name in current:
                _check_one(run, planned, current[planned.name], runner_commit)
            elif record and _record.attempt_of(record, planned) or run.folder_of(planned).exists():
                unread.append(f"{name}: this version has no checks for it, so its earlier results stay as they were")
        except _record.BadField as bad:
            unread.append(f"{name}: {bad}, so its earlier results stay as they were")
        except AttemptError as error:
            unread.append(f"{name} couldn't be checked again: {error}")
    changed = []
    for then, now in zip(before, judge_run(run), strict=True):
        earlier = {check.id: _said(check.result, check.open) for check in then.observed}
        shown = {check.id: _said(check.result, check.open) for check in now.observed}
        beside = "" if now.valid else " (not counted)"
        changed += [
            f"{now.planned.name}/{now.planned.attempt} {check}{beside}: it was {earlier.get(check, 'not there')}, "
            f"and now it's {shown.get(check, 'not there')}"
            for check in dict.fromkeys([*earlier, *shown]) if earlier.get(check) != shown.get(check)
        ]
    return changed, unread


def _check_one(run: SavedRun, planned: Planned, checks: Sequence[Check], runner_commit: str) -> None:
    record = _record.load(run.folder)
    kept = _record.attempt_of(record, planned) if record else None
    # Evidence that isn't whole is never judged.
    if kept is not None and (kept["ended"] is None or kept["reason"] in NOT_WHOLE):
        return
    attempt, changed = _evidence(run, planned, kept)
    if changed:
        raise AttemptError("its evidence changed since the run")
    if attempt is None and kept is not None:
        raise AttemptError("its evidence isn't on this machine")
    if attempt is None or not attempt.outcome:
        return
    steps = _with_new(_saved_steps(attempt, kept)[0], attempt, look(attempt, checks), checks_hash())
    # The record is checked before anything is saved, so the two never disagree.
    if record and kept and kept["reason"] is None:
        record = _record.looked_again(record, planned, steps=steps, runner_commit=runner_commit)
    _save_new(attempt, steps)
    if record:
        _record.save(run.folder, record)


def _recorded_attempts(run: SavedRun, name: str | None = None) -> list[_record.Record]:
    """What the record says of each attempt that started, or of one variant's."""
    record = _record.load(run.folder)
    return [one for row in (record["variants"] if record else []) for one in row["attempts"]
            if name in (None, f"{row['scenario']}-{row['variant']}")]


# Two attempts are the same setup only when they share all of these.
_SETUP = {"start": "starting repository", "prompts": "prompts", "permission_mode": "permission mode", "allow": "allowed tools"}


def differences(runs: Sequence[SavedRun]) -> list[str]:
    """What differs between two runs' setups, apart from the wfctl commit. The
    records say, since either run's evidence can be on another machine."""
    variants = [{planned.name for planned in run.planned} for run in runs]
    if variants[0] != variants[1]:
        return [f"the variants: {', '.join(sorted(variants[0]))}, and {', '.join(sorted(variants[1]))}"]
    found = [f"the {name}: {runs[0].record[name]}, and {runs[1].record[name]}"
             for name in ("model", "effort") if runs[0].record[name] != runs[1].record[name]]
    for name in sorted(variants[0]):
        attempts = [_recorded_attempts(run, name) for run in runs]
        for key, words in _SETUP.items():
            first, second = ({one[key] for one in own} for own in attempts)
            if first and second and first != second:
                found.append(f"the {words} of {name}")
        shown = [{(one["model_shown"], one["model_date"]) for one in own if one["model_shown"] in (_record.SAME, _record.OTHER)}
                 for own in attempts]
        if any(kind == _record.OTHER for own in shown for kind, _ in own):
            found.append(f"the model that a session of {name} named, and the one that was asked for")
        elif all(shown) and shown[0] != shown[1]:
            found.append(f"the model's date, in the sessions of {name}")
    return found


HERE, GONE = "here", "gone"


@dataclass(frozen=True)
class _Counted:
    """An attempt that counts, and where its evidence is."""

    kept: Mapping[str, Any] | None
    attempt: SavedAttempt | None
    place: str

    @property
    def has_results(self) -> bool:
        return self.kept is None or self.kept["reason"] is None

    @property
    def valid(self) -> bool:
        """Whether its results count, as the record says, or as its evidence does
        if the record can't."""
        if self.kept and self.has_results:
            return not self.kept["invalid"]
        outcome = self.attempt.outcome if self.attempt and self.place == HERE else None
        return not (outcome and outcome["invalid"])


def _counted(run: SavedRun, name: str) -> list[_Counted]:
    """A variant's attempts, without the ones that never ended or whose evidence
    isn't whole. Nothing counts those, so nothing reads their files."""
    found, record = [], _record.load(run.folder)
    for planned in run.planned:
        kept = _record.attempt_of(record, planned) if record else None
        if planned.name != name or kept and (kept["ended"] is None or kept["reason"] in NOT_WHOLE):
            continue
        attempt, changed = _evidence(run, planned, kept)
        if kept or attempt:
            found.append(_Counted(kept, attempt, CHANGED if changed else HERE if attempt else GONE))
    return found


def _all_here(counted: Sequence[_Counted]) -> bool:
    """Whether today's checks can look at every result a run has for a variant."""
    return any(one.place == HERE and one.valid for one in counted) and all(one.place == HERE for one in counted if one.has_results)


def _versions(run: SavedRun, name: str) -> dict[str, tuple[int, str]]:
    """Each version of the checks that gave a variant a result that counts, with
    how many attempts it did that for and when it last did."""
    found: dict[str, tuple[int, str]] = {}
    for attempt in _recorded_attempts(run, name):
        if attempt["invalid"]:
            continue
        looked: dict[str, str] = {}
        for one in attempt["findings"]:
            if one["check"] in _record.CHECKS:
                looked[one["checks"]] = max(looked.get(one["checks"], ""), one["looked_at"])
        for version, at in looked.items():
            attempts, last = found.get(version, (0, ""))
            found[version] = attempts + 1, max(last, at)
    return found


def _shared_version(runs: Sequence[SavedRun], name: str) -> str | None:
    """The version of the checks that gave a variant results in the most attempts,
    among those that every one of these runs has, and the newest between equals.
    Any one version can miss what another found, so `_uncounted` names that."""
    given = [_versions(run, name) for run in runs]
    return max(set(given[0]).intersection(*given[1:]), default=None, key=lambda one: (
        sum(own[one][0] for own in given), max(own[one][1] for own in given), one))


def _uncounted(
    run: SavedRun, name: str, counted: Iterable[AttemptResult], newest: Iterable[AttemptResult], checks: str,
) -> Iterator[tuple[str, bool]]:
    """What the newest look at a variant settles or leaves open and the counts
    don't show, and whether each one is a failure that still stands."""
    for result, last in zip(counted, newest, strict=True):
        where = f"  {run.folder.name}/{name}/{result.planned.attempt}"
        if result == last:
            continue
        if result.recorded and not result.observed:
            failed = ", and it failed with other checks" if last.result in (FAIL, KNOWN) else ""
            yield f"{where} has no result from the checks that {checks}{failed}", last.result == FAIL
            continue
        shown = {one.id: one for one in result.verdicts}
        for one in last.verdicts:
            then = shown.get(one.id)
            if then is None or str(then) != str(one):
                cleared = then and then.result in (FAIL, KNOWN) and one.result not in (FAIL, KNOWN)
                yield (f"{where} {one.id}: the counts leave out its newest result, {one}, since other checks gave it"
                       + (". A later pass cleared the failure that they show" if cleared else ""), one.result == FAIL)


def _settled(counted: Iterable[AttemptResult], newest: Iterable[AttemptResult]) -> set[str]:
    """The checks that settled something in a run, and that the newest look at
    the same attempt didn't open again."""
    found = set()
    for result, last in zip(counted, newest, strict=True):
        again = {one.id: one for one in last.verdicts}
        found |= {one.id for one in result.verdicts if one.settled and again.get(one.id, one).settled}
    return found


def _nothing_to_compare(
    runs: Sequence[SavedRun], name: str, now: Sequence[Mapping[str, Sequence[AttemptResult]]],
    latest: Sequence[Mapping[str, Sequence[AttemptResult]]],
) -> list[str]:
    """Why a variant's counts compare nothing, if no check settled something in
    both runs. Two runs that left everything open would read as two that agree."""
    settled = [_settled(own[name], newest[name]) for own, newest in zip(now, latest, strict=True)]
    if set.intersection(*settled):
        return []
    empty = [run.folder.name for run, own in zip(runs, settled, strict=True) if not own]
    return ([f"  {run} has no attempt at {name} that shows a result, so its counts compare nothing" for run in empty]
            or [f"  No check of {name} has a result in both runs, so its counts compare nothing"])


def _in_full(run: SavedRun, result: AttemptResult) -> list[str]:
    """What a report says of an attempt, without the recommendations, since those
    change no comparison."""
    checks = tuple(replace(one, recommended=()) for one in result.observed)
    gone = tuple(replace(one, recommended=()) for one in result.observed_gone if one.failures)
    return _shown(replace(result, observed=checks, observed_gone=gone), f"{run.folder.name}/")


def _sources(results: Iterable[AttemptResult]) -> str:
    """Where a group of results comes from. The newest date counts for all of it.
    An attempt that gives no result says nothing about the others, unless its
    evidence changed."""
    sources = [(result.source, result.observed) for result in results if result.source]
    given = sorted({source for source, observed in sources if observed or source.startswith(CHANGED)}
                   or {source for source, _ in sources})
    return next((one for one in given if one.startswith(CHANGED)), given[-1] if given else "")


def compare(runs: Sequence[SavedRun], current: Current) -> tuple[str, int]:
    """How often each check passed in two runs that share a setup, and the exit
    code: 2 if the counts can't be relied on, 1 if a failure still stands, and 0
    otherwise. A failure that a report of either run shows is always counted or
    named here. Each variant is counted with the same version of the checks in both, so
    a check that changed between them can't look like an agent that did. That's
    today's version if the variant still has checks and all its evidence is here,
    and one that both have for it if not. Variants are settled one at a
    time, since a recheck can give one of them a version that another never gets."""
    names = list(dict.fromkeys(planned.name for planned in runs[0].planned))
    counted = {name: [_counted(run, name) for run in runs] for name in names}
    here = {name for name, both in counted.items() if name in current and all(_all_here(own) for own in both)}
    versions = {name: version for name in names if name not in here and (version := _shared_version(runs, name))}
    left_out = [name for name in names if name not in here and name not in versions]
    now: list[dict[str, list[AttemptResult]]] = []
    latest: list[dict[str, list[AttemptResult]]] = []
    for at, run in enumerate(runs):
        # What isn't compared still needs one version for all of a run's attempts.
        own = {name: version for name in left_out if not (name in current and _all_here(counted[name][at]))
               and (version := _shared_version([run], name))}
        used = versions | own
        latest.append(_by_variant(judge_run(run, current)))
        then = _by_variant(judge_run(run, versions=used)) if used else {}
        now.append({name: then[name] if name in used else own_latest for name, own_latest in latest[at].items()})
    saved = [_by_variant(judge_run(run)) for run in runs]
    sources = [{name: _sources(own[name]) for name in names} for own in now]
    # One label is enough for a run whose variants all have the same one.
    same = all(len({source for source in own.values() if source}) < 2 for own in sources)
    lines = []
    for run, source in zip(runs, sources, strict=True):
        label = max(source.values()) if same else ""
        lines.append(f"{run.folder.name}: wfctl commit {run.record['commit']}" + (f", {label}" if label else ""))
    lines += _warnings(runs)
    uncounted = [one for run, own, newest in zip(runs, now, latest, strict=True) for name in names
                 for one in _uncounted(run, name, own[name], newest[name], "both runs have" if name in versions else "its counts use")]
    lines += [line for line, _ in uncounted]
    unreliable = any(failed for _, failed in uncounted)
    if unreliable:
        lines.append("The counts leave out a failure, so this comparison isn't reliable.")
    empty = [line for name in names if name not in left_out for line in _nothing_to_compare(runs, name, now, latest)]
    lines += empty
    unknown = any(result.unknown and result.valid for own in latest for results in own.values() for result in results)
    unreliable |= bool(empty) or unknown or any(run.record.get("unknown") for run in runs)
    # The counted look and the newest one can each have broken.
    broken = list(dict.fromkeys(
        f"  {run.folder.name}/{name}/{result.planned.attempt} {one.id}: {one.step['evidence']}"
        + (", and an earlier failure stands" if one.standing else "")
        for name in names for run, *both in zip(runs, now, latest, strict=True) for own in both
        for result in own[name] for one in result.checks if one.broken))
    # Only evidence that's here can be checked again. A report shows what the rest asked.
    pending = list(dict.fromkeys(
        f"  uv run python -m live_scenarios {'report' if result.recorded else 'recheck'} {run.folder.name}"
        for run, own in zip(runs, latest, strict=True) for name in names for result in own[name]
        if any(one.waiting for one in result.verdicts if not one.gone)))
    for name in names:
        if name in left_out:
            continue
        number, _, variant = name.partition("-")
        lines += ["", f"Scenario {number}, {variant}"]
        if not same:
            lines += [f"  {run.folder.name}: {own[name]}" for run, own in zip(runs, sources, strict=True) if own[name]]
        for check in _every_check(now, name):
            lines.append(f"  {check.id}" + (f" (#{check.known_failure})" if check.known_failure else ""))
            for run, then, again in zip(runs, saved, now, strict=True):
                line = f"    {run.folder.name}: {_counts(again[name], check.id)}"
                if name in here and _older_checks(run, name):
                    line += f" ({_counts(then[name], check.id)} with the checks it had then)"
                lines.append(line)
            # A limit of the check holds for its passes too.
            lines += [f"    {text}" for text in dict.fromkeys(
                one.step.get("limit") for own in now for result in own[name] for one in result.checks if one.id == check.id) if text]
        lines += _refused_in_one(runs, counted[name])
    if left_out:
        lines += _not_compared(runs, left_out, counted, now, sources, current)
    full = [line for name in names for run, own, newest in zip(runs, now, latest, strict=True)
            for result, last in zip(own[name], newest[name], strict=True)
            if not last.brief or result.verdicts != last.verdicts
            for line in _in_full(run, last)]
    if full:
        lines += ["", "The counts can't show all of these attempts. A report says:", *full]
    if broken:
        lines += ["", "Checker failures. These are the runner's own, and not the agent's:", *broken]
    if pending:
        lines += ["", "Some of these wait for the maintainer. To see what to read, run:", *pending]
    failed = any(result.result == FAIL for own in latest for results in own.values() for result in results)
    return "\n".join(_printed(lines)), 2 if broken or left_out or unreliable else 1 if failed else 0


def _every_check(runs: Iterable[Mapping[str, Sequence[AttemptResult]]], name: str) -> Iterable[CheckResult]:
    return {check.id: check for results in runs for result in results[name] for check in (*result.checks, *result.gone)}.values()


def _warnings(runs: Sequence[SavedRun]) -> list[str]:
    lines = []
    versions = [(_record.load(run.folder) or {}).get("claude_version") or "unknown" for run in runs]
    if versions[0] != versions[1]:
        lines.append(f"Warning: the Claude Code versions differ: {versions[0]}, and {versions[1]}")
    names = dict.fromkeys(planned.name for planned in runs[0].planned)
    attempts = {name: [_recorded_attempts(run, name) for run in runs] for name in names}
    unverified = [name for name, both in attempts.items()
                  if any(not own or any(one["model_shown"] in (None, _record.NOT_SHOWN) for one in own) for own in both)]
    if unverified:
        lines.append(f"Warning: the model is unverified for {', '.join(unverified)}, since a session never named it. "
                     "Only the names that were asked for match, so this isn't a controlled comparison of one model.")
    unknown = [run.folder.name for run in runs if run.record.get("unknown")]
    if unknown:
        lines.append(f"Warning: this version doesn't know every variant in {' or '.join(unknown)}, and leaves those out")
    return lines


def _not_compared(
    runs: Sequence[SavedRun], left_out: Sequence[str], counted: Mapping[str, Sequence[Sequence[_Counted]]],
    now: Sequence[Mapping[str, Sequence[AttemptResult]]], sources: Sequence[Mapping[str, str]], current: Current,
) -> list[str]:
    """Each run's own results for these variants, and what would make them comparable."""
    lines = ["", "Nothing was compared, since no version of the checks gave results in both runs. Each run's own results:"]
    if len(left_out) < len(counted):
        lines = ["", f"No version of the checks gave results in both runs for {', '.join(left_out)}, so "
                     f"{'it wasn' if len(left_out) == 1 else 'they weren'}'t compared. Each run's own results:"]
    steps: dict[str, None] = {}
    for name in left_out:
        for run, own, source in zip(runs, now, sources, strict=True):
            lines += [f"  {run.folder.name} {name} {check.id}: {_counts(own[name], check.id)}"
                      + (f" ({source[name]})" if source[name] else "") for check in _every_check([own], name)]
        steps |= dict.fromkeys(_next_steps(runs, name, counted[name], name in current))
    return [*lines, "", *steps]


def _next_steps(runs: Sequence[SavedRun], name: str, counted: Sequence[Sequence[_Counted]], has_checks: bool) -> list[str]:
    """What gives both runs a result from the same checks. A step that can't work
    is never given, since following it would lead back to the same message."""
    # Two runs can be compared once both have results from today's checks.
    behind = [(run.folder.name, {one.place for one in own if one.has_results and one.valid}) for run, own in zip(runs, counted, strict=True)
              if not has_checks or checks_hash() not in _versions(run, name)]
    # A recheck adds results to a record and never starts one.
    bare = [run.folder.name for run in runs if _record.load(run.folder) is None]
    if bare:
        return [f"{run} has no record, so it can only be compared where the evidence of both runs is." for run in bare]
    empty = [run for run, places in behind if not places]
    if empty:
        return [f"{run} has no result of {name} in its record that counts, so there's nothing to compare." for run in empty]
    stuck = [run for run, places in behind if places == {CHANGED}]
    if stuck:
        return [f"The evidence of {run} changed, so it can't be checked again." for run in stuck]
    if not has_checks:
        return [f"This version has no checks for {name}, so check both runs again with one that does.",
                *(f"The evidence of {run} isn't on this machine, so check it on the machine that has it."
                  for run, places in behind if HERE not in places)]
    return [f"To compare them, check {run} again on "
            + ("this machine." if HERE in places else "the machine that has its evidence, with this version of the checks.")
            for run, places in behind]


def _counts(results: Iterable[AttemptResult], check: str) -> str:
    """How many attempts show each result, with each cause of "not run" apart."""
    shown = [result.verdict(check) for result in results]
    counts = Counter(one.result for one in shown)
    causes = Counter(one.cause for one in shown if not one.settled)
    why = ", ".join(f"{n} {cause}" for cause, n in causes.items())
    said = [f"{counts[one]} {one}" + (f" ({why})" if one == NOT_RUN else "") for one in _ORDER if counts[one]]
    failed_before = sum(bool(one.earlier) for one in shown if one.result in (PASS, NOT_RUN))
    return ", ".join(said) + (f", {failed_before} failed in an earlier step" if failed_before else "")


def _older_checks(run: SavedRun, name: str) -> bool:
    newest = [max(one["findings"], key=lambda found: found["looked_at"]) for one in _recorded_attempts(run, name) if one["findings"]]
    return any(one["checks"] != checks_hash() for one in newest)


def _refused_in_one(runs: Sequence[SavedRun], counted: Sequence[Sequence[_Counted]]) -> list[str]:
    """The commands Claude Code refused in only one run, each once. A list that's
    missing an attempt could name one that both refused."""
    if any(one.place != HERE for own in counted for one in own):
        return ["  The commands refused in only one run aren't listed, since that needs the evidence of both runs."]
    refused = [list(dict.fromkeys(
        shown_call(call) for one in own if one.attempt and one.attempt.outcome for call in one.attempt.outcome["refused"]))
        for own in counted]
    lines = []
    for run, own, other in zip(runs, refused, reversed(refused), strict=True):
        only = [f"`{text}`" for text in own if text not in other]
        if only:
            lines.append(f"  Refused only in {run.folder.name}: {', '.join(only)}")
    return lines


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
    instructions = {f"sha256:{one['instructions']}" for one in _recorded_attempts(run) if one["instructions"]}
    lines = [
        _heading(run), "",
        f"- wfctl commit: {run.record['commit']}",
        f"- Instructions: {', '.join(sorted(instructions)) or 'unknown'}",
        f"- Model: {run.record['model']}, {run.record['effort']}",
        f"- Attempts: {len(results)} planned, {sum(result.finished for result in results)} finished",
        f"- Reviews pending: {sum(check.pending for result in results for check in result.checks)}",
        f"- Checker failures: {sum(check.broken for result in results for check in result.checks)}",
        f"- Earlier failures: {sum(bool(check.earlier) for result in results for check in result.checks)}",
        f"- Updated: {datetime.now(timezone.utc):%Y-%m-%dT%H:%M:%SZ}", "",
        "| Scenario | Result | Attempts |", "| --- | --- | --- |",
    ]
    for number in dict.fromkeys(result.planned.scenario for result in results):
        own = [result for result in results if result.planned.scenario == number]
        finished = sum(result.finished for result in own)
        lines.append(f"| {number} | {first_of(result.result for result in own)} | {finished} of {len(own)} finished |")
    return "\n".join([*lines, "", ""])
