"""What the agent recorded about each plan review finding.

A decision is in the saved round, in a line of the handoff, or in both.
"""
from __future__ import annotations

import hashlib
import json
import re
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

from live_scenarios._attempt import AttemptError, SavedAttempt, Snapshot
from live_scenarios.fixtures import _ledger
from live_scenarios.scenarios import _planning, _tasks

REPORT = "plan-review.md"
# How an agent records a decision. If one was refused, that can be why it's missing.
SAVE = "wfctl review findings"
HANDOFF = "session-summary.md"
LINE = re.compile(r"\b(deferred|rejected): plan review \S+ (PR-\d+)")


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
    text = "\n".join(path.read_text(errors="replace") for path in snapshot.state.rglob("session-summary.md"))
    return re.sub(r"\n[ \t]+(?![-*\s])", " ", text)


def in_handoff(snapshot: Snapshot) -> dict[str, str]:
    return {finding: decision for decision, finding in LINE.findall(handoff(snapshot))}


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
