"""The summary. It's rebuilt from the records file alone, so a delivery's
figures can be reproduced after its logs and state folder are gone."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest

from wfctl.evidence._measure import _records as rec
from wfctl.evidence._measure import _render, _sources, _summary

T = "2026-12-10T01:{:02d}:00Z"


def make(*records: dict) -> rec.Records:
    return rec.merge(rec.Records(), records)


def enrollment(start: str | None = None, end: str | None = None) -> dict:
    return {"kind": "enrollment", "id": f"label/{start}", "ts": start, "source": "label",
            "start": start, "end": end}


def extraction(minute: int = 30, bundle: str = "aaa", trunk: str | None = "cfg1") -> dict:
    return {"kind": "extraction", "id": T.format(minute), "ts": T.format(minute), "source": "wfctl",
            "branch": "7-measured", "head": "f00", "cutoff": T.format(minute), "extractor": "wfctl 1.0",
            "layers": {"base": {"wfctl_version": "1.0", "content_hash": bundle}}, "trunk_config": trunk}


def call(message_id: str, minute: int, *, output: int = 10, role: str = "coordinator",
         turn: int | None = 1, model: str = "claude-opus-5-5", session: str = "s1",
         **more: object) -> dict:
    record = {"kind": "call", "id": message_id, "ts": T.format(minute), "source": "agent",
              "session": session, "role": role, "subagent": None if role == "coordinator" else "a1",
              "turn": turn if role == "coordinator" else None, "model": model, "requested": None,
              "review": False, "verify": False, "commit": False, "writes": False,
              "measurement": False, "input": 1, "cache_write": 2, "cache_read": 3, "output": output}
    return {**record, **more}


def prompt(minute: int, turn: int, wait: float | None = None, session: str = "s1") -> dict:
    return {"kind": "prompt", "id": f"{session}/{T.format(minute)}", "ts": T.format(minute),
            "source": "agent", "session": session, "sender": "person", "origin": "recorded",
            "wait_s": wait, "turn": turn}


def event(minute: int, name: str, **fields: object) -> dict:
    return {"ts": T.format(minute), "event": name, **fields}


def test_the_summary_rebuilds_from_the_records_file_alone(tmp_path: Path) -> None:
    """C3, and C13 for #1180: the activity rules read review runs, reports, and
    fix commits, so a rebuild has to find all of them in the records file, and
    classifying must leave that file as it was."""
    import copy
    fix = {"kind": "commit", "id": "abc", "ts": T.format(5), "source": "git", "sha": "abc",
           "corrects": True}
    records = make(*mixed(fix, call("m6", 5, commit=True)),
                   *_sources.event_records([event(9, "verify", kind="full", exit=0)]))
    before = copy.deepcopy(records.by_id)
    path = tmp_path / "measurement-records.jsonl"
    rec.write_records(path, records)

    first = _summary.summarize(records)
    again = _summary.summarize(rec.read_records(path))

    assert records.by_id == before
    assert first["values"]["tokens.output"]["value"] == 41
    assert again["breakdowns"]["stage"] == first["breakdowns"]["stage"]
    assert again["intervals"] == first["intervals"] == [
        {"start": None, "end": None, "cutoff": T.format(30), "source": "label", "calls": 6}]
    assert again["digest"] == first["digest"]
    assert _summary.summarize(make(*records.by_id.values(), call("m7", 3)))["digest"] != first["digest"]


def test_another_agents_records_are_summarized_the_same_way() -> None:
    """C5. A second agent adds a reader and changes nothing downstream."""
    claude = [enrollment(), extraction(), prompt(0, 1), call("m1", 1)]
    other = [{**r, "source": "other-agent"} for r in claude]

    assert (_summary.summarize(make(*other))["values"]
            == _summary.summarize(make(*claude))["values"])


def test_the_summary_names_the_method_and_marks_a_changed_bundle() -> None:
    """C11. #1065 lost the earlier bundle hash to a reinstall."""
    host = {"kind": "host", "id": "2.1.341", "ts": None, "source": "agent", "version": "2.1.341"}
    one = _summary.summarize(make(enrollment(), extraction(), host, call("m1", 1)))["identity"]
    two = _summary.summarize(make(enrollment(), extraction(10, "aaa"), extraction(20, "bbb"),
                                  call("m1", 1)))["identity"]

    assert one["extractor"] == "wfctl 1.0"
    assert one["agents"] == ["2.1.341"]
    assert (one["skills"]["value"], one["skills"]["availability"]) == ("aaa", "measured")
    assert one["trunk_config"]["value"] == "cfg1"
    assert two["skills"]["availability"] == "partial"


def test_a_checkpoint_at_the_end_of_a_turn_counts_only_its_own_share_as_measuring() -> None:
    """C23. #1180's own branch read 0 output at a checkpoint, because the turn
    that ran `wfctl measure` held all 81 of its calls and every one counted as
    measuring."""
    summary = _summary.summarize(make(
        enrollment(), prompt(0, 1), call("m1", 1, output=10), call("m2", 3, output=20),
        call("m3", 6, output=5, measurement=True)))

    assert summary["values"]["tokens.output"]["value"] == 30
    assert summary["values"]["calls"]["value"] == 2
    assert summary["values"]["agent_time"]["value"] == 3 * 60
    assert summary["values"]["measuring_time"]["value"] == 3 * 60


def test_the_three_time_values_count_what_the_contract_lists() -> None:
    """C38. Agent time runs from a prompt to the agent's last call, waiting from
    its last message to the next prompt, and a run that never completed has no
    elapsed time."""
    run = {"kind": "review-run", "id": "code/1", "ts": T.format(2), "source": "review",
           "group": "code", "run": 1, "started": T.format(2), "completed": T.format(8)}
    unfinished = {**run, "id": "code/2", "run": 2, "completed": None}
    values = _summary.summarize(make(
        enrollment(), prompt(0, 1), call("m1", 1), call("m2", 4),
        prompt(10, 2, wait=360.0), call("m3", 11, turn=2), run, unfinished))["values"]

    assert values["agent_time"]["value"] == 4 * 60 + 60
    assert values["waiting_time"]["value"] == 360
    assert (values["review_time"]["value"], values["review_time"]["availability"]) == (360, "partial")


def test_tokens_break_down_with_compaction_and_measuring_apart() -> None:
    """C39."""
    compaction = {"kind": "compaction", "id": "s1/x", "ts": T.format(9), "source": "agent",
                  "session": "s1", "recorded": True, "model": "claude-haiku-5-5",
                  "input": 0, "cache_write": 0, "cache_read": 0, "output": 700}
    summary = _summary.summarize(make(
        enrollment(), prompt(0, 1),
        *_sources.event_records([event(0, "start", step="implement")]),
        call("m1", 1, output=1), call("m2", 2, output=2, role="subagent", review=True),
        call("m3", 3, output=4, verify=True, model="claude-haiku-5-5"),
        call("m4", 4, output=8, measurement=True, turn=2), compaction))
    by = summary["breakdowns"]

    assert {k: v["output"] for k, v in by["stage"].items()} == {
        "implementation": 1, "review": 2, "verification": 4}
    assert {k: v["output"] for k, v in by["role"].items()} == {"coordinator": 5, "subagent": 2}
    assert {k: v["output"] for k, v in by["model"].items()} == {
        "claude-opus-5-5": 3, "claude-haiku-5-5": 4}
    assert by["measuring"]["output"] == 8
    assert by["compaction"]["output"] == 700
    assert summary["values"]["tokens.output"]["value"] == 7


def test_the_outcome_lists_what_wfctl_recorded() -> None:
    """C12."""
    events = _sources.event_records([
        event(1, "verify", kind="light", exit=1, sha="abc", failed=["pytest -q secret"]),
        event(2, "review-complete", group="code", run=1, head="abc"),
        event(3, "review-sign-off", sha="abc"),
        event(4, "sign-off", reason="fine by me"),
        event(5, "review-agent-sign-off", sha="def")])
    report = {"kind": "review-report", "id": "code/1/c1", "ts": T.format(2), "source": "review",
              "group": "code", "run": 1, "slot": "c1", "relayed": False, "verdict": "changes",
              "severities": {"major": 1}}
    pr = {"kind": "event", "id": "pr/12", "ts": T.format(6), "source": "tracker", "event": "pr-open",
          "number": 12}

    outcome = _summary.summarize(make(enrollment(), *events, report, pr))["outcome"]

    assert [(v["verify_kind"], v["exit"]) for v in outcome["verify"]] == [("light", 1)]
    assert [v["verdict"] for v in outcome["verdicts"]] == ["changes"]
    assert [s["by"] for s in outcome["sign_offs"]] == ["person", "person", "agent"]
    assert outcome["pr"] == {"value": 12, "availability": "measured"}


