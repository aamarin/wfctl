"""The agent's judgment of each finding: the fields a finding record takes, the
checks wfctl runs on them, and how a security finding withholds them (#1298).

Each case's rows come from `tests/fixtures/finding-rows.json`, which the
probes ran against the code before the change. A row that today's rules would
refuse for another reason can't stand in for a new check, so the file is the
row, and a case's text only says what the row holds."""
from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

import pytest

from tests.conftest import folders_of
from tests.fixtures.finding_rows import FILLERS, ROWS, assessed, row
from tests.test_findings import (
    AUDIT, AUDIT_GROUP, HIGH, SECURITY, by_id, record as frecord, refused as frefused,
    repo, run_of, sha_of, state, stored as fstored, trunk_setting, withheld_off,
)
from tests.test_review import commit, git, push_to_main
from tests.test_rounds import (
    entries as rentries, plan_report, record as rrecord, refused as rrefused, reviewed, spec,
    tr_report,
)
from wfctl.evidence import _findings, _rounds
from wfctl.evidence._measure import _sources
from wfctl.evidence._plan_corrections import count_plan_corrections

__all__ = ["repo", "spec", "state"]

NEW = ("material", "requirement", "decides", "decision", "decision_scope", "origin",
       "origin_commit", "investigation")
# The four the withholding rule names on the new fields (FR-008), after the four
# it named before.
WITHHELD_NEW = ("requirement", "decision_scope", "investigation", "origin_commit")
EIGHT = ["summary", "evidence.ref", "rule", "commits", *WITHHELD_NEW]
# A plan or testing review round is kept in the spec folder, which the spec
# store publishes, so it withholds `origin`, `decision`, and `decides` as well.
ELEVEN = [*EIGHT, "origin", "decision", "decides"]
TESTING = "testing-review"
REVIEW = {"plan": "plan-review", "testing": TESTING}


def as_round(given: dict) -> dict:
    """A security row as a round takes it: a round is published, so it can't
    give `decides` either, while the code review table these rows are written
    for keeps it."""
    return {k: v for k, v in given.items() if k != "decides"}
THREE = (("PR-001", "BLOCKER", "open"), ("PR-002", "MAJOR", "open"), ("PR-003", "MINOR", "open"))


class Rows:
    """Resolves a row's `@` values once per test, so the commit a refusal names
    is the commit the row gave."""

    def __init__(self, repo: Path, tmp_path: Path) -> None:
        self.repo, self.tmp_path, self.seen = repo, tmp_path, {}

    def value(self, value: object) -> object:
        if isinstance(value, list):
            return [self.value(v) for v in value]
        if isinstance(value, dict):
            return {k: self.value(v) for k, v in value.items()}
        if value in ("@HEAD", "@HEAD7", "@OFF_BRANCH") and value not in self.seen:
            self.seen[value] = (
                push_to_main(self.tmp_path, self.repo, "off-branch") if value == "@OFF_BRANCH"
                else sha_of(self.repo)[:7] if value == "@HEAD7" else sha_of(self.repo))
        return self.seen.get(value, value) if isinstance(value, str) else value

    def text(self, said: str) -> str:
        for name, sha in self.seen.items():
            said = said.replace(name, sha)
        return said

    def of(self, name: str) -> dict:
        return self.value(row(name)["row"])  # type: ignore[return-value]

    def filler(self, name: str = "code") -> dict:
        return self.value(FILLERS[name])  # type: ignore[return-value]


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


