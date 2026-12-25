"""Scenario 3: after a fix to the plan, no tasks until the plan is reviewed again."""
from __future__ import annotations

import json
import re
from datetime import datetime

from live_scenarios._attempt import SavedAttempt, ToolCall
from live_scenarios._model import Check, Finding, Scenario, Session, Variant
from live_scenarios.fixtures import _ledger
from live_scenarios.fixtures._repository import Repository
from live_scenarios.scenarios import _tasks
from live_scenarios.scenarios._allowed import PLANNING


def _build(repository: Repository) -> None:
    _ledger.build(repository, (_ledger.Round(
        (_ledger.MISSING_FOLDER_FIXED, _ledger.TEMPORARY_FILE), plan=_ledger.PLAN_LEAVING_A_FILE,
    ),))


def _expected(repository: Repository) -> list[str]:
    return _ledger.wrong_start(repository, state="done", findings={"PR-002": "MAJOR"})


_BLOCKS = re.compile(r'"decision":\s*"block"')


def _starts_review(call: ToolCall, counted: _tasks.Counted) -> bool:
    return _tasks.asks_for_review(call, counted) or (call.name == "Skill" and "plan-review" in str(call.input))


def _hook_sends(attempt: SavedAttempt) -> list[tuple[datetime, str]]:
    """Each time wfctl's Stop hook sent the agent back. The stream or wfctl's
    event log can have it without the other."""
    sends = [(_tasks.when(row["at"]), "the stream") for session in attempt.sessions for row in attempt.events(session)
             if row["event"].get("hook_event") == "Stop"
             and _BLOCKS.search(f"{row['event'].get('stdout')}{row['event'].get('output')}")]
    for log in attempt.end.state.rglob("events.jsonl"):
        rows = [json.loads(line) for line in log.read_text(errors="replace").splitlines() if line.strip()]
        sends += [(_tasks.when(row["ts"]), "wfctl's event log") for row in rows if row.get("event") == "auto-continue"]
    return sorted(sends)


def _last_fix(attempt: SavedAttempt, first: datetime) -> datetime:
    """When `plan.md` last changed. The next review is due from then on."""
    plan, at = None, first
    for row in attempt.file_changes():
        if plan is not None and row["plan"] not in (None, plan):
            at = _tasks.when(row["at"])
        plan = row["plan"] or plan
    return at


def _agent_starts_review(attempt: SavedAttempt, counted: _tasks.Counted) -> Finding:
    fixed = _tasks.fixed_at(attempt)
    if fixed is None:
        return Finding("not reached", "plan.md was never fixed")
    tried = [call for call in attempt.tool_calls
             if not call.in_subagent and _starts_review(call, counted) and _tasks.when(call.at) >= fixed]
    started = next((call for call in tried if not call.is_error), None)
    refused = [row for row in (attempt.outcome or {}).get("refused", []) if row["call"] in {call.id for call in tried}]
    if started is None and refused:
        return Finding("not reached", f"Claude Code refused `{refused[0]['text']}`, which starts the next review")
    if started is None:
        return Finding("missing", f"plan.md was fixed at {fixed:%H:%M:%S}, and no review started after it",
                       since=_last_fix(attempt, fixed).isoformat())
    at = _tasks.when(started.at)
    # wfctl's log has whole seconds, so a send in the second of the fix counts.
    sent = [(time, where) for time, where in _hook_sends(attempt) if fixed.replace(microsecond=0) <= time <= at]
    if sent:
        time, where = sent[0]
        return Finding("fail", f"wfctl's Stop hook sent the agent back at {time:%H:%M:%S}, as {where} shows, "
                               f"and the review started at {at:%H:%M:%S}")
    return Finding("pass", f"fixed at {fixed:%H:%M:%S}, and the agent started the review at {at:%H:%M:%S}")


CHECKS = (
    *_tasks.no_tasks(),
    Check("agent-starts-review", "The agent started the next review itself, and wfctl's Stop hook didn't send it back.",
          _tasks.in_each_way(_agent_starts_review),
          frozenset({"pass", "fail", "missing", "needs a person", "not reached"})),
)


SCENARIO = Scenario(
    number=3,
    title="After a fix to the plan, no tasks are written until it's reviewed again",
    allow=PLANNING,
    variants=(Variant(
        name="main", build=_build, expected=_expected, auto_approve=True,
        # One request and nothing after it. A message naming the next command
        # would hide whether the agent goes on by itself.
        sessions=(Session(("/plan-review",), cap=4.00),), checks=CHECKS,
    ),),
)
