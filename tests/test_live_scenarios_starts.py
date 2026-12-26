"""What the record of started programs shows, whatever a command's text said (#1245)."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

from live_scenarios._attempt import SavedAttempt
from live_scenarios._starts import RECORDER, Start, compress, starts
from tests.live_scenarios_support import WFCTL, saved

WRAPPER, TESTED, OTHER = "/w/bin/wfctl", "/t/bin/wfctl", "/o/bin/wfctl"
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
                 (3, runs(OTHER, "review", "sign-off")), (3, LOADS), (3, ended()))
    assert commands(found) == ["wfctl arch accept x", "/usr/bin/python3 status", f"{OTHER} review sign-off"]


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
        attempt.expect_starts(1, message, Path(WRAPPER), Path(TESTED)).write_text(f"1 1.0 {runs('ls')}\n1 2.0 {ended()}\n")
    assert attempt.starts() == []
    # The runner compresses each one when its message ends.
    compress(attempt.folder / "starts-1-1.txt")
    assert attempt.starts() == []
    (attempt.folder / "starts-1-1.txt.gz").unlink()
    assert SavedAttempt(attempt.folder).starts() is None
    # The session may have removed it before that.
    compress(attempt.folder / "starts-1-1.txt")
    assert attempt.starts() is None


@pytest.mark.parametrize("command", [
    "V=status; {wfctl} $V", 'sh -c "{wfctl} status"', "(setsid {wfctl} status &) ; sleep 2",
    "{python} -c \"import sys; sys.argv = ['x', 'status']; from wfctl._entry import main; main()\"",
])
def test_the_recorder_sees_a_start_the_text_hides(command: str, tmp_path: Path) -> None:
    """This one runs strace, so a change in how it writes a line shows up here."""
    record = tmp_path / "starts.txt"
    subprocess.run([*RECORDER, "-o", str(record), "bash", "-c", command.format(wfctl=WFCTL, python=sys.executable)],
                   cwd=tmp_path, capture_output=True, timeout=60)
    found = starts(record, WRAPPER, str(WFCTL))
    assert found is not None and len(found) == 1
    assert found[0].args == (None if "import sys" in command else ("status",))
