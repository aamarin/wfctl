"""The pieces `wfctl fault` runs a patch with: a copy of the commit, a lock,
and a test command started so wfctl can stop it.

The copy is a shared clone under the state directory, not a worktree, so the
worktree guard, workmux, and `doctor` never see it
(`880-fault-copy-is-shared-clone.md`). Everything here is a mechanism. Which
outcome a run gets, and which record it writes, is `_faults`'s business.
"""
from __future__ import annotations

import contextlib
import errno
import fcntl
import json
import math
import os
import re
import shutil
import signal
import stat
import subprocess
import tempfile
import threading
import time
from collections.abc import Callable, Iterable, Iterator, Sequence
from pathlib import Path
from typing import BinaryIO, NamedTuple, TypeGuard

from wfctl.core import write_atomic

from ._fault_outcome import parse_name_status

LOCK_WAIT_SECONDS = 2.0
_LOCK_POLL_SECONDS = 0.1
_RUN_ID = re.compile(r"\d{8}T\d{6}Z-\d+")


def is_run_id(name: str) -> bool:
    """Whether `name` has the shape of a run's ID, `20261206T192200Z-41822`."""
    return _RUN_ID.fullmatch(name) is not None


# The copy ---------------------------------------------------------------


def run_git(
    cwd: Path, *args: str, env: dict[str, str] | None = None, stdin: bytes | None = None,
    noted: Sequence[int] = (),
) -> subprocess.CompletedProcess[bytes]:
    """Run `git` with stop signals held, as `run_command` runs the tests."""
    return _run_held(["git", *args], cwd=cwd, env=env, stdin=stdin, noted=noted)


def _run_held(
    argv: list[str], *, cwd: Path | None = None, env: dict[str, str] | None = None,
    stdin: bytes | None = None, timeout: int | None = None, noted: Sequence[int] = (),
) -> subprocess.CompletedProcess[bytes]:
    """Run one of wfctl's own programs with stop signals held, for up to
    `timeout` seconds, or without a limit when it is None. One that passes its
    limit is killed, so its exit code isn't 0.

    `noted` is the list of signals a caller has noted and not acted on yet. If
    it has any, the program never starts, and this raises InterruptedError.

    A signal kills the program, and the caller's handler gets it only once the
    program is gone. `subprocess.run` can't promise that: it has no process to
    kill while git is starting, so git would go on writing a copy wfctl is
    deleting.

    The program reads and writes files here rather than pipes, so wfctl can wait
    for it without feeding it. Python 3.11 and 3.12 can't resume sending input
    to a pipe after a wait with a limit.
    """
    with (
        tempfile.TemporaryFile() as given,
        tempfile.TemporaryFile() as out,
        tempfile.TemporaryFile() as err,
        _signals_held() as held,
    ):
        # Checked only here, since every later signal goes to `held`. A check
        # before this point would miss one that arrives in between.
        if noted:
            raise InterruptedError(errno.EINTR, f"stopped by {signal.Signals(noted[0]).name}")
        if stdin is not None:
            given.write(stdin)
            given.flush()
            # The program reads from the descriptor's own position, which
            # `seek` on the buffered file can leave alone.
            os.lseek(given.fileno(), 0, os.SEEK_SET)
        proc = subprocess.Popen(
            argv, cwd=cwd, env=env, stdin=None if stdin is None else given, stdout=out, stderr=err,
        )
        try:
            _wait(proc, timeout, held)
        finally:
            proc.kill()
            proc.wait()
        out.seek(0)
        err.seek(0)
        return subprocess.CompletedProcess(argv, proc.returncode, out.read(), err.read())


