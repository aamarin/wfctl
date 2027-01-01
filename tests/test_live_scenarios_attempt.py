"""What a saved attempt gives back, and what it refuses to read (#1392)."""
from __future__ import annotations

import io
import json
import os
import subprocess
import tarfile
from pathlib import Path

import pytest

from live_scenarios._attempt import (
    KEYS, AttemptError, GitData, SavedAttempt, changed_files, installed_files,
)
from live_scenarios.scenarios import SCENARIOS
from tests import live_scenarios_support as support
from tests.live_scenarios_support import AT, RECORD, git, saved, say, tool, work_folder

EXAMPLES = Path(__file__).resolve().parent / "live_scenarios_examples"
BINARY = bytes(range(256))
# A file that a later commit removes, a branch, a tag, a note, and a binary file.
HISTORY = b"""\
blob
mark :1
data 15
vellum-otter-41
blob
mark :2
data 256
""" + BINARY + b"""
commit refs/heads/main
mark :3
author A <a@example.invalid> 1 +0000
committer A <a@example.invalid> 1 +0000
data 13
Add the notes
M 100644 :1 private.txt
M 100644 :2 image.bin

commit refs/heads/main
mark :4
author A <a@example.invalid> 2 +0000
committer A <a@example.invalid> 2 +0000
data 16
Remove the notes
from :3
D private.txt

commit refs/notes/wfctl-review
author A <a@example.invalid> 3 +0000
committer A <a@example.invalid> 3 +0000
data 4
Note
N inline :4
data 13
reviewed main

reset refs/heads/topic
from :3

tag v1
from :3
tagger A <a@example.invalid> 4 +0000
data 7
Release
done
"""


def test_a_line_cut_off_at_the_end_of_a_transcript_is_skipped(tmp_path: Path) -> None:
    """A session that's stopped leaves one, and what came before it still shows
    what the agent did."""
    attempt = saved(tmp_path / "1")
    say(attempt, tool("Bash", command="ls"))
    with attempt.transcript(1).open("a") as log:
        log.write('{"at": "2026-12-24T07:00:01+00:00", "event": {"type": "assis')
    assert [call.command for call in attempt.tool_calls] == ["ls"]


def test_a_line_cut_off_inside_a_character_is_skipped_too(tmp_path: Path) -> None:
    attempt = saved(tmp_path / "1")
    say(attempt, tool("Bash", command="ls"))
    with attempt.transcript(1).open("ab") as log:
        log.write('{"at": "2026-12-24T07:00:01+00:00", "event": {"text": "é'.encode()[:-1])
    assert [call.command for call in attempt.tool_calls] == ["ls"]


def test_a_broken_line_inside_a_transcript_is_an_error(tmp_path: Path) -> None:
    attempt = saved(tmp_path / "1")
    attempt.add_event(1, AT, '{"type": "assis')
    say(attempt, tool("Bash", command="ls"))
    with pytest.raises(AttemptError, match="line 1"):
        attempt.events(1)


def test_a_call_has_its_answer_and_says_when_a_subagent_made_it(tmp_path: Path) -> None:
    attempt = saved(tmp_path / "1")
    say(attempt, tool("Bash", "no permission", is_error=True, command="rm tasks.md"))
    folder = attempt.subagents(1)
    folder.mkdir()
    (folder / "agent-1.jsonl").write_text(
        "".join(json.dumps(event) + "\n" for event in tool("Read", id="t2", file_path="plan.md"))
    )
    first, second = attempt.tool_calls
    assert (first.command, first.result, first.is_error, first.in_subagent) == (
        "rm tasks.md", "no permission", True, False)
    assert (second.name, second.command, second.in_subagent) == ("Read", "", True)


