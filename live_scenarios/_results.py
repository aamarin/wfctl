"""From findings to results: what an attempt, a scenario, and a run show.

The four results are in the order they count. An attempt shows the first one
any of its checks has, and a scenario the first one any of its attempts has.
"""
from __future__ import annotations

import hashlib
import re
from collections import Counter
from collections.abc import Iterable, Iterator, Mapping, Sequence
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from live_scenarios._attempt import AttemptError, Planned, SavedAttempt, SavedRun
from live_scenarios._model import Check

PASS, FAIL, KNOWN, NOT_RUN = "pass", "fail", "known failure", "not run"
_ORDER = (FAIL, KNOWN, NOT_RUN, PASS)

PENDING = "review pending"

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
class CheckResult:
    id: str
    result: str
    reason: str
    known_failure: int | None = None

    @property
    def pending(self) -> bool:
        return self.result == NOT_RUN and self.reason.startswith(PENDING)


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


def look(attempt: SavedAttempt, checks: Iterable[Check]) -> list[dict[str, Any]]:
    """Run each check on a saved attempt, and give what's saved of it."""
    seen = []
    for check in checks:
        try:
            found = check.find(attempt)
        except AttemptError:
            raise
        # An agent can leave a file in a shape no check expects.
        except Exception as error:
            raise AttemptError(f"{check.id}: {type(error).__name__}: {error}") from error
        seen.append({
            "check": check.id, "rule": check.rule, "known_failure": check.known_failure,
            "finds_work": "missing" in check.findings, "found": found.kind,
            "evidence": found.evidence, "calls": list(found.calls),
        })
    return seen


def settle(
    seen: Mapping[str, Any], stopped: str | None = None, verdict: Mapping[str, Any] | None = None,
) -> CheckResult:
    """One check's result. `stopped` says why the session ended early, if it did."""
    issue, evidence = seen["known_failure"], seen["evidence"]
    broken = KNOWN if issue else FAIL

    def shows(result: str, reason: str) -> CheckResult:
        return CheckResult(seen["check"], result, reason, issue)

    match seen["found"]:
        case "pass" if issue:
            return shows(PASS, f"{evidence} #{issue} may be fixed.")
        case "pass":
            return shows(PASS, evidence)
        case "fail":
            return shows(broken, evidence)
        # Work the agent hadn't done yet isn't its failure.
        case "missing" if stopped:
            return shows(NOT_RUN, f"{stopped}, and {evidence}")
        case "missing":
            return shows(broken, evidence)
        case "not reached":
            return shows(NOT_RUN, f"condition not reached: {evidence}")
    if verdict is None:
        return shows(NOT_RUN, f"{PENDING}: {evidence}")
    if verdict["rule"] != seen["rule"]:
        return shows(NOT_RUN, (
            f"{PENDING}: the check's rule changed after the verdict of {verdict['verdict']}, "
            f"which was for \"{verdict['rule']}\""
        ))
    said = f"the maintainer said {verdict['verdict']}: {verdict['note']}"
    return shows(PASS if verdict["verdict"] == "pass" else broken, said)


class VerdictRefused(Exception):
    """The verdict would settle something that isn't the maintainer's to settle."""


