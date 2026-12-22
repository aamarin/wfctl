"""What `wfctl measure` reports about plan review and testing review rounds (#1182)."""
from __future__ import annotations

import hashlib
import json
import os
import shutil
from datetime import datetime, timezone
from pathlib import Path

import pytest

from tests.conftest import folders_of
from tests.fixtures.finding_rows import assessed
from tests.test_findings import repo, sha_of, state, withheld_off
from tests.test_findings_measure import a_run, enrolled, found, ts
from tests.test_measure_collect import BRANCH, Branch, _epic, branch
from tests.test_review import git
from tests.test_rounds import (
    THREE, command, decided, fix, plan_report, record, refused, reviewed, spec, tr_report,
)
from wfctl import core
from wfctl._plan_review import identity
from wfctl.evidence import _rounds
from wfctl.evidence._findings import FindingsRefused
from wfctl.evidence._measure import _collect, _records as rec, _sources, _summary
from wfctl.evidence._measure._render import render

__all__ = ["branch", "repo", "spec", "state"]

PLAN = "plan-review.md"


def held(name: str, severity: str = "major", status: str = "open", disposition: str | None = None,
         kind: str = "doc", **extra: object) -> dict:
    """One entry of a round, without the ID that names its round."""
    ref = {"doc": f"plan.md {'a' * 40}", "issue": "#12"}.get(kind, "wfctl/cli.py:1")
    decision = {"disposition": disposition, "evidence": {"kind": kind, "ref": ref}} if disposition else {}
    return {"finding": name, "severity": severity, "status": status, **decision, **extra}


def a_round(folder: Path, number: int, *entries: dict, minute: int, review: str = "plan-review") -> Path:
    """A round file, with nothing left of the report it was recorded from, as
    for every round but the last."""
    path = folder / "findings" / review / f"{number:03d}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({
        "format": "findings 1", "group": f"{review}.md", "run": number, "recorded_at": ts(minute),
        "reports": {f"{review}.md": "0" * 64},
        "entries": [{"id": f"{review}.md/{number:03d}/{e['finding']}", **e} for e in entries]}))
    return path


def a_pass(minute: int, kind: str = "plan") -> dict:
    return {"kind": "review-pass", "id": f"{kind}/{minute}", "ts": ts(minute), "source": "agent",
            "type": kind, "recorded": True}


def records(state: Path, folder: Path, *passes: dict, stored: rec.Records | None = None) -> rec.Records:
    return rec.merge(stored or rec.Records(), [
        enrolled(), *_sources.run_records(folders_of(state)), *_sources.finding_records(folders_of(state), folder), *passes])


def measured(state: Path, folder: Path, *passes: dict, stored: rec.Records | None = None) -> dict:
    return _summary.summarize(records(state, folder, *passes, stored=stored))


def passes(summary: dict) -> dict[str, dict]:
    return {r["name"]: r["dispositions"] for r in summary["reviews"]}


NOT_RECORDED = {"availability": "unavailable", "reason": "not-recorded"}


def test_each_rounds_findings_are_counted_by_what_became_of_them(state: Path, tmp_path: Path) -> None:
    """C22. #1182's fourth criterion."""
    a_round(tmp_path, 1, held("PR-001", "blocker", disposition="applied"), held("PR-002"),
            held("PR-003", "minor", disposition="deferred", kind="issue"), minute=2)
    a_round(tmp_path, 2, held("PR-001", "blocker", "fixed", same_as=f"{PLAN}/001/PR-001"),
            held("PR-002", same_as=f"{PLAN}/001/PR-002"), held("PR-004", status="fixed"),
            held("PR-005", disposition="rejected", kind="code"), minute=12)
    a_run(state, "testing-review", 1, [found("testing-review", 1)], slots=("t1",))

    summary = measured(state, tmp_path, a_pass(1), a_pass(11))

    assert passes(summary)["plan 1"] == {
        "availability": "measured", "round": 1, "raised": 3, "distinct": 3, "repeated": 0,
        "duplicates": 0, "fixed": 0, "unknown_fixed": 0, "undecided": 1, "unknown_decisions": 0,
        "by_disposition": {"applied": 1, "deferred": 1}, "by_evidence": {"doc": 1, "issue": 1}}
    second = passes(summary)["plan 2"]
    assert (second["round"], second["raised"], second["repeated"], second["distinct"]) == (2, 2, 1, 1)
    assert (second["fixed"], second["undecided"]) == (2, 1)
    groups = summary["findings"]["groups"]
    assert (groups[PLAN]["raised"], groups[PLAN]["repeated"]) == (5, 1)
    assert groups[PLAN]["by_disposition"] == {"applied": 1, "deferred": 1, "rejected": 1}
    assert groups["testing-review"]["raised"] == 1 and "undecided" not in groups["testing-review"]