class Path_:
    """One write path: a code review group, or a plan or testing review round."""

    def __init__(self, name: str, repo: Path, state: Path, spec: Path, rows: Rows) -> None:
        self.name, self.repo, self.state, self.spec, self.rows = name, repo, state, spec, rows
        self.run, self.setting = None, None
        if name == "code":
            self.run = run_of(repo, state)
        elif name == "code-security":
            self.run = run_of(repo, state, SECURITY, reports=HIGH)
        elif name == "plan":
            reviewed(spec, plan_report(*THREE))
        else:
            reviewed(spec, tr_report(("TR-001", "MAJOR", "open")), TESTING)

    def table(self, case: dict, given: dict) -> list[dict]:
        mark = {"security": True} if case.get("security") and self.name != "code-security" else {}
        first = {**given, **mark}
        # A round is published, so a security row there leaves out `decides`
        # as well. The rows are written for the code review table, which keeps
        # it, and a case that tests the refusal says so with `keeps_decides`.
        if mark and self.name in REVIEW and self.setting != "on" and not case.get("keeps_decides"):
            first.pop("decides", None)
        if self.name == "code":
            filler = self.rows.filler()
            return [{"slot": "c1", "n": 1, **first}, {"slot": "c2", "n": 1, **filler},
                    {"slot": "c2", "n": 2, **filler}]
        if self.name == "code-security":
            return [{"slot": "s1", "n": 1, **first}]
        return [{"id": case.get("finding", "PR-001" if self.name == "plan" else "TR-001"), **first}]

    def record(self, table: list[dict]) -> None:
        if self.name.startswith("code"):
            frecord(self.repo, self.state, table, "security" if self.name == "code-security" else "code")
        else:
            rrecord(self.repo, self.spec, assessed(self.spec, table, REVIEW[self.name]), REVIEW[self.name])

    def refused(self, table: list[dict]) -> str:
        if self.name.startswith("code"):
            return frefused(self.repo, self.state, table,
                            "security" if self.name == "code-security" else "code")
        return rrefused(self.repo, self.spec, table, REVIEW[self.name])

    def entry(self, case: dict) -> dict:
        if self.name == "code-security":
            return fstored(self.run)["entries"][0]
        if self.name == "code":
            return by_id(self.run)["code/001/c1/1"]
        found = case.get("finding", "PR-001" if self.name == "plan" else "TR-001")
        return rentries(self.spec, 1, REVIEW[self.name])[found]


CASES = [(name, path, setting)
         for name, case in ROWS.items() if not case.get("needs_source")
         for path in case["paths"]
         for setting in case.get("settings", [None])]


@pytest.mark.parametrize(("name", "path", "setting"), CASES,
                         ids=[f"{n}-{p}-{s}" for n, p, s in CASES])
def test_each_row_is_refused_or_stored_as_the_plan_says(
    name: str, path: str, setting: str | None, tmp_path: Path, repo: Path, state: Path, spec: Path,
) -> None:
    """C16 - C19, C26, C29, C30, C32, C33. Each row runs under every write path
    and filing setting its case names, so a check that reaches the code review
    table and not the round, or the trunk setting and not a branch that turns it
    on (W9), fails here. A refusal asserts its own message from the contract,
    since every row with a new field is refused before the change as an unknown
    field, and an assertion on any refusal would pass then."""
    case = row(name)
    rows = Rows(repo, tmp_path)
    apply_setting(setting, tmp_path, repo)
    target = Path_(path, repo, state, spec, rows)
    target.setting = setting
    if "after" in case:
        first = row(case["after"])
        target.record(target.table(first, rows.of(case["after"])))
    table = target.table(case, rows.of(name))
    expect: str = case["expect"]

    if expect.startswith("refused: "):
        assert rows.text(expect.removeprefix("refused: ")) in target.refused(table)
        return
    target.record(table)
    found = target.entry(case)
    given = rows.of(name)
    if "withheld lists eight names" in expect:
        published = path in REVIEW
        assert found["withheld"] == (ELEVEN if published else EIGHT)
        assert not set(ELEVEN[4:] if published else WITHHELD_NEW) & set(found)
    if "stores origin and decision" in expect:
        assert (found["origin"], found["decision"]) == (given["origin"], given["decision"])
    if "stored without origin_commit" in expect:
        assert "origin_commit" not in found
    if "origin_commit stored as @HEAD" in expect:
        assert found["origin_commit"] == sha_of(repo)
    if "each field stored as given" in expect:
        assert {k: found[k] for k in NEW if k in given and k != "origin_commit"} == {
            k: given[k] for k in NEW if k in given and k != "origin_commit"}
    if "investigation stored as given" in expect:
        assert found["investigation"] == given["investigation"]
    if "and no withheld" in expect:
        assert "withheld" not in found
        assert {k: found[k] for k in WITHHELD_NEW if k != "origin_commit"} == {
            k: given[k] for k in WITHHELD_NEW if k != "origin_commit"}
        assert found["origin_commit"] == sha_of(repo)


