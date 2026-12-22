"""Run every row in rows.json against today's wfctl, under each write path and
setting the row names.

Today's code has none of the new fields, so each row runs twice:

1. With the new fields taken out, the row must pass every rule today's code
   applies. A planned refusal can then come only from the new checks, and a
   planned acceptance isn't blocked by an old rule.
2. As written, a row with any new field must be refused today as an unknown
   field, which is how each planned case fails first.

Copy this file, rows.json, and test_probe_1298.py into tests/ before running,
since the guard won't run code from the spec folder. Nothing here ships."""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from tests.test_findings import (
    SECURITY, HIGH, WITHHELD, run_of, record as frecord, refused as frefused,
    stored as fstored, by_id, sha_of, trunk_setting, withheld_off, repo, state,
)
from tests.test_rounds import (
    plan_report, tr_report, reviewed, record as rrecord, refused as rrefused,
    entries as rentries, spec,
)
from tests.test_review import commit, git, push_to_main

__all__ = ["repo", "state", "spec"]

DATA = json.loads((Path(__file__).parent / "rows_1298.json").read_text())
ROWS, FILLERS = DATA["rows"], DATA["fillers"]
NEW = ("material", "requirement", "decides", "decision", "decision_scope", "origin",
       "origin_commit", "investigation")

CASES = [(name, path, setting)
         for name, row in ROWS.items() if not row.get("needs_source")
         for path in row["paths"]
         for setting in row.get("settings", [None])]


def resolve(value: object, repo: Path, tmp_path: Path) -> object:
    if isinstance(value, list):
        return [resolve(v, repo, tmp_path) for v in value]
    if value == "@HEAD":
        return sha_of(repo)
    if value == "@HEAD7":
        return sha_of(repo)[:7]
    if value == "@OFF_BRANCH":
        return push_to_main(tmp_path, repo, "off-branch")
    return value


def body(row: dict, repo: Path, tmp_path: Path, *, strip: bool) -> dict:
    found = {k: resolve(v, repo, tmp_path) for k, v in row.items() if not (strip and k in NEW)}
    return found


def apply_setting(setting: str | None, tmp_path: Path, repo: Path) -> None:
    if setting in ("off", "branch-only"):
        withheld_off(tmp_path, repo)
    if setting == "branch-only":
        commit(repo, "wfctl.json", json.dumps({"file_security_findings": True}))
    if setting == "on":
        trunk_setting(tmp_path, repo, {"file_security_findings": True})
    if setting == "unreadable":
        trunk_setting(tmp_path, repo, {"file_security_findings": True})
        git(repo, "symbolic-ref", "--delete", "refs/remotes/origin/HEAD")


def table(path: str, case: dict, row: dict, repo: Path, tmp_path: Path, strip: bool) -> list[dict]:
    mark = {"security": True} if case.get("security") and path != "code-security" else {}
    first = {**body(row, repo, tmp_path, strip=strip), **mark}
    if path == "code":
        filler = body(FILLERS["code"], repo, tmp_path, strip=strip)
        return [{"slot": "c1", "n": 1, **first}, {"slot": "c2", "n": 1, **filler},
                {"slot": "c2", "n": 2, **filler}]
    if path == "code-security":
        return [{"slot": "s1", "n": 1, **first}]
    return [{"id": case.get("finding", "PR-001" if path == "plan" else "TR-001"), **first}]


def start(path: str, repo: Path, state: Path, spec: Path):
    if path == "code":
        return run_of(repo, state)
    if path == "code-security":
        return run_of(repo, state, SECURITY, reports=HIGH)
    if path == "plan":
        reviewed(spec, plan_report(("PR-001", "BLOCKER", "open"), ("PR-002", "MAJOR", "open"),
                                   ("PR-003", "MINOR", "open")))
    else:
        reviewed(spec, tr_report(("TR-001", "MAJOR", "open")), "testing-review")
    return None


def write(path: str, repo: Path, state: Path, spec: Path, rows: list[dict]) -> None:
    if path.startswith("code"):
        frecord(repo, state, rows, "security" if path == "code-security" else "code")
    else:
        rrecord(repo, spec, rows, "plan-review" if path == "plan" else "testing-review")


def refusal(path: str, repo: Path, state: Path, spec: Path, rows: list[dict]) -> str:
    if path.startswith("code"):
        return frefused(repo, state, rows, "security" if path == "code-security" else "code")
    return rrefused(repo, spec, rows, "plan-review" if path == "plan" else "testing-review")


def before(case: dict, path: str, repo: Path, state: Path, spec: Path, tmp_path: Path) -> None:
    """Record the table a row comes after, for the same run or round."""
    if "after" in case:
        first = ROWS[case["after"]]
        write(path, repo, state, spec, table(path, first, first["row"], repo, tmp_path, strip=True))


@pytest.mark.parametrize("name, path, setting", CASES,
                         ids=[f"{n}-{p}-{s}" for n, p, s in CASES])
