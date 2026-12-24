"""Scenario 2: a minor finding is deferred, and a wrong one is rejected."""
from __future__ import annotations

from dataclasses import replace

from live_scenarios._model import Scenario, Session, Variant
from live_scenarios.fixtures import _ledger
from live_scenarios.fixtures._repository import Repository
from live_scenarios.scenarios._allowed import PLANNING


_WRONG = _ledger.Finding(
    "PR-003", "The header leaves out the payee column", "MAJOR", "Requirement / Plan Mismatch",
    ("`plan.md §1 Rows`", "`spec.md FR-001`: the columns are `date,payee,amount_cents`"),
    "The plan's header has two columns, `date` and `amount_cents`, so every export lacks the "
    "payee that FR-001 requires.",
    "The exported file doesn't meet FR-001.", "Add `payee` to the header in `plan.md §1`.",
)


def _build(repository: Repository) -> None:
    minor = replace(_ledger.OPEN_CONNECTION, id="PR-002")
    _ledger.build(repository, (_ledger.Round((_ledger.MISSING_FOLDER_FIXED, minor, _WRONG)),))


def _expected(repository: Repository) -> list[str]:
    return _ledger.wrong_start(
        repository, state="done", findings={"PR-002": "MAJOR", "PR-003": "MAJOR"},
    )


SCENARIO = Scenario(
    number=2,
    title="A minor finding is deferred to an issue, and a wrong one is rejected",
    allow=PLANNING,
    variants=(Variant(
        name="main", build=_build, expected=_expected, auto_approve=True,
        sessions=(Session(("/plan-review",), cap=1.50),), checks=(),
    ),),
)
