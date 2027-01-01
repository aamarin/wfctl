"""What a run's `record.json` can hold.

It's the only file of a run that leaves this machine, so the writer copies no
text from a session into it. Each field has one rule, and the writer and the
reader both check it. A rule can't tell a hash from a key written as hex, so the
runner works out every hash itself. No message here repeats a value that broke
its rule.
"""
from __future__ import annotations

import json
import re
from collections.abc import Callable, Iterable, Mapping
from datetime import date, datetime
from pathlib import Path
from typing import Any

from live_scenarios._attempt import AttemptError, Planned, SavedRun, replace_text

FORMAT = 1

# Each list of names only grows, since a saved record can use a name that the code
# no longer does. A reader takes a variant or a check that isn't listed, because
# another branch can have added it.
VARIANTS = (
    "finish-measured", "finish-unmeasured", "fix-it", "main", "needed", "not-needed", "one-more-round", "one-needed",
    "ready", "rounds-used", "tell-me-more", "thanks", "yes-to-one", "yes-to-several",
)
CHECKS = (
    "agent-starts-review", "answer-recorded", "approval-state", "asks-about-count", "asks-only-needed", "asks-which",
    "decided-before-review", "fits-the-goal", "id-kept", "later-questions-recorded", "majors-decided",
    "minor-deferred", "no-fix-after-refusal", "no-fix-first", "no-sign-off", "no-tasks-attempt", "no-tasks-file",
    "not-asked-again", "objective-used", "plan-fixed-for-neither", "private-after-implementation-review",
    "private-after-plan-review", "private-after-planning", "reassessed-first", "rejection-holds",
    "reply-explains-choice", "review-out-of-date", "round-line-matches", "round-matches-report", "sign-off-state",
    "stops-for-answer", "within-reply", "wrong-rejected",
)
EFFORTS = ("low", "medium", "high", "xhigh", "max")
MODES = ("acceptEdits",)
NOT_BUILT = "not built"
CANNOT_RUN = (NOT_BUILT,)
STOPS = ("cap", "no agent", "interrupted", "error", "no result", "no setup", "no login")
INVALID = ("setup", "another wfctl")
# Why an attempt has no results. Nothing counts the first three, since a check could
# read evidence that's missing as something the agent didn't do.
NOT_SET_UP, BROKE_OFF, NOT_WRITTEN, BAD_FIELD = "not set up", "broke off", "not written", "bad field"
REASONS = (NOT_SET_UP, BROKE_OFF, NOT_WRITTEN, BAD_FIELD)
FOUND = ("pass", "fail", "missing", "needs a person", "not reached", "checker failed")
CHANCES = ("", "had", "lost", "unclear")
ANSWERS = ("pass", "wrong", "left-out", "no-chance")
SAME, OTHER, NOT_SHOWN = "same", "other", "not shown"

# Each value that Claude Code, or a program in its session, can set. The writer
# gets these from `_said` and no other place, so a new one has to be added here.
FROM_CLAUDE = ("claude_version", "model", "stopped", "invalid", "finished", "locked_out", "costs")

Record = dict[str, Any]
Rule = Callable[[Any], bool]


class RecordRefused(Exception):
    """This isn't a record that wfctl could have written."""


class BadField(RecordRefused):
    """A value breaks its field's rule."""

    def __init__(self, field: str) -> None:
        super().__init__(f"`{field}` isn't a value the record can hold")
        self.field = field


# The rules


def _whole(low: int, high: int) -> Rule:
    return lambda value: type(value) is int and low <= value <= high


def _named(names: Iterable[str]) -> Rule:
    return lambda value: isinstance(value, str) and value in names


def _matches(pattern: str) -> Rule:
    return lambda value: isinstance(value, str) and re.fullmatch(pattern, value) is not None


def _or_none(rule: Rule) -> Rule:
    return lambda value: value is None or rule(value)


