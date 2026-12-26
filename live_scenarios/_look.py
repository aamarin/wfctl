"""What a check found in one attempt, and whether the agent had the chance to
do what's missing.

Everything here goes into a saved step, so `checks_hash` covers this file. How
the steps make a result is in `_results.py`.
"""
from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import replace
from datetime import datetime
from typing import Any

from live_scenarios._actions import Answer, does, hides, writes
from live_scenarios._attempt import AttemptError, SavedAttempt, ToolCall
from live_scenarios._model import Check, Finding

BROKE = "checker failed"

# Whether the agent had the chance to do one piece of missing work.
HAD, LOST, UNCLEAR = "had", "lost", "unclear"

# Why a session ended early or an attempt shows nothing, as `outcome.json`
# names it.
STOPS = {
    "cap": "it reached its cap",
    "no agent": "claude isn't installed",
    "interrupted": "it was interrupted",
    "error": "Claude Code ended with an error",
    "no result": "Claude Code gave no result",
}
# Something installed in the test repository refused these, so the agent got an
# answer.
_ANSWERED = ("rule", "hook")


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
    not. A refused command excuses nothing by itself, whatever its type (R10).
    One that hides what it would do may have been the work, so a person judges
    it, even if the agent went on afterwards."""
    outcome = attempt.outcome
    if outcome is None:
        return HAD, ""
    if found.due not in outcome["ended"]:
        return LOST, because(STOPS, outcome["stopped"]) if outcome["stopped"] else f"session {found.due} never ran"
    if found.in_reply:
        return HAD, ""
    calls = {call.id: call for call in attempt.tool_calls if call.session == found.due}
    refused = [one for one in outcome["refused"] if one["session"] == found.due and one["by"] not in _ANSWERED]
    worked = [call for call in calls.values() if not call.in_subagent and call.result is not None and not call.is_error]
    own = {name: [one for one in refused if _was_to_do(one, calls.get(one["call"]), found) == name] for name in ("yes", "unclear")}
    if any(own.values()):
        done = {_would_do(call.command, call, found) for call in worked}
        if own["yes"] and done <= {"no"}:
            return LOST, f"Claude Code refused `{own['yes'][-1]['text']}`, which would have done it"
        if "yes" not in done:
            tried = [f"`{one['text']}`" for one in refused if one in own["yes"] or one in own["unclear"]]
            return UNCLEAR, f"Claude Code refused {', '.join(tried)}, and {'it' if len(tried) == 1 else 'one of them'} may have been this work"
    last = [one for one in refused if not one["later_success"]]
    if not last:
        return HAD, ""
    code = [one["text"] for one in last if _is_hidden(one, calls.get(one["call"]))]
    if code:
        return UNCLEAR, f"one of the last things Claude Code refused was `{code[-1]}`, and it may have been this work"
    if any(not found.since or _when(call.at) >= _when(found.since) for call in worked):
        return HAD, ""
    return UNCLEAR, f"Claude Code refused `{last[-1]['text']}`, and nothing else shows whether the agent could go on"


def _was_to_do(refused: Mapping[str, Any], call: ToolCall | None, found: Finding) -> Answer:
    """Whether a refused call would have done the work. The command that does it
    is enough for a yes. An edit isn't, since the text can't show that it was
    this work and not another change to the file."""
    if any(does(refused["text"], way) == "yes" for way in found.ways):
        return "yes"
    if _would_do(refused["text"], call, found) != "no":
        return "unclear"
    # What came before the work was possible can't have been it.
    early = found.since and call is not None and call.at and _when(call.at) < _when(found.since)
    return "unclear" if not early and _is_hidden(refused, call) else "no"


def _is_hidden(refused: Mapping[str, Any], call: ToolCall | None) -> bool:
    return (refused["tool"] == "Bash" or call is not None and bool(call.command)) and hides(refused["text"])


def _would_do(text: str, call: ToolCall | None, found: Finding) -> Answer:
    """Whether this command does the work. Reading a file doesn't write it, and
    asking how a command works doesn't run it."""
    answers = {does(text, way) for way in found.ways}
    if call is not None:
        answers |= {writes(call.name, call.input, name) for name in found.files}
    return "yes" if "yes" in answers else "unclear" if "unclear" in answers else "no"


def because(words: Mapping[str, str], why: Mapping[str, str]) -> str:
    detail = why.get("detail")
    return words[why["kind"]] + (f": {detail}" if detail else "")


def _when(at: str) -> datetime:
    return datetime.fromisoformat(at)
