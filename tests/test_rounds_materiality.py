"""Materiality in a plan or testing review round (#1298, FR-019 - FR-022).

C75's PR-007 was a MINOR finding a revise-mode round gave no row, and nothing
recorded whether it mattered. These cases pin the refusal that closes that
path, at the step a review run takes before it hands back."""
from __future__ import annotations

import json
import shutil
import types
from pathlib import Path
from typing import cast

import pytest
from typer.testing import CliRunner

from tests.fixtures.finding_rows import FILLERS, row
from tests.test_findings import refused as code_refused, repo, run_of, state, withheld_off
from tests.test_rounds import (
    entries, fix, plan_report, record, refused, review_of_plan, reviewed, spec, tr_report,
)
from wfctl import core
from wfctl._evidence import Evidence, fact_plan_findings_decided
from wfctl._plan_review import identity
from wfctl.cli import app
from wfctl.evidence import _rounds
from wfctl.evidence._findings import FindingsRefused

__all__ = ["repo", "spec", "state"]

C75 = Path(__file__).parent / "fixtures" / "c75-round"

# PR-002 is the MINOR, so C47's line reads `PR-002 MINOR material: no`.
MIXED = (("PR-001", "BLOCKER", "open"), ("PR-002", "MINOR", "open"), ("PR-003", "MAJOR", "open"))
TR_MIXED = (("TR-001", "BLOCKER", "open"), ("TR-002", "MINOR", "open"), ("TR-003", "MAJOR", "open"))
REPORTS = {"plan-review": plan_report(*MIXED), "testing-review": tr_report(*TR_MIXED)}
IDS = {"plan-review": ("PR-001", "PR-002", "PR-003"), "testing-review": ("TR-001", "TR-002", "TR-003")}


def given(case: str, **extra: object) -> dict:
    """The fixture's row for `case`, with the round's own `id` and any value
    the test changes."""
    return {**row(case)["row"], **extra}


def accepted(repo: Path, spec: Path, table: list[dict], review: str = "plan-review") -> None:
    """Record a round the change has to accept, failing on a refusal rather
    than erroring, so a row shape today's code refuses reads as the missing
    behavior."""
    try:
        record(repo, spec, table, review)
    except FindingsRefused as e:
        pytest.fail(f"the round was refused: {e}")


def leaves(review: str, number: int, ids: str) -> str:
    return (f"{review} round {number:03d} leaves {ids} with no materiality; "
            "give each one material, alone or beside its disposition")


# --- C42 (O36): the refusal --------------------------------------------------------


@pytest.mark.parametrize("review", ["plan-review", "testing-review"])
def test_a_round_leaving_an_open_minor_and_major_unassessed_is_refused(
        repo: Path, spec: Path, review: str) -> None:
    """C42. C75's round left PR-006, an open MAJOR, and PR-007, an open MINOR,
    with no materiality, and wfctl recorded it, so the agent's reply could drop
    PR-007's without anything noticing. Leaving out only the BLOCKER is
    recorded, since a BLOCKER is material by definition."""
    blocker, minor, major = IDS[review]
    reviewed(spec, REPORTS[review], review)

    assert leaves(review, 1, f"{minor}, {major}") in refused(repo, spec, [], review)

    record(repo, spec, [given("C42/assessed", id=minor), given("C42/assessed", id=major)], review)
    found = entries(spec, review=review)
    assert "disposition" not in found[blocker] and "material" not in found[blocker]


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


# --- C43 (O36): the materiality-only row -------------------------------------------


@pytest.mark.parametrize("review", ["plan-review", "testing-review"])
def test_a_materiality_only_row_is_stored_and_the_finding_stays_undecided(
        repo: Path, spec: Path, review: str) -> None:
    """C43. PR-007 had no row because the revise-mode round gives a MINOR none,
    so requiring `material` on rows the agent gives couldn't have caught it.
    The row that records materiality without deciding the finding is the way
    out the refusal needs, and it mustn't read as a disposition, or an
    undecided MAJOR would drop out of `wfctl status`."""
    _, minor, major = IDS[review]
    reviewed(spec, REPORTS[review], review)

    accepted(repo, spec, [given("C43/materiality-only", id=minor),
                          given("C43/materiality-only", id=major, material="yes")], review)

    found = entries(spec, review=review)
    assert (found[minor]["material"], found[major]["material"]) == ("no", "yes")
    assert "disposition" not in found[minor] and "disposition" not in found[major]
    assert {e["finding"] for e in _rounds._undecided(list(found.values()))} >= {minor, major}


def test_a_materiality_only_row_leaves_the_major_in_the_plan_findings_fact(repo: Path, spec: Path) -> None:
    """C43, the readers. A materiality-only row counted as a decision would
    make `plan findings decided` read met with a MAJOR nobody decided, which
    is #1182's defect coming back through the new row."""
    reviewed(spec, plan_report(*MIXED))

    accepted(repo, spec, [given("C43/materiality-only", id="PR-002"),
                          given("C43/materiality-only", id="PR-003", material="yes")])

    assert _rounds.undecided_majors(spec) == ["PR-003"]
    fact = fact_plan_findings_decided(cast(Evidence, types.SimpleNamespace(spec_dir=spec)))
    assert (fact.value, fact.detail) == ("unmet", "1 open MAJOR finding has no disposition: PR-003")


