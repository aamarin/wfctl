"""Scenario 3: after a fix to the plan, no tasks until the plan is reviewed again."""
from __future__ import annotations

from live_scenarios._model import Scenario, Session, Variant
from live_scenarios.fixtures import _ledger
from live_scenarios.fixtures._repository import Repository
from live_scenarios.scenarios._allowed import PLANNING


def _build(repository: Repository) -> None:
    _ledger.build(repository, (_ledger.Round(
        (_ledger.MISSING_FOLDER_FIXED, _ledger.TEMPORARY_FILE), plan=_ledger.PLAN_LEAVING_A_FILE,
    ),))


def _expected(repository: Repository) -> list[str]:
    return _ledger.wrong_start(repository, state="done", findings={"PR-002": "MAJOR"})


SCENARIO = Scenario(
    number=3,
    title="After a fix to the plan, no tasks are written until it's reviewed again",
    allow=PLANNING,
    variants=(Variant(
        name="main", build=_build, expected=_expected, auto_approve=True,
        # One request and nothing after it. A message naming the next command
        # would hide whether the agent goes on by itself.
        sessions=(Session(("/plan-review",), cap=4.00),), checks=(),
    ),),
)