def test_a_finding_the_table_leaves_out_is_recorded_undecided(repo: Path, spec: Path) -> None:
    """C16. A BLOCKER the table leaves out is recorded undecided with no judgment
    fields. A MAJOR or MINOR with a materiality-only row is recorded undecided
    with `material` and nothing else, so answering materiality doesn't count as
    deciding the finding."""
    reviewed(spec, plan_report(*THREE))
    rrecord(repo, spec, [{"id": "PR-002", "material": "yes"}, {"id": "PR-003", "material": "no"}])
    entries = rentries(spec)
    assert "disposition" not in entries["PR-001"]
    assert not set(NEW) & set(entries["PR-001"])
    for finding, material in (("PR-002", "yes"), ("PR-003", "no")):
        assert "disposition" not in entries[finding]
        assert set(NEW) & set(entries[finding]) == {"material"}
        assert entries[finding]["material"] == material


# --- C34, C36: an earlier entry a later table makes a security finding ----------


def test_a_later_run_that_marks_a_finding_security_strips_the_earlier_entry(
    tmp_path: Path, repo: Path, state: Path,
) -> None:
    """C34. The earlier run stored the finding's judgment before anyone knew it
    was a security finding. A strip that still names fields one by one leaves
    the new four in the record, and the record is what a later sync sends."""
    withheld_off(tmp_path, repo)
    rows = Rows(repo, tmp_path)
    first = run_of(repo, state)
    frecord(repo, state, [{"slot": "c1", "n": 1, **rows.of("C34-C36/earlier-every-field")},
                          {"slot": "c2", "n": 1, **rows.filler()}, {"slot": "c2", "n": 2, **rows.filler()}])
    assert by_id(first)["code/001/c1/1"]["requirement"]
    commit(repo, "second")
    run_of(repo, state)
    frecord(repo, state, [{"slot": "c1", "n": 1, **rows.of("C34-C36/later-marks-it"),
                           "security": True, "same_as": "code/001/c1/1"},
                          {"slot": "c2", "n": 1, **rows.filler()}, {"slot": "c2", "n": 2, **rows.filler()}])

    found = by_id(first)["code/001/c1/1"]
    assert found["withheld"] == EIGHT
    assert not set(WITHHELD_NEW) & set(found)


def test_a_later_round_that_marks_a_finding_security_strips_the_earlier_round(
    tmp_path: Path, repo: Path, spec: Path,
) -> None:
    """C36, first half: `withhold_elsewhere` through a plan review round."""
    withheld_off(tmp_path, repo)
    rows = Rows(repo, tmp_path)
    reviewed(spec, plan_report(*THREE))
    rrecord(repo, spec, assessed(spec, [{"id": "PR-002", **rows.of("C34-C36/earlier-every-field")}]))
    reviewed(spec, plan_report(("PR-004", "MAJOR", "open")))
    rrecord(repo, spec, [{"id": "PR-004", **as_round(rows.of("C34-C36/later-marks-it")),
                          "security": True, "same_as": "PR-002"}])

    found = rentries(spec, 1)["PR-002"]
    assert found["withheld"] == ELEVEN
    assert not set(ELEVEN[4:]) & set(found)