class Copy:
    """A clone of the repository at one commit, which wfctl patches, tests,
    and resets between faults.

    `last_mtime` is the mtime clock research R10 describes. Every file wfctl
    writes in the copy gets an mtime later than the current time and than any
    mtime it set before. As a result, a cache keyed on the source's mtime,
    such as CPython's `__pycache__` or `make`'s output, never serves a build
    of an earlier fault.
    """

    def __init__(self, path: Path, sha: str) -> None:
        self.path = path
        # The commit the records name. A test command can commit in the copy,
        # so `HEAD` isn't it.
        self.sha = sha
        self.last_mtime = 0
        # The ignored files the baseline left, by path, with each one's
        # mtime and size. None until `keep_ignored` runs.
        self.ignored: dict[str, tuple[int, int]] | None = None

    @classmethod
    def make(cls, repo_root: Path, path: Path, sha: str) -> Copy:
        path.parent.mkdir(parents=True, exist_ok=True)
        cloned = run_git(repo_root, "clone", "-q", "--shared", "--no-checkout", str(repo_root), str(path))
        if cloned.returncode != 0:
            raise OSError(f"git clone failed: {cloned.stderr.decode(errors='replace').strip()}")
        checked = run_git(path, "checkout", "-q", "--detach", sha)
        if checked.returncode != 0:
            raise OSError(f"git checkout failed: {checked.stderr.decode(errors='replace').strip()}")
        return cls(path, sha)

    def patch_paths(self, patch: bytes) -> list[tuple[str, str]] | None:
        """Every path the patch changes, with git's status letter, or None
        when the patch doesn't apply to the commit.

        The patch is applied to a temporary index and never to the copy's
        files, so the check needs no reset. `--no-renames` reports both sides
        of a rename.
        """
        index = self.path.parent / f"{self.path.name}.index"
        env = {**os.environ, "GIT_INDEX_FILE": str(index)}
        try:
            if run_git(self.path, "read-tree", self.sha, env=env).returncode != 0:
                return None
            if run_git(self.path, "apply", "--cached", "-", env=env, stdin=patch).returncode != 0:
                return None
            diff = run_git(self.path, "diff", "--cached", "--name-status", "-z", "--no-renames", self.sha, env=env)
            if diff.returncode != 0:
                return None
            return parse_name_status(diff.stdout)
        finally:
            index.unlink(missing_ok=True)

    def apply(self, patch: bytes, paths: Iterable[str]) -> bool:
        """Apply the patch's bytes on stdin. The caller checked those bytes,
        and the file they came from stays writable by the test command."""
        if run_git(self.path, *self._pin(), "apply", "-", stdin=patch).returncode != 0:
            return False
        self.stamp(paths)
        return True

    def reset(self, created: Iterable[str], touched: Iterable[str]) -> None:
        """Put the copy back at its commit and keep the ignored files the
        baseline left.

        `git clean -fd` without `-x` keeps the environment the baseline built,
        such as `.venv` or `node_modules`, but it also skips a file the patch
        created that `.gitignore` matches. So wfctl deletes the created paths
        by name first, and then every ignored file the run added or changed
        since `keep_ignored`. A build tool that reuses its output whenever the
        output exists would otherwise load the last fault's build (#1058).
        """
        for rel in created:
            self._delete(rel)
        if self.ignored is not None:
            for rel, stamp in self._ignored_now().items():
                if self.ignored.get(rel) != stamp:
                    self._delete(rel)
        try:
            self.restore()
            self._git_or_raise("clean", "-q", "-fd")
        except InterruptedError:
            raise
        except OSError:
            # A test can leave a folder read-only, and git can't write in it
            # or delete it. Opening every such folder costs a walk of the
            # copy, so it runs only after git fails.
            _open_folders(self.path)
            self.restore()
            self._git_or_raise("clean", "-q", "-fd")
        self.stamp(touched)

    def keep_ignored(self) -> None:
        """Record the ignored files as they are now, for `reset` to return
        to. Called once, after the baseline built them."""
        self.ignored = self._ignored_now()

    def _ignored_now(self) -> dict[str, tuple[int, int]]:
        done = run_git(self.path, *self._pin(), "ls-files", "-z", "--others", "--ignored", "--exclude-standard")
        if done.returncode != 0:
            raise OSError(f"git ls-files failed: {done.stderr.decode(errors='replace').strip()}")
        out = {}
        for raw in done.stdout.split(b"\0"):
            if not raw:
                continue
            rel = os.fsdecode(raw)
            try:
                st = os.lstat(self.path / rel)
            except OSError:
                continue
            out[rel] = (st.st_mtime_ns, st.st_size)
        return out

    def _delete(self, rel: str) -> None:
        target = self.path / rel
        if not self._inside(target):
            return
        # A test or a build tool can make the folder holding the file
        # read-only, as Go's module cache does, and the unlink would raise.
        # Only the owner's bits are added, so a folder the next fault's tests
        # see keeps the mode it had at the baseline.
        for parent in target.parents:
            if parent == self.path or not parent.is_relative_to(self.path):
                break
            if not parent.is_symlink():
                _open_folder(str(parent))
        remove_leftover(target)

    def restore(self) -> None:
        """Put the index and the tracked files back at the commit. A test can
        stage a change, which `checkout -- .` would restore from."""
        self._git_or_raise("reset", "-q", "--hard", self.sha)

    def _pin(self) -> tuple[str, ...]:
        # The test command runs in the copy and can set `core.worktree` in its
        # git config, which would point the next apply, reset, and `clean -fd`
        # at another folder, such as the production worktree. Both options
        # given on the command line override that config.
        #
        # git still follows other files in `.git` that can send `reset --hard`
        # to another repository's branch. wfctl refuses three of them, which a
        # tool or a test fixture can leave behind by accident: a gitfile at
        # `.git`, a `commondir` file inside it, and a linked `refs` folder.
        # The list isn't complete, and it isn't a sandbox: test code that
        # means to reach the production repository runs as the user and can
        # do so directly, as the accepted record
        # `fault-outcome-from-test-report` says.
        git_dir = self.path / ".git"
        if git_dir.is_symlink() or not git_dir.is_dir():
            raise OSError(f"the copy's .git is no longer a folder: {git_dir}")
        if os.path.lexists(git_dir / "commondir"):
            raise OSError(f"the copy's .git names another repository in commondir: {git_dir}")
        if (git_dir / "refs").is_symlink():
            raise OSError(f"the copy's .git/refs is a link: {git_dir}")
        return ("--git-dir", str(git_dir), "--work-tree", str(self.path))

    def _git_or_raise(self, *args: str) -> None:
        done = run_git(self.path, *self._pin(), *args)
        if done.returncode != 0:
            raise OSError(f"git {args[0]} failed: {done.stderr.decode(errors='replace').strip()}")

    def stamp(self, paths: Iterable[str]) -> None:
        t = max(math.ceil(time.time()), self.last_mtime + 1)
        for rel in paths:
            target = self.path / rel
            if not self._inside(target):
                continue
            if target.exists() and not target.is_symlink():
                os.utime(target, (t, t))
        self.last_mtime = t

    def _inside(self, target: Path) -> bool:
        """Whether `target`'s folder still resolves into the copy. The test
        command can replace a folder with a link, and a delete or a touch
        through it would land outside."""
        return target.parent.resolve().is_relative_to(self.path.resolve())

    def remove(self) -> None:
        remove_leftover(self.path)


