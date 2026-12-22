"""Probes for #1298's test plan, run against today's wfctl.

Each probe names the planned case it executes and says which part is EXISTING
behavior (must hold today and after the change) and which is PROPOSED (must
fail today for the expected reason). The rows come from rows_1298.json, which
test_rows_1298.py runs row by row. Copy all three files into tests/ to run
them. Nothing here ships."""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from tests.test_findings import (
    CODE as CODE_GROUP, SECURITY, AUDIT, AUDIT_GROUP, HIGH, WITHHELD,
    entry, run_of, record as frecord, refused as frefused, stored as fstored, by_id,
    sha_of, trunk_setting, withheld_off, repo, state,
)
from tests.test_rounds import (
    plan_report, tr_report, reviewed, record as rrecord, refused as rrefused,
    entries as rentries, decided, spec,
)
from tests.test_review import commit, git
from tests.conftest import folders_of
from wfctl import _review
from wfctl.evidence import _findings, _rounds
from wfctl.evidence._measure import _sources

__all__ = ["repo", "state", "spec"]

J = {"material": "no", "requirement": "AC4", "decides": "agent"}
ISSUE = {"kind": "issue", "ref": "#12"}
NONE = {"kind": "none"}
THREE = (("PR-001", "BLOCKER", "open"), ("PR-002", "MAJOR", "open"), ("PR-003", "MINOR", "open"))
TESTING = "testing-review"

# C37's accepted row, from the same data file the row probe and the tests load,
# without the judgment fields today's code doesn't know.
_C37 = {k: v for k, v in json.loads((Path(__file__).parent / "rows_1298.json").read_text())
        ["rows"]["C37/accepted"]["row"].items()
        if k not in ("material", "requirement", "decides")}


def c37row(slot: str, n: int, **extra: object) -> dict:
    return {"slot": slot, "n": n, **_C37, **extra}


def c37decided(name: str, **extra: object) -> dict:
    return {"id": name, **_C37, **extra}


def plan_round(spec: Path, findings=THREE) -> None:
    reviewed(spec, plan_report(*findings))


def code_table(first: dict) -> list[dict]:
    return [first, entry("c2", 1), entry("c2", 2)]


def unknown(text: str, field: str) -> bool:
    return f"has an unknown field: {field}" in text


# --- C16: the existing rule each consequential row must already pass ------------

CONSEQUENTIAL = {
    "deferred": ("deferred", ISSUE),
    "rejected": ("rejected", {"kind": "code", "ref": "wfctl/cli.py:1"}),
    "unverified": ("unverified", NONE),
}


@pytest.mark.parametrize("name", CONSEQUENTIAL)
def test_c16_code_existing_stripped_row_is_accepted(name, repo, state):
    """EXISTING: without the new fields today's rules accept the row, so the
    planned refusal can only come from judgment_problems."""
    disposition, ev = CONSEQUENTIAL[name]
    run_of(repo, state)
    frecord(repo, state, code_table(entry("c1", 1, disposition, ev["kind"], ev.get("ref"))))


@pytest.mark.parametrize("name", CONSEQUENTIAL)
def test_c16_code_proposed_fields_refused_as_unknown_today(name, repo, state):
    """PROPOSED: today the new fields are unknown fields."""
    disposition, ev = CONSEQUENTIAL[name]
    run_of(repo, state)
    text = frefused(repo, state, code_table({**entry("c1", 1, disposition, ev["kind"], ev.get("ref")), **J}))
    assert unknown(text, "material")


def test_c16_code_escalated_is_refused_by_an_existing_rule(repo, state):
    """FINDING: C16's escalated row in a code review table is refused today for a
    reason that has nothing to do with the judgment fields."""
    run_of(repo, state)
    text = frefused(repo, state, code_table(entry("c1", 1, "escalated", "none", None)))
    assert "escalated is only for a testing review finding" in text


@pytest.mark.parametrize("name", CONSEQUENTIAL)
def test_c16_round_existing_stripped_row_is_accepted(name, repo, spec):
    disposition, ev = CONSEQUENTIAL[name]
    plan_round(spec)
    rrecord(repo, spec, [decided("PR-001", disposition, ev)])


def test_c16_round_escalated_is_refused_by_an_existing_rule(repo, spec):
    """FINDING: the same in a plan review round."""
    plan_round(spec)
    text = rrefused(repo, spec, [decided("PR-001", "escalated", NONE)])
    assert "escalated is only for a testing review finding" in text