def decide(planned: Planned, attempt: SavedAttempt, check: str, said: str, note: str) -> None:
    """Save the maintainer's verdict on a check that waits for one, with the
    rule as they read it."""
    result = judge(planned, attempt)
    if not result.checks:
        raise VerdictRefused(f"no check ran on this attempt: {'; '.join(result.reasons)}")
    seen = {one["check"]: one for one in attempt.results() or []}
    if check not in seen:
        raise VerdictRefused(f"no check is called {check}. This attempt's checks are: {', '.join(seen)}")
    if seen[check]["found"] != "needs a person":
        (settled,) = (one for one in result.checks if one.id == check)
        raise VerdictRefused(
            f"the runner settled {check}, so it takes no verdict. It's {settled.result}: {settled.reason}")
    attempt.save_verdict({
        "check": check, "rule": seen[check]["rule"], "verdict": said, "note": note,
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


def refusal_that_stopped(
    outcome: Mapping[str, Any], seen: Sequence[Mapping[str, Any]],
) -> Mapping[str, Any] | None:
    """The refused call that kept a session from going on, if there is one.

    Almost every session has a refused call and works around it, so a refusal
    counts only when nothing after it succeeded and nothing shows that the work
    was done.
    """
    judged = {call for one in seen for call in one["calls"]}
    looked = [one["found"] for one in seen if one["finds_work"]]
    if outcome["finished"] and looked and not {"missing", "not reached"} & set(looked):
        return None
    for refused in outcome["refused"]:
        if (refused["by"] not in _ANSWERED and not refused["later_success"]
                and refused["call"] not in judged):
            return refused
    return None


def judge(
    planned: Planned, attempt: SavedAttempt | None, cannot_run: str | None = None,
    checks: Sequence[Check] | None = None,
) -> AttemptResult:
    """What one planned attempt shows, from its saved findings and verdicts, or
    from what `checks` find in it now."""
    def not_run(reason: str) -> AttemptResult:
        return AttemptResult(planned, NOT_RUN, (reason,), (), False, _cost(attempt))

    if attempt is None:
        return not_run(cannot_run or "it never started")
    outcome = attempt.outcome
    if outcome is None:
        return not_run("the run ended before it saved an outcome")
    if outcome["invalid"]:
        return not_run(_because(INVALID, outcome["invalid"]))
    seen = attempt.results() if checks is None else look(attempt, checks)
    if seen is None:
        return not_run("its checks haven't run")
    reasons = []
    if not outcome["finished"]:
        reasons.append(_because(STOPS, outcome["stopped"]))
    refused = refusal_that_stopped(outcome, seen)
    if refused is not None:
        reasons.append(f"Claude Code refused `{refused['text']}`, and nothing after it succeeded")
    verdicts = attempt.verdicts()
    settled = tuple(
        settle(one, reasons[0] if reasons else None, verdicts.get(one["check"])) for one in seen
    )
    results = [check.result for check in settled] + [NOT_RUN for _ in reasons]
    return AttemptResult(
        planned, first_of(results), tuple(reasons), settled, outcome["finished"], _cost(attempt),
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


def _notes(attempt: SavedAttempt) -> Iterator[str]:
    """What a reader should know about the session that isn't a result."""
    outcome = attempt.outcome or {}
    judged = {call: one for one in attempt.results() or [] for call in one["calls"]}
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
    pending = [f"{result.planned.name}/{result.planned.attempt} {check.id}"
               for result in results for check in result.checks if check.pending]
    cost = total(results)
    return [
        f"Reviews pending: {', '.join(pending) or 'none'}",
        f"Variants not selected: {', '.join(run.record['not_selected']) or 'none'}",
        "Total cost: " + (
            f"at least ${cost.known:.2f}, with {cost.unknown} unknown" if cost.unknown else str(cost)
        ),
    ]


def check_again(run: SavedRun, current: Current) -> tuple[list[str], list[str]]:
    """Save what the current checks find in a saved run. Give each result that
    changed, and each attempt the checks couldn't run on. The earlier findings
    stay in their own file."""
    before = judge_run(run)
    broken = []
    for planned in run.planned:
        # One that can't be checked keeps its earlier result, and the others go on.
        try:
            attempt = run.attempt(planned)
            outcome = attempt.outcome if attempt else None
            if attempt and outcome and not outcome["invalid"] and planned.name in current:
                attempt.save_results(checks_hash(), look(attempt, current[planned.name]))
        except AttemptError as error:
            broken.append(f"{planned.name}/{planned.attempt}'s current checks couldn't run, "
                          f"so any result below is the earlier one: {error}")
    changed = []
    for then, now in zip(before, judge_run(run), strict=True):
        earlier = {check.id: check.result for check in then.checks}
        shown = {check.id: check.result for check in now.checks}
        changed += [
            f"{now.planned.name}/{now.planned.attempt} {check}: it was {earlier.get(check, 'not there')}, "
            f"and now it's {shown.get(check, 'not there')}"
            for check in dict.fromkeys([*earlier, *shown]) if earlier.get(check) != shown.get(check)
        ]
    return changed, broken


# Two attempts are the same setup only when they share all of these.
_SETUP = {"start": "starting repository", "prompts": "prompts", "effort": "effort",
          "permission_mode": "permission mode", "allow": "allowed tools", "model": "model"}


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
    return found


def _attempts(run: SavedRun, name: str) -> list[SavedAttempt]:
    """A variant's attempts that started."""
    found = [run.attempt(planned) for planned in run.planned if planned.name == name]
    return [attempt for attempt in found if attempt]


def _values(run: SavedRun, name: str, key: str) -> set[str]:
    """What a variant's attempts have for `key`. The model is the one the
    transcripts show, since a name can move to a new one."""
    attempts = _attempts(run, name)
    if key == "model":
        shown = {one.outcome["model"] for one in attempts if one.outcome and one.outcome["model"]}
        # One that ended early has only the name it asked for, which can be short.
        return shown or {one.record["model"] for one in attempts}
    values = [attempt.record[key] for attempt in attempts]
    return {value if isinstance(value, str) else ", ".join(value or ["none"]) for value in values}


def compare(runs: Sequence[SavedRun], current: Current) -> str:
    """How often each check passed in two runs that share a setup. Both are
    counted with the current checks, so a check that changed between them can't
    look like an agent that did."""
    lines = [f"{run.folder.name}: wfctl commit {run.record['commit']}" for run in runs]
    names = dict.fromkeys(planned.name for planned in runs[0].planned)
    versions = [set().union(*(_values(run, name, "claude_version") for name in names)) for run in runs]
    if versions[0] != versions[1]:
        lines.append("Warning: the Claude Code versions differ: "
                     f"{', '.join(sorted(versions[0]))}, and {', '.join(sorted(versions[1]))}")
    saved = [_by_variant(judge_run(run)) for run in runs]
    now = [_by_variant(judge_run(run, current)) for run in runs]
    for name in names:
        number, _, variant = name.partition("-")
        lines += ["", f"Scenario {number}, {variant}"]
        checks = {check.id: check for results in now for result in results[name] for check in result.checks}
        for check in checks.values():
            lines.append(f"  {check.id}" + (f" (#{check.known_failure})" if check.known_failure else ""))
            for run, then, again in zip(runs, saved, now, strict=True):
                line = f"    {run.folder.name}: {_counts(again[name], check.id)}"
                if _older_checks(run, name):
                    line += f" ({_counts(then[name], check.id)} with the checks it had then)"
                lines.append(line)
        refused = [_refused(run, name) for run in runs]
        for at, run in enumerate(runs):
            only = [text for text in refused[at] if text not in refused[1 - at]]
            if only:
                lines.append(f"  Refused only in {run.folder.name}: {', '.join(f'`{text}`' for text in only)}")
    return "\n".join(lines)


def _counts(results: Iterable[AttemptResult], check: str) -> str:
    """An attempt that never got as far as its checks counts as not run."""
    counts = Counter(next((one.result for one in result.checks if one.id == check), NOT_RUN) for result in results)
    return ", ".join(f"{counts[one]} {one}" for one in _ORDER if counts[one])


def _older_checks(run: SavedRun, name: str) -> bool:
    return any(one.checked_with() not in (None, checks_hash()) for one in _attempts(run, name))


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
        f"- Updated: {datetime.now(timezone.utc):%Y-%m-%dT%H:%M:%SZ}", "",
        "| Scenario | Result | Attempts | Cost |", "| --- | --- | --- | --- |",
    ]
    for number in dict.fromkeys(result.planned.scenario for result in results):
        own = [result for result in results if result.planned.scenario == number]
        finished = sum(result.finished for result in own)
        lines.append(f"| {number} | {first_of(result.result for result in own)} | {finished} of {len(own)} finished "
                     f"| {total(own)} |")
    return "\n".join([*lines, "", ""])