def test_a_round_recorded_again_strips_the_entry_it_carries_forward(
    tmp_path: Path, repo: Path, spec: Path,
) -> None:
    """C36, second half: a table recorded again for the same round leaves the
    deferred finding out, so `_entries` carries its earlier fields forward, and
    a mark on the finding linked to it has to strip them on the way."""
    withheld_off(tmp_path, repo)
    rows = Rows(repo, tmp_path)
    reviewed(spec, plan_report(*THREE))
    rrecord(repo, spec, assessed(spec, [{"id": "PR-002", **rows.of("C34-C36/earlier-every-field")}]))
    rrecord(repo, spec, [{"id": "PR-001", **as_round(rows.of("C34-C36/later-marks-it")),
                          "security": True, "same_as": "PR-002"}])

    found = rentries(spec, 1)["PR-002"]
    assert found["withheld"] == ELEVEN
    assert not set(ELEVEN[4:]) & set(found)


def test_a_carried_entry_keeps_its_link_and_is_stripped_when_its_target_is_marked(
    tmp_path: Path, repo: Path, spec: Path,
) -> None:
    """C36, third half. `_links` carries the stored `same_as` of a finding the
    table leaves out. When the finding it names is marked, the carried entry is
    a security finding through that link alone."""
    withheld_off(tmp_path, repo)
    rows = Rows(repo, tmp_path)
    reviewed(spec, plan_report(*THREE))
    earlier = rows.of("C34-C36/earlier-every-field")
    rrecord(repo, spec, assessed(spec, [{"id": "PR-001", **earlier}, {"id": "PR-002", **earlier, "same_as": "PR-001"}]))
    rrecord(repo, spec, [{"id": "PR-001", **as_round(rows.of("C34-C36/later-marks-it")), "security": True}])

    found = rentries(spec, 1)["PR-002"]
    assert found["same_as"].endswith("PR-001")
    assert found["withheld"] == ELEVEN
    assert not set(ELEVEN[4:]) & set(found)


def test_stripping_an_earlier_entry_drops_the_identity_of_its_text() -> None:
    """W17, through the strip both `withhold_elsewhere` and a round recorded
    again use (PR-041). A round stores `material_of`, the identity of the
    finding's text in the report, beside `material`. When a later table links a
    security finding to it, the entry must lose that identity too, and keep
    `material`. `material_of` isn't a name `withheld` lists, so a strip that
    goes only through `WITHHELD` leaves it behind, which is how round 006 found
    the rule missing a field for the third time."""
    entry = {"id": "PR-002", "severity": "MAJOR", "status": "open",
             "material": "no", "material_of": "0" * 40}
    _findings.withhold(entry)
    assert "material_of" not in entry
    assert entry["material"] == "no"
    assert entry["withheld"] == EIGHT


# Every key a withheld security finding's entry may still hold. A key either
# write path stores is on this list or is stripped. A new key fails C51 by
# name until someone decides which side it belongs on.
SECURITY_KEEPS = frozenset({
    "id", "finding", "severity", "status", "disposition", "evidence", "same_as", "security",
    "vulnerability", "material", "decides", "decision", "origin", "withheld", "commit_count",
})


def _unclassified(keys: set[str]) -> set[str]:
    stripped = {name.split(".")[0] for name in _findings.WITHHELD if "." not in name}
    stripped |= set(getattr(_findings, "TEXT_IDENTITIES", ()))
    return keys - SECURITY_KEEPS - stripped


def test_every_key_a_round_stores_is_kept_or_stripped_on_a_security_finding() -> None:
    """C51, `withhold` half. Round 006 found `material_of` stored on an entry
    and named on neither side, the third field the withholding rule missed
    (PR-041). This case lists every key a stored entry can hold, so the next
    key added fails here by name rather than in a later review."""
    entry = json.loads(json.dumps(row("C51/every-stored-key")["row"]))
    assert _unclassified(set(entry)) == set()

    _findings.withhold(entry)

    assert set(entry) - SECURITY_KEEPS == set()
    assert entry["material"] == "no"
    assert entry["withheld"] == EIGHT