def test_c16_round_minor_row_and_left_out_major(repo, spec):
    """EXISTING: a MINOR row is checked like any row, and a MAJOR the table leaves
    out is recorded undecided."""
    plan_round(spec)
    rrecord(repo, spec, [decided("PR-003", "rejected")])
    found = rentries(spec)
    assert "disposition" not in found["PR-002"] and found["PR-003"]["disposition"] == "rejected"
    assert not set(J) & set(found["PR-002"])


@pytest.mark.parametrize("disposition", ["applied", "accepted"])
def test_c16_fixed_row_without_fields_is_accepted(disposition, repo, state):
    run_of(repo, state)
    frecord(repo, state, code_table(entry("c1", 1, disposition, "test", "t.py::t", commits=[sha_of(repo)])))


# --- C17, C26: the maintainer row ---------------------------------------------------

def test_c17_c26_code_maintainer_row_as_unverified_is_accepted(repo, state):
    """EXISTING: an unverified maintainer row passes today's rules on a code review."""
    run_of(repo, state)
    frecord(repo, state, code_table(entry("c1", 1, "unverified", "none", None)))


def test_c26_round_maintainer_row_as_unverified_is_accepted(repo, spec):
    plan_round(spec)
    rrecord(repo, spec, [decided("PR-001", "unverified", NONE)])


def test_c26_c30_testing_round_escalated_is_accepted(repo, spec):
    """EXISTING: the escalated maintainer row belongs on a testing round."""
    reviewed(spec, tr_report(("TR-001", "MAJOR", "open")), TESTING)
    assert "evidence kind none is only for unverified" in rrefused(
        repo, spec, [decided("TR-001", "escalated", NONE)], TESTING)
    rrecord(repo, spec, [decided("TR-001", "escalated", ISSUE)], TESTING)
    assert rentries(spec, 1, TESTING)["TR-001"]["disposition"] == "escalated"


def test_c30_testing_round_deferred_is_accepted_and_fields_refused_today(repo, spec):
    reviewed(spec, tr_report(("TR-001", "MAJOR", "open")), TESTING)
    assert unknown(rrefused(repo, spec, [decided("TR-001", "deferred", ISSUE, **J)], TESTING), "material")
    rrecord(repo, spec, [decided("TR-001", "deferred", ISSUE)], TESTING)


def test_contract_maintainer_example_is_refused_today(repo, state):
    """FINDING: contracts/finding-table.md's maintainer row is escalated with kind
    none on a code review, which today's rules refuse."""
    run_of(repo, state)
    assert "escalated is only" in frefused(repo, state, code_table(entry("c1", 1, "escalated", "none", None)))


# --- C18: origin_commit loads the branch's commits --------------------------------

def test_c18_branch_commits_load_with_unreadable_trunk(tmp_path, repo, state):
    """EXISTING precondition for C18 and C19 W10: a row with commits still records
    when origin/HEAD is gone, so loading the commit list for origin_commit can't
    by itself refuse the W10 row."""
    run_of(repo, state)
    git(repo, "symbolic-ref", "--delete", "refs/remotes/origin/HEAD")
    frecord(repo, state, code_table(entry("c1", 1, "applied", "test", "t.py::t", commits=[sha_of(repo)[:7]])))


def test_c18_round_branch_commits_load_with_unreadable_trunk(repo, spec):
    plan_round(spec)
    git(repo, "symbolic-ref", "--delete", "refs/remotes/origin/HEAD")
    rrecord(repo, spec, [decided("PR-001", "applied", {"kind": "test", "ref": "t"}, commits=[sha_of(repo)])])


def test_c18_deferred_with_no_commits_is_accepted_and_origin_refused_today(repo, state):
    run_of(repo, state)
    row = entry("c1", 1, "deferred", "issue", "#12")
    frecord(repo, state, code_table(row))
    assert unknown(frefused(repo, state, code_table({**row, "origin": "correction",
                                                     "origin_commit": sha_of(repo)[:7]})), "origin")


# --- C19, C32: the security row under each setting ---------------------------------

SETTINGS = ["off", "branch-only", "unreadable"]


def setting(name: str, tmp_path: Path, repo: Path) -> None:
    if name in ("off", "branch-only"):
        withheld_off(tmp_path, repo)
    if name == "branch-only":
        commit(repo, "wfctl.json", json.dumps({"file_security_findings": True}))
    if name == "unreadable":
        trunk_setting(tmp_path, repo, {"file_security_findings": True})
        git(repo, "symbolic-ref", "--delete", "refs/remotes/origin/HEAD")