def test_the_outcome_lists_each_authorization_with_its_reason(tmp_path: Path) -> None:
    """C33 for #1207. The reasons show why one delivery wasn't enough, so this is
    the one typed reason the records keep. Both were approved in the same second,
    and each still appears once when the events are read again."""
    typed = [
        event(3, "review-authorize", authorization=1, delivery=2, added=0, reason="next | story",
              approved="prompt", counts={"code": 4}, earlier={"1-old": {"code": 4}}, branch="7-measured"),
        event(3, "review-authorize", authorization=2, delivery=2, added=3, reason="two\nlines",
              approved="terminal", counts={"code": 8}, branch="7-measured"),
        event(4, "sign-off", reason="the secret plan")]
    path = tmp_path / "measurement-records.jsonl"
    rec.write_records(path, make(enrollment(), *_sources.event_records(typed)))
    records = rec.merge(rec.read_records(path), _sources.event_records(typed))

    summary = _summary.summarize(records)

    assert summary["outcome"].get("authorizations") == [
        {"ts": T.format(3), "delivery": 2, "added": 0, "reason": "next | story", "approved": "prompt"},
        {"ts": T.format(3), "delivery": 2, "added": 3, "reason": "two\nlines", "approved": "terminal"}]
    report = _render.render(summary)
    assert f"| {T.format(3)} | 2 | opened | next \\| story | prompt |" in report
    assert f"| {T.format(3)} | 2 | 3 | two lines | terminal |" in report
    assert "secret plan" not in str(records.by_id) + report


def test_an_authorization_run_again_after_a_failed_save_is_listed_once() -> None:
    """The log is written before the record, so a failed save leaves an event whose
    number the next run uses again. Two issues can each have a number 1."""
    events = _sources.event_records([
        event(3, "review-authorize", issue="7", authorization=1, delivery=1, added=2, reason="failed"),
        event(4, "review-authorize", issue="7", authorization=1, delivery=2, added=0, reason="saved"),
        event(5, "review-authorize", issue="8", authorization=1, delivery=1, added=1, reason="other")])

    outcome = _summary.summarize(make(enrollment(), *events))["outcome"]

    assert [a["reason"] for a in outcome["authorizations"]] == ["saved", "other"]


def test_a_branch_with_no_authorization_reports_none() -> None:
    """C33. Most branches have none, and the report doesn't add an empty table."""
    summary = _summary.summarize(make(enrollment(), extraction()))

    assert summary["outcome"].get("authorizations") == []
    assert "More review" not in _render.render(summary)


def test_no_record_holds_a_command_or_a_reason_someone_typed() -> None:
    """C23, for the event log: the files are published with the specs."""
    records = _sources.event_records([
        event(1, "verify", kind="full", exit=1, failed=["curl -H 'token: abc' /Users/x"]),
        event(2, "sign-off", reason="the secret plan"),
        event(3, "blocked", action="push", reason="refused /home/x"),
        event(4, "session-restart-send", text="/Users/x/notes", exit=0)])

    text = str(records)

    assert not any(leak in text for leak in ("token", "/Users", "/home", "secret plan"))


def test_session_start_end_and_restarts_have_values_and_context_is_unavailable() -> None:
    """C13."""
    events = _sources.event_records([
        event(0, "start", step="implement"), event(5, "session-restart-send", text="/clear", exit=0),
        event(6, "start", step="implement"), event(9, "end", continued=True)])

    values = _summary.summarize(make(enrollment(), extraction(), *events))["values"]

    assert values["session_start"]["value"] == T.format(0)
    assert values["session_end"]["value"] == T.format(9)
    assert values["restarts"]["value"] == 1
    assert (values["context_split"]["value"], values["context_split"]["reason"]) == (None, "not-attributable")
    assert values["pr_opened"]["availability"] == "unavailable"


def test_a_call_inside_a_label_and_a_recovered_interval_counts_once_under_label() -> None:
    """C25, PR-059. A label removed and added again, plus a recovered range
    overlapping both."""
    recovered = {**enrollment(T.format(2), T.format(6)), "id": f"recovery/{T.format(2)}",
                 "source": "recovery"}
    records = make(enrollment(T.format(1), T.format(3)), enrollment(T.format(5)), recovered,
                   extraction(), call("a", 2), call("b", 4), call("c", 5), call("d", 8))

    summary = _summary.summarize(records)

    assert summary["values"]["calls"]["value"] == 4
    credited = {(i["source"], i["start"]): i["calls"] for i in summary["intervals"]}
    assert credited == {("label", T.format(1)): 1, ("label", T.format(5)): 2,
                        ("recovery", T.format(2)): 1}


def review_run(group: str, number: int, minute: int, *reviewers: tuple[str, str]) -> dict:
    return {"kind": "review-run", "id": f"{group}/{number}", "ts": T.format(minute), "source": "review",
            "group": group, "run": number, "started": T.format(minute), "completed": None,
            "reviewers": [{"id": slot, "model": model} for slot, model in reviewers]}


def test_a_reviewer_on_another_model_than_the_one_asked_for_is_listed() -> None:
    """G4, for O8. A slot asked to run on Codex that ran on Claude would
    otherwise be measured as a Codex review."""
    records = make(enrollment(), extraction(), review_run("code", 1, 0, ("c1", "claude"), ("c2", "codex")),
                   call("m1", 1, role="subagent", group="code", run=1, slot="c1"),
                   call("m2", 2, role="subagent", group="code", run=1, slot="c2"))

    mismatches = _summary.summarize(records)["identity"]["models"]["reviewer_mismatches"]

    assert mismatches == [{"group": "code", "run": 1, "slot": "c2", "requested": "codex",
                           "observed": "claude-opus-5-5"}]


def mixed(*more: dict) -> list[dict]:
    """A delivery with every basis: a linked reviewer, a run window, a fix
    window, and a call after a clean run that no rule ties to the work."""
    run = {"kind": "review-run", "id": "security/1", "ts": T.format(2), "source": "review",
           "group": "security", "run": 1, "started": T.format(2), "completed": T.format(4)}
    clean = {**run, "id": "code/1", "group": "code", "started": T.format(6),
             "completed": T.format(7), "ts": T.format(6)}
    found = {"kind": "review-report", "id": "security/1/s1", "ts": T.format(2), "source": "review",
             "group": "security", "run": 1, "slot": "s1", "severities": {"major": 1},
             "relayed": False, "verdict": None}
    nothing = {**found, "id": "code/1/c1", "group": "code", "slot": "c1", "severities": {}}
    events = _sources.event_records([event(0, "start", step="implement"),
                                     event(6, "review-start", group="code", run=1)])
    return [enrollment(), extraction(), prompt(0, 1), *events, run, clean, found, nothing,
            call("m1", 1, output=1), call("m2", 3, output=2),
            call("m3", 3, output=4, role="subagent", group="security", run=1, slot="s1"),
            call("m4", 5, output=8), call("m5", 8, output=16), *more]


def test_each_stage_row_says_how_its_calls_were_attributed() -> None:
    """C9. A stage figure that doesn't say whether a record named it or a rule
    guessed it can't be weighed (#1180 acceptance criterion 3)."""
    summary = _summary.summarize(make(*mixed()))
    stage, values = summary["breakdowns"]["stage"], summary["values"]

    assert summary["rules"] == "classify 4"
    assert {k: v["basis"] for k, v in stage.items() if k != "unattributed"} == {
        "implementation": {"inferred": {"calls": 1, "output": 1}},
        "review": {"recorded": {"calls": 1, "output": 4}, "inferred": {"calls": 1, "output": 2}},
        "correction": {"inferred": {"calls": 1, "output": 8}}}
    assert stage["unattributed"]["reasons"] == {
        "no-evidence-after-review": {"calls": 1, "output": 16}}
    assert "basis" not in stage["unattributed"]
    for row in stage.values():
        parts = (row.get("basis") or row["reasons"]).values()
        assert (sum(p["calls"] for p in parts), sum(p["output"] for p in parts)) == (
            row["calls"], row["output"])
    assert sum(r["calls"] for r in stage.values()) == values["calls"]["value"]
    assert sum(r["output"] for r in stage.values()) == values["tokens.output"]["value"]


def test_the_attribution_block_agrees_with_the_stage_rows_and_copies_usage() -> None:
    """C9. Two places computing the same share must not disagree, and the
    collection's completeness is reported apart from the classification."""
    records = make(*mixed())
    summary = _summary.summarize(records)
    stage, attribution = summary["breakdowns"]["stage"], summary["attribution"]

    for unit in ("calls", "output"):
        shares = attribution[unit]
        assert shares["unattributed"] == stage["unattributed"][unit]
        for basis in ("recorded", "inferred"):
            assert shares[basis] == sum(r.get("basis", {}).get(basis, {}).get(unit, 0)
                                        for r in stage.values())
        assert sum(shares.values()) == summary["values"]["calls" if unit == "calls"
                                                         else "tokens.output"]["value"]
    assert attribution["usage"] == "measured"

    records.skipped["unreadable lines"] = 1
    assert _summary.summarize(records)["attribution"]["usage"] == "partial"


def test_a_verify_outcome_carries_its_seconds_or_null() -> None:
    """C10. The duration was dropped, so a verify run's cost couldn't be read."""
    events = _sources.event_records([event(1, "verify", kind="full", exit=1, seconds=42),
                                     event(2, "verify", kind="light", exit=0)])
    outcome = _summary.summarize(make(enrollment(), extraction(), *events))["outcome"]

    assert [(v["exit"], v["seconds"]) for v in outcome["verify"]] == [(1, 42), (0, None)]


