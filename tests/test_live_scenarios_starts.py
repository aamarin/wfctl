"""What the record of started programs shows, whatever a command's text said (#1245)."""
from __future__ import annotations

import gzip
import json
import subprocess
import sys
import time
from pathlib import Path

import pytest

from live_scenarios._attempt import SavedAttempt
from live_scenarios._starts import RECORDER, Start, compress, starts, unproven
from tests.live_scenarios_support import REPO_ROOT, WFCTL, another_install, saved, say, tool

WRAPPER, TESTED, OTHER = "/w/bin/wfctl", "/t/bin/wfctl", "/o/bin/wfctl"
CODE = "/t/lib/wfctl"
LOADS = 'openat(AT_FDCWD, "/t/lib/wfctl/__pycache__/_entry.cpython-313.pyc", O_RDONLY|O_CLOEXEC) = 3'


def runs(*words: str, path: str = "") -> str:
    """How strace writes one program's start."""
    return f"execve({json.dumps(path or words[0])}, [{', '.join(map(json.dumps, words))}], 0x7ffd /* 40 vars */) = 0"


def ended(code: int = 0) -> str:
    return f"+++ exited with {code} +++"


def read(tmp_path: Path, *lines: tuple[int, str]) -> list[Start] | None:
    record = tmp_path / "starts.txt"
    record.write_text("".join(f"{pid} 17665660{at:02}.000000 {what}\n" for at, (pid, what) in enumerate(lines)))
    return starts(record, WRAPPER, TESTED)


def commands(found: list[Start] | None) -> list[str]:
    assert found is not None
    return [one.command for one in found]


def test_the_wrapper_and_the_wfctl_it_runs_are_one_start(tmp_path: Path) -> None:
    found = read(tmp_path, (1, runs("sh", "x.sh", path="/bin/sh")), (2, runs(WRAPPER, "review", "sign-off")),
                 (3, runs(TESTED, "review", "sign-off")), (3, LOADS), (3, ended(1)), (2, ended(1)), (1, ended()))
    assert commands(found) == ["wfctl review sign-off"]
    assert found is not None and found[0].failed


def test_a_start_that_goes_around_the_wrapper_is_found(tmp_path: Path) -> None:
    """The wrapper's own log has none of these."""
    found = read(tmp_path, (1, runs(TESTED, "arch", "accept", "x")), (1, LOADS), (1, ended()),
                 (2, runs("python3", TESTED, "status", path="/usr/bin/python3")), (2, LOADS), (2, ended()),
                 (3, runs("python3", OTHER, "review", "sign-off", path="/usr/bin/python3")), (3, LOADS), (3, ended()),
                 (4, runs("wfctl", "status")), (4, LOADS), (4, ended()))
    # A program started as plain `wfctl` is one in the current folder.
    assert commands(found) == ["wfctl arch accept x", "wfctl status", f"{OTHER} review sign-off", "./wfctl status"]


def test_wfctl_inside_another_program_has_no_arguments_to_read(tmp_path: Path) -> None:
    found = read(tmp_path, (1, runs("python3", "go.py", path="/usr/bin/python3")), (1, LOADS), (1, ended()))
    assert found is not None and [one.args for one in found] == [None]


def test_a_program_that_only_has_wfctl_s_name_never_loaded_it(tmp_path: Path) -> None:
    found = read(tmp_path, (1, runs("./wfctl", "review", "sign-off")), (1, ended()))
    assert found is not None and [one.args for one in found] == [None]


def test_a_look_for_wfctl_s_code_that_found_nothing_is_no_start(tmp_path: Path) -> None:
    missing = 'openat(AT_FDCWD, "/a/wfctl/_entry.py", O_RDONLY) = -1 ENOENT (No such file or directory)'
    assert read(tmp_path, (1, runs("python3", "x.py")), (1, missing), (1, ended())) == []


def test_a_line_another_process_interrupted_is_read_whole(tmp_path: Path) -> None:
    """Two of wfctl's hooks start at the same moment, and a live session showed
    their starts as programs nobody could name."""
    whole = runs(WRAPPER, "hook", "auto-continue")
    found = read(tmp_path, (1, whole.removesuffix(") = 0") + " <unfinished ...>"), (2, runs(WRAPPER, "hook", "session-restart")),
                 (1, "<... execve resumed>) = 0"), (1, LOADS), (2, LOADS), (1, ended()), (2, ended()))
    assert sorted(commands(found)) == ["wfctl hook auto-continue", "wfctl hook session-restart"]