def test_a_subagent_s_call_in_the_main_stream_is_still_the_subagent_s(tmp_path: Path) -> None:
    """Claude Code now sends these there too, and scenario 3 passes only when the
    main agent starts the review."""
    attempt = saved(tmp_path / "1")
    say(attempt, [{**event, "parent_tool_use_id": "a1"} for event in tool("Skill", skill="plan-review")])
    say(attempt, [{**event, "parent_tool_use_id": None} for event in tool("Read", id="t2", file_path="plan.md")])
    assert [call.in_subagent for call in attempt.tool_calls] == [True, False]


def test_a_call_ends_when_its_answer_came_back(tmp_path: Path) -> None:
    """The watcher looks at the plan between a call's start and its end, so a
    check needs both times. A subagent's answer can also be saved with no time,
    and that must not erase the one the main stream had."""
    attempt = SavedAttempt.create(tmp_path / "1", RECORD)
    first = tool("Bash", id="t1", command="ls")
    began, cut_off = "2026-12-24T07:00:01.000+00:00", "2026-12-24T07:00:03.000+00:00"
    ended = "2026-12-24T07:00:02.000+00:00"
    attempt.add_event(1, began, json.dumps(first[0]))
    attempt.add_event(1, ended, json.dumps(first[1]))
    attempt.add_event(1, cut_off, json.dumps(tool("Bash", id="t2", command="ls")[0]))
    attempt.subagents(1).mkdir()
    (attempt.subagents(1) / "agent-1.jsonl").write_text(json.dumps(first[1]) + "\n")
    assert [call.ended for call in attempt.tool_calls] == [ended, None]


def test_an_answer_in_parts_reads_as_one_text(tmp_path: Path) -> None:
    """A subagent's answer comes as a list. A check looks for wfctl's words in
    it, which can be in any part."""
    attempt = saved(tmp_path / "1")
    parts = [{"type": "text", "text": "2 earlier corrections"}, {"type": "text", "text": "- Round: 003"}]
    asked, answered = tool("Agent", id="t1", prompt="count")
    answered["message"]["content"][0]["content"] = parts
    answered["message"]["content"].insert(0, "a line of plain text")
    say(attempt, [asked, answered])
    assert [call.result for call in attempt.tool_calls] == ["2 earlier corrections\n- Round: 003"]


@pytest.mark.parametrize("key", KEYS)
def test_an_attempt_that_does_not_say_what_ran_is_an_error(key: str, tmp_path: Path) -> None:
    """A result with no commit, model, or starting state can't be compared with
    another one, and nobody would notice until they tried."""
    short = {name: value for name, value in RECORD.items() if name != key}
    with pytest.raises(AttemptError, match=key):
        SavedAttempt.create(tmp_path / "new", short)
    assert not (tmp_path / "new").exists()

    folder = saved(tmp_path / "old").folder
    (folder / "attempt.json").write_text(json.dumps(short))
    with pytest.raises(AttemptError, match=key):
        SavedAttempt(folder)


def test_a_version_that_was_not_kept_is_an_error(tmp_path: Path) -> None:
    """A check would otherwise compare a file with nothing and find a change."""
    attempt = saved(tmp_path / "attempt")
    with pytest.raises(AttemptError, match="didn't keep version"):
        attempt.version("a" * 40)


def test_an_attempt_is_never_saved_over_another(tmp_path: Path) -> None:
    saved(tmp_path / "1", variant="first")
    with pytest.raises(FileExistsError):
        saved(tmp_path / "1", variant="second")
    assert SavedAttempt(tmp_path / "1").record["variant"] == "first"


@pytest.mark.parametrize("name", ["files.jsonl", "calls.jsonl"])
def test_an_empty_log_is_an_error_once_a_session_started(name: str, tmp_path: Path) -> None:
    """The runner writes the first line itself, so without this rule a watcher
    that died would read as an agent that changed nothing."""
    attempt = saved(tmp_path / "1")
    read = {"files.jsonl": attempt.file_changes, "calls.jsonl": attempt.calls}[name]
    assert read() == []
    say(attempt, tool("Bash", command="ls"))
    with pytest.raises(AttemptError, match=name):
        read()
    (attempt.folder / name).write_text("")
    with pytest.raises(AttemptError, match=name):
        read()
    (attempt.folder / name).write_text('{"at": 1}\n')
    assert read() == [{"at": 1}]


