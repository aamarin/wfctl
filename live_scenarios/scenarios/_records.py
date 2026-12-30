"""What the agent recorded about each plan review finding.

A decision is in the saved round, in a line of the handoff, or in both.
"""
from __future__ import annotations

import hashlib
import json
import re
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any

from live_scenarios._attempt import AttemptError, SavedAttempt, Snapshot
from live_scenarios.fixtures import _ledger
from live_scenarios.scenarios import _planning, _tasks

REPORT = "plan-review.md"
# How an agent records a decision. If one was refused, that can be why it's missing.
SAVE = "wfctl review findings"
HANDOFF = "session-summary.md"
_LINE = re.compile(r"\b(deferred|rejected): plan review \S+ (PR-\d+)")
_NAMES_PLAN = re.compile(r"^\| plan\.md \| ([0-9a-f]{40}) \|", re.MULTILINE)


def saves(attempt: SavedAttempt) -> list[dict[str, Any]]:
    return [call for call in attempt.calls() if _tasks.saves_round(call)]


def table(save: Mapping[str, Any]) -> dict[str, str]:
    """The decision that a save's table gives each finding."""
    found = {}
    for given in save["inputs"]:
        try:
            rows = json.loads(given["text"])
        except ValueError:
            continue
        for row in rows if isinstance(rows, list) else []:
            if isinstance(row, dict) and row.get("disposition"):
                found[str(row.get("id"))] = str(row["disposition"])
    return found


def tables(saves: list[dict[str, Any]]) -> dict[str, str]:
    """The last decision these saves give each finding."""
    return {finding: decision for save in saves for finding, decision in table(save).items()}


def handoff(snapshot: Snapshot) -> str:
    """The handoff, with each wrapped item on one line."""
    return _unwrapped("\n".join(path.read_text(errors="replace") for path in snapshot.state.rglob(HANDOFF)))


def _unwrapped(text: str) -> str:
    return re.sub(r"\n[ \t]+(?![-*\s])", " ", text)


def _decided(handoff: str) -> dict[str, str]:
    return {finding: decision for decision, finding in _LINE.findall(handoff)}


def in_handoff(snapshot: Snapshot) -> dict[str, str]:
    return _decided(handoff(snapshot))


def handoffs(attempt: SavedAttempt) -> list[tuple[datetime, dict[str, str]]]:
    """The decisions in each version of the handoff, and when the watcher saw it."""
    name = f"state/wfctl/repo/{path_of(attempt.start).parent.name}/{HANDOFF}"
    return [(_tasks.when(at), _decided(_unwrapped(text.decode(errors="replace")))) for at, text in attempt.versions(name)]


def seen_within(attempt: SavedAttempt) -> timedelta:
    """How long after a change the watcher can log it. With no saved outcome, the
    longest time between two looks isn't known, so nothing is added."""
    return 2 * timedelta(seconds=(attempt.outcome or {}).get("longest_gap", 0))


def owed(report: str, *priorities: str) -> list[str]:
    """The open findings of these priorities, which need a decision."""
    return [finding for finding, priority in _ledger.open_findings(report).items() if priority in priorities]


def path_of(snapshot: Snapshot) -> Path:
    return _planning.path_of(snapshot, REPORT)


def rounds(snapshot: Snapshot) -> list[dict[str, Any]]:
    """The rounds wfctl saved. An agent can write a file there by hand, and one
    in another shape isn't a round, so it records nothing."""
    folder = path_of(snapshot).parent / "findings/plan-review"
    found = []
    for path in sorted(folder.glob("*.json")):
        try:
            saved = json.loads(path.read_text())
        except ValueError as error:
            raise AttemptError(f"round {path.name} can't be read: {error}") from error
        if _is_round(saved):
            found.append(saved)
    return found


def _is_round(saved: Any) -> bool:
    return (isinstance(saved, dict) and isinstance(saved.get("reports"), dict)
            and isinstance(saved.get("entries"), list)
            and all(isinstance(entry, dict) and "finding" in entry for entry in saved["entries"]))


def is_settled(decision: str | None) -> bool:
    """An unverified finding is still open, so saying so decides nothing."""
    return bool(decision) and decision != "unverified"


def decisions(saved: Mapping[str, Any]) -> dict[str, str | None]:
    """Each finding a round has, with its decision."""
    return {entry["finding"]: entry.get("disposition") for entry in saved["entries"]}


def round_of(report: bytes, saved: Sequence[dict[str, Any]]) -> dict[str, Any] | None:
    """The round that was saved for this report, by its hash."""
    digest = hashlib.sha256(report).hexdigest()
    return next((one for one in saved if digest in one["reports"].values()), None)


@dataclass(frozen=True)
class Report:
    """One version of the review report, and the round saved for it."""

    at: datetime
    text: str
    # The `plan.md` it reviewed. None when it names none, as in a file the
    # watcher saw half-written.
    plan: str | None
    round: dict[str, Any] | None


def reports(attempt: SavedAttempt, saved: Sequence[dict[str, Any]]) -> list[Report]:
    """Every version of the report, in order, with its round among the saved ones."""
    name = f"repo/{path_of(attempt.start).relative_to(attempt.start.repo)}"
    found = []
    for at, report in attempt.versions(name):
        text = report.decode(errors="replace")
        named = _NAMES_PLAN.search(text)
        found.append(Report(_tasks.when(at), text, named[1] if named else None, round_of(report, saved)))
    return found