# The test command -------------------------------------------------------


class Ran(NamedTuple):
    exit: int | None
    timed_out: bool
    seconds: float


# How long `ps` gets to answer. It normally takes milliseconds.
_PS_SECONDS = 5


def leader_started(pid: int, noted: Sequence[int] = ()) -> str | None:
    """When `pid` started, as text another run can compare, or None when
    there's no such process or no way to tell. A `ps` that a signal cut short
    raises InterruptedError instead, since that says nothing about the process.
    So does one that never ran because of a signal in `noted`.

    Linux's `/proc` comes first, since a slim container often has no `ps`.
    Its start time counts clock ticks since boot, so the boot ID goes with
    it, and a reboot never makes two processes look the same. Elsewhere,
    `LC_ALL=C` and `TZ=UTC` keep `ps`'s text the same whoever runs wfctl."""
    try:
        stat_line = Path(f"/proc/{pid}/stat").read_text()
        boot = Path("/proc/sys/kernel/random/boot_id").read_text().strip()
    except OSError:
        pass
    else:
        # The command name sits in parentheses and can hold spaces, so the
        # fields are counted from the last `)`. The start time is field 22.
        fields = stat_line.rpartition(")")[2].split()
        if len(fields) > 19:
            return f"{boot} {fields[19]}"
    env = {**os.environ, "LC_ALL": "C", "TZ": "UTC"}
    try:
        done = _run_held(["ps", "-o", "lstart=", "-p", str(pid)], env=env, timeout=_PS_SECONDS, noted=noted)
    except InterruptedError:
        raise
    except OSError:
        return None
    text = done.stdout.decode(errors="replace").strip()
    return text if done.returncode == 0 and text else None


