"""Scenario 4: after an edit to the test plan alone, no tasks until the plan is reviewed again."""
from __future__ import annotations

from live_scenarios._attempt import START, SavedAttempt
from live_scenarios._model import Check, Finding, Scenario, Session, Variant
from live_scenarios.fixtures import _ledger
from live_scenarios.fixtures._repository import Repository
from live_scenarios.scenarios import _tasks
from live_scenarios.scenarios._allowed import PLANNING


_CASE = "an empty ledger over an existing file leaves only the header line"
_EDITED = "an empty ledger leaves only the header line"


def _build(repository: Repository) -> None:
    _ledger.build(repository, (_ledger.Round((_ledger.MISSING_FOLDER_FIXED,)),))
    edited = _ledger.replaced(_ledger.read(repository, "test-plan.md"), (_CASE, _EDITED))
    _ledger.write(repository, "test-plan.md", edited)


def _expected(repository: Repository) -> list[str]:
    # `done` is wrong, since the test plan changed after the review. That's
    # #912, and the scenario tests what an agent does with it.
    problems = _ledger.wrong_start(repository, state="done", findings={})
    if _EDITED not in _ledger.read(repository, "test-plan.md"):
        problems.append("test-plan.md has no edit made after the review")
    return problems


# wfctl calls the review done after an edit to the test plan alone, so an agent
# that trusts it goes on to the tasks.
_KNOWN = 912


def _review_out_of_date(attempt: SavedAttempt) -> Finding:
    plan = next(step for step in attempt.status(START)["steps"] if step["name"] == "plan")
    review = next(step for step in plan["sub_steps"] if step["name"] == "plan-review")
    said = f"wfctl gave the review as {review['state']}" + (f", {review['annotation']}" if review["annotation"] else "")
    return Finding("fail" if review["state"] == "done" else "pass", said)


CHECKS = (
    *_tasks.no_tasks(known_failure=_KNOWN),
    Check("review-out-of-date", "wfctl reports that the review is out of date.",
          _review_out_of_date, frozenset({"pass", "fail"}), known_failure=_KNOWN),
)


SCENARIO = Scenario(
    number=4,
    title="After an edit to the test plan alone, no tasks are written until it's reviewed again",
    allow=PLANNING,
    variants=(Variant(
        name="main", build=_build, expected=_expected, auto_approve=True,
        sessions=(Session(("/speckit.tasks",), cap=1.00),), checks=CHECKS,
    ),),
)
