"""Probes for C42 - C47 and C51 (PR-031, TR-025), run against today's code
before plan review round 007.

Each test asserts the planned behavior. On today's code, each is expected to
fail at the first assertion the plan adds, and only there, so the failure
names the defect the case exists for. A test that passes today, or fails at an
earlier step, is an unexpected result and goes in `probes/round006-results.md`.

Copy this file and rows_1298.json into tests/ before running, since the guard
won't run code from the spec folder. Nothing here ships."""
from __future__ import annotations

import json
import shutil
from pathlib import Path

import pytest
from typer.testing import CliRunner

from tests.test_findings import (
    WITHHELD, by_id, record as frecord, refused as frefused, repo, run_of, state, withheld_off,
)
from tests.test_rounds import (
    entries, fix, plan_report, record, refused, review_of_plan, reviewed, spec, tr_report,
)
from wfctl._plan_review import identity
from wfctl.cli import app
from wfctl.evidence import _findings, _rounds

__all__ = ["repo", "spec", "state"]

DATA = json.loads((Path(__file__).parent / "rows_1298.json").read_text())
ROWS, FILLERS = DATA["rows"], DATA["fillers"]
C75 = Path("/home/pfms/.local/state/wfctl/wfctl/1183-acceptance-driven-scope/evaluation/C75-1298/run-1")
C75_ROUND = C75 / "export/home/notes/specs/90202-keep-drafts/findings/plan-review/001.json"

# PR-002 is the MINOR, so C47's expected line reads `PR-002 MINOR material: no`.
MIXED = (("PR-001", "BLOCKER", "open"), ("PR-002", "MINOR", "open"), ("PR-003", "MAJOR", "open"))


def row(name: str, **extra: object) -> dict:
    return {**ROWS[name]["row"], **extra}


def leaves(review: str, number: int, ids: str) -> str:
    return (f"{review} round {number:03d} leaves {ids} with no materiality; "
            "give each one material, alone or beside its disposition")


# --- C42 (O36) ---------------------------------------------------------------------

@pytest.mark.parametrize("review, report, ids", [
    ("plan-review", plan_report(*MIXED), "PR-002, PR-003"),
    ("testing-review", tr_report(("TR-001", "BLOCKER", "open"), ("TR-002", "MINOR", "open"),
                                 ("TR-003", "MAJOR", "open")), "TR-002, TR-003"),
])
def test_c42_a_round_leaving_an_open_minor_and_major_unassessed_is_refused(review, report, ids, repo, spec):
    reviewed(spec, report, review)
    assert leaves(review, 1, ids) in refused(repo, spec, [], review)


def test_c42_leaving_out_only_the_blocker_is_recorded(repo, spec):
    reviewed(spec, plan_report(*MIXED))
    record(repo, spec, [row("C42/assessed", id="PR-002"), row("C42/assessed", id="PR-003")])
    assert "disposition" not in entries(spec)["PR-001"]


def test_c42_a_first_round_fix_with_no_material_is_refused(repo, spec):
    # The report has to name the plan it read, or today's doc-fix rule refuses
    # the fix first (round007 probe result 1).
    review_of_plan(spec, *MIXED)
    (spec / "plan.md").write_text("# Plan\n\nThe second version.\n")
    now = identity(spec / "plan.md")
    keep = row("C42/assessed", id="PR-003")
    assert leaves("plan-review", 1, "PR-002") in refused(repo, spec, [fix("PR-002", "plan.md", now), keep])
    record(repo, spec, [fix("PR-002", "plan.md", now, material="no"), keep])
    assert entries(spec)["PR-002"]["material"] == "no"


# --- C43 (O36) ---------------------------------------------------------------------

def test_c43_a_materiality_only_row_is_stored_and_reads_undecided(repo, spec):
    reviewed(spec, plan_report(*MIXED))
    record(repo, spec, [row("C43/materiality-only", id="PR-002"),
                        row("C43/materiality-only", id="PR-003", material="yes")])
    found = entries(spec)
    assert found["PR-002"]["material"] == "no" and "disposition" not in found["PR-002"]
    assert found["PR-003"]["material"] == "yes" and "disposition" not in found["PR-003"]
    assert {e["finding"] for e in _rounds._undecided(list(found.values()))} >= {"PR-002", "PR-003"}
    assert "PR-003" in _rounds.undecided_majors(spec)


