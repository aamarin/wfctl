"""The delivery baseline's own counts, on made-up records. The script takes most
figures from `summarize` and works out the rest itself, so a rule it applies
differently gives one delivery two answers. Each case here did."""
from __future__ import annotations

import importlib.util
from pathlib import Path
from types import ModuleType

import pytest

from wfctl.evidence._measure._records import Records

SCRIPT = Path(__file__).resolve().parent.parent / "docs" / "architecture" / "scans" / "1505-baseline.py"
MERGE = {"merged": "2026-12-20T12:00:00Z"}


@pytest.fixture(scope="module")
def script() -> ModuleType:
    spec = importlib.util.spec_from_file_location("baseline_script", SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def at(hour: int) -> str:
    return f"2026-12-20T{hour:02d}:00:00Z"


def records(*found: dict) -> Records:
    kept = Records()
    for record in found:
        kept.by_id[(record["kind"], record["id"])] = record
    return kept


def call(hour: int, output: int) -> dict:
    return {"kind": "call", "id": f"m{hour}", "ts": at(hour), "session": "s", "turn": hour, "role": "coordinator",
            "model": "claude-opus-5-6", "requested": None, "subagent": None, "folder": "recorded",
            "source": "agent", "input": 0, "cache_write": 0, "cache_read": 0, "output": output,
            "measurement": False, "review": False, "commit": False, "verify": False, "writes": False}


def prompt(hour: int, wait_s: int) -> dict:
    return {"kind": "prompt", "id": f"p{hour}", "ts": at(hour), "session": "s", "turn": hour,
            "sender": "person", "origin": "recorded", "source": "agent", "wait_s": wait_s}


def verify(hour: int) -> dict:
    return {"kind": "event", "id": f"v{hour}", "ts": at(hour), "event": "verify", "exit": 0,
            "seconds": 3600, "seq": 0, "source": "wfctl"}


def restart(hour: int) -> dict:
    return {"kind": "event", "id": f"r{hour}", "ts": at(hour), "event": "session-restart-send", "exit": 0,
            "seq": 0, "source": "wfctl"}


def panel_run(run: int, start: int, end: int) -> dict:
    return {"kind": "review-run", "id": f"code/{run:03d}", "group": "code", "run": run, "ts": at(start),
            "started": at(start), "completed": at(end), "head": f"{run:040x}", "commits": [], "reviewers": [],
            "source": "review"}


def finding(run: int, hour: int) -> dict:
    return {"kind": "finding", "id": f"code/{run:03d}/c1/1", "group": "code", "run": run, "slot": "c1",
            "ts": at(hour), "severity": "major", "status": "open", "source": "review"}


def mode(hour: int, on: bool, seq: int = 0) -> dict:
    return {"kind": "event", "id": f"a{hour}/{seq}", "ts": at(hour), "event": "mode", "auto_approve": on,
            "seq": seq, "source": "wfctl"}


def commit(hour: int, **fields: object) -> dict:
    sha = f"{hour:040x}"
    return {"kind": "commit", "id": sha, "sha": sha, "ts": at(hour), "corrects": False, "source": "git", **fields}


def test_work_outside_the_enrollment_is_left_out_of_every_figure(script: ModuleType) -> None:
    """`summarize` left out the calls before the label and after it, and the
    script's own counts kept them, so one delivery had 10 output tokens in
    total and 1110 by model."""
    row = script._from_records(records(
        {"kind": "enrollment", "id": "label/a", "ts": at(5), "source": "label", "start": at(5), "end": at(9)},
        call(1, 100), prompt(1, 7200), verify(1), restart(1),
        call(6, 10), prompt(6, 3600), verify(6), restart(8),
        call(10, 1000), prompt(10, 7200), verify(10), restart(10),
    ), False, MERGE)

    assert row["tokens_output"] == 10
    assert row["model_output"] == {"coordinator opus": 10}
    assert row["hours_to_merge"] == 6
    assert (row["prompts_person"], row["waiting_hours"]) == (1, 1)
    assert (row["verify_full"], row["verify_hours"]) == (1, 1)
    assert row["restarts"] == 1


def test_a_panel_run_outside_the_enrollment_moves_no_review_time(script: ModuleType) -> None:
    """The first correction named calls, prompts, and events, and the review
    times read panel runs. A run before the label started the review clock, so
    the time before review came out negative."""
    row = script._from_records(records(
        {"kind": "enrollment", "id": "label/a", "ts": at(5), "source": "label", "start": at(5), "end": at(9)},
        panel_run(1, 2, 3), call(6, 10), panel_run(2, 7, 8), panel_run(3, 10, 11),
    ), False, MERGE)

    assert (row["hours_before_review"], row["hours_in_review"], row["hours_after_review"]) == (1, 1, 4)
    assert row["panel_hours"] == 1


def test_runs_findings_and_commits_count_over_the_whole_branch(script: ModuleType) -> None:
    """`summarize` lists these three wherever they fall, so leaving them out
    with the times would give a run count that disagrees with it."""
    row = script._from_records(records(
        {"kind": "enrollment", "id": "label/a", "ts": at(5), "source": "label", "start": at(5), "end": at(9)},
        panel_run(1, 2, 3), finding(1, 3), call(6, 10), panel_run(2, 7, 8), commit(8), commit(10),
    ), False, MERGE)

    assert row["runs_completed"]["code"] == 2
    assert row["findings_new"] == 1
    assert row["commits_after_review_began"] == 2


def test_a_commit_that_main_was_merged_onto_still_counts(script: ModuleType) -> None:
    """wfctl never records a merge. It lists the merge on the commit before it,
    and the script read that list as "this is a merge" and dropped the commit."""
    row = script._from_records(records(
        panel_run(1, 3, 4), commit(2), commit(5, merges=["f" * 40]), commit(6),
    ), False, MERGE)

    assert row["commits_after_review_began"] == 2


@pytest.mark.parametrize("events, on", [
    ([mode(1, True)], True),
    ([mode(1, True), mode(2, False)], False),
    ([mode(6, True)], True),
    ([mode(10, True)], False),
    ([mode(1, False, seq=2), mode(1, True, seq=1)], False),
])
def test_auto_approve_granted_before_the_enrollment_is_still_on_in_it(
        script: ModuleType, events: list[dict], on: bool) -> None:
    """A grant lasts until it's turned off, and the label is often added after
    it. Leaving out every event before the label read that grant as never given."""
    row = script._from_records(records(
        {"kind": "enrollment", "id": "label/a", "ts": at(5), "source": "label", "start": at(5), "end": at(9)},
        call(6, 10), *events,
    ), False, MERGE)

    assert row["auto_approve"] is on
