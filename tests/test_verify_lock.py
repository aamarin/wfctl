"""One `wfctl verify` runs at a time in a worktree (#1370).

After an automatic restart, an agent twice started a second full run beside the
one its last session had left in the background. These tests cover the lock that
refuses the second run, and the ways a lock could block too much or too little.

The first half starts and kills real `wfctl verify` processes, since what holds
the lock after a kill is up to the operating system. The second half holds or
breaks the lock file itself and calls verify in this process. The case and
obligation IDs are the ones in the feature's test plan.
"""
from __future__ import annotations

import contextlib
import errno
import fcntl
import json
import os
import re
import shlex
import signal
import subprocess
import sys
import time
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from pathlib import Path

import pytest

from tests.conftest import git_repo
from wfctl import _verify
from wfctl.core import resolve_agent_dir
from wfctl.evidence import _fault_copy

LOCK_NAME = "wfctl-verify.lock"
WFCTL = [sys.executable, "-c", "from wfctl._entry import main; main()"]
KINDS = {"full": [], "light": ["--light"]}
CHANGED_TESTS = Path(__file__).parents[1] / ".github" / "scripts" / "changed_tests.py"
RECORDS = {"full": "verify.json", "light": "verify-light.json"}
# Generous, since the suite can share the machine with another run.
LIMIT = 60.0

# The command the `verify` lists run. Its files go in a folder named for the
# worktree it runs in. The first start waits for `finish`. A later start adds a
# line to `again` and ends at once, so a second run that wrongly starts fails an
# assertion instead of hanging the test.
JOB = '''
import os, subprocess, sys, time
from pathlib import Path

mode, base = sys.argv[1], Path(sys.argv[2])
here = base / Path.cwd().name
here.mkdir(parents=True, exist_ok=True)

def wait_for(name):
    end = time.monotonic() + 60
    while not (here / name).exists() and time.monotonic() < end:
        time.sleep(0.02)

def child(name):
    # close_fds=False passes on whatever this command inherited, as a shell does.
    subprocess.Popen([sys.executable, __file__, name, str(base)], close_fds=False,
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def write_pid(name):
    (here / "tmp").write_text(str(os.getpid()))
    os.replace(here / "tmp", here / name)

if mode == "survivor":
    write_pid("survivor")
    wait_for("finish")
elif mode == "nested" and "WFCTL_TEST_NESTED" not in os.environ:
    inner = subprocess.run(
        [sys.executable, "-c", "from wfctl._entry import main; main()", "verify"],
        env={**os.environ, "WFCTL_TEST_NESTED": "1"})
    sys.exit(inner.returncode)
elif (here / "started").exists() or mode == "nested":
    with (here / "again").open("a") as f:
        f.write("started again\\n")
else:
    if mode in ("leaves", "parent"):
        child("survivor")
        wait_for("survivor")
    write_pid("started")
    if mode != "leaves":
        wait_for("finish")
'''


# The test the light wrapper picks. It follows `JOB`: the first start waits, and
# a later one leaves a line in `again`.
SLOW_TEST = '''
import os, time
from pathlib import Path

here = Path({here!r})

def test_slow():
    if (here / "started").exists():
        with (here / "again").open("a") as f:
            f.write("started again\\n")
        return
    (here / "tmp").write_text(str(os.getpid()))
    os.replace(here / "tmp", here / "started")
    end = time.monotonic() + 60
    while not (here / "finish").exists() and time.monotonic() < end:
        time.sleep(0.02)
'''


def wait_until(what: str, ready: Callable[[], bool]) -> None:
    end = time.monotonic() + LIMIT
    while not ready():
        assert time.monotonic() < end, f"gave up waiting for {what}"
        time.sleep(0.02)


def ended(pid: int) -> bool:
    """Whether `pid` has exited, counting one nobody has reaped yet, since a
    container's first process may never reap it."""
    state = subprocess.run(["ps", "-o", "stat=", "-p", str(pid)], capture_output=True, text=True)
    return not state.stdout.strip() or state.stdout.strip().startswith("Z")