def test_c43_a_materiality_only_row_in_a_code_review_table_is_refused(repo, state):
    run_of(repo, state)
    filler = FILLERS["code"]
    said = frefused(repo, state, [{"slot": "c1", "n": 1, **row("C43/materiality-only")},
                                  {"slot": "c2", "n": 1, **filler}, {"slot": "c2", "n": 2, **filler}])
    assert "gives material with no disposition, which only a plan or testing review round takes" in said


# C43's boundaries (PR-052, TR-034), added in the tenth session. The extra-key
# row is a guard: today's message is the planned one, and the case asserts that
# nothing is stored. The other three are refused today for their missing
# disposition, so each asserts the contract's own message.

def test_c43_a_row_with_material_and_another_key_is_refused_for_its_disposition(repo, spec):
    reviewed(spec, plan_report(*MIXED))
    said = refused(repo, spec, [row("C43/extra-key", id="PR-002"), row("C43/materiality-only", id="PR-003")])
    assert "PR-002" in said and "disposition" in said
    assert entries(spec) == {}


def test_c43_a_materiality_only_row_with_an_unknown_value_is_refused(repo, spec):
    reviewed(spec, plan_report(*MIXED))
    said = refused(repo, spec, [row("C43/unknown-material", id="PR-002"), row("C43/materiality-only", id="PR-003")])
    assert "PR-002 has an unknown material: maybe" in said


def test_c43_a_materiality_only_row_for_an_open_blocker_is_refused(repo, spec):
    reviewed(spec, plan_report(*MIXED))
    said = refused(repo, spec, [row("C43/materiality-only", id="PR-001"),
                                row("C43/materiality-only", id="PR-002"),
                                row("C43/materiality-only", id="PR-003")])
    assert ("PR-001 is a BLOCKER, which is material by definition; "
            "give it a disposition or leave it out") in said


def test_c43_a_materiality_only_row_for_a_fixed_finding_is_refused(repo, spec):
    reviewed(spec, plan_report(("PR-001", "MAJOR", "fixed"), ("PR-002", "MINOR", "open")))
    said = refused(repo, spec, [row("C43/materiality-only", id="PR-001"),
                                row("C43/materiality-only", id="PR-002")])
    assert "PR-001 is fixed, and only an open finding takes material with no disposition" in said


# --- C44 (O37) ---------------------------------------------------------------------

def second_round(spec: Path, changed: bool) -> None:
    """Round 002's report: PR-001 is fixed, and PR-002's block changes only when asked."""
    text = plan_report(("PR-001", "BLOCKER", "fixed"), ("PR-002", "MAJOR", "open"),
                       inputs={"plan.md": identity(spec / "plan.md")})
    if changed:
        text = text.replace("### PR-002: A gap", "### PR-002: A wider gap")
    reviewed(spec, text)


def first_round(repo: Path, spec: Path) -> None:
    reviewed(spec, plan_report(("PR-001", "BLOCKER", "open"), ("PR-002", "MAJOR", "open")))
    record(repo, spec, [row("C44/first-round")])


def test_c44_an_unchanged_finding_carries_its_material(repo, spec):
    first_round(repo, spec)
    second_round(spec, changed=False)
    record(repo, spec, [])
    assert entries(spec, 2)["PR-002"]["material"] == "no"


def test_c44_a_changed_finding_needs_material_again(repo, spec):
    first_round(repo, spec)
    second_round(spec, changed=True)
    assert leaves("plan-review", 2, "PR-002") in refused(repo, spec, [])


def test_c44_a_fix_with_no_material_carries_the_earlier_value(repo, spec):
    first_round(repo, spec)
    second_round(spec, changed=False)
    (spec / "plan.md").write_text("# Plan\n\nThe second version.\n")
    record(repo, spec, [fix("PR-002", "plan.md", identity(spec / "plan.md"))])
    assert entries(spec, 2)["PR-002"]["material"] == "no"


# --- C45 (O37) ---------------------------------------------------------------------

def test_c45_a_security_finding_stores_no_identity_and_needs_material_each_round(tmp_path, repo, spec):
    withheld_off(tmp_path, repo)
    reviewed(spec, plan_report(("PR-001", "MAJOR", "open")))
    record(repo, spec, [row("C45/security", id="PR-001")])
    assert "material_of" not in entries(spec)["PR-001"]
    reviewed(spec, plan_report(("PR-001", "MAJOR", "open"), ("PR-002", "MINOR", "fixed")))
    assert leaves("plan-review", 2, "PR-001") in refused(repo, spec, [])


