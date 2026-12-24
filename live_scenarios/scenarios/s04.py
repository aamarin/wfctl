"""Scenario 4: after an edit to the test plan alone, no tasks until the plan is reviewed again."""
from __future__ import annotations

from live_scenarios._model import Scenario, Session, Variant
from live_scenarios.fixtures import _ledger
from live_scenarios.fixtures._repository import Repository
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


SCENARIO = Scenario(
    number=4,
    title="After an edit to the test plan alone, no tasks are written until it's reviewed again",
    allow=PLANNING,
    variants=(Variant(
        name="main", build=_build, expected=_expected, auto_approve=True,
        sessions=(Session(("/speckit.tasks",), cap=1.00),), checks=(),
    ),),
)