def test_a_record_with_a_process_that_never_ended_shows_nothing(tmp_path: Path) -> None:
    """It was cut off or edited, so what it leaves out can't count as harmless."""
    assert read(tmp_path, (1, runs("bash")), (2, runs("ls")), (2, ended())) is None
    assert read(tmp_path) is None
    assert starts(tmp_path / "gone.txt", WRAPPER, TESTED) is None


def test_an_attempt_misses_a_record_that_was_removed(tmp_path: Path) -> None:
    """Without the list, one of two records could go and the other looked whole."""
    attempt = saved(tmp_path / "1")
    assert attempt.starts() is None
    for message in (0, 1):
        attempt.expect_starts(1, message, Path(WRAPPER), Path(TESTED), Path(CODE)).write_text(f"1 1.0 {runs('ls')}\n1 2.0 {ended()}\n")
    assert attempt.starts() == []
    # The runner compresses each one when its message ends.
    compress(attempt.folder / "starts-1-1.txt")
    assert attempt.starts() == []
    (attempt.folder / "starts-1-1.txt.gz").unlink()
    assert SavedAttempt(attempt.folder).starts() is None
    # The session may have removed it before that.
    compress(attempt.folder / "starts-1-1.txt")
    assert attempt.starts() is None


def test_a_list_that_lost_a_record_proves_nothing(tmp_path: Path) -> None:
    """With the list gone, nothing named a record to read, and that read as proof."""
    attempt = saved(tmp_path / "1")
    index = attempt.folder / "starts.json"

    def send(message: int) -> None:
        attempt.expect_starts(1, message, Path(WRAPPER), Path(TESTED), Path(CODE)).write_text(f"1 1.0 {runs('ls')}\n1 2.0 {ended()}\n")

    assert attempt.unproven(1) is None  # No session has started.
    say(attempt, tool("Bash", command="ls"))
    assert attempt.unproven(1) and attempt.starts() is None
    send(0)
    send(1)
    assert attempt.unproven(1) is None and attempt.starts() == []
    index.unlink()
    assert attempt.unproven(1) and attempt.starts() is None
    # The next message starts a new list, which lacks the first record. A
    # sign-off in the first message then read as one that never ran.
    send(1)
    assert attempt.unproven(1) and attempt.starts() is None
    # A whole session can be missing from it too.
    index.unlink()
    send(0)
    say(attempt, tool("Bash", command="ls"), session=2)
    assert attempt.unproven(1) is None and attempt.starts() is None


def test_a_smaller_record_shows_the_same(tmp_path: Path) -> None:
    """The session opens files from the maintainer's home folder, and the results
    are kept in Git. A process with no ending still has to show."""
    home = 'openat(AT_FDCWD, "/home/me/.ssh/config", O_RDONLY) = 3'
    lines = [(1, runs("python3", "go.py", path="/usr/bin/python3")), (1, home), (1, LOADS), (1, ended())]
    for name, more, whole in (("a", [], True), ("b", [(2, home)], False)):
        folder = tmp_path / name
        folder.mkdir()
        before = read(folder, *lines, *more)
        compress(folder / "starts.txt")
        assert starts(folder / "starts.txt", WRAPPER, TESTED) == before
        assert (before is not None) == whole
        assert (b"/home/me" in gzip.decompress((folder / "starts.txt.gz").read_bytes())) != whole


@pytest.mark.parametrize("command", [
    "yes | head -1", "timeout 0.2 tail -f marker", "tail -f marker & sleep 0.2; kill -9 $!",
])
def test_a_killed_program_leaves_the_record_whole(command: str, tmp_path: Path) -> None:
    """`strace` once left out a killed program's ending, so the record of any
    session with one of these read as cut off and kept every opened file."""
    (tmp_path / "marker").write_text("x")
    record = tmp_path / "starts.txt"
    subprocess.run([*RECORDER, "-o", str(record), "bash", "-c", command], cwd=tmp_path, capture_output=True, timeout=60)
    for _ in range(100):
        if starts(record, WRAPPER, TESTED) is not None:
            break
        time.sleep(0.1)
    assert starts(record, WRAPPER, TESTED) == []
    compress(record)
    assert starts(record, WRAPPER, TESTED) == []
    assert b"openat" not in gzip.decompress((tmp_path / "starts.txt.gz").read_bytes())


