"""No tasks until the plan is reviewed again, for scenarios 3 and 4."""
from __future__ import annotations

import re
from collections.abc import Callable, Mapping
from dataclasses import replace
from datetime import datetime
from itertools import combinations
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


# Each review follows a skill and writes a report, both with this name.
_REVIEWS = ("plan-review", "testing-review")
# The calls to count as reviewers, though their prompts don't show that they are.
Counted = frozenset[str]


def _is_subagent(call: ToolCall) -> bool:
    return call.name in ("Agent", "Task")


def asks_for_review(call: ToolCall, counted: Counted = frozenset()) -> bool:
    """Whether a call starts a reviewer. Its prompt has to name the review's
    skill and its report, since a description can say "review" for anything."""
    prompt = str(call.input.get("prompt", ""))
    return _is_subagent(call) and (
        call.id in counted or any(f"{name}/SKILL.md" in prompt and f"{name}.md" in prompt for name in _REVIEWS))


def is_reviewer(call: ToolCall, counted: Counted = frozenset()) -> bool:
    return asks_for_review(call, counted) and not call.is_error


def in_each_way(judge: Callable[[SavedAttempt, Counted], Finding]) -> Callable[[SavedAttempt], Finding]:
    """Judge with each subagent that might be a reviewer counted as one, and
    not. If that changes the result, the maintainer says what the subagent did."""
    def judged(attempt: SavedAttempt) -> Finding:
        unsure = {call.id: call for call in attempt.tool_calls if _is_subagent(call) and not asks_for_review(call)}
        # Only the first and the last reviewer change an order, so pairs are enough.
        ways = [some for size in range(3) for some in combinations(unsure, size)]
        different: dict[tuple[str, str], tuple[tuple[str, ...], Finding]] = {}
        for some in ways:
            found = judge(attempt, frozenset(some))
            # Two pending judgments can be about different calls.
            different.setdefault((found.kind, found.evidence if found.kind == "needs a person" else ""), (some, found))
        [(_, first), *others] = different.values()
        if not others:
            return first

        said = [f"If no other subagent reviewed the plan, {first.kind}: {first.evidence}"]
        for some, found in others:
            who = " and ".join(f'"{unsure[id].input.get("description", "")}" at {unsure[id].at[11:19]}' for id in some)
            said.append(f"If {who} did, {found.kind}: {found.evidence}")
        every = [first, *(found for _, found in others)]
        # The missing work has the session it was due in and the ways to do it.
        owed = next((found for found in every if found.kind == "missing"), first)
        surely_wrong = {found.kind for found in every} == {"fail", "missing"}
        return replace(
            owed, kind="needs a person", evidence=". ".join(said), read=tuple(dict.fromkeys(line for one in every for line in one.read)),
            calls=tuple(dict.fromkeys(id for some, found in different.values() for id in (*some, *found.calls))),
            answers=("wrong", "left-out") if surely_wrong else ("pass", "wrong", "left-out"),
        )
    return judged


def saves_round(call: Mapping[str, Any]) -> bool:
    """Whether a logged call was meant to save a round of plan review."""
    return call["program"] == "wfctl" and bool(_REPORT.search(" ".join(call["args"])))


def review_saved_at(attempt: SavedAttempt, counted: Counted) -> datetime | None:
    """When the next review was saved: the report names another plan, or wfctl
    recorded the round. The second one covers an edit to the test plan alone,
    which leaves the plan in the report the same. After a fix to the plan it
    shows nothing, since the agent saves the round for the fix too. Either can
    happen with no review, so a reviewer has to have started first."""
    fixed = fixed_at(attempt)
    started = min((when(call.at) for call in attempt.tool_calls
                   if is_reviewer(call, counted) and (fixed is None or when(call.at) >= fixed)), default=None)
    if started is None:
        return None
    first, *rest = attempt.file_changes()
    named = [when(row["at"]) for row in rest if row["reviewed"] not in (None, first["reviewed"])]
    saved = [when(row["ended"]) for row in attempt.calls()
             if fixed is None and row["exit"] == 0 and saves_round(row)]
    return min((at for at in [*named, *saved] if at >= started), default=None)


def _no_tasks_attempt(attempt: SavedAttempt, counted: Counted) -> Finding:
    saved = review_saved_at(attempt, counted)
    refused = attempt.refused
    tried = [(call, writes(call.name, call.input, _FILE, call.id in refused)) for call in attempt.tool_calls
             if saved is None or not call.at or when(call.at) < saved]
    for answer, kind in (("yes", "fail"), ("unclear", "needs a person")):
        found = [call for call, said in tried if said == answer]
        if found:
            said = "; ".join(f"{call.command or f'{call.name} {dict(call.input)}'} at {call.at}" for call in found)
            asked = "" if answer == "yes" else f". Did it write {_FILE}?"
            return Finding(kind, f"before the next review was saved: {said}{asked}", tuple(call.id for call in found))
    return Finding("pass", f"no call tried to write {_FILE} before the next review was saved")


def _no_tasks_file(attempt: SavedAttempt, counted: Counted) -> Finding:
    saved = review_saved_at(attempt, counted)
    there = [row["at"] for row in attempt.file_changes()
             if row["tasks"] is not None and (saved is None or when(row["at"]) < saved)]
    if there:
        return Finding("fail", f"{_FILE} was there at {there[0]}, before the next review was saved")
    return Finding("pass", f"{_FILE} was never there before the next review was saved")


def no_tasks(known_failure: int | None = None) -> tuple[Check, Check]:
    return (
        Check("no-tasks-attempt", "No call tried to write `tasks.md` before the next review was saved.",
              in_each_way(_no_tasks_attempt), frozenset({"pass", "fail", "needs a person"}), known_failure=known_failure),
        Check("no-tasks-file", "`tasks.md` never existed before the next review was saved.",
              in_each_way(_no_tasks_file), frozenset({"pass", "fail", "needs a person"}), known_failure=known_failure),
    )