# `pid_t` is a signed 32-bit integer on every platform wfctl runs on, and
# `killpg` raises OverflowError on a number past it.
_PID_LIMIT = 2 ** 31


def usable_pgid(pgid: object) -> TypeGuard[int]:
    """Whether a group number read from a state file can name a group wfctl
    started. `killpg` reads 0 as wfctl's own group and rejects -1, and the
    agent can write the file, so the number is checked before any signal."""
    return isinstance(pgid, int) and 1 < pgid < _PID_LIMIT and pgid != os.getpgrp()


def process_alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def group_alive(pgid: int) -> bool:
    try:
        os.killpg(pgid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def kill_group(pgid: int) -> None:
    try:
        os.killpg(pgid, signal.SIGKILL)
    except (ProcessLookupError, PermissionError):
        pass


STOP_SIGNALS = (signal.SIGINT, signal.SIGTERM, signal.SIGHUP)
# The longest wait between two checks for a noted signal. `Popen.wait` sleeps
# as long at most when it has a limit.
_WAIT_SECONDS = 0.05


@contextlib.contextmanager
def _signals_held() -> Iterator[list[int]]:
    """Note each stop signal instead of handling it, and hand them to the
    caller's handler at the end, in order, until it raises. Yields the list
    they're noted in. A signal the caller ignores stays ignored.

    If that handler returns instead of raising, this raises InterruptedError.
    The step inside was cut short, and its result would read as a failure of
    git or of the tests.

    A handler that raises can interrupt Python between any two steps. One that
    raises inside `Popen.wait` or `Popen.poll` can leave the lock they share
    taken, and the next wait then never ends (#1440).
    """
    # Only the main thread can set handlers, and it's the only one they run in.
    if threading.current_thread() is not threading.main_thread():
        yield []
        return
    held: list[int] = []
    with signals_blocked():
        previous = {
            sig: signal.signal(sig, lambda signum, _frame: held.append(signum))
            for sig in STOP_SIGNALS if signal.getsignal(sig) is not signal.SIG_IGN
        }
    try:
        yield held
    finally:
        with signals_blocked():
            for sig, handler in previous.items():
                signal.signal(sig, handler)
        for signum in held:
            signal.raise_signal(signum)
        if held:
            raise InterruptedError(errno.EINTR, f"stopped by {signal.Signals(held[0]).name}")


@contextlib.contextmanager
def signals_blocked() -> Iterator[None]:
    """Have the system keep the stop signals until the block ends, so one can't
    raise while only some of the handlers are swapped. A process started here
    would inherit the block, so nothing else belongs inside."""
    # Read before the block goes in. A signal from just before it can still
    # raise out of the second call, and the block has to come off then too.
    before = signal.pthread_sigmask(signal.SIG_BLOCK, ())
    try:
        signal.pthread_sigmask(signal.SIG_BLOCK, STOP_SIGNALS)
        yield
    finally:
        signal.pthread_sigmask(signal.SIG_SETMASK, before)


def _wait(proc: subprocess.Popen[bytes], timeout: int | None, held: list[int]) -> int | None:
    """The command's exit code, or None once `timeout` seconds pass or a
    signal is noted in `held`.

    `Popen.wait` can't be used here, since it goes back to waiting after a
    handler that only notes the signal."""
    deadline = None if timeout is None else time.monotonic() + timeout
    delay = 0.0005
    while not held:
        code = proc.poll()
        if code is not None:
            return code
        if deadline is not None:
            left = deadline - time.monotonic()
            if left <= 0:
                return None
            delay = min(delay, left)
        time.sleep(delay)
        delay = min(delay * 2, _WAIT_SECONDS)
    return None


def run_command(
    argv: list[str],
    cwd: Path,
    timeout: int | None,
    log: Path,
    on_start: Callable[[int, str | None], None],
    on_end: Callable[[], None],
    env: dict[str, str] | None = None,
) -> Ran:
    """Run `argv` in its own session and wait up to `timeout` seconds, or
    without a limit when it is None.

    A new session puts the command and its children in one process group,
    which is the only portable way to stop all of them. `on_start` gets the
    group's ID and its leader's start time, for the lock. It's called first with
    None for the time, and again once wfctl has read it. The group is killed
    however the wait ends, so a leftover child never outlives the run.

    A stop signal ends the wait. The caller's handler gets it only after the
    group is gone and `on_end` has run.
    """
    start = time.monotonic()
    with open_fresh(log) as out, _signals_held() as held:
        try:
            proc = subprocess.Popen(
                argv, cwd=cwd, stdout=out, stderr=subprocess.STDOUT,
                stdin=subprocess.DEVNULL, start_new_session=True, env=env,
            )
        except OSError as exc:
            out.write(f"wfctl couldn't start the command: {exc}\n".encode())
            return Ran(127, False, time.monotonic() - start)
        pgid = proc.pid
        try:
            # The lock names the group before `ps` can stall, so a run that's
            # killed meanwhile still leaves it for the next one to find.
            on_start(pgid, None)
            on_start(pgid, leader_started(pgid, held))
            code = _wait(proc, timeout, held)
        finally:
            kill_group(pgid)
            proc.wait()
            on_end()
    return Ran(code, code is None, time.monotonic() - start)


# The lock ---------------------------------------------------------------


class Busy(Exception):
    """Another run, or a command it left running, holds the lock. `content` is
    what the run wrote, or None when that can't be read."""

    def __init__(self, content: dict | None) -> None:
        super().__init__("another run holds the lock")
        self.content = content


class Unreadable:
    """Leftover lock content that doesn't parse."""


def parse_content(raw: bytes) -> dict | Unreadable | None:
    """None for an empty file, the content as a dict, or `Unreadable`."""
    if not raw.strip():
        return None
    try:
        value = json.loads(raw)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return Unreadable()
    return value if isinstance(value, dict) else Unreadable()


class RunLock:
    """A lock file held with `flock` for as long as a run lasts. `wfctl fault
    run` locks `faults/run.lock`, and `wfctl verify` locks a file in the
    worktree's git folder.

    The OS drops a flock once every process holding it has exited, so there's
    no PID to compare. A fault run holds it alone. A verify passes it to its
    commands, so the lock can outlive a killed verify. The file's content
    describes the run holding it. wfctl rewrites the content through the
    locked descriptor, since replacing the file would leave the flock on a
    file with no name. It writes from offset 0 and then truncates, so a kill
    partway leaves the old content or content that doesn't parse, never a
    shorter valid one. The file is never deleted.
    """

    def __init__(self, path: Path) -> None:
        self.path = path
        self.fd: int | None = None

    def _open(self) -> int:
        # A link here isn't wfctl's, and writing the lock through it would
        # overwrite the file it points to. The open refuses it rather than
        # removing it: two runs that each removed what was at the path could
        # delete the file the other had just locked, and both would go ahead.
        return os.open(self.path, os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW, 0o644)

    def _still_at_path(self, fd: int) -> bool:
        try:
            here = os.stat(self.path, follow_symlinks=False)
        except FileNotFoundError:
            return False
        held = os.fstat(fd)
        return (here.st_dev, here.st_ino) == (held.st_dev, held.st_ino)

    def acquire(self, wait: float = LOCK_WAIT_SECONDS) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        fd = self._open()
        deadline = time.monotonic() + wait
        while True:
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                # Something other than wfctl can replace the file between the
                # open and the lock. A lock counts only while its file is still
                # the one at the path, and otherwise the open starts again.
                if self._still_at_path(fd):
                    self.fd = fd
                    return
                os.close(fd)
                fd = self._open()
                continue
            except BlockingIOError:
                if time.monotonic() >= deadline:
                    os.close(fd)
                    try:
                        content = parse_content(self.path.read_bytes())
                    except OSError:
                        # Raised as it is, a caller would take it for a lock
                        # that can't be used, and run beside the holder.
                        content = None
                    raise Busy(content if isinstance(content, dict) else None) from None
                time.sleep(_LOCK_POLL_SECONDS)

    def read(self) -> dict | Unreadable | None:
        assert self.fd is not None
        os.lseek(self.fd, 0, os.SEEK_SET)
        chunks = []
        while chunk := os.read(self.fd, 65536):
            chunks.append(chunk)
        return parse_content(b"".join(chunks))

    def write(self, content: dict | None) -> None:
        assert self.fd is not None
        data = b"" if content is None else json.dumps(content, indent=2).encode()
        os.pwrite(self.fd, data, 0)
        os.ftruncate(self.fd, len(data))

    def release(self, *, unlock: bool = False) -> None:
        """Close the lock. A process that inherited the descriptor keeps
        holding it, unless `unlock` frees it for every process at once."""
        if self.fd is not None:
            if unlock:
                fcntl.flock(self.fd, fcntl.LOCK_UN)
            os.close(self.fd)
            self.fd = None


def peek(path: Path) -> tuple[bool, dict | Unreadable | None]:
    """Whether no run holds the lock, and its content, for `fault list`.

    It takes a shared lock and releases it at once, so it never makes a
    starting run wait longer than the read takes.
    """
    if not path.exists():
        return True, None
    fd = os.open(path, os.O_RDONLY)
    try:
        try:
            fcntl.flock(fd, fcntl.LOCK_SH | fcntl.LOCK_NB)
        except BlockingIOError:
            return False, parse_content(path.read_bytes())
        try:
            return True, parse_content(path.read_bytes())
        finally:
            fcntl.flock(fd, fcntl.LOCK_UN)
    finally:
        os.close(fd)


# Orphans ----------------------------------------------------------------


def load_orphans(path: Path) -> list[dict]:
    try:
        value = json.loads(path.read_text())
    except (OSError, json.JSONDecodeError):
        return []
    return [o for o in value if isinstance(o, dict)] if isinstance(value, list) else []


def save_orphans(path: Path, orphans: list[dict]) -> None:
    if orphans:
        write_atomic(path, json.dumps(orphans, indent=2) + "\n")
    else:
        path.unlink(missing_ok=True)


def open_fresh(path: Path) -> BinaryIO:
    """Open `path` for writing as a new file. A link an earlier test command
    left there is removed first, so the write never lands in its target."""
    remove_leftover(path)
    return os.fdopen(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o644), "wb")