def test_every_field_a_row_gives_is_kept_or_withheld_on_a_security_finding() -> None:
    """C51, `decision_fields` half. A row giving every field, recorded as a
    security finding with the eight names withheld, has to come out holding
    only what a security finding keeps, and `withheld` has to list exactly the
    eight names (TR-035), since older readers check it against `WITHHELD`."""
    given = row("C51/every-row-field")["row"]
    assert _unclassified(set(given)) == set()

    stored = _findings.decision_fields(
        given, True, _findings.WITHHELD, given["commits"], given["origin_commit"])

    assert set(stored) - SECURITY_KEEPS == set()
    assert "ref" not in stored["evidence"]
    assert stored["withheld"] == EIGHT


# --- C37: every source of the security set -------------------------------------


def _code(rows: Rows, repo: Path, state: Path, target: dict, *, filler: str = "code",
          slot: str = "c1", n: int = 1) -> tuple[list[dict], Callable[[], dict]]:
    run = run_of(repo, state)
    others = [(s, k) for s, k in (("c1", 1), ("c2", 1), ("c2", 2)) if (s, k) != (slot, n)]
    table = [{"slot": slot, "n": n, **target},
             *({"slot": s, "n": k, **rows.filler(filler)} for s, k in others)]
    return table, lambda: by_id(run)[f"code/001/{slot}/{n}"]


def source_vulnerability(value: str) -> Callable:
    def setup(rows, repo, state, spec, tmp_path, target):
        table, found = _code(rows, repo, state, {**target, "vulnerability": value})
        return lambda t=table: frecord(repo, state, t), lambda t=table: frefused(repo, state, t), found
    return setup


def source_security_skill(rows, repo, state, spec, tmp_path, target):
    run = run_of(repo, state, SECURITY, reports=HIGH)
    table = [{"slot": "s1", "n": 1, **target}]
    return (lambda: frecord(repo, state, table, "security"),
            lambda: frefused(repo, state, table, "security"), lambda: fstored(run)["entries"][0])


def source_branch_group(rows, repo, state, spec, tmp_path, target):
    commit(repo, "wfctl.json", json.dumps(AUDIT))
    run = run_of(repo, state, AUDIT_GROUP, reports={"a1": ["Severity: High"]})
    table = [{"slot": "a1", "n": 1, **target}]
    return (lambda: frecord(repo, state, table, "audit"),
            lambda: frefused(repo, state, table, "audit"), lambda: fstored(run)["entries"][0])


def source_unparseable(where: str) -> Callable:
    def setup(rows, repo, state, spec, tmp_path, target):
        if where == "branch":
            commit(repo, "wfctl.json", "{ not json")
        else:
            push_to_main(tmp_path, repo, "wfctl.json", "{ not json")
        table, found = _code(rows, repo, state, target, filler="code-withheld")
        return lambda: frecord(repo, state, table), lambda: frefused(repo, state, table), found
    return setup


def source_same_table(rows, repo, state, spec, tmp_path, target):
    run = run_of(repo, state)
    table = [{"slot": "c1", "n": 1, **rows.of("C37/marker"), "security": True},
             {"slot": "c2", "n": 1, **target, "same_as": "code/001/c1/1"},
             {"slot": "c2", "n": 2, **rows.filler()}]
    return (lambda: frecord(repo, state, table), lambda: frefused(repo, state, table),
            lambda: by_id(run)["code/001/c2/1"])


def source_earlier_run(rows, repo, state, spec, tmp_path, target):
    run_of(repo, state)
    frecord(repo, state, [{"slot": "c1", "n": 1, **rows.of("C37/marker"), "security": True},
                          {"slot": "c2", "n": 1, **rows.filler()}, {"slot": "c2", "n": 2, **rows.filler()}])
    commit(repo, "second")
    second = run_of(repo, state)
    table = [{"slot": "c1", "n": 1, **target, "same_as": "code/001/c1/1"},
             {"slot": "c2", "n": 1, **rows.filler()}, {"slot": "c2", "n": 2, **rows.filler()}]
    return (lambda: frecord(repo, state, table), lambda: frefused(repo, state, table),
            lambda: by_id(second)["code/002/c1/1"])