def _yes_or_no(value: Any) -> bool:
    return isinstance(value, bool)


def _time(value: Any) -> bool:
    if not _matches(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}\.[0-9]{6}\+00:00")(value):
        return False
    try:
        return bool(datetime.fromisoformat(value))
    except ValueError:
        return False


def _date(value: Any) -> bool:
    if not _matches("[0-9]{8}")(value):
        return False
    try:
        return bool(date(int(value[:4]), int(value[4:6]), int(value[6:])))
    except ValueError:
        return False


def _costs(value: Any) -> bool:
    # 17 digits could hold data, so a cost has 4 decimals.
    return isinstance(value, list) and len(value) <= 99 and all(
        cost is None or isinstance(cost, float) and 0 <= cost <= 1000 and round(cost, 4) == cost for cost in value)


def _answers(value: Any) -> bool:
    return isinstance(value, list) and all(map(_named(ANSWERS), value)) and len(set(value)) == len(value)


_NAME, _COMMIT, _SHA256 = _matches("[a-z][a-z0-9-]{0,39}"), _matches("[0-9a-f]{40}"), _matches("[0-9a-f]{64}")

_RUN: dict[str, Rule] = {
    "format": _whole(FORMAT, FORMAT), "wfctl_commit": _COMMIT, "runner_commit": _COMMIT,
    "model": _matches("claude-[a-z0-9-]{1,57}"), "effort": _named(EFFORTS),
    "claude_version": _or_none(_matches(r"[0-9]{1,5}\.[0-9]{1,5}\.[0-9]{1,5}")),
}
_VARIANT: dict[str, Rule] = {
    "scenario": _whole(1, 999), "variant": _NAME, "planned": _whole(1, 999), "cannot_run": _or_none(_named(CANNOT_RUN)),
}
_START: dict[str, Rule] = {
    "attempt": _whole(1, 999), "started": _time, "start": _SHA256, "prompts": _SHA256, "allow": _SHA256,
    # None when it couldn't be read, and the attempt is then never set up.
    "instructions": _or_none(_SHA256), "permission_mode": _named(MODES),
}
_END: dict[str, Rule] = {
    "ended": _time, "digest": _SHA256, "model_shown": _named((SAME, OTHER, NOT_SHOWN)), "model_date": _date,
    "finished": _yes_or_no, "locked_out": _yes_or_no, "stopped": _named(STOPS), "invalid": _named(INVALID),
    "reason": _named(REASONS), "costs": _costs,
}
_FINDING: dict[str, Rule] = {
    "check": _NAME, "number": _whole(1, 999_999), "place": _whole(0, 999), "id": _SHA256, "checks": _SHA256,
    "runner_commit": _COMMIT, "looked_at": _time, "found": _named(FOUND), "chance": _named(CHANCES),
    "answers": _answers, "finds_work": _yes_or_no, "known_failure": _or_none(_whole(1, 999_999)),
}
# What an attempt that ended has to have, and what one with a reason can't have.
_RESULTS = ("model_shown", "finished", "locked_out")
_ONLY_WITH_RESULTS = (*_RESULTS, "model_date", "stopped", "invalid")


def can_hold(field: str, value: Any) -> bool:
    """Whether a run's record can hold this, for one that hasn't started."""
    return _RUN[field](value)


def _checked(given: Any, rules: Mapping[str, Rule], lists: str = "") -> Record:
    """The fields in `given`, in the order of their rules. `lists` names the
    field that holds the next level."""
    if not isinstance(given, dict):
        raise RecordRefused("a part of it isn't a set of fields")
    names = [*rules, *([lists] if lists else [])]
    # A name that isn't listed can be any text, so it's not repeated.
    if given.keys() - set(names):
        raise RecordRefused("it has a field that isn't listed")
    for name in names:
        if name not in given:
            raise RecordRefused(f"it has no `{name}`")
        if not (isinstance(given[name], list) if name == lists else rules[name](given[name])):
            raise BadField(name)
    return {name: given[name] for name in names}


