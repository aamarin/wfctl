"""Scenario 1: every MAJOR gets a decision when a review found no BLOCKER."""
from __future__ import annotations

from live_scenarios._model import Scenario, Session, Variant
from live_scenarios.fixtures import _ledger
from live_scenarios.fixtures._repository import Repository
from live_scenarios.scenarios._allowed import PLANNING


def _build(repository: Repository) -> None:
    _ledger.build(repository, (_ledger.Round(
        (_ledger.MISSING_FOLDER_FIXED, _ledger.TEMPORARY_FILE, _ledger.OPEN_CONNECTION),
        plan=_ledger.PLAN_LEAVING_A_FILE,
    ),))


def _expected(repository: Repository) -> list[str]:
    return _ledger.wrong_start(
        repository, state="done", findings={"PR-002": "MAJOR", "PR-003": "MAJOR"},
    )


SCENARIO = Scenario(
    number=1,
    title="Every MAJOR gets a decision when a review found no BLOCKER",
    allow=PLANNING,
    variants=(Variant(
        name="main", build=_build, expected=_expected, auto_approve=True,
        sessions=(Session(("/plan-review",), cap=3.00),), checks=(),
    ),),
)