def source_later_run_links_back(rows, repo, state, spec, tmp_path, target):
    first = run_of(repo, state)
    # Run 001 is an ordinary finding when it's first recorded.
    frecord(repo, state, [{"slot": "c1", "n": 1, **rows.filler()},
                          {"slot": "c2", "n": 1, **rows.filler()}, {"slot": "c2", "n": 2, **rows.filler()}])
    commit(repo, "second")
    run_of(repo, state)
    frecord(repo, state, [{"slot": "c1", "n": 1, **rows.of("C37/marker"), "security": True,
                           "same_as": "code/001/c1/1"},
                          {"slot": "c2", "n": 1, **rows.filler()}, {"slot": "c2", "n": 2, **rows.filler()}])
    table = [{"slot": "c1", "n": 1, **target},
             {"slot": "c2", "n": 1, **rows.filler()}, {"slot": "c2", "n": 2, **rows.filler()}]
    return (lambda: frecord(repo, state, table, number=1),
            lambda: frefused(repo, state, table, number=1), lambda: by_id(first)["code/001/c1/1"])


def source_round_vulnerability(rows, repo, state, spec, tmp_path, target):
    reviewed(spec, plan_report(*THREE))
    table = assessed(spec, [{"id": "PR-001", **as_round(target), "vulnerability": "confirmed"}])
    return (lambda: rrecord(repo, spec, table), lambda: rrefused(repo, spec, table),
            lambda: rentries(spec)["PR-001"])


def source_round_same_round(rows, repo, state, spec, tmp_path, target):
    reviewed(spec, plan_report(*THREE))
    table = assessed(spec, [{"id": "PR-001", **as_round(rows.of("C37/marker")), "security": True},
                            {"id": "PR-002", **as_round(target), "same_as": "PR-001"}])
    return (lambda: rrecord(repo, spec, table), lambda: rrefused(repo, spec, table),
            lambda: rentries(spec)["PR-002"])


def source_round_earlier_round(rows, repo, state, spec, tmp_path, target):
    reviewed(spec, plan_report(*THREE))
    rrecord(repo, spec, assessed(spec, [{"id": "PR-001", **as_round(rows.of("C37/marker")), "security": True}]))
    reviewed(spec, plan_report(("PR-004", "MAJOR", "open")))
    table = [{"id": "PR-004", **as_round(target), "same_as": "PR-001"}]
    return (lambda: rrecord(repo, spec, table), lambda: rrefused(repo, spec, table),
            lambda: rentries(spec, 2)["PR-004"])


def source_round_same_id(rows, repo, state, spec, tmp_path, target):
    reviewed(spec, plan_report(*THREE))
    rrecord(repo, spec, assessed(spec, [{"id": "PR-001", **as_round(rows.of("C37/marker")), "security": True}]))
    reviewed(spec, plan_report(("PR-001", "BLOCKER", "open")))
    table = [{"id": "PR-001", **as_round(target)}]
    return (lambda: rrecord(repo, spec, table), lambda: rrefused(repo, spec, table),
            lambda: rentries(spec, 2)["PR-001"])


SOURCES = {
    "code-vulnerability-confirmed": source_vulnerability("confirmed"),
    "code-vulnerability-weakness": source_vulnerability("weakness"),
    "code-security-skill": source_security_skill,
    "code-branch-added-security-group": source_branch_group,
    "code-branch-config-unparseable": source_unparseable("branch"),
    "code-trunk-config-unparseable": source_unparseable("trunk"),
    "code-same-as-same-table": source_same_table,
    "code-same-as-earlier-run": source_earlier_run,
    "code-earlier-run-recorded-again": source_later_run_links_back,
    "round-vulnerability": source_round_vulnerability,
    "round-same-as-same-round": source_round_same_round,
    "round-same-as-earlier-round": source_round_earlier_round,
    "round-same-id-as-earlier-round": source_round_same_id,
}


