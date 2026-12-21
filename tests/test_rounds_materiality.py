"""Materiality in a plan or testing review round (#1298, FR-019 - FR-022).

C75's PR-007 was a MINOR finding a revise-mode round gave no row, and nothing
recorded whether it mattered. These cases pin the refusal that closes that
path, at the step a review run takes before it hands back."""
from __future__ import annotations

from pathlib import Path

from tests.test_rounds import entries, fix, record, refused, review_of_plan, spec
from tests.test_findings import repo
from wfctl._plan_review import identity

__all__ = ["repo", "spec"]


def test_a_fix_with_no_materiality_is_refused_in_a_first_round(repo: Path, spec: Path) -> None:
    """C42, the `applied` parameter (TR-026). A check that looks only at the
    findings a table leaves out passes every other C42 parameter and lets a
    fixed MINOR through with no materiality, which AC5 forbids. A first round
    has nothing to carry, so the row is the only place the value can come
    from. The fix cites the plan's new identity, so today's doc-fix rule
    accepts it and only the new check can refuse it."""
    review_of_plan(spec, ("PR-003", "MINOR", "open"))
    (spec / "plan.md").write_text("# Plan\n\nThe second version.\n")
    now = identity(spec / "plan.md")

    said = refused(repo, spec, [fix("PR-003", "plan.md", now)])
    assert "plan-review round 001 leaves PR-003 with no materiality" in said

    record(repo, spec, [fix("PR-003", "plan.md", now, material="no")])
    assert entries(spec)["PR-003"]["material"] == "no"