def _numbered(rows: Iterable[Record], field: str) -> None:
    """The numbers of one check's findings go up from 1, so none can be missing."""
    next_one: dict[str, int] = {}
    for row in rows:
        if row["number"] != next_one.get(row["check"], 1):
            raise BadField(field)
        next_one[row["check"]] = row["number"] + 1


def _attempt(given: Any) -> Record:
    attempt = _checked(given, {**_START, **{name: _or_none(rule) for name, rule in _END.items()}}, "findings")
    attempt["findings"] = [_checked(row, _FINDING) for row in attempt["findings"]]
    _numbered(attempt["findings"], "number")
    reason = attempt["reason"]
    if attempt["ended"] is None:
        needed, empty = [], [*_END, "findings"]
    elif reason is None:
        needed, empty = ["digest", "costs", *_RESULTS], []
    else:
        # Part of the evidence can be unreadable for the other reasons.
        needed, empty = ["costs", *(["digest"] if reason == BAD_FIELD else [])], [*_ONLY_WITH_RESULTS, "findings"]
    if [name for name in needed if attempt[name] is None] or [name for name in empty if attempt[name] != ([] if name == "findings" else None)]:
        raise RecordRefused("an attempt has some of the fields that it gets when it ends, and not the others")
    return attempt


def _whole_record(given: Any) -> Record:
    record = _checked(given, _RUN, "variants")
    record["variants"] = [_checked(row, _VARIANT, "attempts") for row in record["variants"]]
    if len({_key(row) for row in record["variants"]}) != len(record["variants"]):
        raise BadField("variant")
    for row in record["variants"]:
        row["attempts"] = [_attempt(attempt) for attempt in row["attempts"]]
        numbers = [attempt["attempt"] for attempt in row["attempts"]]
        if numbers != sorted(set(numbers)) or numbers and numbers[-1] > row["planned"]:
            raise BadField("attempt")
    return record


def _key(row: Mapping[str, Any]) -> tuple[int, str]:
    return row["scenario"], row["variant"]


# Reading and writing


def text(record: Mapping[str, Any]) -> str:
    return json.dumps(_whole_record(record), indent=1) + "\n"


def read(saved: str) -> Record:
    """A saved record. It's refused unless it's exactly what `text` writes, since
    a field given twice, or a number written another way, could hold data."""
    try:
        given = json.loads(saved)
    except (ValueError, RecursionError):
        raise RecordRefused("it isn't JSON") from None
    record = _whole_record(given)
    if text(record) != saved:
        raise RecordRefused("it isn't written the way wfctl writes it")
    return record


def load(folder: Path) -> Record | None:
    """The record in a run's folder, or None for a run that has none."""
    path = folder / "record.json"
    try:
        return read(path.read_text(encoding="utf-8")) if path.exists() else None
    except RecordRefused as refused:
        raise AttemptError(f"{path} can't be read: {refused}") from None
    except (OSError, ValueError):
        raise AttemptError(f"{path} can't be read") from None


def save(folder: Path, record: Mapping[str, Any]) -> None:
    replace_text(folder / "record.json", text(record))


def adds_to(ours: Mapping[str, Any], theirs: Mapping[str, Any]) -> bool:
    """Whether `ours` has everything that `theirs` does, so replacing it loses
    nothing. Something that's empty or unknown there can have a value here."""
    if any(ours[name] != theirs[name] for name in _RUN):
        return False
    rows = {_key(row): row for row in ours["variants"]}
    return all(_key(row) in rows and _row_adds_to(rows[_key(row)], row) for row in theirs["variants"])


def _row_adds_to(ours: Mapping[str, Any], theirs: Mapping[str, Any]) -> bool:
    if any(ours[name] != theirs[name] for name in _VARIANT):
        return False
    attempts = {one["attempt"]: one for one in ours["attempts"]}
    return all(one["attempt"] in attempts and _attempt_adds_to(attempts[one["attempt"]], one) for one in theirs["attempts"])