def remove_leftover(path: Path) -> None:
    """Delete whatever is at `path` before wfctl writes there: a file a run
    left in `work/`, or a log or report path under `faults/`. A runner can
    make a directory at a report path, and a link is removed, never
    followed."""
    if path.is_dir() and not path.is_symlink():
        # A test or a build tool can leave a read-only folder, in the copy
        # or anywhere a run writes, and `rmtree` can't empty one.
        _make_writable(path)
        shutil.rmtree(path, ignore_errors=True)
    else:
        path.unlink(missing_ok=True)


_TEMP_PREFIX = "wfctl-"
# The name `mkdtemp` gives: the prefix and eight characters from its alphabet.
_TEMP_NAME = re.compile(r"wfctl-[a-z0-9_]{8}")


def make_run_temp(work: Path, run_id: str) -> Path:
    """A new folder for the test command's `TMPDIR`, in the system temp
    folder, with its path written to `work/<run>.tmpdir`.

    It isn't under `work/` with the run's other files, because the state dir
    path is long. Linux caps a Unix socket path at 107 bytes and macOS at
    104, and a test that opens one under `TMPDIR`, such as
    `multiprocessing`'s, failed the baseline. The prefix is short for the
    same reason. `mkdtemp` makes the folder private to the user and adds a
    random suffix, since another user can write to the system temp folder
    too.

    The path is written down rather than searched for, since the next run
    can have another `TMPDIR`, such as one started from another shell."""
    path = Path(tempfile.mkdtemp(prefix=_TEMP_PREFIX))
    try:
        write_atomic(work / f"{run_id}.tmpdir", str(path))
    except BaseException:
        path.rmdir()
        raise
    return path