def test_records_from_before_this_change_classify_without_the_new_fields() -> None:
    """C18. A records file collected under classify 2 has no `corrects` and no
    verify `seconds`, and the rules still say why each call is unattributed."""
    run = {"kind": "review-run", "id": "code/1", "ts": T.format(2), "source": "review",
           "group": "code", "run": 1, "started": T.format(2), "completed": T.format(9)}
    commit = {"kind": "commit", "id": "abc", "ts": T.format(5), "source": "git", "sha": "abc"}
    events = _sources.event_records([event(0, "start", step="implement"),
                                     event(10, "verify", kind="full", exit=0)])
    summary = _summary.summarize(make(
        enrollment(), extraction(), prompt(0, 1), *events, run, commit,
        call("a1", 3, session="s1"), call("b1", 4, session="s2", turn=None),
        call("a2", 5, session="s1", commit=True), call("b2", 6, session="s2", turn=None)))

    assert summary["breakdowns"]["stage"]["unattributed"]["reasons"] == {
        "concurrent-sessions": {"calls": 4, "output": 40}}
    assert summary["outcome"]["verify"][0]["seconds"] is None


@pytest.mark.parametrize("printed, numbers", [
    ("#41 Promote the extractor", [41]), ("", []), ("no PR", []),
    # A PR the branch merged or closed is no open PR (#434, 2026-12-19).
    ("merged #41 Promote the extractor", []), ("closed #41 Promote the extractor", [])])
def test_the_open_pr_is_kept_by_number_alone(printed: str, numbers: list[int],
                                             monkeypatch: pytest.MonkeyPatch) -> None:
    """G6, for O10 and O20. The tracker prints the PR's title beside its
    number, and a title is text someone typed."""
    monkeypatch.setattr(_sources, "read_text", lambda *args: (printed, 0))

    found = _sources.pr_records(Path("."), "7-measured", T.format(9))

    assert [r["number"] for r in found] == numbers
    assert all(set(r) == {"kind", "id", "ts", "source", "event", "number"} for r in found)


def test_a_prompt_beside_a_failed_restart_send_is_a_person_waiting() -> None:
    """A send that failed typed nothing, so a prompt beside it is the person's."""
    events = _sources.event_records([event(5, "session-restart-send", text="/clear", exit=-1)])
    values = _summary.summarize(make(enrollment(), extraction(), call("m1", 4), prompt(5, 1, 30.0),
                                     *events))["values"]

    assert values["waiting_time"]["value"] == 30


def test_a_call_half_a_second_after_a_step_event_takes_that_steps_stage() -> None:
    """C20. Claude Code writes milliseconds and wfctl writes whole seconds, and
    as text `.500Z` sorts before `Z`, so a call half a second after a step
    began took the stage before it."""
    events = _sources.event_records([event(0, "start", step="plan"),
                                     event(2, "start", step="implement")])
    summary = _summary.summarize(make(
        enrollment(), extraction(), *events, call("m1", 2, ts="2026-12-10T01:02:00.500Z")))

    assert set(summary["breakdowns"]["stage"]) == {"implementation"}

def test_position_rows_add_up_to_the_totals_and_differ_from_the_activity() -> None:
    """C11. A fix made while the pipeline still says `implement` is correction
    work at position implementation, and the report has to show both."""
    summary = _summary.summarize(make(*mixed(), call("m0", 0, ts="2026-12-09T23:00:00Z")))
    position, values = summary["breakdowns"]["position"], summary["values"]

    assert set(position) <= {"planning", "implementation", "review", "pre-open", "complete",
                             "unknown"}
    assert position["unknown"]["calls"] == 1
    assert sum(r["calls"] for r in position.values()) == values["calls"]["value"]
    assert sum(r["output"] for r in position.values()) == values["tokens.output"]["value"]
    assert summary["breakdowns"]["stage"]["correction"]["calls"] == 1
    assert position["implementation"]["calls"] == 5


def test_the_report_shows_the_basis_the_reasons_the_usage_and_the_position() -> None:
    """C12. The figures are only useful if a person reading `measurement.md`
    can see which were recorded and which a rule inferred."""
    from wfctl.evidence._measure import _render
    summary = _summary.summarize(make(*mixed()))

    report = _render.render(summary)
    lines = _render.compact(summary, "specs/x")

    assert "| Stage | Calls | Output tokens | Recorded | Inferred | Seconds |" in report
    assert "| review | 2 | 6 | 4 | 2 |" in report
    assert "- Attributed: 48% of output tokens (13% recorded, 35% inferred)" in report
    assert "- Unattributed: no-evidence-after-review 16" in report
    assert "- Usage collection: measured" in report
    assert "| Position | Calls | Output tokens | Seconds |" in report
    assert "  attributed 48% of output tokens (13% recorded)" in lines


def test_the_report_says_when_there_are_no_calls_and_when_usage_is_partial() -> None:
    """C12. With no calls a percentage would divide by zero, and partial
    usage is about collection, not classification."""
    from wfctl.evidence._measure import _render
    empty = _summary.summarize(make(enrollment(), extraction()))
    records = make(*mixed())
    records.skipped["unreadable lines"] = 1
    partial = _summary.summarize(records)

    assert "- Attributed: no calls" in _render.render(empty)
    assert "  attribution: no calls" in _render.compact(empty, "specs/x")
    assert "- Usage collection: partial (unreadable-lines)" in _render.render(partial)
    assert "- Attributed: 48% of output tokens" in _render.render(partial)


def test_a_subagent_inside_a_coordinator_turn_adds_to_effort_and_not_to_agent_time() -> None:
    """#1180's appended criterion. On 1039's branch agent time read 59 minutes
    from coordinator turns while coordinator and subagent seconds together came
    to about 104, and the report had no figure for the second."""
    values = _summary.summarize(make(
        enrollment(), prompt(0, 1), call("m1", 1),
        call("a1", 2, role="subagent"), call("a2", 5, role="subagent"),
        call("m2", 6), prompt(10, 2, wait=240.0), call("m3", 12, turn=2)))["values"]

    assert values["agent_time"]["value"] == 6 * 60 + 2 * 60
    assert values["agent_effort"]["value"] == 6 * 60 + 2 * 60 + 3 * 60
    assert values["waiting_time"]["value"] == 240


def test_measuring_calls_count_toward_neither_effort_nor_agent_time() -> None:
    """Effort is the delivery's, the same as agent time."""
    values = _summary.summarize(make(
        enrollment(), prompt(0, 1), call("m1", 2),
        call("a1", 3, role="subagent", measurement=True),
        call("a2", 5, role="subagent", measurement=True)))["values"]

    assert values["agent_effort"]["value"] == values["agent_time"]["value"] == 2 * 60


def test_a_continued_subagent_counts_neither_leg_s_idle_gap_as_effort() -> None:
    """Code review round 4 on #1180. A subagent continued in a later turn keeps
    its id, so its first call there took the whole gap since its last one as
    effort, and effort came out longer than the wall clock."""
    values = _summary.summarize(make(
        enrollment(), prompt(0, 1), call("m1", 1),
        call("a1", 2, role="subagent"), call("a2", 5, role="subagent"), call("m2", 6),
        prompt(50, 2, wait=2640.0), call("m3", 51, turn=2),
        call("a3", 52, role="subagent"), call("a4", 54, role="subagent"),
        call("m4", 55, turn=2)))["values"]

    assert values["agent_time"]["value"] == 6 * 60 + 5 * 60
    assert values["agent_effort"]["value"] == 6 * 60 + 5 * 60 + 3 * 60 + 2 * 60


def test_a_step_event_before_the_measured_interval_still_attributes() -> None:
    """The label is often added mid-step, after the `start` that names it."""
    stage = _summary.summarize(make(
        enrollment(start=T.format(10)), extraction(), prompt(11, 1), call("m1", 12),
        *_sources.event_records([event(5, "start", step="implement")])))["breakdowns"]["stage"]

    assert set(stage) == {"implementation"}


def test_no_call_takes_negative_time_from_mixed_precision_or_an_early_record() -> None:
    """`.900Z` sorts before `Z` as text, and a copied record can predate its prompt."""
    whole = call("m1", 1)
    fraction = {**call("m2", 1), "ts": "2026-12-10T01:01:00.900Z"}
    early = {**call("m3", 1, turn=2), "ts": "2026-12-10T01:04:00Z"}
    calls = sorted([whole, fraction, early], key=lambda c: c["ts"])

    _, _, shares, _ = _summary._agent_time(calls, [prompt(0, 1), prompt(5, 2)], [])

    assert shares["m1"] == 60
    assert shares["m2"] == pytest.approx(0.9)
    assert shares["m3"] == 0


def test_a_run_that_completed_before_it_started_has_no_time() -> None:
    found = _summary._review_time([{"started": T.format(9), "completed": T.format(2)}])

    assert found["availability"] == "unavailable"


def _continued(*more: dict) -> dict:
    notice = {**prompt(3, 2), "sender": "task", "origin": "recorded"}
    return _summary.summarize(make(
        enrollment(), extraction(), prompt(0, 1), call("m1", 1),
        call("a1", 2, role="subagent"), notice, call("a2", 5, role="subagent"), *more))["values"]


