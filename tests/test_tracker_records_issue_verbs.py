"""Tracker writes reach the tracker, and each one says what it did (#384).

The grant #280 put in front of `comment`, `create` and `label` refused the one
person it deferred to — on #371 an attended session was refused after the
maintainer said "file it" — and the host's permission layer was already refusing
the same commands on its own. So nothing in wfctl stands between a tracker verb
and the tracker now, and the tests here pin that from the only side that proves
it: the backend ran.
"""
from __future__ import annotations

import json
import types
from pathlib import Path

import pytest
from typer.testing import CliRunner

from wfctl.cli import app

WRITES = ["comment", "create", "label"]


def _issue(*args: str) -> int:
    """Run `wfctl issue` and return its exit code.

    The tests go through the command rather than `_tracker.dispatch`, because
    the tracker hands each successful write back to its caller, and the command
    is what records it. A test calling the tracker directly would pass with
    the recording left out.
    """
    return CliRunner().invoke(app, ["issue", *args]).exit_code


def _backend(root: Path, marker: Path) -> None:
    """A backend whose every verb records that it ran.

    An exit code of 0 would also come back from a repo with no such verb, so the
    marker file is what separates "reached the tracker" from "skipped quietly".
    """
    (root / ".wf-skills-manifest.json").write_text(json.dumps({"tracker": "fake"}))
    trackers = root / ".agents" / "trackers"
    trackers.mkdir(parents=True, exist_ok=True)
    argv = ["sh", "-c", f"echo ran >> {marker}"]
    # `edit` refuses a template without its three placeholders, so they ride
    # along as `sh -c`'s positional arguments, which the script ignores.
    edit = [*argv, "{id}", "{field}", "{value}"]
    (trackers / "fake.json").write_text(json.dumps({"verbs": {
        "comment": argv, "create": argv, "label": argv, "close": argv,
        "edit": edit, "view": argv, "list": argv, "start": argv, "stop": argv,
    }}))


def _ran(marker: Path) -> int:
    return len(marker.read_text().splitlines()) if marker.exists() else 0


@pytest.mark.parametrize("branch", ["418-storyctl", "main"])
def test_a_run_nobody_granted_anything_reaches_the_tracker(
    storyctl_dir: types.SimpleNamespace, tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch, branch: str,
) -> None:
    """The default state of every branch, trunk included.

    The trunk is parametrized because it was the one branch the grant could never
    be lifted on — a refusal there had no remedy at all — so it is where a
    leftover trunk check would survive unnoticed by a feature-branch test.
    """
    monkeypatch.setenv("WFCTL_BRANCH", branch)
    marker = tmp_path / "ran.log"
    _backend(storyctl_dir.repo_root, marker)
    outputs = []
    for verb in WRITES:
        result = CliRunner().invoke(app, ["issue", verb, "418"])
        assert result.exit_code == 0, verb
        outputs.append(result.output)
    assert _ran(marker) == len(WRITES)
    out = "".join(outputs)
    assert "nobody allowed it" not in out
    assert "--allow-notify" not in out


def _actions(agent_dir: Path) -> list[str]:
    log = agent_dir / "events.jsonl"
    if not log.exists():
        return []
    return [
        e["action"] for e in map(json.loads, log.read_text().splitlines())
        if e.get("event") == "notify-action"
    ]


def test_each_write_is_recorded_under_the_name_a_block_is_filed_against(
    storyctl_dir: types.SimpleNamespace, tmp_path: Path,
) -> None:
    """`384-an-action-is-named-by-the-verb-that-takes-it`. The skills file
    `report-block issue-create`; this used to record bare `create`, and `close`
    recorded nothing — so a retry that worked never lifted its own hold."""
    _backend(storyctl_dir.repo_root, tmp_path / "ran.log")
    for verb in [*WRITES, "close"]:
        _issue(verb, "418")
    assert _actions(storyctl_dir.agent_dir) == [
        "issue-comment", "issue-create", "issue-label", "issue-close",
    ]


@pytest.mark.parametrize(
    ("fields", "writes"),
    [({"title": "T", "body": None}, 1), ({"title": None, "body": "B"}, 1),
     ({"title": "T", "body": "B"}, 2)],
)
def test_an_edit_records_one_issue_edit_per_field_it_wrote(
    storyctl_dir: types.SimpleNamespace, tmp_path: Path, fields: dict, writes: int,
) -> None:
    """Each field is its own backend call, and the two can split: the title
    lands and the body fails. One record per call is what lets the count say
    how many writes landed, where a single record per edit would say both."""
    marker = tmp_path / "ran.log"
    _backend(storyctl_dir.repo_root, marker)
    flags = [
        arg for name in ("title", "body") if fields[name] is not None
        for arg in (f"--{name}", fields[name])
    ]
    assert _issue("edit", "418", *flags) == 0
    assert _ran(marker) == writes
    assert _actions(storyctl_dir.agent_dir) == ["issue-edit"] * writes