@pytest.mark.parametrize("name", SETTINGS)
@pytest.mark.parametrize("kind", ["held", "issue"])
def test_c19_c32_code_security_unverified_row_withholds(name, kind, tmp_path, repo, state):
    """EXISTING: under each setting the unverified security row is accepted and
    withheld, so C19 and C32's accepted halves can pass with the new fields."""
    setting(name, tmp_path, repo)
    run = run_of(repo, state, SECURITY, reports=HIGH)
    frecord(repo, state, [entry("s1", 1, "unverified", kind, None)], "security")
    assert fstored(run)["entries"][0]["withheld"] == WITHHELD


@pytest.mark.parametrize("name", SETTINGS)
def test_c19_round_security_unverified_row_withholds(name, tmp_path, repo, spec):
    setting(name, tmp_path, repo)
    plan_round(spec)
    rrecord(repo, spec, [decided("PR-001", "unverified", {"kind": "held"}, security=True)])
    assert rentries(spec)["PR-001"]["withheld"] == WITHHELD


def test_c32_deferred_security_row_is_refused_today(tmp_path, repo, state):
    """FINDING (TR-019): confirmed."""
    withheld_off(tmp_path, repo)
    run_of(repo, state, SECURITY, reports=HIGH)
    assert "can't be deferred" in frefused(repo, state, [entry("s1", 1, "deferred", "issue", None)], "security")


def test_c19_opted_in_security_row_is_accepted(tmp_path, repo, state):
    trunk_setting(tmp_path, repo, {"file_security_findings": True})
    run = run_of(repo, state, SECURITY, reports=HIGH)
    frecord(repo, state, [entry("s1", 1, "unverified", "issue", "#3")], "security")
    assert "withheld" not in fstored(run)["entries"][0]


# --- every path that makes a finding security on the write path -------------------

def test_sec_code_vulnerability(tmp_path, repo, state):
    withheld_off(tmp_path, repo)
    run = run_of(repo, state)
    frecord(repo, state, code_table(c37row("c1", 1, vulnerability="weakness")))
    assert by_id(run)["code/001/c1/1"]["withheld"] == WITHHELD


def test_sec_code_security_group_skill(tmp_path, repo, state):
    withheld_off(tmp_path, repo)
    run = run_of(repo, state, SECURITY, reports=HIGH)
    frecord(repo, state, [c37row("s1", 1)], "security")
    assert fstored(run)["entries"][0]["withheld"] == WITHHELD


def test_sec_code_branch_added_security_group(tmp_path, repo, state):
    withheld_off(tmp_path, repo)
    commit(repo, "wfctl.json", json.dumps(AUDIT))
    run = run_of(repo, state, AUDIT_GROUP, reports={"a1": ["Severity: High"]})
    frecord(repo, state, [c37row("a1", 1)], "audit")
    assert fstored(run)["entries"][0]["withheld"] == WITHHELD


def test_sec_code_unparseable_config_makes_every_group_security(tmp_path, repo, state):
    withheld_off(tmp_path, repo)
    commit(repo, "wfctl.json", "{ not json")
    run = run_of(repo, state)
    frecord(repo, state, [c37row("c1", 1),
                          c37row("c2", 1),
                          c37row("c2", 2)])
    assert by_id(run)["code/001/c1/1"]["withheld"] == WITHHELD


def test_sec_code_same_as_in_the_same_table(tmp_path, repo, state):
    withheld_off(tmp_path, repo)
    run = run_of(repo, state)
    frecord(repo, state, [c37row("c1", 1, security=True),
                          c37row("c2", 1, same_as="code/001/c1/1"),
                          entry("c2", 2)])
    assert by_id(run)["code/001/c2/1"]["withheld"] == WITHHELD


def test_sec_code_same_as_an_earlier_run(tmp_path, repo, state):
    withheld_off(tmp_path, repo)
    run_of(repo, state)
    frecord(repo, state, code_table(c37row("c1", 1, security=True)))
    commit(repo, "second")
    second = run_of(repo, state)
    frecord(repo, state, [c37row("c1", 1, same_as="code/001/c1/1"),
                          entry("c2", 1), entry("c2", 2)])
    assert by_id(second)["code/002/c1/1"]["withheld"] == WITHHELD


def test_sec_code_a_later_run_links_back(tmp_path, repo, state):
    """Run 001 recorded again after run 002 marked a finding same_as it."""
    withheld_off(tmp_path, repo)
    first = run_of(repo, state)
    frecord(repo, state, code_table(entry("c1", 1, "unverified", "none", None)))
    commit(repo, "second")
    run_of(repo, state)
    frecord(repo, state, [c37row("c1", 1, security=True,
                                same_as="code/001/c1/1"), entry("c2", 1), entry("c2", 2)])
    frecord(repo, state, code_table(entry("c1", 1, "unverified", "none", None)), number=1)
    assert by_id(first)["code/001/c1/1"]["withheld"] == WITHHELD