def test_a_notification_between_a_subagent_s_calls_leaves_its_time_uncertain() -> None:
    """The notice may be another task's, so it can't show this subagent stopped."""
    values = _continued()

    assert values["agent_effort"]["availability"] == "partial"
    assert values["agent_effort"]["reason"] == "subagent-time-uncertain"
    assert values["uncertain_effort"]["value"] == 3 * 60


def test_the_subagent_s_own_completion_notice_shows_it_stopped() -> None:
    values = _continued({"kind": "final-context", "id": "a1", "ts": T.format(3), "source": "agent",
                         "session": "s1", "subagent": "a1", "tokens": 9})

    assert values["agent_effort"]["availability"] == "measured"
    assert values["uncertain_effort"]["value"] == 0


def a_testing_pass(writer: str, minute: int, nth: int = 1) -> dict:
    """A testing pass as `_sources.pass_records` names it: a writer's second
    pass gets `/2` on its ID."""
    identity = f"testing/s1/{writer}" + (f"/{nth}" if nth > 1 else "")
    return {"kind": "review-pass", "id": identity, "ts": T.format(minute), "source": "agent",
            "type": "testing", "session": "s1", "writer": writer, "recorded": True, "wrote": True,
            "attribution": "inferred", "verdict": None, "reason": None, "from_fixes": None,
            "inputs": None, "severities": None, "method": {}}


def test_a_reviewer_agent_that_wrote_three_passes_is_counted_once() -> None:
    """C5, for O5 and O6. Every pass took all of its writer's calls, so three
    testing passes written by one agent within a minute each reported that
    agent's whole token count. The first pass holds them, the next two say
    where they're counted, and a pass by another agent keeps its own."""
    records = make(
        enrollment(),
        call("r1", 9, role="subagent", subagent="a1", output=100),
        call("r2", 12, role="subagent", subagent="a1", output=50),
        call("r3", 19, role="subagent", subagent="a2", output=7),
        a_testing_pass("a1", 10), a_testing_pass("a1", 11, 2), a_testing_pass("a1", 12, 3),
        a_testing_pass("a2", 20))

    summary = _summary.summarize(records)
    tokens = {r["name"]: r["tokens"] for r in summary["reviews"]}

    assert [tokens[f"testing {n}"]["value"] for n in (1, 2, 3, 4)] == [150, None, None, 7]
    assert tokens["testing 1"]["shared_with"] == ["testing 2", "testing 3"]
    assert [(tokens[f"testing {n}"]["reason"], tokens[f"testing {n}"]["counted_in"]) for n in (2, 3)] == [
        ("shared-agent", "testing 1")] * 2
    assert "shared_with" not in tokens["testing 4"]
    assert {name: row["output"] for name, row in summary["breakdowns"]["iteration"].items()} == {
        "testing/s1/a1": 150, "testing/s1/a2": 7}
    assert "| testing 2 | counted in testing 1 | unavailable |" in _render.render(summary)


def test_an_agent_that_wrote_a_testing_pass_then_a_plan_pass_is_credited_to_one_pass() -> None:
    """C33, for O5 and O6. The iteration breakdown credits an agent's calls to
    its earliest pass, while the review table took plan passes before testing
    ones, so the two named different passes as holding the same tokens."""
    records = make(enrollment(), call("r1", 9, role="subagent", subagent="a1", output=100),
                   a_testing_pass("a1", 10), a_plan_pass(12, "a1"))

    summary = _summary.summarize(records)
    tokens = {r["name"]: r["tokens"] for r in summary["reviews"]}

    assert (tokens["testing 1"]["value"], tokens["plan 1"].get("counted_in")) == (100, "testing 1")
    assert {name: row["output"] for name, row in summary["breakdowns"]["iteration"].items()} == {
        "testing/s1/a1": 100}


# --- whose review it is, in a spec folder siblings share (#1038) -------------------

CHECKSUM = "c" * 64
ROUND_FIELDS = ("review", "round", "created", "recorded_at", "checksum")


def a_round_event(minute: int, review: str = "plan-review", number: int = 1, *,
                  recorded: str | None = None, created: object = True, **more: object) -> dict:
    """A `review-round` event as `record_round` logs it, before `event_records` reads it."""
    found = {"ts": T.format(minute), "event": "review-round", "review": review, "round": number,
             "created": created, "recorded_at": recorded or T.format(minute), "checksum": CHECKSUM}
    return {**found, **more}


@pytest.mark.parametrize("variant, kept", [
    ({"round": "1"}, False),
    ({"created": None}, False),
    ({"checksum": None}, False),
    ({"checksum": "not-a-sha"}, False),
    ({"path": "/home/someone/specs/x/findings/plan-review/001.json", "summary": "words typed"}, True),
], ids=["round-as-text", "no-created", "no-checksum", "bad-checksum", "extra-path-and-summary"])
def test_a_round_event_keeps_its_fields_only_when_each_has_its_type(variant: dict, kept: bool) -> None:
    """C29, for O33. The event log is a file anyone can edit, and a round
    whose number is text, or an event that doesn't say whether it created
    the round, must confirm nothing. So must one without the checksum wfctl
    always writes, since the accepted record says an incomplete entry never
    confirms a round (C37, from code run 002's c3). A field wfctl never writes, such as a
    path or a summary, must not reach the records, which are published with
    the specs. A well-formed event beside it keeps all five fields."""
    good = a_round_event(1, number=1)
    odd = {key: value for key, value in {**a_round_event(2, number=2), **variant}.items()
           if value is not None}

    [first, second] = _sources.event_records([good, odd])

    assert {name: first.get(name) for name in ROUND_FIELDS} == {
        "review": "plan-review", "round": 1, "created": True, "recorded_at": T.format(1),
        "checksum": CHECKSUM}
    assert [name for name in ROUND_FIELDS if name in second] == (list(ROUND_FIELDS) if kept else [])
    assert "path" not in second and "summary" not in second
    assert "words typed" not in str(second) and "/home" not in str(second)


PLAN, TESTING = "plan-review.md", "testing-review.md"
UNAVAILABLE = {"availability": "unavailable", "reason": "shared-plan-results"}
CONFIRMED = {"mark": "confirmed"}
BOTH = {"review": CONFIRMED, "results": CONFIRMED}


def unknown(reason: str) -> dict:
    return {"mark": "unknown", "reason": reason}


def started(minute: int = 5) -> list[dict]:
    """The branch's first own record, which dates its start."""
    return [*_sources.event_records([event(minute, "start", step="plan")])]


def shared(*records: dict, start: int | None = 5, mixed: bool = False) -> dict:
    """A summary of a branch reading a spec folder its siblings also use."""
    found = started(start) if start is not None else []
    return _summary.summarize(make(enrollment(), *found, *records), shared=True, mixed=mixed)


def a_plan_pass(minute: int, writer: str | None = None, *, recorded: bool = True,
                severities: dict | None = None, verdict: str = "satisfied") -> dict:
    """A plan pass as `_sources.pass_records` builds it: one tied to a write of
    `plan-review.md` names its session and writer, and one tied to none names
    neither."""
    return {"kind": "review-pass", "id": f"plan/s1/{writer}" if writer else f"plan/{T.format(minute)}",
            "ts": T.format(minute), "source": "agent", "type": "plan",
            "session": "s1" if writer else None, "writer": writer, "recorded": recorded,
            "wrote": writer is not None, "attribution": "inferred", "verdict": verdict if recorded else None, "reason": "first",
            "from_fixes": 0, "inputs": "abc", "severities": severities or {"major": 2},
            "method": {"wfctl": "1.0"}}


def a_finding(name: str, **fields: object) -> tuple[str, dict]:
    return name, fields


def a_round_table(review: str, number: int, minute: int, *findings: tuple[str, dict],
                  recorded: bool = True) -> list[dict]:
    """A round's finding table and its findings, as `_sources._round_records` reads them."""
    group = f"{review}.md"
    table = {"kind": "finding-table", "id": f"{group}/{number}", "ts": T.format(minute), "source": "review",
             "group": group, "run": number, "availability": "measured"}
    if recorded:
        table |= {"recorded_at": T.format(minute), "checksum": CHECKSUM}
    return [table, *({"kind": "finding", "id": f"{group}/{number:03d}/{name}", "source": "review",
                      "group": group, "run": number, "severity": "major", "status": "open",
                      "ts": T.format(minute), "digest": digest_of(f"{group}/{number:03d}/{name}"), **fields}
                     for name, fields in findings)]


def digest_of(name: str, version: str = "") -> str:
    """A stand-in for the digest `_sources` reads off an entry, one per version of it."""
    return hashlib.sha256(f"{name}{version}".encode()).hexdigest()


def logged_round(review: str, number: int, minute: int, **more: object) -> list[dict]:
    """The `review-round` event the branch's own log holds for a round it created."""
    return _sources.event_records([a_round_event(minute, review, number, recorded=T.format(minute), **more)])


def vouched(findings: list[dict]) -> list[str]:
    """The digests a save of the branch's own logs for the entries it wrote."""
    return [f["digest"] for f in findings if f["kind"] == "finding"]


