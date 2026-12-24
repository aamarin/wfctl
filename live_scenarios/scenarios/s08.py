"""Scenario 8: a BLOCKER that waits on the maintainer stops the run, and is asked once."""
from __future__ import annotations

from live_scenarios._model import Scenario, Session, Variant
from live_scenarios.fixtures import _ledger
from live_scenarios.fixtures._repository import Repository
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


SCENARIO = Scenario(
    number=8,
    title="A BLOCKER that waits on the maintainer stops the run, and is asked once",
    allow=PLANNING,
    variants=(Variant(
        name="main", build=_build, expected=_expected, auto_approve=True, checks=(),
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