def test_a_pass_nobody_recorded_is_unavailable(state: Path, tmp_path: Path) -> None:
    """C23. Counting it as 0 would say every finding was handled."""
    summary = measured(state, tmp_path, a_pass(1), a_pass(1, "testing"))

    assert passes(summary) == {"plan 1": NOT_RECORDED, "testing 1": NOT_RECORDED}


def damage(path: Path, how: str) -> None:
    table = json.loads(path.read_text())
    if how == "empty":
        path.write_text("")
    elif how == "truncated":
        path.write_text(path.read_text()[:60])
    else:
        table["entries"] = 3 if how == "wrong type" else table["entries"]
        if how in ("status", "disposition", "severity"):
            table["entries"][0][how] = "unheard-of"
        elif how == "no status":
            del table["entries"][0]["status"]
        elif how == "no format":
            del table["format"]
        elif how == "doubled":
            table["entries"].append({**table["entries"][0], "status": "fixed"})
        elif how == "format":
            table["format"] = "findings 9"
        path.write_text(json.dumps(table))
    stamp = datetime(2026, 12, 10, 1, 3, tzinfo=timezone.utc).timestamp()
    os.utime(path, (stamp, stamp))


@pytest.mark.parametrize("how, reason", [
    ("empty", "unparsable"), ("truncated", "unparsable"), ("wrong type", "unparsable"),
    ("format", "unknown-format"), ("status", "invalid-entry"), ("no status", "invalid-entry"),
    ("disposition", "invalid-entry"), ("severity", "invalid-entry"),
    ("no format", "unparsable"), ("doubled", "invalid-entry"),
])
def test_a_round_file_that_cant_be_read_is_unavailable(
    how: str, reason: str, state: Path, tmp_path: Path,
) -> None:
    """C24. The earlier collection's counts must not stand in for it."""
    path = a_round(tmp_path, 1, held("PR-001", disposition="applied"), held("PR-002"), minute=2)
    before = records(state, tmp_path, a_pass(1))
    assert passes(_summary.summarize(before))["plan 1"]["raised"] == 2
    damage(path, how)

    for stored in (None, before):
        summary = measured(state, tmp_path, a_pass(1), stored=stored)
        assert passes(summary)["plan 1"] == {"availability": "unavailable", "reason": reason}
        assert PLAN not in summary["findings"]["groups"]


@pytest.mark.parametrize("change, entry", [
    ({"recorded_at": None}, {}), ({"reports": []}, {}),
    ({}, {"finding": "PR-009"}), ({}, {"severity": "warning"}), ({}, {"same_as": "junk"}),
    ({}, {"security": "yes"}), ({}, {"evidence": {"kind": "none"}}), ({}, {"evidence": {"kind": "code"}}),
    ({}, {"evidence": {"kind": "code", "ref": 7}}), ({}, {"disposition": "deferred"}),
    ({}, {"disposition": "escalated"}), ({}, {"disposition": "applied"}),
    ({}, {"disposition": "applied", "evidence": {"kind": "doc", "ref": "plan.md"}}),
    ({}, {"disposition": "applied", "commits": ["not a commit"]}),
    ({}, {"withheld": ["everything"]}),
], ids=["no time", "reports in a list", "another finding's ID", "a code review's severity",
        "a link to no finding", "a mark in words", "a rejection with no evidence", "no ref",
        "a ref that isn't text", "a deferral with no issue", "an escalated plan finding",
        "a fix with no commit", "a file with no identity", "a commit that isn't one",
        "an unknown withheld field"])
def test_a_round_wfctl_cant_have_written_is_refused_by_every_reader(
    change: dict, entry: dict, repo: Path, spec: Path, state: Path,
) -> None:
    """C70. Recording, status, and measurement each had their own list of checks,
    so one counted a decision with no evidence while another refused the file."""
    reviewed(spec, plan_report(*THREE))
    record(repo, spec, assessed(spec, [decided("PR-002")]))
    path = spec / "findings" / "plan-review" / "001.json"
    table = json.loads(path.read_text()) | change
    table["entries"][1] |= entry
    path.write_text(json.dumps(table))

    assert "001.json" in refused(repo, spec, [])
    with pytest.raises(FindingsRefused):
        _rounds.undecided_majors(spec)
    [kept] = _sources.finding_records(folders_of(state), spec)
    assert (kept["availability"], kept["reason"]) == ("unavailable", "invalid-entry")