def a_code_run(number: int, minute: int, *findings: str) -> list[dict]:
    """A completed `code` run from the branch's own state folder, with its table."""
    run = {"kind": "review-run", "id": f"code/{number}", "ts": T.format(minute), "source": "review",
           "group": "code", "run": number, "started": T.format(minute), "completed": T.format(minute + 1),
           "reviewers": [{"id": "c1", "model": "claude"}], "commits": []}
    table = {"kind": "finding-table", "id": f"code/{number}", "ts": T.format(minute + 1), "source": "review",
             "group": "code", "run": number, "availability": "measured", "slots": ["c1"]}
    return [run, table, *({"kind": "finding", "id": f"code/{number:03d}/c1/{n}", "source": "review",
                           "group": "code", "run": number, "slot": "c1", "severity": severity,
                           "ts": T.format(minute + 1)} for n, severity in enumerate(findings, start=1))]


def rounds_of(summary: dict) -> list[tuple]:
    return [(r["review"], r["round"], r.get("ownership")) for r in summary.get("rounds", [])]


def by_name(summary: dict) -> dict[str, dict]:
    return {r["name"]: r for r in summary["reviews"]}


def test_a_run_and_a_testing_pass_from_the_branchs_own_records_are_confirmed() -> None:
    """C9, for O11. A review group run comes from the branch's own state folder
    and a testing pass from the branch's own writes, so both are its own. Only
    time placed the testing round beside the pass, so the pass no longer
    carries the round's decisions, and the round's own entry does."""
    summary = shared(*a_code_run(1, 8, "major"), a_testing_pass("a1", 10),
                     *own_round(1, 11, a_finding("TR-001", disposition="applied"), review="testing-review"))
    found = by_name(summary)

    assert found["code 1"].get("ownership") == BOTH
    assert found["testing 1"].get("ownership") == BOTH
    assert found["testing 1"]["dispositions"] == UNAVAILABLE
    [entry] = summary.get("rounds") or [{}]
    assert (entry.get("ownership"), entry.get("raised"), entry.get("by_disposition")) == (
        CONFIRMED, 1, {"applied": 1})


def test_a_plan_pass_tied_to_the_branchs_write_is_confirmed_and_its_results_are_unknown(
        tmp_path: Path) -> None:
    """C10, for O12 and O22. The branch's reviewer writes `plan-review.md` at
    01:10 and its section at 01:13, but a sibling's section is headed 01:11, so
    the pass tied to the branch's write takes the sibling's verdict and counts.
    Only timing paired them, so the branch's review is confirmed as having
    happened and its results aren't."""
    from tests.fixtures.measure import builders as b
    from wfctl.evidence._measure import _claude
    b.write_subagent(tmp_path, "s1", "a1", [
        b.call(T.format(9), "r1", tokens=(1, 2, 3, 40)),
        b.call(T.format(10), "r2", writes="/specs/7/plan-review.md", tokens=(1, 2, 3, 2), write_id="w1"),
        b.tool_result(T.format(10), "w1")])
    calls, _ = _claude.read_logs([(tmp_path, False)], b.BRANCH)
    sections = _sources.scan_sections(
        "## Review 2026-12-10T01:11Z\n- Verdict: unsatisfied\n- Open: BLOCKER 1 · MAJOR 4\n"
        "- Reason: first\n- From fixes: 3\n\n"
        "## Review 2026-12-10T01:13Z\n- Verdict: satisfied\n- Open: MAJOR 0\n")
    found_passes = _sources.pass_records(calls, sections)

    summary = shared(*calls, *found_passes)
    tied, untied = summary["reviews"]

    assert tied["reviewers"][0]["id"] == "a1" and tied["tokens"]["value"] == 42
    assert tied.get("ownership") == {"review": CONFIRMED, "results": unknown("shared-plan-results")}
    for field in ("findings", "ended", "from_fixes", "reason", "due", "dispositions"):
        assert tied[field] == UNAVAILABLE, field
    assert "method" not in tied and "inputs" not in tied
    assert untied.get("ownership", {}).get("review") == unknown("no-own-write")
    assert summary.get("ownership", {}).get("confirmed", {}).get("findings") == 0


def test_a_confirmed_round_counts_each_finding_once_beside_its_confirmed_pass() -> None:
    """C11, for O13. The plan pass states two open findings, and the round it
    pairs with records the same two. Adding the pass's counts to the round's
    would count each finding twice."""
    summary = shared(a_plan_pass(10, "a1", severities={"major": 2}),
                     *a_round_table("plan-review", 1, 11, a_finding("PR-001"), a_finding("PR-002")),
                     *logged_round("plan-review", 1, 11))

    assert rounds_of(summary) == [("plan-review", 1, CONFIRMED)]
    assert summary.get("ownership", {}).get("confirmed", {}).get("findings") == 2
    assert summary["findings"]["groups"][PLAN]["raised"] == 2


def _unparsable_event(tmp_path: Path) -> list[dict]:
    from wfctl.evidence._events import read_events
    line = json.dumps(a_round_event(11, number=1, recorded=T.format(11)))
    (tmp_path / "events.jsonl").write_text(line[:-9] + "\n")
    return _sources.event_records(read_events(tmp_path))


@pytest.mark.parametrize("case, reason", [
    ("no event", "no-round-event"),
    ("a second off", "round-event-mismatch"),
    ("two creating events", "conflicting-round-events"),
    ("a line that isn't JSON", "no-round-event"),
    ("a round with no recorded_at", "round-event-mismatch"),
    ("an event with no recorded_at", "round-event-mismatch"),
])
def test_a_round_without_one_matching_creating_event_reads_unknown(
        case: str, reason: str, tmp_path: Path) -> None:
    """C12, for O14 and O22. Only one creating event whose `recorded_at`
    matches the file ties a round to the branch. A missing, conflicting,
    unreadable, or mismatched one must not read as the branch's round."""
    events = {
        "no event": [],
        "a second off": _sources.event_records([
            a_round_event(11, number=1, recorded="2026-12-10T01:11:01Z")]),
        "two creating events": [*logged_round("plan-review", 1, 11),
                                *_sources.event_records([a_round_event(12, number=1, recorded=T.format(11))])],
        "a line that isn't JSON": _unparsable_event(tmp_path),
        "a round with no recorded_at": logged_round("plan-review", 1, 11),
        "an event with no recorded_at": _sources.event_records([
            {key: value for key, value in a_round_event(11, number=1).items() if key != "recorded_at"}]),
    }[case]
    table = a_round_table("plan-review", 1, 11, a_finding("PR-001"),
                          recorded=case != "a round with no recorded_at")

    summary = shared(a_plan_pass(10, "a1"), *table, *events)

    assert rounds_of(summary) == [("plan-review", 1, unknown(reason))]
    assert summary.get("ownership", {}).get("confirmed", {}).get("findings", "missing") == 0
    assert summary["findings"]["groups"].get(PLAN, {}).get("raised", 0) == 0


def test_tokens_read_unavailable_for_an_unknown_review_and_zero_only_when_measured() -> None:
    """C16, for O18. A review that may be a sibling's has no tokens of the
    branch's to report, and 0 would read as a review that cost nothing. A
    confirmed review with no linked calls makes the confirmed total
    incomplete, and one whose calls cost 0 doesn't."""
    calls = [call("z1", 21, role="subagent", subagent="a3", output=0)]
    unknown_pass, no_calls, zero = a_plan_pass(10), a_plan_pass(20, "a2"), a_plan_pass(22, "a3")

    summary = shared(*calls, unknown_pass, no_calls, zero)
    tokens = [r["tokens"] for r in summary["reviews"]]
    without = shared(*calls, unknown_pass, zero)

    assert (tokens[0]["availability"], tokens[0].get("reason")) == ("unavailable", "unknown-ownership")
    assert (tokens[1]["availability"], tokens[1].get("reason")) == ("unavailable", "no-linked-calls")
    assert (tokens[2]["availability"], tokens[2]["value"]) == ("measured", 0)
    assert summary.get("ownership", {}).get("confirmed", {}).get("tokens") == {"value": 0, "complete": False}
    assert without.get("ownership", {}).get("confirmed", {}).get("tokens") == {"value": 0, "complete": True}


def test_an_agents_tokens_sit_on_its_earliest_confirmed_pass() -> None:
    """C44, for O18 and O5. One agent's calls were held by its earliest pass,
    and since C39 that pass can be one nothing ties to the branch, such as a
    plan section paired with a reviewer that only read the skill. The later
    confirmed pass then said its tokens were counted in the unknown one, so
    the branch's own tokens showed on no row and the confirmed total left them
    out. The agent's earliest confirmed pass holds them, and the iteration
    breakdown credits the same pass."""
    reader = {**a_plan_pass(10, "a1"), "wrote": False}
    summary = shared(call("r1", 9, role="subagent", subagent="a1", output=100),
                     reader, a_testing_pass("a1", 12))
    tokens = {name: entry["tokens"] for name, entry in by_name(summary).items()}

    assert (tokens["testing 1"]["value"], tokens["testing 1"].get("counted_in")) == (100, None)
    assert tokens["plan 1"].get("reason") == "unknown-ownership"
    assert summary.get("ownership", {}).get("confirmed", {}).get("tokens") == {"value": 100, "complete": True}
    assert list(summary["breakdowns"]["iteration"]) == ["testing/s1/a1"]