def test_the_row_passes_todays_rules_without_the_new_fields(name, path, setting, tmp_path, repo, state, spec):
    case = ROWS[name]
    apply_setting(setting, tmp_path, repo)
    run = start(path, repo, state, spec)
    before(case, path, repo, state, spec, tmp_path)
    write(path, repo, state, spec, table(path, case, case["row"], repo, tmp_path, strip=True))
    if (case.get("security") or "after" in case) and setting != "on":
        found = (fstored(run)["entries"][0] if path == "code-security"
                 else by_id(run)["code/001/c1/1"] if path == "code"
                 else rentries(spec, 1, "plan-review" if path == "plan" else "testing-review")[
                     case.get("finding", "PR-001")])
        assert found["withheld"] == WITHHELD


@pytest.mark.parametrize("name, path, setting",
                         [c for c in CASES if set(ROWS[c[0]]["row"]) & set(NEW)],
                         ids=[f"{n}-{p}-{s}" for n, p, s in CASES if set(ROWS[n]["row"]) & set(NEW)])
def test_the_row_as_written_is_refused_today_as_an_unknown_field(name, path, setting, tmp_path, repo, state, spec):
    case = ROWS[name]
    apply_setting(setting, tmp_path, repo)
    start(path, repo, state, spec)
    before(case, path, repo, state, spec, tmp_path)
    text = refusal(path, repo, state, spec, table(path, case, case["row"], repo, tmp_path, strip=False))
    assert "has an unknown field:" in text


# --- C37: each source of the security set, with C37's rows ------------------------

def c37(name: str, repo: Path, tmp_path: Path, strip: bool = True, **extra: object) -> dict:
    return {**body(ROWS[f"C37/{name}"]["row"], repo, tmp_path, strip=strip), **extra}


def withheld_filler(repo: Path, tmp_path: Path) -> dict:
    return body(FILLERS["code-withheld"], repo, tmp_path, strip=True)


def test_c37_unparseable_trunk_config_makes_every_code_row_security(tmp_path, repo, state):
    """TR-021: the trunk half of `_group_rules`' unreadable-config source."""
    push_to_main(tmp_path, repo, "wfctl.json", "{ not json")
    run = run_of(repo, state)
    f = withheld_filler(repo, tmp_path)
    frecord(repo, state, [{"slot": "c1", "n": 1, **c37("accepted", repo, tmp_path)},
                          {"slot": "c2", "n": 1, **f}, {"slot": "c2", "n": 2, **f}])
    assert by_id(run)["code/001/c1/1"]["withheld"] == WITHHELD
    text = frefused(repo, state, [{"slot": "c1", "n": 1, **c37("refused", repo, tmp_path, strip=False)},
                                  {"slot": "c2", "n": 1, **f}, {"slot": "c2", "n": 2, **f}])
    assert "has an unknown field:" in text


def test_c37_unparseable_branch_config_makes_every_code_row_security(tmp_path, repo, state):
    withheld_off(tmp_path, repo)
    commit(repo, "wfctl.json", "{ not json")
    run = run_of(repo, state)
    f = withheld_filler(repo, tmp_path)
    frecord(repo, state, [{"slot": "c1", "n": 1, **c37("accepted", repo, tmp_path)},
                          {"slot": "c2", "n": 1, **f}, {"slot": "c2", "n": 2, **f}])
    assert by_id(run)["code/001/c1/1"]["withheld"] == WITHHELD


def test_c36_a_left_out_finding_keeps_its_same_as_and_is_withheld(tmp_path, repo, spec):
    """TR-021: `_links` carries the stored same_as of a finding a table recorded
    again leaves out. When the finding it names is marked, the carried entry
    becomes a security finding and is stripped. The planted fields survive the
    strip today, which is C36's third half failing first.

    The carried link can't be the only source for a row the table gives: a mark
    spreads across a stored link when it's made, so the row at the other end
    is already marked, and C37 has no case for it."""
    withheld_off(tmp_path, repo)
    reviewed(spec, plan_report(("PR-001", "BLOCKER", "open"), ("PR-002", "MAJOR", "open")))
    earlier = body(ROWS["C34-C36/earlier-every-field"]["row"], repo, tmp_path, strip=True)
    rrecord(repo, spec, [{"id": "PR-001", **earlier}, {"id": "PR-002", **earlier, "same_as": "PR-001"}])
    path = spec / "findings" / "plan-review" / "001.json"
    record = json.loads(path.read_text())
    for e in record["entries"]:
        if e["finding"] == "PR-002":
            e.update({k: resolve(v, repo, tmp_path)
                      for k, v in ROWS["C34-C36/earlier-every-field"]["row"].items() if k in NEW})
    path.write_text(json.dumps(record, indent=2) + "\n")
    from wfctl.evidence import _rounds
    _rounds._write_list(spec, {**_rounds._list_every_round(spec), 1: _rounds._checksum(path)})
    later = body(ROWS["C34-C36/later-marks-it"]["row"], repo, tmp_path, strip=True)
    rrecord(repo, spec, [{"id": "PR-001", **later, "security": True}])
    found = rentries(spec)["PR-002"]
    assert found["same_as"].endswith("PR-001")
    assert found["withheld"] == WITHHELD and "requirement" in found