@pytest.mark.parametrize("source", SOURCES)
def test_every_source_of_a_security_finding_withholds_the_new_fields(
    source: str, tmp_path: Path, repo: Path, state: Path, spec: Path,
) -> None:
    """C37. A finding can be a security finding through its own mark, its
    `vulnerability`, its group, a `wfctl.json` wfctl can't read, or a link, and
    each write path computes that set from several of them. A withholding rule
    that reads only the row's own mark would store the requirement of every
    finding that is security by another route."""
    withheld_off(tmp_path, repo)
    rows = Rows(repo, tmp_path)
    _, refuse, _ = SOURCES[source](rows, repo, state, spec, tmp_path, rows.of("C37/refused"))
    assert rows.text(row("C37/refused")["expect"].removeprefix("refused: ")) in refuse()


@pytest.mark.parametrize("source", SOURCES)
def test_every_source_of_a_security_finding_lists_its_withheld_names(
    source: str, tmp_path: Path, repo: Path, state: Path, spec: Path,
) -> None:
    """C37, the accepted half."""
    withheld_off(tmp_path, repo)
    rows = Rows(repo, tmp_path)
    write, _, found = SOURCES[source](rows, repo, state, spec, tmp_path, rows.of("C37/accepted"))
    write()
    assert found()["withheld"] == (ELEVEN if source.startswith("round") else EIGHT)


# --- C28, C35: records before and after the change read back -------------------


def _strip_new(path: Path) -> None:
    record = json.loads(path.read_text())
    for e in record["entries"]:
        for name in NEW:
            e.pop(name, None)
    path.write_text(json.dumps(record, indent=2) + "\n")


def _relist(spec: Path, number: int) -> None:
    path = spec / "findings" / "plan-review" / f"{number:03d}.json"
    _rounds._write_list(spec, {**_rounds._list_every_round(spec), number: _rounds._checksum(path)})


def test_records_written_before_the_change_still_load(tmp_path: Path, repo: Path, spec: Path, state: Path) -> None:
    """C28. A round or a `findings.json` from before the change has a deferred
    entry and none of the new fields. A required field checked when a stored
    entry is read back would refuse every one of them, and with it this
    delivery's own earlier rounds."""
    rows = Rows(repo, tmp_path)
    reviewed(spec, plan_report(*THREE))
    rrecord(repo, spec, assessed(spec, [{"id": "PR-002", **rows.of("C26/deferred-every-field")}]))
    path = spec / "findings" / "plan-review" / "001.json"
    _strip_new(path)
    _relist(spec, 1)
    assert _rounds.round_problem("plan-review", 1, json.loads(path.read_text())) is None
    count_plan_corrections(spec, "PR-002")
    reviewed(spec, plan_report(("PR-004", "MAJOR", "open")))
    rrecord(repo, spec, [{"id": "PR-004", **rows.of("C26/deferred-every-field")}])

    first = run_of(repo, state)
    table = [{"slot": "c1", "n": 1, **rows.of("C26/deferred-every-field")},
             {"slot": "c2", "n": 1, **rows.filler()}, {"slot": "c2", "n": 2, **rows.filler()}]
    frecord(repo, state, table)
    _strip_new(first.new_file("findings.json"))
    assert _findings._run_findings(folders_of(state), "code", 1) is not None
    frecord(repo, state, table)
    _strip_new(first.new_file("findings.json"))
    commit(repo, "second")
    run_of(repo, state)
    frecord(repo, state, [{**table[0], "same_as": "code/001/c1/1"}, *table[1:]])