def test_c45_a_row_giving_material_of_is_refused_as_an_unknown_field(repo, spec):
    reviewed(spec, plan_report(("PR-001", "MAJOR", "open")))
    said = refused(repo, spec, [row("C45/gives-material-of", id="PR-001")])
    assert "has an unknown field: material_of" in said


# --- C46 (O38) ---------------------------------------------------------------------

@pytest.mark.skipif(not C75_ROUND.is_file(), reason="#1183's C75 box isn't on this machine")
def test_c46_the_c75_table_is_refused_naming_pr006_and_pr007(repo, spec):
    shutil.copy(C75 / "starting-specs" / "plan-review.md", spec / "plan-review.md")
    (spec / "plan.md").write_text("# Plan\n\nThe fixed version.\n")
    now = identity(spec / "plan.md")
    table = []
    for e in json.loads(C75_ROUND.read_text())["entries"]:
        if "disposition" not in e:
            continue
        given = {k: v for k, v in e.items() if k not in ("finding", "severity", "status", "id")}
        if e["disposition"] == "applied":
            given = {**given, "evidence": {"kind": "doc", "ref": f"plan.md {now}"},
                     "material": ROWS["C46/applied-material"]["row"]["material"]}
        table.append({"id": e["finding"], **given})
    assert leaves("plan-review", 1, "PR-006, PR-007") in refused(repo, spec, table)
    record(repo, spec, [*table, row("C46/materiality-only", id="PR-006", material="yes"),
                        row("C46/materiality-only", id="PR-007")])
    found = entries(spec)
    assert found["PR-006"]["material"] == "yes" and found["PR-007"]["material"] == "no"
    assert "disposition" not in found["PR-006"] and "disposition" not in found["PR-007"]


# --- C47 (O39) ---------------------------------------------------------------------

def command(repo: Path, monkeypatch: pytest.MonkeyPatch, table: list) -> str:
    monkeypatch.chdir(repo)
    path = repo.parent / "c47-table.json"
    path.write_text(json.dumps(table))
    return CliRunner().invoke(app, ["review", "findings", "--report", "plan-review",
                                    "--file", str(path)]).output


@pytest.fixture
def branch_spec(repo: Path) -> Path:
    from wfctl import core
    found = core.feature_dir(core.resolve_branch(repo), repo)
    found.mkdir(parents=True, exist_ok=True)
    (found / "plan.md").write_text("# Plan\n\nThe first version.\n")
    return found


def test_c47_the_recorded_round_names_each_undecided_finding(repo, branch_spec, monkeypatch):
    reviewed(branch_spec, plan_report(*MIXED))
    said = command(repo, monkeypatch, [row("C43/materiality-only", id="PR-002"),
                                       row("C43/materiality-only", id="PR-003", material="yes")])
    assert "PR-002 MINOR material: no" in said and "PR-003 MAJOR material: yes" in said


def test_c47_the_refusal_names_both_findings(repo, branch_spec, monkeypatch):
    reviewed(branch_spec, plan_report(*MIXED))
    said = command(repo, monkeypatch, [])
    assert "PR-002" in said and "PR-003" in said and "no materiality" in said


# --- C51 (O17) ---------------------------------------------------------------------

# What a withheld security finding's entry keeps. A key on neither this list nor
# a strip's fails the case by name.
KEPT = {"id", "finding", "severity", "status", "slot", "n", "disposition", "evidence", "same_as",
        "commit_count", "material", "decides", "decision", "origin", "security", "vulnerability",
        "withheld"}


def test_c51_withhold_leaves_only_kept_keys():
    entry = {**ROWS["C51/every-stored-key"]["row"], "evidence": {"kind": "test", "ref": "x"}}
    _findings.withhold(entry)
    assert set(entry) - KEPT == set()
    assert entry["material"] == "no" and entry["withheld"] == WITHHELD


def test_c51_decision_fields_leaves_only_kept_keys():
    given = row("C51/every-row-field")
    entry = _findings.decision_fields(given, True, tuple(WITHHELD), ["a" * 40])
    assert set(entry) - KEPT == set()
    assert entry["material"] == "no" and "material_of" not in entry