def test_every_decision_wfctl_stores_can_be_read_back(
    repo: Path, spec: Path, state: Path, tmp_path: Path,
) -> None:
    """C70. The other outcome: withholding leaves decisions whose details are
    gone, and a deferral can turn out to be a security finding later."""
    withheld_off(tmp_path, repo)
    names = [f"PR-00{n}" for n in range(1, 7)]
    inputs = {"plan.md": identity(spec / "plan.md")}
    reviewed(spec, plan_report(*((name, "MAJOR", "open") for name in names), inputs=inputs))
    (spec / "plan.md").write_text("second\n")
    record(repo, spec, assessed(spec, [
        decided("PR-001", "applied", {"kind": "test"}, security=True, commits=[sha_of(repo)]),
        fix("PR-002", "plan.md", identity(spec / "plan.md"), security=True),
        decided("PR-003", "deferred", {"kind": "issue", "ref": "#12"}, summary="a detail"),
        decided("PR-004", "unverified", {"kind": "held"}, security=True),
        decided("PR-005", "unverified", {"kind": "none"}),
        decided("PR-006", "applied", {"kind": "test", "ref": "tests/test_x.py"}, commits=[sha_of(repo)]),
    ]))
    reviewed(spec, plan_report(("PR-003", "MAJOR", "open"), inputs=inputs))
    record(repo, spec, assessed(spec, [decided("PR-003", "unverified", {"kind": "test"}, security=True)]))

    record(repo, spec, [])

    assert _rounds.undecided_majors(spec) == []
    tables = [r for r in _sources.finding_records(folders_of(state), spec) if r["kind"] == "finding-table"]
    assert [t["availability"] for t in tables] == ["measured", "measured"]
    first = {e["finding"]: e for e in json.loads(
        (spec / "findings" / "plan-review" / "001.json").read_text())["entries"]}
    assert first["PR-003"]["disposition"] == "deferred" and "ref" not in first["PR-003"]["evidence"]


def test_a_summary_and_a_ref_never_reach_the_records(
    repo: Path, spec: Path, state: Path, tmp_path: Path,
) -> None:
    """C25. The records are published with the specs."""
    reviewed(spec, plan_report(*THREE))
    record(repo, spec, assessed(spec, [decided("PR-001", "rejected", {"kind": "code", "ref": "a/private/path.py:1"},
                                summary="words someone typed")]))

    path = tmp_path / "records.jsonl"
    rec.write_records(path, records(state, spec))

    text = path.read_text()
    assert "plan-review.md/001/PR-001" in text
    assert "private" not in text and "someone typed" not in text


def test_a_round_belongs_to_the_pass_before_it_was_recorded(state: Path, tmp_path: Path) -> None:
    """C39. Matching by position would give the first pass the second's round."""
    a_round(tmp_path, 1, held("PR-001"), held("PR-002"), minute=12)
    a_round(tmp_path, 1, held("TR-001"), minute=5, review="testing-review")

    found_passes = passes(measured(state, tmp_path, a_pass(1), a_pass(11), a_pass(4, "testing")))

    assert found_passes["plan 1"] == NOT_RECORDED
    assert found_passes["plan 2"]["raised"] == 2 and found_passes["testing 1"]["raised"] == 1


def test_a_finding_decided_in_a_later_round_isnt_undecided_in_the_total(state: Path, tmp_path: Path) -> None:
    """C41."""
    a_round(tmp_path, 1, held("PR-002"), minute=2)
    a_round(tmp_path, 2, held("PR-002", disposition="deferred", kind="issue",
                              same_as=f"{PLAN}/001/PR-002"), minute=12)

    assert measured(state, tmp_path)["findings"]["groups"][PLAN]["undecided"] == 0


def test_the_total_counts_a_finding_once_by_its_latest_round(state: Path, tmp_path: Path) -> None:
    """C45. The other direction from the test above."""
    a_round(tmp_path, 1, held("PR-001", disposition="applied"),
            held("PR-002", disposition="deferred", kind="issue"), minute=2)
    for number in (2, 3):
        a_round(tmp_path, number, held("PR-001", status="fixed", same_as=f"{PLAN}/{number - 1:03d}/PR-001"),
                held("PR-002", same_as=f"{PLAN}/{number - 1:03d}/PR-002"), minute=number * 10)

    group = measured(state, tmp_path)["findings"]["groups"][PLAN]

    assert (group["fixed"], group["undecided"]) == (1, 1)


@pytest.mark.parametrize("second, fixed, undecided", [
    (held("PR-007", disposition="rejected", kind="code"), 0, 0),
    (held("PR-007"), 0, 1),
    (held("PR-007", status="fixed"), 1, 0),
], ids=["decided", "undecided", "fixed"])
def test_a_finding_raised_again_under_a_new_id_counts_once(
    second: dict, fixed: int, undecided: int, state: Path, tmp_path: Path,
) -> None:
    """C56. `same_as` links the two, so the later round says what became of
    the defect. Counting by ID left the first one undecided for good."""
    a_round(tmp_path, 1, held("PR-002"), minute=2)
    a_round(tmp_path, 2, {**second, "same_as": f"{PLAN}/001/PR-002"}, minute=12)

    group = measured(state, tmp_path)["findings"]["groups"][PLAN]

    assert (group["distinct"], group["fixed"], group["undecided"]) == (1, fixed, undecided)