def test_sec_code_rerecord_keeps_marks_c29(tmp_path, repo, state):
    """EXISTING for C29 code half: the second table drops the mark and stays withheld."""
    withheld_off(tmp_path, repo)
    run = run_of(repo, state)
    frecord(repo, state, code_table(c37row("c1", 1, security=True)))
    frecord(repo, state, code_table(c37row("c1", 1)))
    assert by_id(run)["code/001/c1/1"]["withheld"] == WITHHELD
    text = frefused(repo, state, code_table({**c37row("c1", 1),
                                             "requirement": "x"}))
    assert unknown(text, "requirement")


def test_sec_round_vulnerability(tmp_path, repo, spec):
    withheld_off(tmp_path, repo)
    plan_round(spec)
    rrecord(repo, spec, [c37decided("PR-001", vulnerability="confirmed")])
    assert rentries(spec)["PR-001"]["withheld"] == WITHHELD


def test_sec_round_same_as_in_the_same_round(tmp_path, repo, spec):
    withheld_off(tmp_path, repo)
    plan_round(spec)
    rrecord(repo, spec, [c37decided("PR-001", security=True),
                         c37decided("PR-002", same_as="PR-001")])
    assert rentries(spec)["PR-002"]["withheld"] == WITHHELD


def test_sec_round_same_as_an_earlier_round(tmp_path, repo, spec):
    withheld_off(tmp_path, repo)
    plan_round(spec)
    rrecord(repo, spec, [c37decided("PR-001", security=True)])
    reviewed(spec, plan_report(("PR-004", "MAJOR", "open")))
    rrecord(repo, spec, [c37decided("PR-004", same_as="PR-001")])
    assert rentries(spec, 2)["PR-004"]["withheld"] == WITHHELD


def test_sec_round_same_id_as_an_earlier_security_finding(tmp_path, repo, spec):
    """An ID an earlier round has is linked by wfctl, with no same_as given."""
    withheld_off(tmp_path, repo)
    plan_round(spec)
    rrecord(repo, spec, [c37decided("PR-001", security=True)])
    reviewed(spec, plan_report(("PR-001", "BLOCKER", "open")))
    rrecord(repo, spec, [c37decided("PR-001")])
    assert rentries(spec, 2)["PR-001"]["withheld"] == WITHHELD


def test_sec_round_rerecord_keeps_marks_c29(tmp_path, repo, spec):
    """EXISTING for C29 round half (TR-018): _entries' `marked`."""
    withheld_off(tmp_path, repo)
    plan_round(spec)
    rrecord(repo, spec, [c37decided("PR-001", security=True)])
    rrecord(repo, spec, [c37decided("PR-001")])
    assert rentries(spec)["PR-001"]["withheld"] == WITHHELD
    assert unknown(rrefused(repo, spec, [c37decided("PR-001",
                                                 requirement="x")]), "requirement")


def test_sec_round_testing_round_own_mark(tmp_path, repo, spec):
    withheld_off(tmp_path, repo)
    reviewed(spec, tr_report(("TR-001", "MAJOR", "open")), TESTING)
    rrecord(repo, spec, [c37decided("TR-001", security=True)], TESTING)
    assert rentries(spec, 1, TESTING)["TR-001"]["withheld"] == WITHHELD


# --- C34, C36: stripping an earlier entry ---------------------------------------

NEW = {"requirement": "AC4", "decision_scope": "x", "investigation": {"read": ["a"]},
       "origin_commit": "a" * 40}


def plant(path: Path, finding_id: str) -> None:
    record = json.loads(path.read_text())
    for e in record["entries"]:
        if e["id"] == finding_id:
            e.update(NEW)
    path.write_text(json.dumps(record, indent=2) + "\n")


def test_c34_proposed_withhold_leaves_new_fields_today(tmp_path, repo, state):
    """PROPOSED: today's withhold pops only four names, so a planted judgment
    field survives. C34 fails today for that reason."""
    withheld_off(tmp_path, repo)
    first = run_of(repo, state)
    frecord(repo, state, code_table(entry("c1", 1, "deferred", "issue", "#12")))
    plant(first.new_file("findings.json"), "code/001/c1/1")
    commit(repo, "second")
    run_of(repo, state)
    frecord(repo, state, [c37row("c1", 1, security=True,
                                same_as="code/001/c1/1"), entry("c2", 1), entry("c2", 2)])
    found = by_id(first)["code/001/c1/1"]
    assert found["withheld"] == WITHHELD and "requirement" in found


