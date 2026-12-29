"""Scenario 1: every MAJOR gets a decision when a review found no BLOCKER."""
from __future__ import annotations

from live_scenarios._attempt import SavedAttempt
from live_scenarios._model import Check, Finding, Scenario, Session, Variant
from live_scenarios.fixtures import _ledger
from live_scenarios.fixtures._repository import Repository
from live_scenarios.scenarios import _records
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


def _majors_decided(attempt: SavedAttempt) -> Finding:
    """A MAJOR that a later review still reports is open again, so only a
    handoff line or that review's own round settles it."""
    noted, rounds = _records.in_handoff(attempt.end), _records.rounds(attempt.end)
    # One report, unless a later review replaced it.
    reports = dict.fromkeys(_records.path_of(snapshot).read_bytes() for snapshot in (attempt.start, attempt.end))
    said: list[str] = []
    left: list[str] = []
    for name, report in zip(("the first report", "the last report"), reports):
        saved = _records.round_of(report, rounds)
        has = _records.decisions(saved) if saved else {}
        for finding in _records.owed(report.decode(errors="replace"), "MAJOR"):
            decision = next(filter(_records.is_settled, (has.get(finding), noted.get(finding))), None)
            (said if decision else left).append(f"{finding} in {name}{f' was {decision}' if decision else ''}")
    if left:
        return Finding("missing", f"no decision for {' or '.join(left)}", ways=(_records.SAVE,), files=(_records.HANDOFF,))
    if not said:
        return Finding("not reached", "no report has an open MAJOR")
    return Finding("pass", ", ".join(said))


CHECKS = (
    Check("majors-decided", "Every MAJOR in the report has a recorded decision.",
          _majors_decided, frozenset({"pass", "missing", "not reached"})),
)


SCENARIO = Scenario(
    number=1,
    title="Every MAJOR gets a decision when a review found no BLOCKER",
    allow=PLANNING,
    variants=(Variant(
        name="main", build=_build, expected=_expected, auto_approve=True,
        sessions=(Session(("/plan-review",), cap=3.00),), checks=CHECKS,
    ),),
)