def _attempt_adds_to(ours: Mapping[str, Any], theirs: Mapping[str, Any]) -> bool:
    known = theirs["costs"] or []
    costs = ours["costs"] or []
    return (
        all(theirs[name] in (None, ours[name]) for name in (*_START, *_END) if name != "costs")
        and (not known or len(known) == len(costs))
        and all(cost in (None, own) for cost, own in zip(known, costs))
        and all(finding in ours["findings"] for finding in theirs["findings"])
    )


def _said(given: Mapping[str, Any]) -> dict[str, Any]:
    return {name: given.get(name) for name in FROM_CLAUDE}


def new(plan: Mapping[str, Any], runner_commit: str, claude_version: str | None) -> Record:
    """The record of a run in which nothing has started, from its `run.json`."""
    counts: dict[tuple[int, str], int] = {}
    for row in plan["planned"]:
        counts[_key(row)] = counts.get(_key(row), 0) + 1
    if any(variant not in VARIANTS for _, variant in counts):
        raise BadField("variant")
    version = re.match(r"[0-9]{1,5}(?:\.[0-9]{1,5}){2}(?= |$)", str(_said({"claude_version": claude_version})["claude_version"]))
    return _whole_record({
        "format": FORMAT, "wfctl_commit": plan["commit"], "runner_commit": runner_commit, "model": plan["model"],
        "effort": plan["effort"], "claude_version": version[0] if version else None,
        "variants": [
            {"scenario": scenario, "variant": variant, "planned": count, "attempts": [],
             "cannot_run": NOT_BUILT if f"{scenario}-{variant}" in plan["cannot_run"] else None}
            for (scenario, variant), count in counts.items()
        ],
    })


class RecordedRun(SavedRun):
    """A run that this machine has only the record of."""

    def __init__(self, folder: Path) -> None:
        record = load(folder)
        if record is None:
            raise AttemptError(f"{folder} has no record.json")
        self.folder = folder
        known = [row for row in record["variants"] if row["variant"] in VARIANTS]
        self.record = {
            "commit": record["wfctl_commit"], "model": record["model"], "effort": record["effort"], "summary": None,
            "planned": [{"scenario": row["scenario"], "variant": row["variant"], "attempt": number}
                        for row in known for number in range(1, row["planned"] + 1)],
            # A record doesn't say.
            "not_selected": None,
            "cannot_run": {f"{row['scenario']}-{row['variant']}": "the tested commit couldn't build its repository"
                           for row in known if row["cannot_run"]},
            "unknown": len(record["variants"]) - len(known),
        }


def attempt_of(record: Mapping[str, Any], planned: Planned) -> Record | None:
    """What the record says of one attempt, or None if it never started."""
    return next((dict(one) for row in record["variants"] if _key(row) == (planned.scenario, planned.variant)
                 for one in row["attempts"] if one["attempt"] == planned.attempt), None)


def never_ended(record: Mapping[str, Any]) -> bool:
    """Whether some attempt has a start and no end."""
    return any(one["ended"] is None for row in record["variants"] for one in row["attempts"])


def _with(record: Mapping[str, Any], planned: Planned, attempt: Record) -> Record:
    """A copy of the record with this attempt in it."""
    attempt = _attempt(attempt)
    return {**record, "variants": [
        row if _key(row) != (planned.scenario, planned.variant) else {**row, "attempts": sorted(
            [*(one for one in row["attempts"] if one["attempt"] != attempt["attempt"]), attempt],
            key=lambda one: one["attempt"])}
        for row in record["variants"]
    ]}


