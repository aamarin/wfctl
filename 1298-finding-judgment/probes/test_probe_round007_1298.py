"""Probes for round 007's waiver findings (PR-048, PR-057, PR-049, PR-050,
PR-056), run against today's code before the maintainer's plan sign-off.

The `closes` half asserts the planned reading. A placeholder parameter is
expected to fail today, and every other parameter is a guard that passes
today and has to keep passing. The `_unrun` half pins today's order, which
the plan keeps, so every one of its tests is a guard.

`checks()` doesn't exist yet, so its readings are C40 and C53's to test.

Copy this file into tests/ before running, since the guard won't run code
from the spec folder. Nothing here ships."""
from __future__ import annotations

import pytest

from wfctl.evidence._plan_tables import closes
from wfctl.evidence._walkthrough import _unrun

# Every placeholder the plan contract, the spec, and the contracts spell, and
# two the review found by running `closes`.
PLACEHOLDERS = [
    "accepted risk (<who>, issue #1298)",
    "accepted risk (<name>, issue #1298)",
    "accepted risk (maintainer, <link>)",
    "withdrawn (<reason>)",
    "accepted risk (<person>, issue #1298)",
    "accepted risk (maintainer, <where>)",
]

GUARDS_CLOSED = [
    "accepted risk (maintainer, issue #1298)",
    "withdrawn (scope moved)",
    "withdrawn (merged into O2, which keeps a < b and c > d)",
    "accepted risk (maintainer, <https://github.com/aamarin/wfctl/issues/1298#issuecomment-1>)",
    "accepted risk (maintainer, https://github.com/aamarin/wfctl/issues/1298)",
    # Form only: wfctl reads it closed, and the testing review's BLOCKER on an
    # accepted risk with no named person is the authority check (PR-056).
    "accepted risk (the agent, auto-approve)",
]

GUARDS_OPEN = [
    "accepted risk (pending, issue #1298)",
    "accepted risk (maintainer)",
    "withdrawn ()",
    "",
]


@pytest.mark.parametrize("cell", PLACEHOLDERS)
def test_a_placeholder_disposition_does_not_close(cell):
    assert closes(cell) is False


@pytest.mark.parametrize("cell", GUARDS_CLOSED)
def test_a_complete_disposition_still_closes(cell):
    assert closes(cell) is True


@pytest.mark.parametrize("cell", GUARDS_OPEN)
def test_an_incomplete_disposition_still_does_not_close(cell):
    assert closes(cell) is False


def plan(evidence: str, *dispositions: str) -> str:
    names = [f"O{n}" for n in range(2, 2 + len(dispositions))]
    rows = "".join(f"| {o} | AC1 | x | walkthrough | {d} | C4 |\n" for o, d in zip(names, dispositions))
    return (
        "# Test plan\n\n## Obligations\n\n"
        "| ID | Source | Expected outcome | Level | Disposition | Cases |\n"
        "| --- | --- | --- | --- | --- | --- |\n" + rows + "\n"
        "## Cases\n\n| ID | Test | Shows | Fails before |\n| --- | --- | --- | --- |\n"
        f"| C4 | walkthrough: x | {', '.join(names)} | |\n\n"
        "## Implementation\n\n### Case evidence\n\n"
        "| Case | Test | Evidence |\n| --- | --- | --- |\n"
        f"| C4 | walkthrough | {evidence} |\n"
    )


ACCEPTED = "accepted risk (maintainer, issue #1298)"


@pytest.mark.parametrize("evidence", [
    "not run: no device. Decides: maintainer",
    "not run: no device. escalated as E1",
    "ran at abc1234",
])
def test_unrun_drops_a_case_whose_obligations_all_close(evidence):
    """PR-057 and PR-050: the closing disposition answers the Decides line,
    and a run doesn't make an accepted risk outstanding. checks() reads the
    same cases `waived`."""
    assert _unrun(plan(evidence, ACCEPTED)) == []


def test_unrun_drops_a_mixed_case_and_checks_keeps_both_reasons():
    """PR-049: `_unrun` drops it, so the reason's two parts are checks()'s to
    write, which C53 asserts."""
    assert _unrun(plan("not run", ACCEPTED, "withdrawn (scope moved)")) == []


@pytest.mark.parametrize("evidence, kind", [
    ("not run: no device. Decides: maintainer", "person"),
    ("not run", "fix"),
])
def test_unrun_lists_a_case_with_an_open_obligation(evidence, kind):
    found = _unrun(plan(evidence, ACCEPTED, "planned"))
    assert [(p.kind, p.subject) for p in found] == [(kind, "C4 walkthrough not run")]


def test_unrun_lists_a_placeholder_case_once_closes_refuses_it():
    """PR-048's effect on the pre-open walkthrough check. Fails today."""
    found = _unrun(plan("not run: no device. Decides: maintainer", "accepted risk (<who>, issue #1298)"))
    assert [(p.kind, p.subject) for p in found] == [("person", "C4 walkthrough not run")]