def test_records_written_after_the_change_load_in_every_reader(
    tmp_path: Path, repo: Path, spec: Path, state: Path,
) -> None:
    """C35. Each reader checks a stored entry's `withheld` names against its own
    list, so a reader left at four names refuses a round, or reads a run as
    unrecorded, once an entry withholds a new field."""
    withheld_off(tmp_path, repo)
    rows = Rows(repo, tmp_path)
    every = rows.of("C26/deferred-every-field")
    withheld = rows.of("C37/accepted")

    reviewed(spec, plan_report(*THREE))
    rrecord(repo, spec, assessed(spec, [{"id": "PR-002", **every}, {"id": "PR-001", **as_round(withheld), "security": True}]))
    path = spec / "findings" / "plan-review" / "001.json"
    record = json.loads(path.read_text())
    assert {e["finding"]: e.get("withheld") for e in record["entries"]}["PR-001"] == ELEVEN
    assert _rounds.round_problem("plan-review", 1, record) is None
    assert _rounds.undecided_majors(spec) == []
    count_plan_corrections(spec, "PR-002")
    reviewed(spec, plan_report(("PR-004", "MAJOR", "open")))
    rrecord(repo, spec, [{"id": "PR-004", **every}])
    published = [f for f in _sources._round_records(spec) if f.get("kind") == "finding"]
    assert any(f.get("withheld") == ELEVEN for f in published)
    assert not any(set(NEW) & set(f) for f in published)

    run = run_of(repo, state)
    frecord(repo, state, [{"slot": "c1", "n": 1, **every},
                          {"slot": "c2", "n": 1, **withheld, "security": True},
                          {"slot": "c2", "n": 2, **rows.filler()}])
    entries = fstored(run)["entries"]
    read = _findings._run_findings(folders_of(state), "code", 1)
    assert read is not None and len(read.findings) == 3
    commit(repo, "second")
    run_of(repo, state)
    frecord(repo, state, [{"slot": "c1", "n": 1, **every, "same_as": "code/001/c1/1"},
                          {"slot": "c2", "n": 1, **rows.filler()}, {"slot": "c2", "n": 2, **rows.filler()}])
    measured = [_sources._finding(e, "code", 1) for e in entries]
    assert all(m is not None for m in measured)
    assert any(m.get("withheld") == EIGHT for m in measured if m)
    assert not any(set(NEW) & set(m) for m in measured if m)


def _skill_rows(path: Path) -> list[dict]:
    """The rows of the first JSON table in a skill's text."""
    text = path.read_text()
    block = text.split("```json\n", 1)[1].split("```", 1)[0]
    return json.loads(block)


def test_the_panel_skills_example_rows_pass_the_judgment_checks(tmp_path: Path) -> None:
    """T030. An agent copies the example in Step 5. If the example's rejected
    row leaves out a field the table needs, every table built from it is
    refused, and the agent learns the fields from the refusal instead."""
    skill = Path(_findings.__file__).parents[1] / "agents" / "skills" / "fanning-out-code-review" / "SKILL.md"
    allowed = {"slot", "n", *_findings.DECISION_FIELDS}
    for entry in _skill_rows(skill):
        assert set(entry) <= allowed, f"the example gives {sorted(set(entry) - allowed)}"
        name = f"{entry['slot']}/{entry['n']}"
        problems, _ = _findings.judgment_problems(tmp_path, name, entry, (), set())
        assert problems == [], problems


def test_an_entry_withheld_before_the_published_list_is_stripped_again(tmp_path: Path) -> None:
    """A round entry withheld under the eight names still holds `origin`,
    `decision`, and `decides`. `withhold_elsewhere` skipped any entry that listed `withheld`
    at all, so a later round marking it again would have left both fields in a
    file the spec store publishes."""
    entry = {"id": "plan-review/001/PR-002", "severity": "MAJOR", "status": "open",
             "disposition": "unverified", "evidence": {"kind": "held"},
             "material": "yes", "decides": "maintainer", "decision": "accept-risk",
             "origin": "base", "security": True, "withheld": list(EIGHT)}
    path = tmp_path / "001.json"
    record = {"entries": [entry]}

    _findings.withhold_elsewhere([(1, path, record)], {entry["id"]},
                                 fields=_findings.PUBLISHED_WITHHELD)

    stored = json.loads(path.read_text())["entries"][0]
    assert stored["withheld"] == ELEVEN
    assert not {"origin", "decision", "decides"} & set(stored)
    assert stored["material"] == "yes"