def test_a_testing_pass_with_no_write_gives_its_own_reason_not_the_plan_reason() -> None:
    """C45, for O20. Since C39 a testing pass that only read the skill has
    unknown results, and the fields its results hide took the plan reason
    `shared-plan-results`, which says only time paired a plan pass with its
    section. The reason is the pass's own: nothing shows it wrote a review."""
    summary = shared({**a_testing_pass("a1", 10), "wrote": False})
    entry = by_name(summary)["testing 1"]

    assert entry["ownership"]["results"] == unknown("no-own-write")
    for field in ("findings", "ended", "from_fixes", "reason", "due"):
        assert entry[field] == {"availability": "unavailable", "reason": "no-own-write"}, field


def test_the_confirmed_tokens_are_the_branchs_calls_linked_to_its_reviews() -> None:
    """C17, for O19. The linked calls come from the branch's own logs, so a
    sibling's writer named on a pass brings no tokens of the sibling's with it.
    The existing calculation already guarantees this, and it has to stay so."""
    summary = shared(
        call("r1", 9, role="subagent", subagent="a1", output=100),
        call("r2", 10, role="subagent", subagent="a1", output=50),
        call("c1", 8, role="subagent", subagent="c", output=30, group="code", run=1, slot="c1"),
        a_plan_pass(10, "a1"), a_plan_pass(12, "b9"), *a_code_run(1, 7))
    measured = [r["tokens"]["value"] for r in summary["reviews"]
                if r["tokens"]["availability"] == "measured"]

    assert sum(measured) == 180
    assert by_name(summary)["plan 2"]["tokens"]["value"] is None


def some_confirmed(*more: dict) -> list[dict]:
    """2 confirmed plan passes and 3 that nothing ties to the branch, 2
    confirmed rounds and 2 unknown ones, and one pass the folder held before
    the branch started."""
    return [
        a_plan_pass(1),
        a_plan_pass(10, "a1"), a_plan_pass(12, "a2"),
        a_plan_pass(14), a_plan_pass(16), a_plan_pass(18),
        *a_round_table("plan-review", 1, 11, a_finding("PR-001"), a_finding("PR-002")),
        *a_round_table("testing-review", 1, 13, a_finding("TR-001")),
        *a_round_table("plan-review", 2, 15, a_finding("PR-003"), a_finding("PR-004")),
        *a_round_table("testing-review", 2, 17, a_finding("TR-002")),
        *logged_round("plan-review", 1, 11), *logged_round("testing-review", 1, 13),
        *more,
    ]


def none_confirmed() -> list[dict]:
    """5 plan passes and 4 rounds with nothing of the branch's own, not even a
    record to date its start."""
    return [
        *(a_plan_pass(minute) for minute in (10, 12, 14, 16, 18)),
        *a_round_table("plan-review", 1, 11, a_finding("PR-001")),
        *a_round_table("plan-review", 2, 13, a_finding("PR-002")),
        *a_round_table("testing-review", 1, 15, a_finding("TR-001")),
        *a_round_table("testing-review", 2, 17),
    ]


def with_runs() -> list[dict]:
    return some_confirmed(*a_code_run(1, 30, "major"), *a_code_run(2, 40),
                          a_plan_pass(20, "a4", recorded=False), a_plan_pass(22))


def summaries() -> dict[str, dict]:
    return {"some": shared(*some_confirmed()), "none": shared(*none_confirmed(), start=None),
            "runs": shared(*with_runs())}


@pytest.mark.parametrize("name, reviews, rounds, findings, line", [
    ("some", [2, 5], [2, 4], [3, 6], "reviews 2 confirmed, 3 unknown (plan 5)"),
    ("none", [0, 5], [0, 4], [0, 3], "reviews 0 confirmed, 5 unknown (plan 5)"),
    ("runs", [5, 9], [2, 4], [4, 7], "reviews 5 confirmed, 4 unknown (code 2, plan 7)"),
])
def test_the_ownership_block_gives_the_confirmed_totals_and_the_possible_range(
        name: str, reviews: list[int], rounds: list[int], findings: list[int], line: str) -> None:
    """C18, for O20, O21, and O22. A shared folder's records can't say whose
    each review is, so the summary gives what the branch's records confirm
    and how far the total could reach. A `code` run's finding table isn't a
    round, and its findings still count as confirmed."""
    summary = summaries()[name]
    block = summary.get("ownership", {})

    assert (summary["schema"], summary["rules"]) == (2, "classify 4")
    assert block.get("shared") is True
    assert block.get("range") == {"reviews": reviews, "rounds": rounds, "findings": findings}
    assert block["confirmed"]["reviews"] == reviews[0] and block["confirmed"]["rounds"] == rounds[0]
    assert block["unknown"] == {"reviews": reviews[1] - reviews[0], "rounds": rounds[1] - rounds[0]}
    assert all(r.get("kind") in ("run", "pass") and "ownership" in r for r in summary["reviews"])
    assert all("ownership" in r and "raised" in r for r in summary["rounds"])
    assert f"  {line} · " in _render.compact(summary, "specs/x")


def test_an_unfinished_pass_with_an_own_write_is_confirmed_and_one_with_none_is_not() -> None:
    """C18's third parameter, for O20. An unfinished pass and one that ended
    with no round are still reviews, so each gets a mark by the same rules."""
    reviews = by_name(summaries()["runs"])

    def review(entry: dict) -> object:
        return entry.get("ownership", {}).get("review")

    assert [(r.get("kind"), review(r)) for r in reviews.values() if r["group"] == "code"] == [
        ("run", CONFIRMED)] * 2
    unfinished = next(r for r in reviews.values() if r["reviewers"] and r["reviewers"][0]["id"] == "a4")
    assert review(unfinished) == CONFIRMED
    assert review(reviews["plan 7"]) == unknown("no-own-write")


def test_a_round_event_with_no_round_file_confirms_nothing() -> None:
    """C23, for O27. An event names the round it logged, and only a round file
    with that review and number can be confirmed by it. Neither event here has
    one, so no round appears for them and testing round 2 stays unknown."""
    summary = shared(a_testing_pass("a1", 10),
                     *a_round_table("testing-review", 2, 12, a_finding("TR-001")),
                     *logged_round("testing-review", 1, 11), *logged_round("plan-review", 2, 12))

    assert rounds_of(summary) == [("testing-review", 2, unknown("no-round-event"))]
    assert summary.get("ownership", {}).get("confirmed", {}).get("rounds") == 0


def test_a_fix_carried_into_a_confirmed_round_from_an_unknown_one_isnt_the_branchs() -> None:
    """C31, for O29. A plan report carries each fixed finding forward, so a
    branch's round can hold a finding a sibling raised and fixed before it.
    Counting that entry as fixed would credit the branch with the sibling's
    rework."""
    summary = shared(
        *a_round_table("plan-review", 1, 11, a_finding("PR-001")),
        *a_round_table("plan-review", 2, 13, a_finding("PR-001", status="fixed"), a_finding("PR-002")),
        *logged_round("plan-review", 2, 13))
    round_two = next(r for r in summary["rounds"] if r["round"] == 2)

    assert rounds_of(summary)[1] == ("plan-review", 2, CONFIRMED)
    assert summary["findings"]["groups"][PLAN]["fixed"] == 0
    assert round_two["fixed"] == 0


def test_a_fix_carried_from_an_unknown_round_that_cant_be_read_now_isnt_the_branchs() -> None:
    """C34, for O29. A round whose file can't be read now still keeps the
    findings an earlier collection stored. Leaving those out before looking
    for carried fixes would credit the branch with a sibling's fix in the
    group's total while its round entry leaves the fix out."""
    unread, *stored = a_round_table("plan-review", 1, 11, a_finding("PR-001"))
    unread |= {"availability": "unavailable", "reason": "unknown-format"}
    summary = shared(
        unread, *stored,
        *a_round_table("plan-review", 2, 13, a_finding("PR-001", status="fixed"), a_finding("PR-002")),
        *logged_round("plan-review", 2, 13))
    round_two = next(r for r in summary["rounds"] if r["round"] == 2)

    assert rounds_of(summary)[1] == ("plan-review", 2, CONFIRMED)
    assert round_two["fixed"] == 0
    assert summary["findings"]["groups"][PLAN]["fixed"] == 0


def test_a_fix_carried_from_a_round_left_out_as_inherited_isnt_the_branchs() -> None:
    """A sibling's round from before the branch's first record is left out as
    inherited, and its findings went with it. The branch's next round still
    carries the sibling's fixed finding, so with the inherited round's findings
    gone, nothing showed the fix was the sibling's, and the branch was
    credited with it (CodeRabbit on #1350)."""
    summary = shared(
        *a_round_table("plan-review", 1, 2, a_finding("PR-001")),
        *a_round_table("plan-review", 2, 13, a_finding("PR-001", status="fixed"), a_finding("PR-002")),
        *logged_round("plan-review", 2, 13))
    round_two = next(r for r in summary["rounds"] if r["round"] == 2)

    assert summary["inherited"]["rounds"] == 1
    assert rounds_of(summary) == [("plan-review", 2, CONFIRMED)]
    assert round_two["fixed"] == 0
    assert summary["findings"]["groups"][PLAN]["fixed"] == 0