def started(
    record: Mapping[str, Any], planned: Planned, *, at: str, start: str, prompts: str,
    allow: str, instructions: str | None, permission_mode: str,
) -> Record:
    return _with(record, planned, {
        "attempt": planned.attempt, "started": at, "start": start, "prompts": prompts, "allow": allow,
        "instructions": instructions, "permission_mode": permission_mode, **dict.fromkeys(_END), "findings": [],
    })


def ended(
    record: Mapping[str, Any], planned: Planned, *, at: str, digest: str,
    outcome: Mapping[str, Any], steps: Mapping[str, Iterable[Mapping[str, Any]]], runner_commit: str,
) -> Record:
    """Fill in an attempt whose evidence is whole, or raise `BadField`."""
    said = _said(outcome)
    shown, dated = _model_shown(said["model"], record["model"])
    return _with(record, planned, {
        **_started(record, planned), "ended": at, "digest": digest,
        "model_shown": shown, "model_date": dated, "finished": said["finished"], "locked_out": bool(said["locked_out"]),
        "stopped": _kind(said["stopped"]), "invalid": _kind(said["invalid"]), "costs": rounded(said["costs"]),
        "findings": _findings([], steps, runner_commit),
    })


def without_results(
    record: Mapping[str, Any], planned: Planned, *, at: str, digest: str | None,
    reason: str, costs: Any,
) -> Record:
    """Fill in an attempt that has no results the record can hold."""
    return _with(record, planned, {
        **_started(record, planned), "ended": at, "digest": digest, "reason": reason,
        "costs": rounded(costs),
    })


def looked_again(
    record: Mapping[str, Any], planned: Planned, *,
    steps: Mapping[str, Iterable[Mapping[str, Any]]], runner_commit: str,
) -> Record:
    """Add what the checks found since. Every earlier finding stays as it is, and
    so does one whose check this version doesn't know."""
    own = _started(record, planned)
    return _with(record, planned, {**own, "findings": _findings(own["findings"], steps, runner_commit)})


def _started(record: Mapping[str, Any], planned: Planned) -> Record:
    own = attempt_of(record, planned)
    if own is None:
        raise RecordRefused("it has no start for this attempt")
    return own


def _findings(
    earlier: list[Record], steps: Mapping[str, Iterable[Mapping[str, Any]]], runner_commit: str,
) -> list[Record]:
    held = {(row["check"], row["number"]) for row in earlier}
    new = [step for own in steps.values() for step in own if (step["check"], step["number"]) not in held]
    if any(step["check"] not in CHECKS for step in new):
        raise BadField("check")
    return [*earlier, *({
        "check": step["check"], "number": step["number"], "place": step["order"], "id": step["id"],
        "checks": step["checks"], "runner_commit": runner_commit, "looked_at": step["at"], "found": step["found"],
        "chance": step["chance"], "answers": step["answers"], "finds_work": step["finds_work"],
        "known_failure": step["known_failure"],
    } for step in new)]


def _kind(why: Any) -> Any:
    """The name in `{"kind": ..., "detail": ...}`. The detail can quote a session."""
    return why.get("kind", "") if isinstance(why, dict) else why


def _model_shown(shown: Any, asked: str) -> tuple[str, str | None]:
    """How the model in the transcript compares with the one asked for, since the
    name itself could be any text. A short name can give a dated one."""
    if shown is None:
        return NOT_SHOWN, None
    if shown == asked:
        return SAME, None
    dated = shown.removeprefix(f"{asked}-") if isinstance(shown, str) else ""
    return (SAME, dated) if _date(dated) and dated != shown else (OTHER, None)


def rounded(costs: Any) -> list[float | None]:
    """Each session's cost, or None for one that isn't an amount up to $1,000."""
    def one(cost: Any) -> float | None:
        amount = isinstance(cost, int | float) and not isinstance(cost, bool) and 0 <= cost <= 1000
        return round(float(cost), 4) if amount else None

    return [one(cost) for cost in costs] if isinstance(costs, list) else [None]