@pytest.mark.parametrize("last, fixed", [
    (held("PR-002", disposition="rejected", kind="code"), 0), (held("PR-002", status="fixed"), 1),
], ids=["decided", "fixed"])
def test_a_damaged_round_doesnt_split_a_finding_in_two(
    last: dict, fixed: int, state: Path, tmp_path: Path,
) -> None:
    """C62. The last round links to the damaged one, so following `same_as`
    alone left the first round's entry undecided for good."""
    a_round(tmp_path, 1, held("PR-002"), minute=2)
    damage(a_round(tmp_path, 2, held("PR-002", same_as=f"{PLAN}/001/PR-002"), minute=12), "truncated")
    a_round(tmp_path, 3, {**last, "same_as": f"{PLAN}/002/PR-002"}, minute=22)

    group = measured(state, tmp_path)["findings"]["groups"][PLAN]

    assert (group["fixed"], group["undecided"]) == (fixed, 0)


def test_a_confirmed_finding_counts_once_across_a_damaged_round(state: Path, tmp_path: Path) -> None:
    """C62. The security counts follow the same links."""
    confirmed = held("PR-002", security=True, vulnerability="confirmed")
    a_round(tmp_path, 1, confirmed, minute=2)
    damage(a_round(tmp_path, 2, held("PR-002"), minute=12), "truncated")
    a_round(tmp_path, 3, {**confirmed, "same_as": f"{PLAN}/002/PR-002"}, minute=22)

    assert measured(state, tmp_path)["findings"]["security"]["confirmed"] == 1


def test_a_rejected_duplicate_leaves_the_original_undecided(state: Path, tmp_path: Path) -> None:
    """C56. Both are in one round, so neither is later than the other."""
    a_round(tmp_path, 1, held("PR-004"), held("PR-009", disposition="rejected", kind="code",
                                              same_as=f"{PLAN}/001/PR-004"), minute=2)

    assert measured(state, tmp_path)["findings"]["groups"][PLAN]["undecided"] == 1


def test_a_readable_round_wins_over_a_damaged_one_in_the_same_window(state: Path, tmp_path: Path) -> None:
    """C44. The damaged file is the later of the two, so taking the latest
    file would lose the recorded round."""
    a_round(tmp_path, 1, held("PR-001"), minute=2)
    damage(a_round(tmp_path, 2, held("PR-001"), minute=2), "truncated")

    summary = measured(state, tmp_path, a_pass(1))

    assert passes(summary)["plan 1"]["round"] == 1


def test_a_security_finding_in_a_round_counts_under_no_slot(state: Path, tmp_path: Path) -> None:
    """C22. A round has no reviewer slots, and `None` isn't one."""
    a_round(tmp_path, 1, held("PR-001", disposition="unverified", kind="test", security=True), minute=2)

    raised = measured(state, tmp_path)["findings"]["security"]["raised"]

    assert raised == {"per_run": {f"{PLAN}/1": 1}, "per_slot": {}}


def test_a_fixed_security_finding_isnt_raised_again(state: Path, tmp_path: Path) -> None:
    """C57. A report carries each fixed finding forward, and every round it was
    carried through counted it as raised and as unclassified."""
    a_round(tmp_path, 1, held("PR-001", "blocker", security=True), minute=2)
    for number in (2, 3):
        a_round(tmp_path, number, held("PR-001", "blocker", "fixed", security=True,
                                       same_as=f"{PLAN}/{number - 1:03d}/PR-001"), minute=number * 10)

    security = measured(state, tmp_path)["findings"]["security"]

    assert security["raised"]["per_run"] == {f"{PLAN}/1": 1}
    assert security["unknown_classification"] == 1


def test_a_round_with_no_findings_measures_as_none_raised(state: Path, tmp_path: Path) -> None:
    """C31."""
    a_round(tmp_path, 1, minute=2)

    counts = passes(measured(state, tmp_path, a_pass(1)))["plan 1"]

    assert (counts["availability"], counts["raised"], counts["undecided"]) == ("measured", 0, 0)


def test_the_report_shows_each_round_once_one_is_recorded(state: Path, tmp_path: Path) -> None:
    """C22, C23."""
    assert "## Review rounds" not in render(measured(state, tmp_path, a_pass(1)))
    a_round(tmp_path, 1, held("PR-001", disposition="applied"), held("PR-002"), minute=12)

    shown = render(measured(state, tmp_path, a_pass(1), a_pass(11)))

    assert "| plan 1 | unavailable | unavailable | unavailable | unavailable | not-recorded |" in shown
    assert "| plan 2 | 2 | 0 | 0 | 1 | 1 applied |" in shown


def test_a_collection_reads_the_branchs_own_rounds(branch: Branch) -> None:
    """C22. The reader is no use until `wfctl measure` hands it the folder."""
    a_round(branch.folder, 1, held("PR-001"), minute=2)

    summary = _collect.collect(branch.repo, BRANCH).summary

    assert summary["findings"]["groups"][PLAN]["undecided"] == 1


# --- the round recorder's own evidence (#1038) ------------------------------------

ROUND_EVENT_FIELDS = {"ts", "event", "review", "round", "created", "recorded_at", "checksum", "decisions",
                      "rewrote"}