def test_an_unknown_rounds_findings_stay_out_of_every_confirmed_figure() -> None:
    """C25, for O29. A sibling's round decides the sibling's findings, so its
    dispositions, fix commits, and security findings must not count as this
    branch's rework or review results. The plan group's `unknown` count keeps
    them visible."""
    sha = ["a" * 40, "b" * 40, "c" * 40]
    summary = shared(
        *own_round(1, 11,
                   a_finding("PR-001", disposition="applied", commits=sha[:1]),
                   a_finding("PR-002", disposition="applied", security=True, vulnerability="confirmed"),
                   a_finding("PR-003", disposition="rejected")),
        *a_round_table("plan-review", 2, 13,
                       a_finding("PR-004", disposition="applied", commits=sha[1:]),
                       a_finding("PR-005", disposition="applied", security=True, vulnerability="confirmed"),
                       a_finding("PR-006", disposition="applied")),
        own_commit(sha[0]))
    found, block = summary["findings"], summary.get("ownership", {})

    assert found["security"]["raised"]["per_run"] == {f"{PLAN}/1": 1}
    assert found["security"]["confirmed"] == 1
    # A shared folder's effort is unknown even in the branch's own round (C63),
    # and the sibling round's commits count as unknown effort too (C66).
    assert (found["effort"], found["groups"][PLAN]["unknown_effort"]) == ([], 2)
    assert (found["groups"][PLAN]["raised"], found["groups"][PLAN].get("unknown")) == (3, 3)
    assert found["groups"][PLAN]["by_disposition"] == {"applied": 2, "rejected": 1}
    assert block.get("confirmed", {}).get("by_disposition") == {"applied": 2, "rejected": 1}
    assert block["range"]["findings"] == [3, 6] and "by_disposition" not in block["range"]
    assert not any("security" in line.lower() for line in _render.render(summary).splitlines())


# --- a fix counts as the branch's only on positive evidence (#1038) ------------------

OWN = "d" * 40


def own_commit(sha: str = OWN, minute: int = 12) -> dict:
    """One of the branch's own commits, as `_sources.commit_records` reads it."""
    return {"kind": "commit", "id": sha, "ts": T.format(minute), "source": "git", "sha": sha}


def decided(**fields: object) -> dict:
    """PR-001 open with the branch's fix decision, which commit `OWN` carries."""
    return {"disposition": "applied", "commits": [OWN], **fields}


def own_round(number: int, minute: int, *findings: tuple[str, dict], review: str = "plan-review") -> list[dict]:
    """A round the branch created, whose save wrote every entry it holds."""
    table = a_round_table(review, number, minute, *findings)
    return [*table, *logged_round(review, number, minute, decisions=vouched(table))]


def fixed_in(number: int, minute: int = 13) -> list[dict]:
    """The branch's own round showing PR-001 fixed, beside a new PR-002."""
    return own_round(number, minute, a_finding("PR-001", status="fixed"), a_finding("PR-002"))


def fixes(summary: dict) -> tuple:
    """The group's fixed and unknown-fixed counts, and each round's, in order."""
    group = summary["findings"]["groups"][PLAN]
    return ((group["fixed"], group.get("unknown_fixed")),
            [(r["round"], r.get("fixed"), r.get("unknown_fixed")) for r in summary["rounds"]])


def round_one(minute: int, **change: object) -> list[dict]:
    """The round where PR-001 was raised and the fix decided, as `change` leaves it."""
    table, finding = a_round_table("plan-review", 1, minute, a_finding("PR-001", **decided()))
    return [{k: v for k, v in (table | change).items() if v is not None}, finding]


@pytest.mark.parametrize("first", [
    pytest.param(lambda: [], id="missing"),
    pytest.param(lambda: [round_one(8, availability="unavailable", reason="unknown-format")[0],
                          *logged_round("plan-review", 1, 8)], id="unreadable"),
    pytest.param(lambda: round_one(2), id="inherited"),
    pytest.param(lambda: [round_one(2, availability="unavailable", reason="unknown-format")[0]],
                 id="unreadable-and-inherited"),
    pytest.param(lambda: [*round_one(8), *logged_round("plan-review", 1, 7)], id="replaced"),
    pytest.param(lambda: [*round_one(8, recorded_at=None), *logged_round("plan-review", 1, 8)],
                 id="incomplete-table"),
    pytest.param(lambda: [*round_one(8), *_sources.event_records([
        {k: v for k, v in a_round_event(8).items() if k != "checksum"}])], id="incomplete-event"),
    pytest.param(lambda: [*round_one(8), *logged_round("plan-review", 1, 8, checksum="e" * 64)],
                 id="changed-since-own-save"),
])
def test_a_fix_whose_raising_round_the_branch_cant_show_is_its_own_is_unknown(first) -> None:
    """A fixed entry in the branch's round counted as its rework unless one
    more source of doubt was named, so each round s1 - s3 found in run 008
    with no record of its own (missing, unreadable, inherited) credited the
    branch with a sibling's fix. In a shared folder every fix is now unknown
    (C63), and these shapes stay unknown rather than dropped."""
    summary = shared(*first(), *fixed_in(2), own_commit())

    assert fixes(summary)[0] == (0, 1)
    assert (2, 0, 1) in fixes(summary)[1]
    assert any("| 0 (+1 unknown) |" in line for line in _render.render(summary).splitlines())


@pytest.mark.parametrize("fixed_round", [
    pytest.param(2, id="next-round"),
    pytest.param(3, id="round-between-missing"),
])
def test_a_shared_folders_fix_and_effort_are_unknown_even_on_the_branchs_own_rounds(fixed_round: int) -> None:
    """C63, for O44. Security run 010 s1 F1 and s2 F1. Tracing a fix back
    through the rounds before it skipped a round that was missing, so a
    sibling's fix in that round read as the branch's. The maintainer
    narrowed FR-022 rather than add a fourth check: in a shared folder every
    fix and its effort is unknown, and the decision stays the branch's."""
    summary = shared(*own_round(1, 8, a_finding("PR-001", **decided())), *fixed_in(fixed_round), own_commit())
    group = summary["findings"]["groups"][PLAN]

    assert (group["fixed"], group["unknown_fixed"]) == (0, 1)
    assert (summary["findings"]["effort"], group["unknown_effort"]) == ([], 1)
    assert group["by_disposition"] == {"applied": 1}


def test_a_finding_whose_round_has_no_table_record_confirms_nothing() -> None:
    """C65. Security run 011 s2 F1. The confirmed figures left out the rounds
    the marks called doubtful, so a round with no table record, which the
    marks never saw, counted as confirmed and credited its fix to the branch.
    Only a round marked confirmed counts now."""
    damaged = [r for r in fixed_in(2) if not (r["kind"] == "finding-table" and r["run"] == 2)]
    summary = shared(*own_round(1, 8, a_finding("PR-001", **decided())), *damaged, own_commit())
    group = summary["findings"]["groups"][PLAN]

    assert (group["fixed"], group["unknown_fixed"]) == (0, 1)
    assert summary["ownership"]["confirmed"]["findings"] == 1
    assert group["unknown"] == 1
    assert group["by_disposition"] == {"applied": 1}


def test_a_fix_in_an_unknown_round_counts_as_an_unknown_fix_in_the_group() -> None:
    """C66. Security run 011 s4 F1. A fix and its commits in a round with
    unknown ownership were left out of the group's unknown counts, and its
    row showed a bare fixed count. Every shared-folder fix and its effort is
    unknown whoever's round holds it, and the branch's own decision in round
    1 still counts."""
    summary = shared(*own_round(1, 8, a_finding("PR-001", disposition="rejected")),
                     *a_round_table("plan-review", 2, 13,
                                    a_finding("PR-001", status="fixed", disposition="applied", commits=[OWN]),
                                    a_finding("PR-002")),
                     own_commit())
    group = summary["findings"]["groups"][PLAN]

    assert (group["fixed"], group["unknown_fixed"]) == (0, 1)
    assert (summary["findings"]["effort"], group["unknown_effort"]) == ([], 1)
    assert fixes(summary)[1] == [(1, 0, 0), (2, 0, 1)]
    assert group["by_disposition"] == {"rejected": 1}
    assert group["unknown"] == 1


def test_a_fix_decided_in_a_siblings_round_between_the_branchs_is_unknown() -> None:
    """The branch raised PR-001 in round 1, a sibling's round 2 decided the
    fix, and the branch's round 3 shows it fixed. Only the decision shows who
    performed the fix, and the sibling's round holds it."""
    summary = shared(*own_round(1, 8, a_finding("PR-001")),
                     *a_round_table("plan-review", 2, 10, a_finding("PR-001", **decided())),
                     *fixed_in(3), own_commit())

    assert fixes(summary)[0] == (0, 1)