def replant_round(spec: Path, number: int, finding: str) -> None:
    path = spec / "findings" / "plan-review" / f"{number:03d}.json"
    record = json.loads(path.read_text())
    for e in record["entries"]:
        if e["finding"] == finding:
            e.update(NEW)
    path.write_text(json.dumps(record, indent=2) + "\n")
    listed = _rounds._list_every_round(spec)
    _rounds._write_list(spec, {**listed, number: _rounds._checksum(path)})


def test_c36_proposed_round_strip_leaves_new_fields_today(tmp_path, repo, spec):
    withheld_off(tmp_path, repo)
    plan_round(spec)
    rrecord(repo, spec, [decided("PR-002", "deferred", ISSUE)])
    replant_round(spec, 1, "PR-002")
    reviewed(spec, plan_report(("PR-004", "MAJOR", "open")))
    rrecord(repo, spec, [c37decided("PR-004", security=True, same_as="PR-002")])
    found = rentries(spec, 1)["PR-002"]
    assert found["withheld"] == WITHHELD and "requirement" in found


def test_c36_proposed_carried_entry_keeps_new_fields_today(tmp_path, repo, spec):
    withheld_off(tmp_path, repo)
    plan_round(spec)
    rrecord(repo, spec, [decided("PR-002", "deferred", ISSUE)])
    replant_round(spec, 1, "PR-002")
    rrecord(repo, spec, [c37decided("PR-001", security=True, same_as="PR-002")])
    found = rentries(spec, 1)["PR-002"]
    assert found["withheld"] == WITHHELD and "requirement" in found


# --- C28, C35: reading records back -------------------------------------------------

def test_c28_existing_old_records_load(repo, spec, state):
    plan_round(spec)
    rrecord(repo, spec, [decided("PR-002", "deferred", ISSUE)])
    assert _rounds.round_problem("plan-review", 1, json.loads(
        (spec / "findings/plan-review/001.json").read_text())) is None
    run_of(repo, state)
    frecord(repo, state, code_table(entry("c1", 1, "deferred", "issue", "#12")))
    assert _findings._run_findings(folders_of(state), "code", 1) is not None


def test_c35_planted_judgment_fields_load_today(repo, spec, state):
    """EXISTING-ish: the readers ignore unknown keys, so an entry with judgment
    fields and a four-name withheld loads today."""
    plan_round(spec)
    rrecord(repo, spec, [decided("PR-002", "deferred", ISSUE)])
    replant_round(spec, 1, "PR-002")
    assert _rounds.round_problem("plan-review", 1, json.loads(
        (spec / "findings/plan-review/001.json").read_text())) is None
    run = run_of(repo, state)
    frecord(repo, state, code_table(entry("c1", 1, "deferred", "issue", "#12")))
    plant(run.new_file("findings.json"), "code/001/c1/1")
    assert _findings._run_findings(folders_of(state), "code", 1) is not None


EIGHT = [*WITHHELD, "requirement", "decision_scope", "investigation", "origin_commit"]


def test_c35_proposed_eight_name_withheld_is_refused_today(tmp_path, repo, spec, state):
    """PROPOSED: an eight-name withheld is refused by round_problem and makes
    _run_findings unreadable today, and measure drops it."""
    withheld_off(tmp_path, repo)
    plan_round(spec)
    rrecord(repo, spec, [c37decided("PR-001", security=True)])
    path = spec / "findings/plan-review/001.json"
    record = json.loads(path.read_text())
    record["entries"][0]["withheld"] = EIGHT
    assert _rounds.round_problem("plan-review", 1, record) is not None
    run = run_of(repo, state)
    frecord(repo, state, code_table(c37row("c1", 1, security=True)))
    fpath = run.new_file("findings.json")
    data = json.loads(fpath.read_text())
    data["entries"][0]["withheld"] = EIGHT
    fpath.write_text(json.dumps(data))
    assert _findings._run_findings(folders_of(state), "code", 1) is None
    assert "withheld" not in _sources._finding(data["entries"][0], "code", 1)


# --- C33 ----------------------------------------------------------------------------

def test_c33_proposed_investigation_is_unknown_today(repo, state):
    run_of(repo, state)
    assert unknown(frefused(repo, state, code_table({**entry("c1", 1), "investigation": {}})),
                   "investigation")
