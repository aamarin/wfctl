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


def mode(hour: int, on: bool) -> dict:
    return {"kind": "event", "id": f"a{hour}", "ts": at(hour), "event": "mode", "auto_approve": on,
            "seq": 0, "source": "wfctl"}


def commit(hour: int, **fields: object) -> dict:
    sha = f"{hour:040x}"
    return {"kind": "commit", "id": sha, "sha": sha, "ts": at(hour), "corrects": False, "source": "git", **fields}


def test_work_outside_the_enrollment_is_left_out_of_every_figure(script: ModuleType) -> None:
    """`summarize` left out the calls before the label and the script's own
    counts kept them, so one delivery had 10 output tokens in total and 110
    by model."""
    row = script._from_records(records(
        {"kind": "enrollment", "id": "label/a", "ts": at(5), "source": "label", "start": at(5), "end": at(9)},
        call(1, 100), prompt(1, 7200), verify(1),
        call(6, 10), prompt(6, 3600), verify(6),
        call(10, 1000), prompt(10, 7200), verify(10),
    ), False, MERGE)

    assert row["tokens_output"] == 10
    assert row["model_output"] == {"coordinator opus": 10}
    assert row["hours_to_merge"] == 6
    assert (row["prompts_person"], row["waiting_hours"]) == (1, 1)
    assert (row["verify_full"], row["verify_hours"]) == (1, 1)


def test_a_commit_that_main_was_merged_onto_still_counts(script: ModuleType) -> None:
    """wfctl never records a merge. It lists the merge on the commit before it,
    and the script read that list as "this is a merge" and dropped the commit."""
    row = script._from_records(records(
        {"kind": "review-run", "id": "code/1", "group": "code", "run": 1, "ts": at(3), "started": at(3),
         "completed": at(4), "head": f"{2:040x}", "commits": [], "reviewers": [], "source": "review"},
        commit(2), commit(5, merges=["f" * 40]), commit(6),
    ), False, MERGE)

    assert row["commits_after_review_began"] == 2


@pytest.mark.parametrize("events, on", [
    ([mode(1, True)], True),
    ([mode(1, True), mode(2, False)], False),
    ([mode(6, True)], True),
    ([mode(10, True)], False),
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