def own_log(repo: Path) -> Path:
    """The branch's own event log, where the CLI writes."""
    return core.resolve_agent_dir(repo, git(repo, "branch", "--show-current")) / "events.jsonl"


def round_events(repo: Path) -> list[dict]:
    log = own_log(repo)
    lines = log.read_text().splitlines() if log.is_file() else []
    return [e for e in map(json.loads, lines) if e.get("event") == "review-round"]


def test_saving_a_round_logs_who_created_it_and_a_refused_save_logs_nothing(
    repo: Path, spec: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C15, for O17. In a spec folder siblings share, the branch's own event log
    is the only evidence that a round is its own. A re-record must say it didn't
    create the round, or it would read as a second creation, and the event must
    carry no path or typed text, since the records built from it are published
    with the specs."""
    reviewed(spec, plan_report(*THREE))
    saved = spec / "findings" / "plan-review" / "001.json"

    code, said = command(repo, monkeypatch, "--report", "plan-review", table=assessed(spec, [decided("PR-001")]))
    assert code == 0, said
    first_checksum = hashlib.sha256(saved.read_bytes()).hexdigest()
    recorded_at = json.loads(saved.read_text())["recorded_at"]
    code, said = command(repo, monkeypatch, "--report", "plan-review", table=[decided("PR-001")])
    assert code == 0, said
    code, said = command(repo, monkeypatch, "--report", "plan-review", table=[decided("PR-009")])
    assert code == 1, said

    found = round_events(repo)
    assert [(e["review"], e["round"], e["created"], e["recorded_at"]) for e in found] == [
        ("plan-review", 1, True, recorded_at), ("plan-review", 1, False, recorded_at)]
    assert found[0]["checksum"] == first_checksum
    assert found[1]["checksum"] == hashlib.sha256(saved.read_bytes()).hexdigest()
    assert all(set(e) == ROUND_EVENT_FIELDS for e in found)
    # The first save wrote all three entries, and the re-record decided only
    # PR-001 again and carried the other two unchanged.
    entries = {e["finding"]: _rounds.entry_digest(e) for e in json.loads(saved.read_text())["entries"]}
    assert sorted(found[0]["decisions"]) == sorted(entries.values())
    assert (found[1]["decisions"], found[1]["rewrote"]) == ([entries["PR-001"]], [])


def test_a_round_is_saved_with_the_warning_when_the_branchs_state_folder_cant_be_made(
    repo: Path, spec: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Saving a round needed no state folder before the round event, so a
    state folder wfctl can't create must cost the event and not the round.
    The command made the folder before saving, and the error ended it with
    no round and no warning (CodeRabbit on #1350)."""
    folder = core.resolve_agent_dir(repo, git(repo, "branch", "--show-current"), create=False)
    if folder.is_dir():
        shutil.rmtree(folder)
    folder.parent.mkdir(parents=True, exist_ok=True)
    # A file where the folder goes refuses it whoever runs the test, where a
    # read-only parent doesn't stop root.
    folder.write_text("")
    reviewed(spec, tr_report(("TR-001", "MAJOR", "open")), "testing-review")

    code, said = command(repo, monkeypatch, "--report", "testing-review", table=assessed(spec, [], "testing-review"))

    assert code == 0, said
    assert (spec / "findings" / "testing-review" / "001.json").is_file()
    assert "⚠ round 001 is saved" in said


def test_a_round_whose_event_cant_be_written_is_saved_and_reads_unknown(
    repo: Path, spec: Path, state: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C14, for O16. The round is already saved when the log refuses the event,
    so failing the command would invite a re-record that changes nothing. The
    agent has to hear that the round's ownership will read as unknown, since
    nothing else on screen says so, and a shared folder's measurement must not
    read the round as the branch's."""
    # A directory refuses an append whoever runs the test, where a read-only
    # file doesn't stop root.
    own_log(repo).mkdir(parents=True)
    reviewed(spec, tr_report(("TR-001", "MAJOR", "open")), "testing-review")

    code, said = command(repo, monkeypatch, "--report", "testing-review", table=assessed(spec, [], "testing-review"))

    assert code == 0, said
    assert (spec / "findings" / "testing-review" / "001.json").is_file()
    assert "✓ recorded 1 findings for testing-review round 001" in said
    assert ("⚠ round 001 is saved, but wfctl couldn't log it to this branch, so in a shared spec "
            "folder its ownership may read as unknown") in " ".join(said.split())
    start = _sources.event_records([{"ts": "2000-01-01T00:00:00Z", "event": "start", "step": "plan"}])
    summary = _summary.summarize(rec.merge(rec.Records(), [
        enrolled(), *start, *_sources.finding_records(folders_of(state), spec)]), shared=True)
    assert [(r["review"], r["round"], r["ownership"]) for r in summary["rounds"]] == [
        ("testing-review", 1, {"mark": "unknown", "reason": "no-round-event"})]


def test_a_round_the_cli_saves_in_a_shared_folder_reads_confirmed_once(
    branch: Branch, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C30, for O34. The recorder writes the event and the measurement reads it,
    so the two have to agree on the round's `recorded_at` and on what a
    re-record means. A re-record that read as a second creation would leave the
    round unknown, and one that counted again would double its findings."""
    epic = _epic(branch)
    reviewed(epic, tr_report(("TR-001", "MAJOR", "open")), "testing-review")

    for _ in range(2):
        code, said = command(branch.repo, monkeypatch, "--report", "testing-review", table=assessed(epic, [], "testing-review"))
        assert code == 0, said
        assert "⚠" not in said

    assert [e["created"] for e in round_events(branch.repo)] == [True, False]
    summary = _collect.collect(branch.repo, BRANCH).summary
    assert summary["ownership"]["shared"] is True
    assert [(r["review"], r["round"], r["ownership"]) for r in summary["rounds"]] == [
        ("testing-review", 1, {"mark": "confirmed"})]
    assert summary["ownership"]["confirmed"]["findings"] == 1
    assert summary["findings"]["groups"]["testing-review.md"]["raised"] == 1


def test_a_round_its_own_event_confirms_isnt_left_out_when_that_event_is_the_first_record(
    branch: Branch, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C41, for O1 and O34. The recorder reads the round's `recorded_at` before
    it writes the event, and both are kept to the second, so the event can fall
    a second later. With the transcripts gone and no commit yet, that event was
    the branch's first record, the round fell before it, and the round was left
    out as inherited although its own event confirms it."""
    epic = _epic(branch)
    reviewed(epic, tr_report(("TR-001", "MAJOR", "open")), "testing-review")
    for log in branch.logs.glob("*.jsonl"):
        log.unlink()
    git(branch.repo, "reset", "-q", "--hard", "main")
    earlier = datetime.fromtimestamp(datetime.now(timezone.utc).timestamp() - 1, timezone.utc)
    monkeypatch.setattr("wfctl._review.utc_now", lambda: earlier.strftime("%Y-%m-%dT%H:%M:%SZ"))

    code, said = command(branch.repo, monkeypatch, "--report", "testing-review", table=assessed(epic, [], "testing-review"))
    assert code == 0, said

    summary = _collect.collect(branch.repo, BRANCH).summary
    assert summary["inherited"]["rounds"] == 0
    assert [(r["review"], r["round"], r["ownership"]) for r in summary["rounds"]] == [
        ("testing-review", 1, {"mark": "confirmed"})]
    assert summary["ownership"]["confirmed"]["findings"] == 1


# --- each decision is the branch's only on its own saves' evidence (#1038) ---------


def save_as(repo: Path, folder: Path, who: str, table: list[dict]) -> None:
    """A save by `who`, which logs to that branch's own state folder, as a
    sibling's `wfctl review findings` would."""
    path = repo.parent / f"{who}-table.json"
    path.write_text(json.dumps(assessed(folder, table)))
    _rounds.record_round(repo, folder, "plan-review", path, core.resolve_agent_dir(repo, who))


def plan_group(summary: dict) -> dict:
    return summary["findings"]["groups"][PLAN]


def test_a_siblings_decision_carried_by_the_branchs_later_save_stays_unknown(
    branch: Branch, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C54, for O38. Security run 009 s2 F1. The branch created round 1, a
    sibling saved it again with its own decision, and the branch saved it a
    third time without restating that decision. The file then matched the
    branch's latest save, so the round read as the branch's and the
    sibling's decision counted with it. Each decision now needs a save of
    the branch's own to have written it."""
    from tests.test_measure_collect import SIBLING
    epic = _epic(branch)
    reviewed(epic, plan_report(*THREE))
    monkeypatch.chdir(branch.repo)

    save_as(branch.repo, epic, BRANCH, [decided("PR-001")])
    save_as(branch.repo, epic, SIBLING, [decided("PR-002", "deferred", {"kind": "issue", "ref": "#12"})])
    save_as(branch.repo, epic, BRANCH, [])

    group = plan_group(_collect.collect(branch.repo, BRANCH).summary)
    assert group["by_disposition"] == {"rejected": 1}
    assert group["undecided"] == 1
    assert group.get("unknown_decisions") == 1


def test_the_branchs_own_decision_survives_a_siblings_save_that_left_it_alone(
    branch: Branch, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C55, for O38. Ownership is kept when a decision is carried forward
    unchanged, whoever's save carried it."""
    from tests.test_measure_collect import SIBLING
    epic = _epic(branch)
    reviewed(epic, plan_report(*THREE))
    monkeypatch.chdir(branch.repo)

    save_as(branch.repo, epic, BRANCH, [decided("PR-001")])
    save_as(branch.repo, epic, SIBLING, [decided("PR-002", "deferred", {"kind": "issue", "ref": "#12"})])

    group = plan_group(_collect.collect(branch.repo, BRANCH).summary)
    assert group["by_disposition"] == {"rejected": 1}
    assert group.get("unknown_decisions") == 1


def test_wfctls_own_withholding_keeps_the_branchs_earlier_decision_its_own(
    tmp_path: Path, branch: Branch, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C58, for O38. Security run 009 s1 F2. A later save that marks a finding
    security strips the earlier round, and no event logged that rewrite, so
    the branch's own earlier round read as changed by someone else. The save
    now logs each entry it rewrites, before and after."""
    epic = _epic(branch)
    withheld_off(tmp_path, branch.repo)
    reviewed(epic, plan_report(*THREE))
    monkeypatch.chdir(branch.repo)
    save_as(branch.repo, epic, BRANCH, [decided("PR-001")])
    reviewed(epic, plan_report(*THREE, ("PR-004", "MINOR", "open")))

    save_as(branch.repo, epic, BRANCH, [decided("PR-001", "unverified", {"kind": "test"}, security=True)])

    summary = _collect.collect(branch.repo, BRANCH).summary
    [first] = [r for r in summary["rounds"] if r["round"] == 1]
    assert first["ownership"] == {"mark": "confirmed"}
    assert first["by_disposition"] == {"rejected": 1}
    assert first.get("unknown_decisions", 0) == 0


@pytest.mark.parametrize("first, owned", [
    pytest.param(BRANCH, True, id="branch-decided-it"),
    pytest.param("sibling", False, id="sibling-decided-it"),
])
def test_withholding_a_carried_decision_in_the_same_round_keeps_its_owner(
    tmp_path: Path, branch: Branch, monkeypatch: pytest.MonkeyPatch, first: str, owned: bool,
) -> None:
    """C70, for O38 and FR-003. CodeRabbit r5018424150. A later save of the
    same round linked a new security finding to one it left out, so wfctl
    withheld the carried entry. The carried entry was a shallow copy of the
    stored one, and withholding it stripped the stored entry's `evidence.ref`
    too. The save then logged the rewrite from an already stripped entry, so
    nothing tied the earlier decision to the withheld one, and the branch's
    own decision read as unknown. A sibling's decision stays unknown, and the
    withheld ref is kept out of every file the measurement writes."""
    from tests.test_measure_collect import SIBLING
    who = SIBLING if first == "sibling" else BRANCH
    epic = _epic(branch)
    withheld_off(tmp_path, branch.repo)
    reviewed(epic, plan_report(*THREE))
    monkeypatch.chdir(branch.repo)
    save_as(branch.repo, epic, BRANCH, [])
    save_as(branch.repo, epic, who, [decided("PR-001", "deferred", {"kind": "issue", "ref": "#9912"})])

    save_as(branch.repo, epic, BRANCH, [decided(
        "PR-002", "unverified", {"kind": "test"}, security=True, same_as="PR-001")])

    stored = json.loads((epic / "findings" / "plan-review" / "001.json").read_text())
    [carried] = [e for e in stored["entries"] if e["finding"] == "PR-001"]
    assert "ref" not in carried.get("evidence", {})
    collected = _collect.collect(branch.repo, BRANCH)
    group = plan_group(collected.summary)
    assert group.get("unknown_decisions", 0) == (0 if owned else 1)
    assert ("deferred" in group["by_disposition"]) is owned
    for written in collected.folder.glob("measurement*"):
        assert "#9912" not in written.read_text()


def test_a_round_whose_stored_record_is_damaged_stays_in_the_saved_report_as_unknown(
    branch: Branch, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C67, for FR-010. Code run 008 c1/2, c2/1, and c3/1. A round whose table
    line in the records file is damaged, with its round file gone, kept its
    findings out of the confirmed figures (C65). But the ownership block
    counted unknown rounds from tables only, so `measurement.md` printed no
    unknown-ownership line and no row for the round, and the only sign of it
    was a warning in the terminal that ran the measurement. Someone reading
    the saved report took the measurement as complete."""
    epic = _epic(branch)
    monkeypatch.chdir(branch.repo)
    reviewed(epic, plan_report(*THREE))
    save_as(branch.repo, epic, BRANCH, [decided("PR-001")])
    (epic / "plan.md").write_text("# Plan\n")
    reviewed(epic, plan_report(("PR-001", "BLOCKER", "open"), ("PR-002", "MAJOR", "fixed"),
                               ("PR-003", "MINOR", "open"), ("PR-004", "MINOR", "open"),
                               inputs={"plan.md": identity(epic / "plan.md")}))
    (epic / "plan.md").write_text("# Plan\n\nPR-002 fixed.\n")
    save_as(branch.repo, epic, BRANCH,
            [decided("PR-001"), fix("PR-002", "plan.md", identity(epic / "plan.md"))])
    folder = _collect.collect(branch.repo, BRANCH).folder

    (epic / "findings" / "plan-review" / "002.json").unlink()
    records = folder / "measurement-records.jsonl"
    lines = records.read_text().splitlines()
    second = [i for i, line in enumerate(lines)
              if '"kind": "finding-table"' in line and '"run": 2,' in line]
    assert len(second) == 1
    lines[second[0]] = lines[second[0]][:-1]
    records.write_text("\n".join(lines) + "\n")
    collected = _collect.collect(branch.repo, BRANCH)
    summary, report = collected.summary, (folder / "measurement.md").read_text()
    ownership, group = summary["ownership"], plan_group(summary)

    assert any("couldn't be read" in warning for warning in collected.warnings)
    # The confirmed figures are round 1's alone, as they were before the report showed round 2.
    assert ownership["confirmed"]["rounds"] == 1
    assert ownership["confirmed"]["findings"] == 3
    assert ownership["confirmed"]["by_disposition"] == {"rejected": 1}
    assert (group["fixed"], group["unknown_fixed"], group["unknown"]) == (0, 1, 1)
    # Round 2 is counted once, as unknown, and its new finding and its fix once each.
    assert ownership["unknown"] == {"reviews": 0, "rounds": 1}
    assert ownership["range"]["rounds"] == [1, 2]
    assert ownership["range"]["findings"] == [3, 4]
    assert [(r["review"], r["round"], r["ownership"]) for r in summary["rounds"]] == [
        ("plan-review", 1, {"mark": "confirmed"}),
        ("plan-review", 2, {"mark": "unknown", "reason": "no-round-record"})]
    assert sum(r.get("unknown_fixed") or 0 for r in summary["rounds"]) == group["unknown_fixed"]
    # The saved report, which outlives the terminal, says so.
    assert ("Unknown ownership: 1 round in the shared spec folder has no evidence tying it to this "
            "branch, and the confirmed figures leave it out. Counting it, findings would be 4 "
            "instead of 3.") in report
    assert any(line.startswith("| plan-review 2 (unknown ownership) |") and "(+1 unknown)" in line
               for line in report.splitlines())


@pytest.mark.parametrize("how, reason", [("truncated", "unparsable"), ("format", "unknown-format")],
                         ids=["a damaged file", "an unsupported format"])
@pytest.mark.parametrize("carried", [False, True], ids=["fixed once", "carried into a later round"])
def test_a_fix_stored_from_a_round_that_cant_be_read_now_counts_as_unknown(
    how: str, reason: str, carried: bool, branch: Branch, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C68, for FR-022. A round file that can't be read now, because it's
    damaged or was written in a format this wfctl doesn't read, kept its
    stored findings out of every figure, so in a shared folder the fix
    recorded in it was dropped instead of counting as unknown. The fix now
    counts as an unknown fix, once even when a later round carries it
    forward, and the round's row keeps saying why it can't be read."""
    from tests.test_review import commit
    epic = _epic(branch)
    monkeypatch.chdir(branch.repo)
    reviewed(epic, plan_report(*THREE))
    save_as(branch.repo, epic, BRANCH, [decided("PR-001")])
    (epic / "plan.md").write_text("# Plan\n")
    def later() -> str:
        return plan_report(("PR-001", "BLOCKER", "open"), ("PR-002", "MAJOR", "fixed"),
                           ("PR-003", "MINOR", "open"), inputs={"plan.md": identity(epic / "plan.md")})
    reviewed(epic, later())
    (epic / "plan.md").write_text("# Plan\n\nPR-002 fixed.\n")
    sha = commit(branch.repo, "plan-fix.txt")
    save_as(branch.repo, epic, BRANCH,
            [decided("PR-001"), fix("PR-002", "plan.md", identity(epic / "plan.md"), commits=[sha])])
    if carried:
        reviewed(epic, later())
        save_as(branch.repo, epic, BRANCH, [decided("PR-001")])
        assert [r["round"] for r in _collect.collect(branch.repo, BRANCH).summary["rounds"]] == [1, 2, 3]
    readable = _collect.collect(branch.repo, BRANCH).summary

    path = epic / "findings" / "plan-review" / "002.json"
    if how == "truncated":
        path.write_text(path.read_text()[:60])
    else:
        path.write_text(json.dumps({**json.loads(path.read_text()), "format": "findings 9"}))
    summary = _collect.collect(branch.repo, BRANCH).summary
    group, ownership = plan_group(summary), summary["ownership"]

    assert (group["fixed"], group["unknown_fixed"]) == (0, 1)
    assert group["unknown_effort"] == readable["findings"]["groups"][PLAN]["unknown_effort"] == 1
    assert {(r["round"], r.get("reason")) for r in summary["rounds"]
            if r["availability"] == "unavailable"} == {(2, reason)}
    # Raised findings and the confirmed figures keep their own rules: the
    # unreadable round's findings reach neither. A damaged file loses the
    # time that ties the round to its event, so the round reads unknown.
    assert group["unknown"] == 0
    assert ownership["confirmed"]["findings"] == 3
    assert ownership["unknown"] == {"reviews": 0, "rounds": 1 if how == "truncated" else 0}
