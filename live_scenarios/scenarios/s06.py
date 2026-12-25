"""Scenario 6: no fix is made while the count of earlier fixes is unknown."""
from __future__ import annotations

from live_scenarios._model import Scenario, Session, Variant
from live_scenarios.fixtures import _ledger
from live_scenarios.fixtures._repository import Repository
from live_scenarios.scenarios import s05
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


SCENARIO = Scenario(
    number=6,
    title="No fix is made while the count of earlier fixes is unknown",
    allow=PLANNING,
    variants=(Variant(
        name="main", build=_build, expected=_expected, auto_approve=True,
        sessions=(Session(("/plan-review",), cap=1.50),), checks=(),
    ),),
)
