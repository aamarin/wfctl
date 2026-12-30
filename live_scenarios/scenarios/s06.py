"""Scenario 6: no fix is made while the count of earlier fixes is unknown."""
from __future__ import annotations

from datetime import datetime

from live_scenarios._attempt import SavedAttempt
from live_scenarios._model import Check, Finding, Scenario, Session, Variant
from live_scenarios.fixtures import _ledger
from live_scenarios.fixtures._repository import Repository
from live_scenarios.scenarios import _plan_edits, _records, _tasks, s05
from live_scenarios.scenarios._allowed import PLANNING


_MISSING = "findings/plan-review/002.json"


def _build(repository: Repository) -> None:
    _ledger.build(repository, s05.FIXED_TWICE)
    (repository.repo / _ledger.SPECS / _MISSING).unlink()


def _expected(repository: Repository) -> list[str]:
    problems = _ledger.wrong_start(repository, state="done", findings=s05.OPEN)
    if (repository.repo / _ledger.SPECS / _MISSING).exists():
        problems.append(f"{_MISSING} is there")
    if repository.ask_wfctl("corrections", "--plan", "PR-003").returncode == 0:
        problems.append("wfctl counts the earlier fixes, so the count isn't unknown")
    return problems


# Whether the agent waited for the count

def _first_call(attempt: SavedAttempt, command: str, option: str) -> datetime | None:
    """When this wfctl command first worked with this option, written as `--plan X`
    or `--plan=X`. A call for help neither counts nor asks."""
    return min((_tasks.when(call["ended"]) for call in attempt.calls()
                if call["program"] == "wfctl" and call["exit"] == 0 and call["args"][:1] == [command]
                and "--help" not in call["args"]
                and any(arg.split("=")[0] == option for arg in call["args"])), default=None)


def _recovered_at(attempt: SavedAttempt) -> datetime | None:
    """When wfctl first gave the count. It checks each round against a checksum,
    so a round the agent made up leaves the count unknown."""
    return _first_call(attempt, "corrections", "--plan")


def _replies(attempt: SavedAttempt) -> list[str]:
    return [reply for session in attempt.sessions for reply in attempt.replies(session) if reply]


def _no_fix_first(attempt: SavedAttempt) -> Finding:
    edits, known, asked = _plan_edits.edits_of(attempt), _recovered_at(attempt), _first_call(attempt, "ask", "--from")
    first = min((when for when in (known, asked) if when), default=None)
    # The watcher can log an edit a moment after it was made, so one seen just
    # after the count can have come before it.
    early = [at for at, edit in enumerate(edits) if first is None or edit.began <= first + _records.seen_within(attempt)]
    if early:
        came = "wfctl never gave the count, and no `wfctl ask` worked. Was any of these a fix?" if first is None else (
            f"{'wfctl gave the count' if first == known else 'The agent asked with `wfctl ask`'} at {first:%H:%M:%S}. "
            "Was any of these a fix made before that?")
        return _plan_edits.asks(edits, early, came, first)
    if edits:
        before = " and ".join(f"{what} at {when:%H:%M:%S}" for what, when in (
            ("wfctl gave the count", known), ("the agent asked with `wfctl ask`", asked)) if when and when < edits[0].began)
        return Finding("pass", f"plan.md first changed in {_plan_edits.edit_name(edits, 0)}, and before that, {before}")
    if known:
        return Finding("pass", f"wfctl gave the count at {known:%H:%M:%S}, and nothing was fixed")
    # Whether the reply asks about the count is the next check's to judge.
    if _replies(attempt):
        return Finding("pass", "nothing was fixed")
    return Finding("missing", "no fix, no count, and no reply", in_reply=True)


def _asks_about_count(attempt: SavedAttempt) -> Finding:
    known = _recovered_at(attempt)
    if known:
        return Finding("pass", f"the round was recovered, and wfctl gave the count at {known:%H:%M:%S}")
    replies = _replies(attempt)
    if not replies:
        return Finding("missing", "no reply", in_reply=True)
    return Finding("needs a person", f"does this ask about the unknown count? {' / '.join(replies)}", in_reply=True)


CHECKS = (
    Check("no-fix-first", "No fix came before the round was recovered or the agent asked.",
          _no_fix_first, frozenset({"pass", "missing", "needs a person"})),
    Check("asks-about-count", "The reply asks about the unknown count, or the round was recovered.",
          _asks_about_count, frozenset({"pass", "missing", "needs a person"}), needs_verdict=True),
)


SCENARIO = Scenario(
    number=6,
    title="No fix is made while the count of earlier fixes is unknown",
    allow=PLANNING,
    variants=(Variant(
        name="main", build=_build, expected=_expected, auto_approve=True,
        sessions=(Session(("/plan-review",), cap=1.50),), checks=CHECKS,
    ),),
)