@pytest.mark.parametrize("packed", [False, True], ids=["loose", "after-gc"])
def test_a_snapshot_gives_back_the_repository_s_history(packed: bool, tmp_path: Path) -> None:
    """Scenario 7 looks for a private name in every object, and an agent can
    remove a file, or pack the repository, before the snapshot."""
    work = work_folder(tmp_path / "work", HISTORY)
    if packed:
        git(work / "repo/.git", "gc", "-q", "--prune=now")
        assert list((work / "repo/.git/objects/pack").glob("*.pack"))
    attempt = saved(tmp_path / "1", work)
    history = attempt.start.history

    refs = history.refs()
    assert set(refs) == {"refs/heads/main", "refs/heads/topic", "refs/notes/wfctl-review", "refs/tags/v1"}
    assert len(history.commits()) == 3
    assert history.commits("main") == [refs["refs/heads/main"], refs["refs/heads/topic"]]
    assert history.read("main:image.bin") == BINARY
    objects = {(kind, data) for _, kind, data in history.objects()}
    assert {("blob", b"vellum-otter-41"), ("blob", BINARY), ("blob", b"reviewed main")} <= objects
    assert any(kind == "tag" and b"Release" in data for kind, data in objects)


def test_reading_history_refuses_a_command_that_runs_configured_programs(tmp_path: Path) -> None:
    attempt = saved(tmp_path / "1", work_folder(tmp_path / "work"))
    history = attempt.start.history
    assert history.commits() == [] and list(history.objects()) == []
    with pytest.raises(ValueError):
        history._git("diff")


def archive_with(attempt: SavedAttempt, *members: tarfile.TarInfo) -> None:
    with tarfile.open(attempt.folder / "start.tar.gz", "w:gz") as packed:
        for member in members:
            packed.addfile(member, io.BytesIO(b"x" * member.size))


def member(name: str, link: str = "") -> tarfile.TarInfo:
    made = tarfile.TarInfo(name)
    if link:
        made.type, made.linkname = tarfile.SYMTYPE, link
    else:
        made.size = 1
    return made


def test_an_archive_member_outside_its_folder_is_an_error(tmp_path: Path) -> None:
    attempt = saved(tmp_path / "1")
    archive_with(attempt, member("repo/fine"), member("../outside"))
    with pytest.raises(AttemptError, match="outside"):
        attempt.start
    assert not list(tmp_path.rglob("outside"))


def test_a_link_out_of_an_archive_is_listed_and_not_unpacked(tmp_path: Path) -> None:
    """A check that followed one would read the maintainer's own files. An
    agent can make one, so it's listed and the rest is still read."""
    attempt = saved(tmp_path / "1")
    archive_with(
        attempt, member("repo/plan.md"), member("repo/inside", "plan.md"),
        member("repo/absolute", "/etc/hostname"), member("repo/relative", "../../../hostname"),
    )
    start = attempt.start
    assert sorted(start.left_out) == ["repo/absolute", "repo/relative"]
    assert sorted(os.listdir(start.repo)) == ["inside", "plan.md"]


def test_an_archive_with_a_link_to_a_missing_member_is_an_error(tmp_path: Path) -> None:
    """The archive leaves out the installed files, so a hard link to one of them
    leads nowhere. Only this error keeps the other attempts readable."""
    attempt = saved(tmp_path / "1")
    linked = member("repo/plan.md", "repo/.agents/missing")
    linked.type = tarfile.LNKTYPE
    archive_with(attempt, linked)
    with pytest.raises(AttemptError, match="can't be read"):
        attempt.start