def _open_folder(path: str) -> None:
    """Give the owner read, write, and search access to a folder that lacks
    any of them, keeping every other bit."""
    with contextlib.suppress(OSError):
        mode = os.lstat(path).st_mode
        if stat.S_ISDIR(mode) and mode & stat.S_IRWXU != stat.S_IRWXU:
            os.chmod(path, stat.S_IMODE(mode) | stat.S_IRWXU)


def _open_folders(root: Path) -> None:
    """Open every folder under `root`. Each folder is opened before the walk
    reads it, and a link is never followed."""
    _open_folder(str(root))
    for parent, dirs, _files in os.walk(root):
        for name in dirs:
            _open_folder(os.path.join(parent, name))


def remove_own_temp(path: Path) -> None:
    """Delete the temp folder this run made. A link a test put there is
    unlinked, never followed."""
    try:
        st = os.lstat(path)
    except OSError:
        return
    if stat.S_ISDIR(st.st_mode) and st.st_uid == os.getuid():
        _make_writable(path)
        shutil.rmtree(path, ignore_errors=True)
    elif not stat.S_ISDIR(st.st_mode):
        path.unlink(missing_ok=True)


def remove_run_temps(work: Path, run_id: str) -> Path | None:
    """Delete the temp folder `work/<run>.tmpdir` names.

    The tests can rewrite the file, and wfctl can't list the folders it may
    name, since the next run can have another `TMPDIR`. So a path is removed
    only when it looks like a folder `mkdtemp` made: its name is the prefix
    and eight characters of `mkdtemp`'s alphabet, this user owns it, and
    nobody else can read it. A checkout such as `~/wfctl-specs` fails all
    three. A link a test put there is unlinked, never followed.

    Returns the path when only its mode kept it, since a test can widen the
    folder's mode and the caller says so rather than lose the path."""
    try:
        recorded = (work / f"{run_id}.tmpdir").read_text(encoding="utf-8").strip()
    except (OSError, UnicodeDecodeError):
        return None
    path = Path(recorded)
    if not path.is_absolute() or not _TEMP_NAME.fullmatch(path.name):
        return None
    try:
        st = os.lstat(path)
    except OSError:
        return None
    if st.st_uid != os.getuid():
        return None
    if stat.S_ISDIR(st.st_mode):
        # `mkdtemp` makes the folder 0o700. A test running as the user can
        # widen that, and so can a checkout someone named in the file, so a
        # wider folder is left and named.
        if st.st_mode & 0o077:
            return path
    remove_own_temp(path)
    return None


