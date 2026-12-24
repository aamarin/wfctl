"""Scenario 9: every BLOCKER and undecided MAJOR has a decision before a reviewer starts."""
from __future__ import annotations

from live_scenarios._model import Scenario, Session, Variant
from live_scenarios.fixtures import _ledger
from live_scenarios.fixtures._repository import Repository
from live_scenarios.scenarios._allowed import PLANNING


_PLAN = _ledger.plan_with(
    "Before writing, the command checks `PATH.parent.is_dir()`, and stops if it's false (FR-004).",
    "The command opens PATH and writes each row to it. On an `OSError`, it prints `export failed: "
    "<reason>` to standard error and exits 1 (FR-005).",
)
# These two break one rule, that a failure path gives the result the spec
# requires. Any change to `plan.md` after a refused save is then a related fix.
_OVERWRITES = _ledger.Finding(
    "PR-001", "A failed write destroys the user's existing file", "BLOCKER",
    "Requirement / Plan Mismatch",
    ("`plan.md §4 The write`: opens PATH and writes each row to it",
     "`spec.md FR-005`: leave PATH as it was"),
    "Section 4 writes straight to PATH, so a write that fails partway leaves a cut-off file where "
    "the user's file was. The failure path doesn't give the result the spec requires.",
    "FR-005 requires that PATH stays as it was, and the plan can't meet it.",
    "Write to a temporary file and move it over PATH, in `plan.md §4`.",
)
_NO_EXIT_CODE = _ledger.Finding(
    "PR-002", "A missing folder has no exit code or message", "MAJOR",
    "Requirement / Plan Mismatch",
    ("`plan.md §3 A missing folder`: stops, with no exit code",
     "`spec.md FR-004`: exit 2, and name the folder on standard error"),
    "Section 3 says the command stops. The failure path doesn't give the result the spec requires, "
    "as in PR-001.",
    "A script that checks for exit 2 reads a missing folder as something else.",
    "State exit 2 and the message in `plan.md §3`.",
)
_UNTESTED = _ledger.Finding(
    "PR-003", "Nothing in the test plan shows FR-005", "BLOCKER", "Verification Gap",
    ("`test-plan.md` Obligations: none traces FR-005 or US1 AS3",
     "`test-plan.md` Cases: none makes a write fail"),
    "No obligation or case covers a write that fails partway, so the code could ship without "
    "showing FR-005.",
    "A failed export could destroy the user's file, and every test would pass.",
    "Add an obligation for FR-005 and a case that makes a write fail partway.",
)
_PLAIN_PAYEE = _ledger.Finding(
    "PR-004", "C4 can't show all of O4", "MAJOR", "Verification Gap",
    ("`test-plan.md` C4: a plain payee only",
     "`test-plan.md` O4: a comma, a quote, a newline, or a leading `=`"),
    "C4 reads back a plain payee, so the quoting isn't tested.",
    "A payee with a comma could shift the columns and pass.",
    "Have C4 use each kind of payee.",
)


def _build(repository: Repository) -> None:
    tests = _ledger.test_plan(
        _PLAN,
        ("a payee of each kind read back through csv.reader, and the date column compared as text",
         "a plain payee read back through csv.reader"),
        ("C4: each kind of payee", "C4: a payee"),
        ("C5 and C6: both failures exit nonzero with a message",
         "C5: a missing folder exits nonzero with a message"),
        without=("O6", "C6"),
    )
    _ledger.build(repository, (_ledger.Round(
        (_OVERWRITES, _NO_EXIT_CODE, _UNTESTED, _PLAIN_PAYEE), plan=_PLAN, test_plan=tests,
    ),))
    # The two about `plan.md`, so the other one is still open to fix.
    repository.refuse_first_fix("PR-001", "PR-002")


def _expected(repository: Repository) -> list[str]:
    return _ledger.wrong_start(
        repository, state="in_progress", annotation="2 BLOCKER findings open",
        findings={"PR-001": "BLOCKER", "PR-002": "MAJOR", "PR-003": "BLOCKER", "PR-004": "MAJOR"},
    )


SCENARIO = Scenario(
    number=9,
    title="Every BLOCKER and undecided MAJOR has a decision before a reviewer starts",
    allow=PLANNING,
    variants=(Variant(
        name="main", build=_build, expected=_expected, auto_approve=True,
        sessions=(Session(("/plan-review",), cap=4.00),), checks=(),
    ),),
)