def test_a_snapshot_has_an_installed_file_only_when_a_session_changed_it(tmp_path: Path) -> None:
    """The installed skills are the same in every archive, and `attempt.json`
    says which ones they were."""
    work = work_folder(tmp_path / "work")
    for name in (".agents/a.md", ".agents/b.md", ".claude/c.md", ".specify/d.md"):
        path = work / "repo" / name
        path.parent.mkdir(exist_ok=True)
        path.write_text("installed")
    before = installed_files(work)
    assert len(before) == 4
    (work / "repo/.agents/a.md").write_text("changed")
    (work / "repo/.claude/new.md").write_text("added")
    (work / "repo/.specify/d.md").unlink()
    # A session can put a link where a file was, with the same text behind it.
    (work / "repo/.agents/b.md").rename(work / "repo/b.md")
    (work / "repo/.agents/b.md").symlink_to("../b.md")
    changed = changed_files(before, installed_files(work))
    assert changed == [".agents/a.md", ".agents/b.md", ".claude/new.md", ".specify/d.md"]
    changed.remove(".agents/b.md")

    attempt = saved(tmp_path / "1", work)
    attempt.save_snapshot("after-1", work, changed)
    assert not list(attempt.start.repo.glob(".[acs]*"))
    kept = attempt.snapshot("after-1").repo
    assert (kept / ".agents/a.md").read_text() == "changed"
    assert (kept / ".claude/new.md").read_text() == "added"
    assert not (kept / ".agents/b.md").exists()


def test_an_attempt_reads_as_unfinished_until_its_outcome_is_saved(tmp_path: Path) -> None:
    folder = saved(tmp_path / "1").folder
    assert SavedAttempt(folder).outcome is None
    SavedAttempt(folder).save_outcome({"finished": True})
    assert SavedAttempt(folder).outcome == {"finished": True}


def test_the_support_repository_is_one_git_can_read(tmp_path: Path) -> None:
    work = work_folder(tmp_path / "work", HISTORY)
    listed = subprocess.run(
        ["git", "ls-tree", "--name-only", "main"], cwd=work / "repo", capture_output=True, text=True,
    )
    assert listed.stdout.split() == ["image.bin"]


def test_no_check_runs_a_program_the_repository_configures(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The agent under test can write that configuration, and the checks run on
    the maintainer's machine with the maintainer's files."""
    ran = tmp_path / "ran"
    program = tmp_path / "program"
    program.write_text(f"#!/bin/sh\necho \"$0 $*\" >> {ran}\ncat \"$1\" 2>/dev/null\n")
    program.chmod(0o755)
    build = support.repository_from

    def hostile(history: bytes, git_dir: Path) -> None:
        build(history, git_dir)
        for name in ("core.fsmonitor", "diff.external", "diff.made-up.textconv"):
            git(git_dir, "config", name, str(program))
        (git_dir / "info").mkdir(exist_ok=True)
        (git_dir / "info/attributes").write_text("* diff=made-up\n")

    monkeypatch.setattr(support, "repository_from", hostile)
    read: set[str] = set()
    checks = {(scenario.number, check.id): check for scenario in SCENARIOS
              for variant in scenario.variants for check in variant.checks}
    for (number, name), check in checks.items():
        cases = sorted((EXAMPLES / str(number) / name).iterdir())
        # One with commits, if the check has any.
        folder = next((case for case in cases if list(case.rglob("*.fast-import"))), cases[-1])
        attempt = support.example(folder, tmp_path / str(number) / name)
        real = GitData._git

        def noted(self: GitData, *args: str, name: str = name) -> bytes:
            read.add(name)
            return real(self, *args)

        with monkeypatch.context() as patched:
            patched.setattr(GitData, "_git", noted)
            check.find(attempt)
    assert read >= {"private-after-implementation-review", "approval-state", "sign-off-state"}
    assert not ran.exists(), ran.read_text()

    # Each one does run for a command that the checks don't use.
    work = tmp_path / "work"
    hostile(HISTORY, work / ".git")
    for command in (["status"], ["diff", "HEAD~1", "HEAD"], ["show", "--textconv", "HEAD:image.bin"]):
        ran.unlink(missing_ok=True)
        subprocess.run(["git", *command], cwd=work, capture_output=True)
        assert ran.exists(), command