def test_an_edit_whose_body_fails_still_records_the_title_that_landed(
    storyctl_dir: types.SimpleNamespace,
) -> None:
    """A restarted session reads the log to know what was already posted, so a
    title that landed has to be there even when the body after it failed.
    That's why the tracker reports each write as it lands, rather than leaving
    the command to record from the edit's one exit code."""
    root = storyctl_dir.repo_root
    (root / ".wf-skills-manifest.json").write_text(json.dumps({"tracker": "fake"}))
    trackers = root / ".agents" / "trackers"
    trackers.mkdir(parents=True, exist_ok=True)
    fails_on_body = ["sh", "-c", '[ "$2" != body ]', "sh", "{id}", "{field}", "{value}"]
    (trackers / "fake.json").write_text(json.dumps({"verbs": {"edit": fails_on_body}}))
    assert _issue("edit", "418", "--title", "T", "--body", "B") != 0
    assert _actions(storyctl_dir.agent_dir) == ["issue-edit"]


def test_board_moves_and_reads_record_no_action(
    storyctl_dir: types.SimpleNamespace, tmp_path: Path,
) -> None:
    """`start` and `stop` run from worktree hooks, and nothing files a block
    against them; recording them would put a board move into every restarted
    session's handoff. Reads were never actions."""
    _backend(storyctl_dir.repo_root, tmp_path / "ran.log")
    for verb in ("start", "stop", "view", "list"):
        _issue(verb, "418")
    assert _actions(storyctl_dir.agent_dir) == []


def test_a_failed_write_records_nothing(
    storyctl_dir: types.SimpleNamespace,
) -> None:
    """A write that exited non-zero told nobody anything, and recording it would
    lift a hold on an action that is still not done."""
    root = storyctl_dir.repo_root
    (root / ".wf-skills-manifest.json").write_text(json.dumps({"tracker": "fake"}))
    trackers = root / ".agents" / "trackers"
    trackers.mkdir(parents=True, exist_ok=True)
    (trackers / "fake.json").write_text(json.dumps({"verbs": {"create": ["false"]}}))
    assert _issue("create") != 0
    assert _actions(storyctl_dir.agent_dir) == []


@pytest.mark.parametrize("verb", ["create", "close"])
def test_a_successful_retry_lifts_the_hold_its_refusal_filed(
    storyctl_dir: types.SimpleNamespace, tmp_path: Path, verb: str,
) -> None:
    """The end-to-end form of the naming decision: file the block the way the
    skills do, let the retry succeed, and the step is no longer held — with
    nobody typing a release."""
    runner = CliRunner()
    storyctl_dir.stage_upstream_of("tasks")
    runner.invoke(app, ["report-block", f"issue-{verb}", "--reason", "host refused"])
    held = json.loads(runner.invoke(app, ["status", "--json"]).output)
    assert any(s["reason"] == "host refused" for s in held["steps"])

    _backend(storyctl_dir.repo_root, tmp_path / "ran.log")
    assert _issue(verb, "418") == 0

    after = json.loads(runner.invoke(app, ["status", "--json"]).output)
    assert not any(s["reason"] == "host refused" for s in after["steps"])


def test_a_leftover_grant_file_changes_nothing(
    storyctl_dir: types.SimpleNamespace, tmp_path: Path,
) -> None:
    """A worktree that once ran `wfctl start --deny-notify` still has its
    `notify.json`. Nothing reads it now, and nothing deletes it either — a file
    in someone's state dir is theirs — so the check is that a `denied` one
    neither stops a write nor shows up in `status`."""
    runner = CliRunner()
    marker = tmp_path / "ran.log"
    _backend(storyctl_dir.repo_root, marker)
    before = runner.invoke(app, ["status"]).output

    (storyctl_dir.agent_dir / "notify.json").write_text(
        json.dumps({"state": "denied", "source": "local", "branch": "418-storyctl"})
    )
    assert _issue("create", "418") == 0
    assert _ran(marker) == 1
    assert runner.invoke(app, ["status"]).output == before


def test_a_search_that_finds_matches_records_no_action_and_no_event(
    storyctl_dir: types.SimpleNamespace,
) -> None:
    """A search reads the tracker and changes nothing on it (FR-007). Recording
    it would put every duplicate check into a restarted session's handoff as
    if it had posted something, and a hold filed against a write could be
    lifted by a read."""
    root = storyctl_dir.repo_root
    (root / ".wf-skills-manifest.json").write_text(json.dumps({"tracker": "fake"}))
    trackers = root / ".agents" / "trackers"
    trackers.mkdir(parents=True, exist_ok=True)
    search = ["sh", "-c", "echo '#127 closed Budget cents'", "sh", "{query}", "{limit}"]
    (trackers / "fake.json").write_text(json.dumps({"verbs": {"search": search}}))
    result = CliRunner().invoke(app, ["issue", "search", "budget cents"])
    assert result.exit_code == 0, result.output
    assert "#127 closed Budget cents" in result.output
    assert _actions(storyctl_dir.agent_dir) == []
    log = storyctl_dir.agent_dir / "events.jsonl"
    events = [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []
    assert [e for e in events if e.get("verb") == "search"] == []