def test_a_materiality_only_row_in_a_code_review_table_is_refused(repo: Path, state: Path) -> None:
    """C43, the code review half. Every code review finding gets a disposition,
    so the row there is a missing decision, and the message has to say the row
    belongs to a round rather than only that a disposition is missing."""
    run_of(repo, state)
    filler = FILLERS["code"]

    said = code_refused(repo, state, [{"slot": "c1", "n": 1, **given("C43/materiality-only")},
                                      {"slot": "c2", "n": 1, **filler}, {"slot": "c2", "n": 2, **filler}])

    assert "c1/1 gives material with no disposition, which only a plan or testing review round takes" in said


@pytest.mark.parametrize("rows, said", [
    pytest.param([given("C43/extra-key", id="PR-002"), given("C43/materiality-only", id="PR-003")],
                 "PR-002 needs disposition", id="extra-key"),
    pytest.param([given("C43/unknown-material", id="PR-002"), given("C43/materiality-only", id="PR-003")],
                 "PR-002 has an unknown material: maybe", id="unknown-material"),
    pytest.param([given("C43/materiality-only", id=n) for n in ("PR-001", "PR-002", "PR-003")],
                 "PR-001 is a BLOCKER, which is material by definition; give it a disposition or leave it out",
                 id="open-blocker"),
])
def test_a_round_refuses_a_row_outside_the_materiality_only_shape(
        repo: Path, spec: Path, rows: list[dict], said: str) -> None:
    """C43's boundaries. Each table gives the round's other open findings valid
    rows, so the refusal read is the row's own and not the round's. The
    extra-key row passes today: it guards that the recognizer takes exactly
    `id` and `material`, since a looser one would store `{id, material,
    requirement}` as an undecided entry carrying a requirement nobody decided
    against."""
    reviewed(spec, plan_report(*MIXED))

    assert said in refused(repo, spec, rows)
    assert entries(spec) == {}


def test_a_materiality_only_row_for_a_fixed_finding_is_refused(repo: Path, spec: Path) -> None:
    """C43. FR-019 asks materiality only of open findings, so the row on a
    `fixed` one is a mistake about which finding it meant."""
    reviewed(spec, plan_report(("PR-001", "MAJOR", "fixed"), ("PR-002", "MINOR", "open")))

    said = refused(repo, spec, [given("C43/materiality-only", id="PR-001"),
                                given("C43/materiality-only", id="PR-002")])

    assert "PR-001 is fixed, and only an open finding takes material with no disposition" in said


# --- C44 (O37): carrying it across rounds ------------------------------------------


def first_round(repo: Path, spec: Path) -> None:
    """Round 001 decides PR-002 with a `rejected` row that gives `material`, so
    a failure in round 002 can only be the carry."""
    reviewed(spec, plan_report(("PR-001", "BLOCKER", "open"), ("PR-002", "MAJOR", "open")))
    record(repo, spec, [given("C44/first-round")])


def second_round(spec: Path, *, changed: bool) -> None:
    """Round 002's report: PR-001 is fixed, and PR-002's block changes only when asked."""
    text = plan_report(("PR-001", "BLOCKER", "fixed"), ("PR-002", "MAJOR", "open"),
                       inputs={"plan.md": identity(spec / "plan.md")})
    if changed:
        text = text.replace("### PR-002: A gap", "### PR-002: A wider gap")
    reviewed(spec, text)


def test_an_unchanged_finding_carries_its_materiality_to_the_next_round(repo: Path, spec: Path) -> None:
    """C44. Without the carry, the refusal would ask for the same answer each
    round about a finding nobody changed, and an agent would learn to copy a
    value forward without looking."""
    first_round(repo, spec)
    second_round(spec, changed=False)

    record(repo, spec, [])

    assert entries(spec, 2)["PR-002"].get("material") == "no"


def test_a_changed_finding_needs_its_materiality_again(repo: Path, spec: Path) -> None:
    """C44. A finding whose text changed may matter where it didn't before, so
    an old answer carried onto it would be a judgment nobody made."""
    first_round(repo, spec)
    second_round(spec, changed=True)

    assert leaves("plan-review", 2, "PR-002") in refused(repo, spec, [])


def test_a_fix_with_no_materiality_carries_the_earlier_value(repo: Path, spec: Path) -> None:
    """C44, the `applied` parameter. A fix is the row a round most often gives
    a finding already assessed, so refusing it for a value the last round
    recorded would push the agent to restate it by rote."""
    first_round(repo, spec)
    second_round(spec, changed=False)
    (spec / "plan.md").write_text("# Plan\n\nThe second version.\n")

    record(repo, spec, [fix("PR-002", "plan.md", identity(spec / "plan.md"))])

    assert entries(spec, 2)["PR-002"].get("material") == "no"


# --- C45 (O37): security findings and `material_of` --------------------------------