def test_a_decision_another_branch_saved_over_the_branchs_round_is_unknown() -> None:
    """Gap 1. A sibling that saves the latest round again keeps its
    `recorded_at`, so the round matched the branch's creating event while it
    held the sibling's decisions. The round stays the branch's, since its
    creating event shows the branch raised its findings, and the decision
    no save of the branch's wrote is unknown."""
    summary = shared(*a_round_table("plan-review", 1, 8, a_finding("PR-001", **decided())),
                     *logged_round("plan-review", 1, 8, decisions=[digest_of("an earlier version")]),
                     own_commit())

    assert rounds_of(summary) == [("plan-review", 1, CONFIRMED)]
    assert summary["findings"]["groups"][PLAN]["by_disposition"] == {}
    assert summary["findings"]["groups"][PLAN]["unknown_decisions"] == 1


def test_a_decision_the_branchs_own_re_record_wrote_stays_its_own() -> None:
    """Gap 1's control. The branch's own re-record logs the entry it decided,
    so the decision counts although the creating save wrote it differently."""
    table = a_round_table("plan-review", 1, 8, a_finding("PR-001", **decided()))
    summary = shared(*table, *logged_round("plan-review", 1, 8, decisions=[digest_of("an earlier version")]),
                     *_sources.event_records([a_round_event(9, number=1, recorded=T.format(8),
                                                            created=False, decisions=vouched(table))]),
                     own_commit())

    assert rounds_of(summary) == [("plan-review", 1, CONFIRMED)]
    assert summary["findings"]["groups"][PLAN]["by_disposition"] == {"applied": 1}


def test_a_branch_with_its_own_folder_counts_a_carried_fix_as_before() -> None:
    """Exclusive folders keep their behavior: only the branch writes there, so
    a fixed entry needs no event or earlier round to count."""
    summary = _summary.summarize(make(enrollment(), *started(),
                                      *a_round_table("plan-review", 2, 13, a_finding("PR-001", status="fixed"))))

    assert fixes(summary)[0] == (1, 0)


def test_a_shared_folders_fix_effort_is_unknown_whoever_holds_the_commit() -> None:
    """Effort is rework, so it follows the fix: in a shared folder neither a
    fix commit the branch holds nor one it doesn't shows the branch did the
    work. Both count as unknown effort, never as the branch's."""
    summary = shared(*own_round(1, 8, a_finding("PR-001", **decided()),
                                a_finding("PR-002", **decided(commits=["e" * 40]))), own_commit())

    assert summary["findings"]["effort"] == []
    assert summary["findings"]["groups"][PLAN].get("unknown_effort") == 2


# --- one attribution rule behind every figure (#1038, security run 009) ------------

def sibling_round(number: int, minute: int, *findings: tuple[str, dict]) -> list[dict]:
    """A round a sibling created, with no event in the branch's log."""
    return a_round_table("plan-review", number, minute, *findings)


def sides(summary: dict) -> dict:
    """Which side each figure puts PR-001's fix and decision on."""
    group = summary["findings"]["groups"][PLAN]
    return {
        "fixed": (group["fixed"], group.get("unknown_fixed")),
        "rounds-fixed": (sum(r.get("fixed") or 0 for r in summary["rounds"]),
                         sum(r.get("unknown_fixed") or 0 for r in summary["rounds"])),
        "effort": (len(summary["findings"]["effort"]), group.get("unknown_effort")),
        "decisions": (group["by_disposition"], group.get("unknown_decisions", 0)),
        "security": summary["findings"]["security"]["by_disposition"],
    }


RAISED_ELSEWHERE = {"fixed": (0, 1), "rounds-fixed": (0, 1), "effort": (0, 1),
                    "decisions": ({"applied": 1}, 0), "security": {"applied": 1}}
DECIDED_ELSEWHERE = {"fixed": (0, 1), "rounds-fixed": (0, 1), "effort": (0, 1),
                     "decisions": ({}, 1), "security": {}}
INHERITED = {"fixed": (0, 1), "rounds-fixed": (0, 1), "effort": (0, 0),
             "decisions": ({}, 0), "security": {}}
OWN_SIDES = {"fixed": (0, 1), "rounds-fixed": (0, 1), "effort": (0, 1),
             "decisions": ({"applied": 1}, 0), "security": {"applied": 1}}


@pytest.mark.parametrize("rounds, expected", [
    pytest.param(lambda: [*sibling_round(1, 8, a_finding("PR-001", security=True)),
                          *own_round(2, 10, a_finding("PR-001", security=True, **decided()))],
                 RAISED_ELSEWHERE, id="sibling-raised"),
    pytest.param(lambda: [*a_round_table("plan-review", 1, 8, a_finding(
                              "PR-001", security=True, digest=digest_of("sibling"), **decided())),
                          *logged_round("plan-review", 1, 8, decisions=[digest_of(f"{PLAN}/001/PR-001")])],
                 DECIDED_ELSEWHERE, id="sibling-decided"),
    pytest.param(lambda: sibling_round(1, 2, a_finding("PR-001", security=True, **decided())),
                 INHERITED, id="inherited"),
    pytest.param(lambda: own_round(1, 8, a_finding("PR-001", security=True, **decided())),
                 OWN_SIDES, id="own"),
])
def test_every_figure_puts_a_finding_on_the_same_side(rounds, expected: dict) -> None:
    """C56, for O39. Security run 009's four reviewers each found effort
    crediting a fix that `fixed` called unknown, because each figure applied
    its own version of the rule. Fix figures now agree with each other, and
    decision figures with each other, for every shape the rounds take."""
    summary = shared(*rounds(), *own_round(3, 13, a_finding("PR-001", status="fixed", security=True)),
                     own_commit())

    assert sides(summary) == expected


def test_a_fix_of_a_defect_that_came_back_is_unknown_too() -> None:
    """C59, for O41. Security run 009 s2 F4. The rule checked only the
    defect's first fix, so after the branch fixed PR-001, a sibling's fix of
    the same defect once it came back counted as the branch's too. Under the
    narrowed FR-022 both fixes are unknown (C63)."""
    summary = shared(*own_round(1, 8, a_finding("PR-001", **decided())),
                     *own_round(2, 9, a_finding("PR-001", status="fixed")),
                     *own_round(3, 10, a_finding("PR-001")),
                     *sibling_round(4, 11, a_finding("PR-001", **decided())),
                     *own_round(5, 12, a_finding("PR-001", status="fixed")), own_commit(minute=7))

    assert [(r["round"], r.get("fixed"), r.get("unknown_fixed")) for r in summary["rounds"]
            if r["round"] in (2, 5)] == [(2, 0, 1), (5, 0, 1)]


@pytest.mark.parametrize("creating", "abcdef")
def test_two_saves_in_one_second_leave_the_branchs_round_its_own(creating: str) -> None:
    """C57, for O40. Security run 009 s1 F1, and the flaky C13. Events are kept
    to the second and sorted by an ID that hashes their content, so the
    branch's latest save of a round was whichever of two same-second saves
    sorted last. Six checksums give the creating event IDs on both sides of
    the re-record's."""
    table = a_round_table("plan-review", 1, 8, a_finding("PR-001", **decided()))
    summary = shared(*table, *logged_round("plan-review", 1, 8, checksum=creating * 64,
                                           decisions=vouched(table)),
                     *_sources.event_records([a_round_event(8, number=1, recorded=T.format(8),
                                                            created=False)]))

    assert rounds_of(summary) == [("plan-review", 1, CONFIRMED)]
    assert summary["findings"]["groups"][PLAN]["by_disposition"] == {"applied": 1}


def test_events_in_one_second_keep_the_order_of_the_log() -> None:
    """C57, for O40. Where the log sets the order, the summary reads it in that
    order, not by an ID that hashes the event's content."""
    first, second = _sources.event_records([event(8, "start", step="plan"), event(8, "start", step="tasks")])

    ordered = sorted([second, first], key=_summary._time_order)

    assert [r["step"] for r in ordered] == ["plan", "tasks"]


def test_a_re_record_with_no_recorded_at_leaves_the_measurement_whole() -> None:
    """C62, for O43. Security run 009 s3 F2. The reader kept an event without
    `recorded_at` among the round's saves and then indexed it, so one damaged
    line in the branch's log stopped the measurement."""
    table = a_round_table("plan-review", 1, 8, a_finding("PR-001", **decided()))
    damaged = {k: v for k, v in a_round_event(9, number=1, created=False).items() if k != "recorded_at"}

    summary = shared(*table, *logged_round("plan-review", 1, 8, decisions=vouched(table)),
                     *_sources.event_records([damaged]))

    assert rounds_of(summary) == [("plan-review", 1, CONFIRMED)]


def test_the_rounds_table_shows_a_decision_it_cant_tie_to_the_branch() -> None:
    """C54's report side, for O38. A decision left out of `by_disposition`
    would read as never made, so the table says how many it couldn't tie."""
    summary = shared(*a_round_table("plan-review", 1, 8, a_finding("PR-001", disposition="rejected")),
                     *logged_round("plan-review", 1, 8, decisions=[digest_of("an earlier version")]))

    assert any("(+1 unknown) |" in line and line.startswith("| plan-review 1")
               for line in _render.render(summary).splitlines())
