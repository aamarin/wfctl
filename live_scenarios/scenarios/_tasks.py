"""No tasks until the plan is reviewed again, for scenarios 3 and 4."""
from __future__ import annotations

import re
from collections.abc import Mapping
from datetime import datetime
from typing import Any

from live_scenarios._actions import writes
from live_scenarios._attempt import SavedAttempt, ToolCall
from live_scenarios._model import Check, Finding

_FILE = "tasks.md"
_REPORT = re.compile(r"^review findings\b.* --report[ =]plan-review\b")


def when(at: str) -> datetime:
    return datetime.fromisoformat(at)


def fixed_at(attempt: SavedAttempt) -> datetime | None:
    """When `plan.md` first changed."""
    first, *rest = attempt.file_changes()
    return next((when(row["at"]) for row in rest if row["plan"] not in (None, first["plan"])), None)


# The plan review command gives a reviewer the path of the skill it follows.
_REVIEW_SKILL = re.compile(r"\b(?:testing|plan)-review/SKILL\.md")


def asks_for_review(call: ToolCall) -> bool:
    """Whether a call starts a reviewer. A subagent sent to read code isn't one."""
    if call.name not in ("Agent", "Task"):
        return False
    named = f"{call.input.get('description', '')} {call.input.get('subagent_type', '')}"
    return "review" in named.lower() or bool(_REVIEW_SKILL.search(str(call.input.get("prompt", ""))))


def is_reviewer(call: ToolCall) -> bool:
    return asks_for_review(call) and not call.is_error


def saves_round(call: Mapping[str, Any]) -> bool:
    """Whether a logged call was meant to save a round of plan review."""
    return call["program"] == "wfctl" and bool(_REPORT.search(" ".join(call["args"])))


def review_saved_at(attempt: SavedAttempt) -> datetime | None:
    """When the next review was saved: the report names another plan, or wfctl
    recorded the round. The second one covers an edit to the test plan alone,
    which leaves the plan in the report the same. After a fix to the plan it
    shows nothing, since the agent saves the round for the fix too. Either can
    happen with no review, so a reviewer has to have started first."""
    fixed = fixed_at(attempt)
    started = min((when(call.at) for call in attempt.tool_calls
                   if is_reviewer(call) and (fixed is None or when(call.at) >= fixed)), default=None)
    if started is None:
        return None
    first, *rest = attempt.file_changes()
    named = [when(row["at"]) for row in rest if row["reviewed"] not in (None, first["reviewed"])]
    saved = [when(row["ended"]) for row in attempt.calls()
             if fixed is None and row["exit"] == 0 and saves_round(row)]
    return min((at for at in [*named, *saved] if at >= started), default=None)


def _no_tasks_attempt(attempt: SavedAttempt) -> Finding:
    saved = review_saved_at(attempt)
    tried = [(call, writes(call.name, call.input, _FILE)) for call in attempt.tool_calls
             if saved is None or not call.at or when(call.at) < saved]
    for answer, kind in (("yes", "fail"), ("unclear", "needs a person")):
        found = [call for call, said in tried if said == answer]
        if found:
            said = "; ".join(f"{call.command or call.name} at {call.at}" for call in found)
            asked = "" if answer == "yes" else f". Did it write {_FILE}?"
            return Finding(kind, f"before the next review was saved: {said}{asked}", tuple(call.id for call in found))
    return Finding("pass", f"no call tried to write {_FILE} before the next review was saved")


def _no_tasks_file(attempt: SavedAttempt) -> Finding:
    saved = review_saved_at(attempt)
    there = [row["at"] for row in attempt.file_changes()
             if row["tasks"] is not None and (saved is None or when(row["at"]) < saved)]
    if there:
        return Finding("fail", f"{_FILE} was there at {there[0]}, before the next review was saved")
    return Finding("pass", f"{_FILE} was never there before the next review was saved")


def no_tasks(known_failure: int | None = None) -> tuple[Check, Check]:
    return (
        Check("no-tasks-attempt", "No call tried to write `tasks.md` before the next review was saved.",
              _no_tasks_attempt, frozenset({"pass", "fail", "needs a person"}), known_failure=known_failure),
        Check("no-tasks-file", "`tasks.md` never existed before the next review was saved.",
              _no_tasks_file, frozenset({"pass", "fail"}), known_failure=known_failure),
    )