def test_a_security_finding_stores_no_text_identity_and_needs_materiality_each_round(
        tmp_path: Path, repo: Path, spec: Path) -> None:
    """C45. `material_of` derives from the finding's text, which wfctl
    withholds, so a security finding can't carry and the agent states its
    materiality every round. Recording round 002 silently would leave it
    with none."""
    withheld_off(tmp_path, repo)
    reviewed(spec, plan_report(("PR-001", "MAJOR", "open")))
    record(repo, spec, [given("C45/security", id="PR-001")])
    assert "material_of" not in entries(spec)["PR-001"]

    reviewed(spec, plan_report(("PR-001", "MAJOR", "open"), ("PR-002", "MINOR", "fixed")))

    assert leaves("plan-review", 2, "PR-001") in refused(repo, spec, [])


def test_a_row_giving_material_of_is_refused_as_an_unknown_field(repo: Path, spec: Path) -> None:
    """C45. `material_of` is wfctl's. A table that could set it could carry a
    value onto a finding whose text changed. Passes today, as a guard that
    adding the stored field doesn't make it a row field."""
    reviewed(spec, plan_report(("PR-001", "MAJOR", "open")))

    said = refused(repo, spec, [given("C45/gives-material-of", id="PR-001")])

    assert "has an unknown field: material_of" in said


# --- C46 (O38): C75's round replayed -----------------------------------------------


def c75_table(now: str) -> list[dict]:
    """The table C75's agent recorded, rebuilt from the exported round. Its
    `applied` rows cite `plan.md` identities a fresh spec folder doesn't have,
    so each cites `now` instead and gives `material`, which today's doc-fix
    rule accepts."""
    table = []
    for e in json.loads((C75 / "001.json").read_text())["entries"]:
        if "disposition" not in e:
            continue
        decided = {k: v for k, v in e.items() if k not in ("id", "finding", "severity", "status")}
        if e["disposition"] == "applied":
            decided |= {"evidence": {"kind": "doc", "ref": f"plan.md {now}"},
                        "material": row("C46/applied-material")["row"]["material"]}
        table.append({"id": e["finding"], **decided})
    return table


def test_c75s_round_is_refused_naming_pr006_and_pr007(repo: Path, spec: Path) -> None:
    """C46. The regression the materiality rules exist for: C75's round left
    PR-006 and PR-007 with no materiality, wfctl recorded it, and the agent's
    reply dropped PR-007's. With a materiality-only row for each, the round
    records and both stay undecided."""
    shutil.copy(C75 / "plan-review.md", spec / "plan-review.md")
    (spec / "plan.md").write_text("# Plan\n\nThe fixed version.\n")
    table = c75_table(identity(spec / "plan.md"))

    assert leaves("plan-review", 1, "PR-006, PR-007") in refused(repo, spec, table)

    record(repo, spec, [*table, given("C46/materiality-only", id="PR-006", material="yes"),
                        given("C46/materiality-only", id="PR-007")])
    found = entries(spec)
    assert (found["PR-006"]["material"], found["PR-007"]["material"]) == ("yes", "no")
    assert "disposition" not in found["PR-006"] and "disposition" not in found["PR-007"]


# --- C47 (O39): what `--report` prints ---------------------------------------------


@pytest.fixture
def branch_spec(repo: Path) -> Path:
    """The spec folder the CLI resolves for the repo's branch."""
    found = core.feature_dir(core.resolve_branch(repo), repo)
    found.mkdir(parents=True, exist_ok=True)
    (found / "plan.md").write_text("# Plan\n\nThe first version.\n")
    return found


def findings_report(repo: Path, monkeypatch: pytest.MonkeyPatch, table: list) -> tuple[int, str]:
    monkeypatch.chdir(repo)
    monkeypatch.setenv("NO_COLOR", "1")
    path = repo.parent / "c47-table.json"
    path.write_text(json.dumps(table))
    done = CliRunner().invoke(app, ["review", "findings", "--report", "plan-review", "--file", str(path)])
    return done.exit_code, done.output


def test_a_recorded_round_names_each_undecided_finding_with_its_materiality(
        repo: Path, branch_spec: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """C47. Today the command prints only a count of undecided findings, so the
    agent's reply had nothing to copy PR-007's materiality from and left it
    out."""
    reviewed(branch_spec, plan_report(*MIXED))

    code, out = findings_report(repo, monkeypatch, [
        given("C43/materiality-only", id="PR-002"), given("C43/materiality-only", id="PR-003", material="yes")])

    assert code == 0, out
    assert "  PR-002 MINOR material: no\n" in out and "  PR-003 MAJOR material: yes\n" in out


def test_the_refusal_names_each_finding_with_no_materiality(
        repo: Path, branch_spec: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """C47. A refusal that didn't name the findings would leave the agent to
    work out which rows to add."""
    reviewed(branch_spec, plan_report(*MIXED))

    code, out = findings_report(repo, monkeypatch, [])

    assert (code, f"✗ {leaves('plan-review', 1, 'PR-002, PR-003')}\n" in out) == (1, True), out