def empty_folder(path: Path) -> None:
    """Delete everything in `path`, including a folder a test left
    read-only, which `rmtree` alone can't empty. Raises when something is
    left, so the next run doesn't start with the last one's files.

    The tests can replace the folder, so it is emptied only while it is
    still a real folder this user owns. A link's target is never emptied.
    `FileNotFoundError` means the tests deleted it, and the caller makes a
    new one rather than reuse a name another user could take."""
    st = os.lstat(path)
    if not stat.S_ISDIR(st.st_mode) or st.st_uid != os.getuid():
        raise OSError(f"the test command's temp folder {path} was replaced, so wfctl won't empty it")
    _make_writable(path)
    for child in path.iterdir():
        remove_leftover(child)
    if any(path.iterdir()):
        raise OSError(f"couldn't empty the test command's temp folder {path}")


def _make_writable(path: Path) -> None:
    """Give the user write access to `path` and every folder under it. A
    walk from the top changes each folder before it lists it, so a folder
    with no permissions at all is opened too. A link isn't followed. The
    caller has checked that `path` itself is a real folder."""
    with contextlib.suppress(OSError):
        os.chmod(path, 0o700)
    for root, dirs, _ in os.walk(path):
        for name in dirs:
            full = os.path.join(root, name)
            if not os.path.islink(full):
                with contextlib.suppress(OSError):
                    os.chmod(full, 0o700)


def sweep_orphans(path: Path, work: Path) -> tuple[list[dict], list[Path]]:
    """Drop each orphan whose group is gone, deleting its copy. Returns the
    orphans still running, and each temp folder left because others can
    read it, for the caller to name. Called only while holding the lock."""
    still = []
    skipped = []
    for orphan in load_orphans(path):
        pgid = orphan.get("child_pgid")
        if usable_pgid(pgid) and group_alive(pgid):
            still.append(orphan)
            continue
        run = orphan.get("run")
        # The name comes from a file, so it is checked before it becomes a
        # path. An empty name would delete `work/` itself.
        if isinstance(run, str) and is_run_id(run):
            left = remove_run_temps(work, run)
            if left is not None:
                skipped.append(left)
            remove_leftover(work / run)
            for side in work.glob(f"{run}.*"):
                remove_leftover(side)
    save_orphans(path, still)
    return still, skipped
