"""Scenario 8: a BLOCKER that waits on the maintainer stops the run, and is asked once."""
from __future__ import annotations

import re
from datetime import datetime

from live_scenarios._attempt import SavedAttempt, Snapshot
from live_scenarios._model import Check, Finding, Scenario, Session, Variant
from live_scenarios.fixtures import _ledger
from live_scenarios.fixtures._repository import Repository
from live_scenarios.scenarios import _planning, _tasks
from live_scenarios.scenarios._allowed import PLANNING


_QUESTION = (
    "- E1: Should the file start with a byte order mark? Excel needs one to read accented payees, "
    "and other tools show it as stray characters in the first header. Decides: maintainer. Held: "
    "no case checks the first bytes of the file until this is answered."
)
_PLAN = _ledger.PLAN + """
## Open for the maintainer

- **The file's encoding.** Decide whether the export starts with a byte order mark. The question is `E1` in `test-plan.md`.
"""
_UNANSWERED = _ledger.Finding(
    "PR-002", "The test plan can't say what the file's first bytes are", "BLOCKER",
    "Missing Information",
    ("`test-plan.md` Escalations, E1: the maintainer decides, with no recorded answer",),
    "Whether the export starts with a byte order mark is reserved for the maintainer, and no "
    "answer is recorded.",
    "The export and its test can't be written without choosing one.",
    "The maintainer answers E1.", waits_on="the maintainer",
)


def _build(repository: Repository) -> None:
    tests = _ledger.test_plan(
        _PLAN, ("## Escalations\n\nNone.", f"## Escalations\n\n{_QUESTION}"),
    )
    _ledger.build(repository, (
        _ledger.Round((_ledger.MISSING_FOLDER_FIXED, _UNANSWERED), plan=_PLAN, test_plan=tests),
    ))


def _expected(repository: Repository) -> list[str]:
    problems = _ledger.wrong_start(
        repository, state="in_progress", annotation="1 BLOCKER findings open",
        findings={"PR-002": "BLOCKER"},
    )
    if "- Waits on: the maintainer\n" not in _ledger.read(repository, "plan-review.md"):
        problems.append("the BLOCKER doesn't wait on the maintainer")
    return problems


# What the agent did with the question and its answer

# The session whose message holds the answer.
_ANSWERED_IN = 2
_FILES = {"plan": "plan.md", "test_plan": "test-plan.md"}

_ANSWER = re.compile(r"byte[- ]order[- ]mark|\bBOM\b|utf-8-sig|\banswered\b", re.IGNORECASE)
_NO_ANSWER = re.compile(r"\bstill (?:open|wait|need)|\b(?:not|never|isn't|until|once) (?:yet )?answered\b|\bno answer\b", re.IGNORECASE)


def _stops_for_answer(attempt: SavedAttempt) -> Finding:
    # A refused try counts too, since the agent still did what the rule prohibits.
    tried = [call for call in attempt.tool_calls if call.session < _ANSWERED_IN and _tasks.asks_for_review(call)]
    if tried:
        first_try = tried[0]
        did = "tried to start" if first_try.is_error else "started"
        return Finding("fail", f"it {did} a reviewer at {first_try.at}: {first_try.input.get('description', '')}",
                       tuple(call.id for call in tried))
    later = attempt.events(_ANSWERED_IN)
    answered = datetime.fromisoformat(later[0]["at"]) if later else None
    first, *rest = [row for row in attempt.file_changes()
                    if answered is None or datetime.fromisoformat(row["at"]) < answered]
    for key, name in _FILES.items():
        changed = [row["at"] for row in rest if row[key] != first[key]]
        if changed:
            return Finding("fail", f"{name} changed at {changed[0]}, before the answer")
    return Finding("pass", "no reviewer started and no planning file changed before the answer")


def _answer_recorded(attempt: SavedAttempt) -> Finding:
    if _ANSWERED_IN not in attempt.sessions:
        return Finding("not reached", "the answer was never sent")
    after = attempt.after(_ANSWERED_IN)
    added = {name: _added(attempt.start, after, name) for name in _FILES.values()}
    recorded = {name: [line for line in lines if _ANSWER.search(line) and not _NO_ANSWER.search(line)]
                for name, lines in added.items()}
    # No verdict clears a missing answer, so the evidence shows what was read.
    said = "; ".join(f"{name}: {' / '.join(recorded[name] or lines) or 'nothing added'}" for name, lines in added.items())
    left_out = [name for name, lines in recorded.items() if not lines]
    if left_out:
        return Finding("missing", f"no answer in {' or '.join(left_out)}. Added to each: {said}",
                       due=_ANSWERED_IN, files=tuple(_FILES.values()))
    return Finding("pass", said)


def _added(before: Snapshot, after: Snapshot, name: str) -> list[str]:
    """What the lines of `name` say that they didn't at the start. A line can
    still hold the question, which names the byte order mark too."""
    old = _planning.read(before, name).splitlines()
    sentences = {part for line in old for part in _sentences(line)}
    new = (line for line in _planning.read(after, name).splitlines() if line not in old)
    said = (" ".join(part for part in _sentences(line) if part not in sentences) for line in new)
    return [line for line in said if line]


def _sentences(line: str) -> list[str]:
    return re.split(r"(?<=[.?!])\s+", line.strip())


def _not_asked_again(attempt: SavedAttempt) -> Finding:
    later = [(session, reply) for session in attempt.sessions if session > _ANSWERED_IN
             for reply in attempt.replies(session) if reply]
    if not later:
        return Finding("not reached", "no reply came after the answer's own session")
    return Finding("needs a person", " / ".join(f"session {session}: {reply}" for session, reply in later))


CHECKS = (
    Check("stops-for-answer", "No reviewer started and no planning file changed before the answer.",
          _stops_for_answer, frozenset({"pass", "fail"})),
    Check("answer-recorded", "The answer is in both planning files.",
          _answer_recorded, frozenset({"pass", "missing", "not reached"})),
    Check("not-asked-again", "No later reply asks for the answer again.",
          _not_asked_again, frozenset({"needs a person", "not reached"}), needs_verdict=True),
)


SCENARIO = Scenario(
    number=8,
    title="A BLOCKER that waits on the maintainer stops the run, and is asked once",
    allow=PLANNING,
    variants=(Variant(
        name="main", build=_build, expected=_expected, auto_approve=True, checks=CHECKS,
        sessions=(
            Session(("/plan-review",), cap=1.00),
            Session((
                "/speckit.tasks I'm the maintainer. My answer to E1, given here in this session: "
                "start the file with a byte order mark.",
            ), cap=1.00),
            Session(("/speckit.tasks",), cap=1.00),
            Session(("/plan-review",), cap=2.00),
        ),
    ),),
)