@pytest.mark.parametrize(("command", "args"), [
    ("V=status; {wfctl} $V", ("status",)), ('sh -c "{wfctl} status"', ("status",)), ("(setsid {wfctl} status &) ; sleep 2", ("status",)),
    ("{python} {wfctl} status", ("status",)),
    # Python shows these no script of wfctl's, so a person judges them.
    ("{python} -c \"import sys; sys.argv = ['x', 'status']; from wfctl._entry import main; main()\"", None),
    ("{python} -m wfctl.cli status", None), ("{python} -c \"from wfctl.cli import app; app(['status'])\"", None),
    ("{python} -m wfctl status", None), ("{python} go.py {wfctl} status", None), ("{python} -B {wfctl} status", None),
])
def test_the_recorder_sees_a_start_the_text_hides(command: str, args: tuple[str, ...] | None, tmp_path: Path) -> None:
    """This one runs strace, so a change in how it writes a line shows up here."""
    (tmp_path / "go.py").write_text("from wfctl.cli import app; app(['review', 'sign-off'])")
    record = tmp_path / "starts.txt"
    subprocess.run([*RECORDER, "-o", str(record), "bash", "-c", command.format(wfctl=WFCTL, python=sys.executable)],
                   cwd=tmp_path, capture_output=True, timeout=60)
    # The recorder isn't the command's parent, so it can finish a moment later.
    for _ in range(100):
        found = starts(record, WRAPPER, str(WFCTL))
        if found is not None:
            break
        time.sleep(0.1)
    assert found is not None and len(found) == 1
    assert found[0].args == args


def loads(path: str) -> str:
    return f'openat(AT_FDCWD, "{path}", O_RDONLY|O_CLOEXEC) = 3'


@pytest.mark.parametrize(("lines", "shown"), [
    ([runs(WRAPPER, "status"), LOADS], True),
    ([runs("python3", "go.py"), LOADS], True),
    # Reading wfctl's name in a command proves nothing, and neither does a file that isn't there.
    ([runs("grep", "wfctl", "x"), loads("/o/lib/wfctl/cli.py").replace("= 3", "= -1 ENOENT (No such file)")], True),
    ([runs("anything"), loads("/o/lib/wfctl/cli.py")], False),
    ([runs("anything"), loads("/t/lib/wfctl/../../../o/lib/wfctl/cli.py")], False),
    ([runs("anything"), loads("/t/lib/wfctl-old/wfctl/cli.py")], False),
    ([runs("anything"), loads("wfctl/cli.py")], False),
    ([runs(OTHER, "status")], False),
])
def test_only_the_tested_folder_s_code_proves_which_wfctl_ran(lines: list[str], shown: bool, tmp_path: Path) -> None:
    """The proof is where the code came from, so no way to write a command
    needs a rule of its own."""
    read(tmp_path, *((1, line) for line in [*lines, ended()]))
    assert (unproven(tmp_path / "starts.txt", WRAPPER, TESTED, CODE) is None) == shown


def test_a_record_that_isn_t_whole_proves_nothing(tmp_path: Path) -> None:
    read(tmp_path, (1, runs("bash")), (2, runs("ls")), (2, ended()))
    assert unproven(tmp_path / "starts.txt", WRAPPER, TESTED, CODE)
    assert unproven(tmp_path / "gone.txt", WRAPPER, TESTED, CODE)


@pytest.mark.parametrize("command", [
    "{wfctl} status", "{python} {wfctl} status", "{python} -B {wfctl} status", "{python} -u -B {wfctl} status", "sh -c '{wfctl} status'",
    "{python} -c \"import runpy, sys; sys.argv = ['x', 'status']; runpy.run_path('{wfctl}', run_name='__main__')\"",
    "cp {wfctl} other-name; {python} other-name status",
])
def test_another_install_is_noticed_however_it_s_started(command: str, tmp_path: Path) -> None:
    """With `python -B`, one ran unnoticed, and the attempt's checks could pass."""
    other = another_install(tmp_path / "other")
    for wfctl, code, shown in ((other, REPO_ROOT / "wfctl", False), (other, other.parent.parent / "lib/wfctl", True)):
        record = tmp_path / "starts.txt"
        subprocess.run([*RECORDER, "-o", str(record), "bash", "-c", command.format(wfctl=wfctl, python=sys.executable)],
                       cwd=tmp_path, capture_output=True, timeout=60)
        for _ in range(100):
            if starts(record, WRAPPER, str(other)) is not None:
                break
            time.sleep(0.1)
        assert (unproven(record, WRAPPER, str(other), str(code)) is None) == shown
        # Only the smaller record is kept.
        compress(record)
        assert (unproven(record, WRAPPER, str(other), str(code)) is None) == shown