class Worktree:
    """A repository whose verify lists run `JOB`, and the processes it started."""

    def __init__(self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        self.root = git_repo(tmp_path / "repo")
        self.base = tmp_path / "jobs"
        self.job = tmp_path / "job.py"
        self.job.write_text(JOB)
        self.groups: list[int] = []
        monkeypatch.setenv("WFCTL_STATE_DIR", str(tmp_path / "state"))
        for name in ("WFCTL_BRANCH", "WFCTL_REPO_ROOT"):
            monkeypatch.delenv(name, raising=False)
        self.git("checkout", "-q", "-b", "7-first")
        self.declare("waits")

    def git(self, *args: str) -> None:
        subprocess.run(["git", "-C", str(self.root), *args], check=True, capture_output=True)

    def declare(self, mode: str) -> None:
        command = [sys.executable, str(self.job), mode, str(self.base)]
        (self.root / "wfctl.json").write_text(
            json.dumps({"verify": [command], "verify_light": [command]}))
        self.git("add", "wfctl.json")
        self.git("commit", "-q", "-m", f"verify {mode}")

    def state(self, branch: str = "7-first") -> Path:
        return resolve_agent_dir(self.root, branch)

    def files(self, root: Path | None = None) -> Path:
        return self.base / (root or self.root).name

    def finish(self, root: Path | None = None) -> None:
        (self.files(root) / "finish").touch()

    def pid(self, name: str) -> int:
        return int((self.files() / name).read_text())

    def ran_again(self) -> bool:
        return (self.files() / "again").exists()

    def declare_light_wrapper(self) -> None:
        """Declare this repository's own light test step, with one slow test for
        it to pick. The step is a Python script that starts pytest with
        `subprocess.run`, which closes every descriptor it wasn't told to pass."""
        self.files().mkdir(parents=True, exist_ok=True)
        (self.root / "tests").mkdir()
        (self.root / "tests" / "test_slow.py").write_text(SLOW_TEST.format(here=str(self.files())))
        (self.root / ".gitignore").write_text("__pycache__/\n.pytest_cache/\n")
        command = [sys.executable, str(CHANGED_TESTS), "--base", "7-first~1"]
        (self.root / "wfctl.json").write_text(
            json.dumps({"verify": [command], "verify_light": [command]}))
        self.git("add", ".")
        self.git("commit", "-q", "-m", "a slow test")

    def start(
        self, kind: str = "full", root: Path | None = None, out: int = subprocess.PIPE,
    ) -> subprocess.Popen[str]:
        """Start verify in its own process group and wait for its command."""
        proc = subprocess.Popen(
            [*WFCTL, "verify", *KINDS[kind]], cwd=root or self.root, text=True,
            stdout=out, stderr=subprocess.STDOUT, start_new_session=True,
            # A shell that starts pytest in the background leaves Ctrl-C ignored,
            # and a child inherits that.
            preexec_fn=lambda: signal.signal(signal.SIGINT, signal.default_int_handler),
        )
        self.groups.append(proc.pid)
        wait_until("the first command", (self.files(root) / "started").exists)
        return proc

    def verify(self, kind: str = "full", root: Path | None = None) -> tuple[int, str]:
        """Run verify to its end, and return its exit code and output."""
        proc = subprocess.Popen(
            [*WFCTL, "verify", *KINDS[kind]], cwd=root or self.root, text=True,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, start_new_session=True,
        )
        self.groups.append(proc.pid)
        out, _ = proc.communicate(timeout=LIMIT)
        return proc.returncode, out

    def stop_all(self) -> None:
        for group in self.groups:
            try:
                os.killpg(group, signal.SIGKILL)
            except ProcessLookupError:
                pass


@pytest.fixture
def wt(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[Worktree]:
    worktree = Worktree(tmp_path, monkeypatch)
    yield worktree
    worktree.stop_all()


def head(root: Path) -> str:
    return subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"],
                          check=True, capture_output=True, text=True).stdout.strip()


def old_record(state: Path) -> bytes:
    """A result from an earlier run, in both record files."""
    state.mkdir(parents=True, exist_ok=True)
    data = json.dumps({"command": [["old"]], "exit": 0, "failed": [], "sha": "0" * 40,
                       "dirty": False, "inconclusive": False, "at": "2026-01-01T00:00:00Z"}).encode()
    for name in RECORDS.values():
        (state / name).write_bytes(data)
    return data


# --- Real processes -----------------------------------------------------------


@pytest.mark.parametrize("second", ["full", "light"])
@pytest.mark.parametrize("first", ["full", "light"])
def test_a_second_verify_is_refused_and_names_the_first(wt: Worktree, first: str, second: str) -> None:
    """C1. Light and full block each other, since they compete for the same
    machine and the same working tree."""
    wt.start(first)

    code, out = wt.verify(second)

    assert code == 1, out
    assert not wt.ran_again()
    assert f"A {first} verify is already running in this worktree, on {head(wt.root)[:7]}" in out
    assert re.search(r"since \d\d:\d\d UTC\.", out)
    assert str(wt.state() / RECORDS[first]) in out


def test_a_refusal_leaves_no_trace(wt: Worktree) -> None:
    """C2. A refused run checked nothing. A record would read as a verdict, and
    an event would count in `wfctl timings` as a run that failed."""
    old = old_record(wt.state())
    wt.start()
    log = wt.state() / "events.jsonl"
    before = log.read_bytes() if log.exists() else None

    code, out = wt.verify()

    assert code == 1, out
    assert [(wt.state() / name).read_bytes() for name in RECORDS.values()] == [old, old]
    assert (log.read_bytes() if log.exists() else None) == before


@pytest.mark.parametrize("how", [signal.SIGTERM, signal.SIGKILL], ids=["term", "kill"])
def test_a_killed_verify_blocks_while_its_command_runs(wt: Worktree, how: signal.Signals) -> None:
    """C4. The tests are what use the machine, and they outlive wfctl. A lock
    only wfctl held was free the moment it died."""
    first = wt.start()
    first.send_signal(how)
    first.wait(LIMIT)

    code, out = wt.verify()

    assert code == 1, out
    assert not wt.ran_again()
    assert f"A verify on {head(wt.root)[:7]} was stopped, but the tests it started are still running." in out


def test_verify_recovers_by_itself_once_a_killed_runs_command_ends(wt: Worktree) -> None:
    """C5. The killed run recorded nothing, so the next one has to run, with no
    file for anyone to delete first."""
    old = old_record(wt.state())
    first = wt.start()
    first.kill()
    first.wait(LIMIT)
    wt.finish()
    wait_until("the command to end", lambda: ended(wt.pid("started")))
    assert (wt.state() / "verify.json").read_bytes() == old

    code, out = wt.verify()

    assert code == 0, out
    assert json.loads((wt.state() / "verify.json").read_text())["sha"] == head(wt.root)


def test_a_killed_verify_with_nothing_left_running_blocks_nothing(wt: Worktree) -> None:
    """C6. Details left in the lock file aren't a held lock."""
    first = wt.start()
    first.kill()
    first.wait(LIMIT)
    os.kill(wt.pid("started"), signal.SIGKILL)
    wait_until("the command to end", lambda: ended(wt.pid("started")))

    code, out = wt.verify()

    assert code == 0, out


def test_switching_branches_does_not_get_past_a_running_verify(wt: Worktree) -> None:
    """C9. The state folder follows the branch, so a lock kept there would be a
    different file after the switch. The message still names the first run's
    record, which the new branch's folder doesn't hold."""
    wt.start()
    wt.git("checkout", "-q", "-b", "8-second")

    code, out = wt.verify()

    assert code == 1, out
    assert not wt.ran_again()
    assert str(wt.state("7-first") / "verify.json") in out


def test_two_worktrees_verify_at_the_same_time(wt: Worktree, tmp_path: Path) -> None:
    """C10. Each worktree has its own files, and agents work in several at once."""
    other = tmp_path / "other"
    wt.git("worktree", "add", "-q", "-b", "8-second", str(other))
    first = wt.start()
    wt.files(other).mkdir(parents=True)
    wt.finish(other)

    code, out = wt.verify(root=other)

    assert code == 0, out
    assert first.poll() is None


def test_a_process_left_by_a_finished_verify_does_not_block_the_next(wt: Worktree) -> None:
    """C12. A suite can leave a build daemon behind, which inherited the lock.
    Closing the lock without unlocking it would block verify until it exits."""
    wt.declare("leaves")
    code, out = wt.verify()
    assert code == 0, out
    assert not ended(wt.pid("survivor"))

    code, out = wt.verify()

    assert code == 0, out
    assert wt.ran_again()


def test_an_interrupted_light_verify_stays_locked_while_its_tests_run(wt: Worktree) -> None:
    """C27. `changed_tests.py` starts pytest without the lock's descriptor, as any
    Python script does by default. Python killed the script when wfctl was
    interrupted, so nothing held the lock, and a second run started beside the
    tests. C13 missed it because its child inherits the lock."""
    old = old_record(wt.state())
    wt.declare_light_wrapper()
    first = wt.start("light")
    first.send_signal(signal.SIGINT)
    first.wait(LIMIT)
    assert not ended(wt.pid("started"))

    code, out = wt.verify("light")

    assert code == 1, out
    assert not wt.ran_again()
    assert "was stopped, but the tests it started are still running" in out
    assert (wt.state() / "verify-light.json").read_bytes() == old
    wt.finish()
    wait_until("the tests to end", lambda: ended(wt.pid("started")))
    wait_until("the lock to be free", lambda: wt.verify("light")[0] == 0)
    assert wt.ran_again()


@pytest.mark.parametrize("output", ["pipe", "terminal"])
def test_an_interrupt_with_no_output_left_keeps_the_worktree_locked(wt: Worktree, output: str) -> None:
    """C30. An agent's shell can close verify's output before it interrupts it.
    The warning that the tests are still running then failed to print, and that
    error replaced the interrupt and unlocked the worktree."""
    reader, writer = os.pipe() if output == "pipe" else os.openpty()
    first = wt.start(out=writer)
    os.close(writer)
    os.close(reader)
    first.send_signal(signal.SIGINT)
    first.wait(LIMIT)
    assert not ended(wt.pid("started"))

    code, out = wt.verify()

    assert code == 1, out
    assert not wt.ran_again()


def test_tests_that_outlive_ctrl_c_and_their_script_keep_the_worktree_locked(wt: Worktree) -> None:
    """C31. A shell starts a background job with Ctrl-C ignored, so Ctrl-C ends
    the script and not its tests. wfctl took the script's end for theirs."""
    job = shlex.join([sys.executable, str(wt.job), "waits", str(wt.base)])
    (wt.root / "wfctl.json").write_text(
        json.dumps({"verify": [["sh", "-c", f"{job} & wait"]], "verify_light": []}))
    wt.git("commit", "-q", "-am", "a script with a background job")
    first = wt.start()
    os.killpg(first.pid, signal.SIGINT)
    first.wait(LIMIT)
    assert not ended(wt.pid("started"))

    code, out = wt.verify()

    assert code == 1, out
    assert not wt.ran_again()
    wt.finish()
    wait_until("the tests to end", lambda: ended(wt.pid("started")))
    code, out = wt.verify()
    assert code == 0, out


def test_ctrl_c_stops_the_tests_and_frees_the_worktree(wt: Worktree) -> None:
    """C28. A terminal sends Ctrl-C to every process in the group, so the tests
    stop by themselves. Nothing may be left running or locked after it."""
    wt.declare_light_wrapper()
    first = wt.start("light")
    os.killpg(first.pid, signal.SIGINT)
    out, _ = first.communicate(timeout=LIMIT)

    assert ended(wt.pid("started"))
    assert "still running" not in out
    code, out = wt.verify("light")
    assert code == 0, out


def test_a_run_whose_event_cannot_be_logged_still_frees_the_worktree(wt: Worktree) -> None:
    """C29. The commands have ended by the time the event is written. A process
    one of them left behind held the lock after that write failed, so every later
    verify was refused until the process exited."""
    wt.declare("leaves")
    log = wt.state() / "events.jsonl"
    log.mkdir(parents=True)
    code, out = wt.verify()
    assert code != 0, out
    assert not ended(wt.pid("survivor"))
    log.rmdir()

    code, out = wt.verify()

    assert code == 0, out


def test_an_interrupted_verify_stays_locked_while_a_child_survives(wt: Worktree) -> None:
    """C13. A command can be killed and leave behind a child that inherited the
    lock. Unlocking after an interrupt would free the worktree under it."""
    wt.declare("parent")
    first = wt.start()
    first.send_signal(signal.SIGINT)
    first.wait(LIMIT)
    with contextlib.suppress(ProcessLookupError):
        os.kill(wt.pid("started"), signal.SIGKILL)
    wait_until("the command to end", lambda: ended(wt.pid("started")))
    assert not ended(wt.pid("survivor"))

    code, out = wt.verify()

    assert code == 1, out
    assert "was stopped" in out
    wt.finish()
    wait_until("the child to end", lambda: ended(wt.pid("survivor")))
    code, out = wt.verify()
    assert code == 0, out


def test_a_verify_inside_a_verify_fails_the_outer_run(wt: Worktree) -> None:
    """C15. The outer run holds the lock its own command asks for, so the list
    can never pass. The command stops after one level, since nothing else would."""
    wt.declare("nested")

    code, out = wt.verify()

    assert code == 1, out
    assert "already running in this worktree" in out
    assert not wt.ran_again()


# --- The lock file, held or broken by the test --------------------------------


class Repo:
    """A repository whose only verify command creates `ran`."""

    def __init__(self, tmp_path: Path) -> None:
        self.root = git_repo(tmp_path / "repo")
        self.state = tmp_path / "state"
        self.state.mkdir()
        self.lock = self.root / ".git" / LOCK_NAME
        self.ran = tmp_path / "ran"
        self.command = ["touch", str(self.ran)]

    def verify(self, capsys: pytest.CaptureFixture[str]) -> tuple[int, str]:
        (self.root / "wfctl.json").write_text(
            json.dumps({"verify": [self.command], "verify_light": [self.command]}))
        code = _verify.perform(self.state, self.root, "7-first")
        return code, capsys.readouterr().out

    def recorded(self) -> bool:
        record = _verify.load_record(self.state)
        return record is not None and record["exit"] == 0


@pytest.fixture
def repo(tmp_path: Path) -> Repo:
    return Repo(tmp_path)


@contextmanager
def held(lock: Path, content: bytes) -> Iterator[int]:
    """Hold the lock the way another process would, with `content` in it.

    `flock` belongs to the open file, so a second open in this process meets it
    too."""
    lock.write_bytes(content)
    fd = os.open(lock, os.O_RDWR)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        yield fd
    finally:
        os.close(fd)


def pid_namespace() -> str | None:
    """Only Linux has PID namespaces, so there's no link to read elsewhere."""
    try:
        return os.readlink("/proc/self/ns/pid")
    except OSError:
        return None


def details(**over: object) -> dict[str, object]:
    """What a live full run writes. This process stands in for its wfctl."""
    return {
        "kind": "full", "sha": "216fa91" + "0" * 33, "started": "2026-12-23T14:02:11Z",
        "record": "/state/verify.json", "pid": os.getpid(),
        "pid_started": _fault_copy.leader_started(os.getpid()),
        "pid_namespace": pid_namespace(), **over,
    }


def encoded(**over: object) -> bytes:
    return json.dumps(details(**over)).encode()


def dead_pid() -> int:
    proc = subprocess.Popen(["true"])
    proc.wait()
    return proc.pid


def gone() -> dict[str, object]:
    return {"pid": dead_pid(), "pid_started": "an earlier start"}


UNREADABLE = "A verify is already running in this worktree, but wfctl can't read its details."


@pytest.mark.parametrize("message", ["running", "stopped", "unreadable", "warning"])
def test_no_message_promises_a_result(
    repo: Repo, capsys: pytest.CaptureFixture[str], message: str,
) -> None:
    """C3. The first draft said the result "will be recorded", and a run that is
    killed later records none. An agent told to expect one would wait for it."""
    if message == "warning":
        repo.lock.symlink_to(repo.state / "elsewhere")
        _, out = repo.verify(capsys)
        lines = [line for line in out.splitlines() if "Couldn't lock this worktree" in line]
        assert len(lines) == 1, out
        assert "result" not in lines[0]
        return

    content = {"running": encoded(), "stopped": encoded(**gone()), "unreadable": b""}[message]
    with held(repo.lock, content):
        _, out = repo.verify(capsys)

    shown = " ".join(out.split())
    if message == "running":
        assert "Nothing was run. If it finishes, its result will be recorded in" in shown
        assert shown.count("will be recorded") == 1
        assert "run this again if there's no result" in shown
    elif message == "stopped":
        assert "It won't record a result." in shown
        assert "will be recorded" not in shown
    else:
        assert UNREADABLE in shown
        assert "run this again if there's no result" in shown
        assert "will be recorded" not in shown


@pytest.mark.parametrize("content", [
    b"", b"{half", b"[1]", b'{"kind": "full"}',
    encoded(sha=5), encoded(kind="other"), encoded(started="yesterday"),
    encoded(record=None), encoded(pid="1"), encoded(pid=True), encoded(pid_started=7),
], ids=["empty", "unparseable", "not-an-object", "missing-fields", "sha", "kind",
        "started", "record", "pid", "pid-bool", "pid-started"])
def test_a_held_lock_refuses_whatever_its_details_hold(
    repo: Repo, capsys: pytest.CaptureFixture[str], content: bytes,
) -> None:
    """C7. The details only choose the message. If damaged ones let a run
    through, editing the file would be a way past the lock."""
    with held(repo.lock, content):
        code, out = repo.verify(capsys)

    assert code == 1, out
    assert not repo.ran.exists()
    assert UNREADABLE in out
    assert "since" not in out


def test_a_run_that_cannot_write_its_details_leaves_no_earlier_ones(
    repo: Repo, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C7. A killed run's details left in place would describe this run as
    stopped, and send the reader after tests that aren't there."""
    repo.lock.write_bytes(encoded(**gone()))
    seen = repo.state / "seen"
    repo.command = ["cp", str(repo.lock), str(seen)]
    write_details = _fault_copy.RunLock.write

    def full_disk(self: _fault_copy.RunLock, content: dict | None) -> None:
        if content is not None:
            raise OSError(errno.ENOSPC, "No space left on device")
        write_details(self, content)

    monkeypatch.setattr(_fault_copy.RunLock, "write", full_disk)

    code, out = repo.verify(capsys)

    assert code == 0, out
    assert seen.read_bytes() == b""


def test_a_held_lock_nobody_can_read_still_refuses(
    repo: Repo, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C8. A failed read and an unusable lock are both an `OSError`, and only
    the second may let the run go on."""
    read_bytes = Path.read_bytes

    def unreadable(self: Path) -> bytes:
        if self.name == LOCK_NAME:
            raise OSError(errno.EIO, "Input/output error")
        return read_bytes(self)

    monkeypatch.setattr(Path, "read_bytes", unreadable)
    with held(repo.lock, encoded()):
        code, out = repo.verify(capsys)

    assert code == 1, out
    assert not repo.ran.exists()
    assert UNREADABLE in out


@pytest.mark.parametrize("why", ["link", "unsupported", "no-git-folder", "no-fcntl"])
def test_verify_warns_and_runs_when_no_lock_can_be_used(
    repo: Repo, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path, why: str,
) -> None:
    """C11. The lock only prevents duplicate work, and a verify that can't run
    at all would block the PR."""
    if why == "link":
        repo.lock.symlink_to(repo.state / "elsewhere")
    elif why == "unsupported":
        def flock(fd: int, operation: int) -> None:
            raise OSError(errno.ENOTSUP, "Operation not supported")
        monkeypatch.setattr(fcntl, "flock", flock)
    elif why == "no-git-folder":
        repo.root = tmp_path / "plain"
        repo.root.mkdir()
    else:
        monkeypatch.delitem(sys.modules, "wfctl.evidence._fault_copy")
        monkeypatch.setitem(sys.modules, "fcntl", None)

    code, out = repo.verify(capsys)

    assert code == 0, out
    assert re.search(r"⚠ Couldn't lock this worktree \(.+\), so a second verify could run", out), out
    assert repo.ran.exists()
    assert repo.recorded()


def on_first_wait(monkeypatch: pytest.MonkeyPatch, act: Callable[[], object]) -> None:
    """Run `act` in place of the pause before verify tries the lock again."""
    calls: list[float] = []

    def pause(seconds: float) -> None:
        if not calls:
            act()
        calls.append(seconds)

    monkeypatch.setattr(time, "sleep", pause)


@pytest.mark.parametrize("left", ["details", "nothing"])
def test_a_run_that_finishes_during_the_check_is_not_called_stopped(
    repo: Repo, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch, left: str,
) -> None:
    """C14. The first run's process can end between the failed lock and the look
    at its process ID. It would then read as stopped with its tests running. A
    normal end also empties the file before it unlocks, and a check that lands
    between the two was refused by a lock that was already free."""
    with held(repo.lock, encoded(**gone()) if left == "details" else b"") as fd:
        on_first_wait(monkeypatch, lambda: fcntl.flock(fd, fcntl.LOCK_UN))
        code, out = repo.verify(capsys)

    assert code == 0, out
    assert "stopped" not in out
    assert repo.ran.exists()


@pytest.mark.parametrize("holder", ["reused-pid", "no-start-time", "new-holder", "markup"])
def test_the_refusal_describes_the_run_that_holds_the_lock(
    repo: Repo, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch, holder: str,
) -> None:
    """C20. The wrong message sends the reader to wait for a result that isn't
    coming, or to stop tests that belong to a healthy run."""
    content = {
        "reused-pid": encoded(pid_started="an earlier start"),
        "no-start-time": encoded(pid=dead_pid(), pid_started=None),
        "new-holder": encoded(**gone()),
        "markup": encoded(record="/a/[bold]b[/bold]/\x1b[31mverify.json"),
    }[holder]
    with held(repo.lock, content):
        if holder == "new-holder":
            on_first_wait(monkeypatch, lambda: repo.lock.write_bytes(encoded(sha="b" * 40)))
        code, out = repo.verify(capsys)

    assert code == 1, out
    assert not repo.ran.exists()
    if holder == "reused-pid":
        assert "A verify on 216fa91 was stopped" in out
    elif holder == "no-start-time":
        assert "A full verify is already running in this worktree, on 216fa91 since 14:02 UTC." in out
    elif holder == "new-holder":
        assert "already running in this worktree, on bbbbbbb" in out
    else:
        assert "\x1b" not in out
        assert "/a/[bold]b[/bold]/\\x1b[31mverify.json" in out


@pytest.mark.parametrize("why", ["start-time-unreadable", "other-namespace"])
def test_a_run_wfctl_cannot_look_up_is_not_called_stopped(
    repo: Repo, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch, why: str,
) -> None:
    """C24. A sandbox can block `ps`, and a container numbers its own processes.
    Either one made a healthy run read as stopped, and the message told the
    reader to stop its tests."""
    if why == "start-time-unreadable":
        content = encoded()
        monkeypatch.setattr(_fault_copy, "leader_started", lambda pid: None)
    else:
        content = encoded(**gone(), pid_namespace="pid:[1]")
    with held(repo.lock, content):
        code, out = repo.verify(capsys)

    assert code == 1, out
    assert not repo.ran.exists()
    assert "A full verify is already running in this worktree, on 216fa91 since 14:02 UTC." in out
    assert "stopped" not in out


@pytest.mark.skipif(not Path("/proc/self/stat").exists(), reason="only /proc shows the state")
def test_a_killed_run_nobody_reaped_is_called_stopped(
    repo: Repo, capsys: pytest.CaptureFixture[str],
) -> None:
    """C26. A container's first process may never reap a killed verify. The
    process then stays listed with its start time, so the refusal said the run
    was still going and might record a result."""
    killed = subprocess.Popen(["sleep", "60"])
    try:
        pid_started = _fault_copy.leader_started(killed.pid)
        killed.kill()
        # WNOWAIT leaves the process unreaped.
        os.waitid(os.P_PID, killed.pid, os.WEXITED | os.WNOWAIT)
        assert pid_started and _fault_copy.leader_started(killed.pid) == pid_started
        with held(repo.lock, encoded(pid=killed.pid, pid_started=pid_started)):
            code, out = repo.verify(capsys)
    finally:
        killed.wait()

    assert code == 1, out
    assert not repo.ran.exists()
    assert "A verify on 216fa91 was stopped" in out
    assert "already running" not in out


def test_a_refusal_leaves_out_the_commit_of_a_run_that_had_none(
    repo: Repo, capsys: pytest.CaptureFixture[str],
) -> None:
    """C23. Verify runs before a repository's first commit too, and "on since"
    would read as a broken message."""
    with held(repo.lock, encoded(sha="")):
        code, out = repo.verify(capsys)

    assert code == 1, out
    assert "already running in this worktree, since 14:02 UTC." in out
