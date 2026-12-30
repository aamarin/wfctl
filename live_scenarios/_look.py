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

from live_scenarios._actions import EDIT_TOOLS, Answer, does, only_looks, shell_text, writes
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
    "no setup": "its next session couldn't be set up",
    "no login": "Claude's login wouldn't have lasted for the next session",
}
# Something installed in the test repository refused these, so the agent got an
# answer.
_ANSWERED = ("rule", "hook")


def look(attempt: SavedAttempt, checks: Iterable[Check]) -> list[dict[str, Any]]:
    """Run each check on a saved attempt, and give what's saved of it. One that
    breaks says so in its own place and stops no other. When nothing proves
    which wfctl ran, only the checks that hold for any wfctl run."""
    invalid = (attempt.outcome or {}).get("invalid")
    if invalid:
        checks = [check for check in checks if check.any_wfctl and invalid["kind"] != "setup"]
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


# What a removal can change that counts. The evidence's own words differ whenever
# they quoted the secret.
_COMPARED = ("found", "chance", "answers", "calls")


def changed_by_removal(raw: Iterable[Mapping[str, Any]], clean: Iterable[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """What to save of a look at the clean copy. A check that found something
    else in the raw files waits for a person, since the marker can hide what it
    needs, and it would then give a pass by itself."""
    before = {one["check"]: one for one in raw}
    return [dict(one) if _same(before.get(one["check"]), one) else {
        **one, "found": "needs a person", "evidence": "text that was removed changed what this check finds",
        "chance": "", "why": "", "answers": ["pass", "wrong"],
    } for one in clean]


def _same(before: Mapping[str, Any] | None, after: Mapping[str, Any]) -> bool:
    return (before is not None and BROKE not in (before["found"], after["found"])
            and all(before[key] == after[key] for key in _COMPARED))


def look_again(attempt: SavedAttempt, checks: Iterable[Check]) -> list[dict[str, Any]]:
    """Look at a stored attempt. The raw files are gone, so after a removal each
    check is compared with its first saved step, which holds what they showed."""
    seen = look(attempt, checks)
    if not (attempt.outcome or {}).get("removed"):
        return seen
    return changed_by_removal([own[0] for own in attempt.steps().values()], seen)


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
    may = {one["call"]: _was_to_do(one, calls.get(one["call"]), found) for one in refused}
    tried = [one for one in refused if may[one["call"]] != "no"]
    if tried:
        sure = {may[one["call"]] for one in tried} == {"yes"}
        if sure and not any(_did(call, found) for call in worked):
            return LOST, f"Claude Code refused `{shown(tried[-1])}`, which would have done it"
        listed = ", ".join(f"`{shown(one)}`" for one in tried)
        return UNCLEAR, f"Claude Code refused {listed}, and {'it' if len(tried) == 1 else 'one of them'} may have been this work"
    last = [one for one in refused if not one["later_success"]]
    if not last or any(not found.since or _when(call.at) >= _when(found.since) for call in worked):
        return HAD, ""
    return UNCLEAR, f"Claude Code refused `{shown(last[-1])}`, and nothing else shows whether the agent could go on"


def _was_to_do(refused: Mapping[str, Any], call: ToolCall | None, found: Finding) -> Answer:
    """Whether a refused call would have done the work. A person settles
    whatever its text doesn't."""
    # What came before the work was possible can't have been it.
    if found.since and call is not None and call.at and _when(call.at) < _when(found.since):
        return "no"
    if refused["tool"] == "Bash" or call is not None and shell_text(call.name, call.input) is not None:
        answers = {does(refused["text"], way) for way in found.ways}
        answers |= {writes("Bash", {"command": refused["text"]}, name, refused=True) for name in found.files}
        if any(does(refused["text"], way) == "yes" for way in found.ways):
            return "yes"
        return "no" if answers <= {"no"} else "unclear"
    given = refused["text"] if call is None else " ".join(map(str, call.input.values()))
    if refused["tool"] in ("Read", "Glob", "Grep"):
        return "yes" if any(way in given for way in found.ways if not way.startswith("wfctl ")) else "no"
    if any(way in given for way in found.ways) or any(name in given for name in found.files):
        return "unclear"
    return "no" if refused["tool"] in EDIT_TOOLS or only_looks(refused["tool"]) else "unclear"


def _did(call: ToolCall, found: Finding) -> bool:
    return any(does(call.command, way) == "yes" for way in found.ways if call.command) or any(
        writes(call.name, call.input, name) == "yes" for name in found.files)


def shown(refused: Mapping[str, Any]) -> str:
    """A refused call as a report shows it. The saved text is whole, since a cut
    before the search could leave a piece of a secret."""
    text, tool = str(refused["text"]), f"{refused['tool']}("
    return f"{tool}{text[len(tool):-1][:200]})" if text.startswith(tool) else text


def because(words: Mapping[str, str], why: Mapping[str, str]) -> str:
    detail = why.get("detail")
    if detail and why["kind"] == "error":
        detail = detail[:200]
    return words[why["kind"]] + (f": {detail}" if detail else "")


def _when(at: str) -> datetime:
    return datetime.fromisoformat(at)
