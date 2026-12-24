"""The definition of done: read it, run it, record what happened.

Separate from `_pipeline` because this module spawns subprocesses and writes
state, while `_pipeline` is pure inference over files. Folded together, step
inference could not be exercised without a subprocess — and `_infer_steps` is the
most heavily tested function in the package.

The record this module writes is what `_pipeline` reads to decide whether
`implement` is done. Nothing here accepts a verdict from its caller: the whole
point of #69 is that the agent doing the work does not get to certify it.
"""
from __future__ import annotations

import contextlib
import json
import os
import shlex
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import TYPE_CHECKING, NamedTuple

from rich.console import Console
from rich.markup import escape

from wfctl.core import append_event, spec_root, write_atomic

if TYPE_CHECKING:
    from wfctl.evidence._fault_copy import RunLock

# highlight=False: this output is read beside a test runner's own, and rich
# colourising argv tokens makes the two hard to tell apart.
console = Console(highlight=False)

CONFIG_PATH = "wfctl.json"
RECORD_NAME = "verify.json"
# A light run keeps its own file, so a light run at the same commit as a full
# pass can't erase the pass the PR needs (`design/935-verify-kinds-in-separate-records`).
LIGHT_RECORD_NAME = "verify-light.json"

# In the worktree's own git folder, because the state folder follows the branch,
# and a branch switch would get past a lock kept there (`one-verify-per-worktree`).
LOCK_NAME = "wfctl-verify.lock"
_RECHECK_SECONDS = 0.1
# Ctrl-C at a terminal reaches the command too, and a test runner needs a moment
# to stop its tests and print what it has.
_INTERRUPT_SECONDS = 3.0
_TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"

# Every key a record must carry to be usable. A record missing any of them is
# treated as absent rather than partially trusted — see `load_record`.
_RECORD_FIELDS = ("command", "exit", "failed", "sha", "dirty", "inconclusive", "at")


def load_config(repo_root: Path) -> tuple[list[list[str]], list[str]]:
    """Return (definition of done, problems). Both empty means none configured.

    Problems are returned rather than raised so `doctor` can report them without
    catching, and so a caller that only wants to know "is anything configured"
    does not have to guard. A non-empty problem list always comes with an empty
    command list: a config that is half-valid is not a definition of done.

    A string entry is rejected, never split on whitespace. Splitting is exactly
    how `"pytest && rm -rf /"` becomes two commands, and the repository can ask
    for a shell explicitly — `["sh", "-c", "..."]` — where a reviewer sees it.
    """
    data, errs = _read_config(repo_root)
    if data is None:
        return [], errs
    verify = data.get("verify")
    if verify is None:
        return [], []
    commands, errs = _parse_commands("verify", verify)
    return ([], errs) if errs else (commands, [])


def load_light_config(repo_root: Path) -> tuple[list[list[str]] | None, list[str]]:
    """Return (light list, problems) from `verify_light`.

    `None` means the key is missing, so the repository hasn't chosen and the
    notice prints. `[]` means it chose to run the full list every round. A
    malformed list is `None` with its problems, so every reader falls back to the
    full list rather than running part of a light list.

    `load_config` never reads this key, so a typo in the optional light list
    can't cost a repository the full check it already had.
    """
    data, _ = _read_config(repo_root)
    if data is None or "verify_light" not in data:
        return None, []
    commands, errs = _parse_commands("verify_light", data["verify_light"])
    return (None, errs) if errs else (commands, [])


def _read_config(repo_root: Path) -> tuple[dict | None, list[str]]:
    """The parsed `wfctl.json` object, or None with the reason it can't be read.

    A missing file is `(None, [])`, since no file means no configuration.
    """
    path = repo_root / CONFIG_PATH
    if not path.exists():
        return None, []
    try:
        data = json.loads(path.read_text())
    except (json.JSONDecodeError, OSError) as e:
        return None, [f"{CONFIG_PATH}: not valid JSON ({e})"]
    if not isinstance(data, dict):
        return None, [f"{CONFIG_PATH}: top level must be an object"]
    return data, []


def _parse_commands(key: str, value: object) -> tuple[list[list[str]], list[str]]:
    """Check one command list's shape, naming `key` in every problem.

    `verify` and `verify_light` share it, so the two lists can't drift apart in
    what they accept.
    """
    if not isinstance(value, list):
        return [], [f"{CONFIG_PATH}: '{key}' must be a list of commands"]
    commands: list[list[str]] = []
    errs: list[str] = []
    for i, entry in enumerate(value, 1):
        if isinstance(entry, str):
            errs.append(
                f"{CONFIG_PATH}: '{key}' entry {i} must be a non-empty list of "
                "strings, got a string — write it as argv, e.g. [\"pytest\", \"-q\"]"
            )
        elif (
            not isinstance(entry, list)
            or not entry
            or not all(isinstance(t, str) for t in entry)
        ):
            errs.append(
                f"{CONFIG_PATH}: '{key}' entry {i} must be a non-empty list of strings"
            )
        else:
            commands.append(entry)
    return commands, errs


def record_path(agent_dir: Path) -> Path:
    return agent_dir / RECORD_NAME


def light_record_path(agent_dir: Path) -> Path:
    return agent_dir / LIGHT_RECORD_NAME


def load_light_record(agent_dir: Path) -> dict | None:
    """The last light run's record, or None, by the rules `load_record` gives."""
    return _load_record_at(light_record_path(agent_dir))


def load_record(agent_dir: Path) -> dict | None:
    """The last completed run's record, or None.

    None for absent, unreadable, unparseable, or missing any field. There is no
    migration path and none is needed — re-running regenerates it — so a record
    this function cannot fully interpret is treated as no record at all. The
    alternative is trusting a verdict whose provenance we cannot read.
    """
    return _load_record_at(record_path(agent_dir))


def _load_record_at(path: Path) -> dict | None:
    if not path.exists():
        return None
    try:
        data = json.loads(path.read_text())
    except (json.JSONDecodeError, OSError):
        return None
    if not isinstance(data, dict) or any(f not in data for f in _RECORD_FIELDS):
        return None
    return data


def write_record(agent_dir: Path, record: dict) -> None:
    """Write atomically: `status` runs constantly while a run takes minutes."""
    write_atomic(record_path(agent_dir), json.dumps(record, indent=2))


def write_light_record(agent_dir: Path, record: dict) -> None:
    write_atomic(light_record_path(agent_dir), json.dumps(record, indent=2))


# What `wfctl measure` writes into a spec folder.
_MEASUREMENT_FILES = ("measurement-records.jsonl", "measurement.json", "measurement.md")


def _measurement_excludes(repo_root: Path) -> list[str]:
    """Pathspecs leaving measurements out of the dirty check, when the specs are
    kept in the repo.

    `pre-open` and `review check` collect after they read the tree, so counting
    these files would make each result stale as soon as it was written.
    """
    specs = spec_root(repo_root).resolve()
    if not specs.is_relative_to(repo_root.resolve()):
        return []
    inside = specs.relative_to(repo_root.resolve())
    # Joined as a path, so specs kept at the repo root give no leading `./`.
    return [f":(exclude,top,glob){(inside / '**' / name).as_posix()}" for name in _MEASUREMENT_FILES]


def code_identity(repo_root: Path) -> tuple[str, bool]:
    """Return (commit sha, whether the tree has uncommitted changes).

    The sha alone identifies the last commit, not the code on disk — an agent
    that edits without committing leaves HEAD untouched. `--porcelain` counts
    untracked files too, deliberately: a new source file is untracked until it is
    added, and excluding it would let unverified code reach a passing verdict.

    A repository with no commits yields an empty sha, which never matches a later
    read. That is honest: there is nothing to verify against yet.

    If `git status` fails, the tree reads as dirty. It prints nothing when it
    fails, so its output alone would read as a clean tree.
    """
    head = subprocess.run(
        ["git", "rev-parse", "HEAD"], cwd=repo_root, capture_output=True, text=True
    )
    sha = head.stdout.strip() if head.returncode == 0 else ""
    porcelain = subprocess.run(
        # The flag overrides `status.showUntrackedFiles`, which can hide new files.
        ["git", "status", "--porcelain", "--untracked-files=normal", "--", ":/",
         *_measurement_excludes(repo_root)],
        cwd=repo_root, capture_output=True, text=True
    )
    return sha, porcelain.returncode != 0 or bool(porcelain.stdout.strip())


class CommandResult(NamedTuple):
    """What one verify command did: how it ended and how long it took."""

    argv: list[str]
    exit: int
    seconds: float


class Holder(NamedTuple):
    """The run that holds the worktree's lock, as its details describe it."""

    kind: str
    sha: str
    started: datetime
    record: str
    stopped: bool


def _pid_namespace() -> str | None:
    """The namespace this process's ID belongs to, or None where there are none,
    such as on macOS."""
    try:
        return os.readlink("/proc/self/ns/pid")
    except OSError:
        return None


def _is_unreaped(pid: int) -> bool:
    """Whether `pid` has exited but its parent hasn't collected it.

    A container's first process may never do so, and the process then keeps its
    ID and start time. This reads `/proc`, so it's always False on macOS, where
    `launchd` reaps what a killed parent leaves.
    """
    try:
        stat_line = Path(f"/proc/{pid}/stat").read_text()
    except OSError:
        return False
    # The process name sits in parentheses and can hold any text, so the state
    # is the first field after the last one.
    return stat_line.rpartition(")")[2].split()[:1] == ["Z"]


def _has_ended(pid: int, started: str) -> bool:
    """Whether the process that had `pid` at `started` is gone.

    `leader_started` also returns None when it can't look, such as in a sandbox
    that blocks `ps`, so None alone doesn't show that the process ended.
    """
    from wfctl.evidence._fault_copy import leader_started

    now = leader_started(pid)
    if now is not None:
        # The start time tells a reused process ID from the run that wrote it.
        return now != started or _is_unreaped(pid)
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return True
    except (OSError, OverflowError):
        pass
    return False


def _holder(content: dict | None) -> Holder | None:
    """Read a held lock's details, or None when any field can't be trusted.

    They only choose which refusal prints, so a wrong value here can never let a
    second run start.
    """
    if content is None:
        return None
    kind, sha, record = content.get("kind"), content.get("sha"), content.get("record")
    pid, pid_started = content.get("pid"), content.get("pid_started")
    if kind not in ("full", "light") or not isinstance(sha, str) or not isinstance(record, str):
        return None
    if type(pid) is not int or not (pid_started is None or isinstance(pid_started, str)):
        return None
    try:
        started = datetime.strptime(str(content.get("started")), _TIME_FORMAT)
    except ValueError:
        return None
    # A run in another container has a process ID that means nothing here, so it
    # reads as running. Calling a healthy run stopped tells the reader to stop it.
    stopped = (
        pid_started is not None
        and content.get("pid_namespace") == _pid_namespace()
        and _has_ended(pid, pid_started)
    )
    return Holder(kind, sha, started, record, stopped)


def _refusal(holder: Holder | None) -> tuple[str, str]:
    """The first line of a refusal, and the rest of it.

    None of them promises a result, since the run that holds the lock can still
    be stopped before it records one.
    """
    from wfctl.evidence._scope import escaped

    if holder is None:
        return (
            "✗ A verify is already running in this worktree, but wfctl can't read its details.",
            "  Nothing was run. Check `wfctl status` once it ends, and run this again "
            "if there's no result.",
        )
    on = f" on {escaped(holder.sha[:7])}" if holder.sha else ""
    if holder.stopped:
        return (
            f"✗ A verify{on} was stopped, but the tests it started are still running.",
            "  It won't record a result. Wait for them to end or stop them, then run this again.",
        )
    return (
        f"✗ A {holder.kind} verify is already running in this worktree,"
        f"{on} since {holder.started:%H:%M} UTC.",
        f"  Nothing was run. If it finishes, its result will be recorded in {escaped(holder.record)}.\n"
        "  Check `wfctl status` once it ends, and run this again if there's no result.",
    )


def _warn_unlocked(why: str) -> None:
    """Say that this run goes on without a lock.

    It goes on because the lock only prevents duplicate work, and a verify that
    can't run would block the PR.
    """
    console.print(
        f"[yellow]⚠[/yellow] Couldn't lock this worktree ({escape(why)}), "
        "so a second verify could run beside this one.",
        soft_wrap=True,
    )


def _lock_or_refuse(repo_root: Path) -> tuple[RunLock | None, bool]:
    """Take the worktree's lock without waiting: (the lock, whether to refuse).

    Prints the refusal when another run holds it, and the warning when no lock
    can be used here. That second case is no lock and no refusal.
    """
    try:
        from wfctl.evidence._fault_copy import Busy, RunLock
    except ImportError:
        # `fcntl` is POSIX only.
        _warn_unlocked("this system has no file locks")
        return None, False
    git = subprocess.run(
        ["git", "rev-parse", "--absolute-git-dir"], cwd=repo_root, capture_output=True, text=True
    )
    if git.returncode != 0:
        _warn_unlocked("no git folder")
        return None, False
    lock = RunLock(Path(git.stdout.removesuffix("\n")) / LOCK_NAME)

    # A run that ends between the failed lock and the look at its process would
    # read as stopped with its tests still running, or as unreadable, since it
    # empties its details before it unlocks. Either one gets one more try, and
    # any other holder is reported at once.
    for last_try in (False, True):
        try:
            lock.acquire(wait=0)
            return lock, False
        except Busy as busy:
            holder = _holder(busy.content)
        except OSError as exc:
            _warn_unlocked(exc.strerror or str(exc))
            return None, False
        if last_try or (holder is not None and not holder.stopped):
            break
        time.sleep(_RECHECK_SECONDS)
    first, rest = _refusal(holder)
    console.print(f"[red]{escape(first)}[/red]", soft_wrap=True)
    console.print(escape(rest), soft_wrap=True)
    return None, True


def _describe_run(lock: RunLock, kind: str, sha: str, record: Path) -> None:
    """Write what a refused run will read about this one.

    The file is emptied first, so if the write fails, a killed run's details
    can't be taken for this run's. A failure doesn't stop the run, since the
    details only choose the message.
    """
    from wfctl.evidence._fault_copy import leader_started

    with contextlib.suppress(OSError):
        lock.write(None)
        lock.write({
            "kind": kind, "sha": sha, "started": _now(), "record": str(record.absolute()),
            "pid": os.getpid(), "pid_started": leader_started(os.getpid()),
            "pid_namespace": _pid_namespace(),
        })


class _Held:
    """The worktree's lock, as the commands inherit it.

    `command_running` decides whether wfctl may unlock when it stops. It's set
    before a command starts and cleared only once that command has ended, so no
    error in between, such as a warning that can't print, unlocks the worktree
    under a command that's still running.
    """

    def __init__(self, fd: int | None) -> None:
        self.fd = fd
        self.command_running = False


def _run_command(argv: list[str], repo_root: Path, held: _Held | None) -> int:
    """Run one command and return its exit code. An interrupt never kills it.

    `subprocess.run` would kill it. A command that is a script, such as a Python
    wrapper around pytest, then leaves its tests running without the lock, since
    Python closes the descriptor in every child it starts. Left alone, the
    command holds the lock until its tests end.
    """
    if held is None:
        held = _Held(None)
    held.command_running = True
    try:
        proc = subprocess.Popen(argv, cwd=repo_root, pass_fds=() if held.fd is None else (held.fd,))
    except OSError:
        held.command_running = False
        raise
    try:
        code = proc.wait()
    except KeyboardInterrupt:
        try:
            proc.wait(_INTERRUPT_SECONDS)
            held.command_running = False
        except subprocess.TimeoutExpired:
            # rich exits on a closed pipe, and a closed terminal is an OSError.
            # Neither may replace the interrupt.
            with contextlib.suppress(OSError, SystemExit):
                console.print(
                    f"[yellow]⚠[/yellow] Interrupted, but {escape(argv[0])} (process {proc.pid}) "
                    "is still running. This run won't record a result.",
                    soft_wrap=True,
                )
        raise
    held.command_running = False
    return code


def run_verification(
    repo_root: Path, commands: list[list[str]], held: _Held | None = None,
) -> list[CommandResult]:
    """Run every command in order and return one result for each.

    Each command inherits `held`, the worktree's lock. If wfctl is killed or
    interrupted, the lock then stays held until the command ends, since the
    command is what a second run would compete with.

    Output is inherited, not captured: a suite that runs for minutes behind
    `capture_output=True` prints nothing until it finishes, which is
    indistinguishable from a hang. The verdict comes from the exit code either
    way, so capturing buys nothing the record needs. This is the one place the
    tracker dispatch's buffered pattern is deliberately not reused.

    Every command runs even after one fails (FR-013), so a single run reports
    every problem rather than making the user re-run to find the next one.

    A command that cannot be executed at all is a failure, not a configuration
    problem (FR-023). Reporting complete because the checker is absent is the
    defect this feature exists to remove. It records the shell's own codes, 127
    for a missing executable and 126 for one that can't run.

    Never `shell=True`. Tokens arrive from a tracked file and are passed as argv,
    so `$(...)`, backticks and `;` are inert.
    """
    results: list[CommandResult] = []
    for argv in commands:
        console.print(f"[dim]→[/dim] {escape(shlex.join(argv))}")
        started = time.monotonic()
        try:
            code = _run_command(argv, repo_root, held)
        except (FileNotFoundError, NotADirectoryError):
            console.print(f"[red]✗ {escape(argv[0])}: no such executable[/red]")
            code = 127
        except OSError as exc:
            # PermissionError, a bare OSError such as ENOEXEC for a file with the
            # execute bit and no format the system can run, and resource errors
            # such as EMFILE. Each names its own cause.
            console.print(f"[red]✗ {escape(argv[0])}: {escape(exc.strerror or str(exc))}[/red]")
            code = 126
        results.append(CommandResult(argv, code, time.monotonic() - started))
    return results


def _now() -> str:
    """UTC, second precision — the same format `append_event` writes."""
    return datetime.now(timezone.utc).strftime(_TIME_FORMAT)


def perform(agent_dir: Path, repo_root: Path, branch: str, *, light: bool = False) -> int:
    """Run the definition of done, record the outcome, return an exit code.

    `light` picks the `verify_light` list. A missing light list refuses and
    writes nothing, and an empty one runs the full list as a full run, since
    the kind a record carries comes from the list wfctl ran, never from the
    flag the agent passed.
    """
    if light:
        light_commands, light_errs = load_light_config(repo_root)
        if light_errs:
            for e in light_errs:
                console.print(f"[red]✗ {escape(e)}[/red]")
            return 1
        if light_commands is None:
            for line in NOTICE:
                console.print(escape(line), soft_wrap=True)
            return 1
        if light_commands:
            # `light_list` counts a light record only with a valid, non-empty
            # full list behind it, so a run without one would print a pass the
            # pipeline never reads.
            full, full_errs = load_config(repo_root)
            if full_errs or not full:
                problems = full_errs or light_notice(repo_root)[1]
                for e in problems:
                    console.print(f"[red]✗ {escape(e)}[/red]")
                return 1
            return _run_and_record(agent_dir, repo_root, branch, light_commands, kind="light")
        console.print(
            "ℹ wfctl.json sets verify_light to [], so this repository runs "
            "the full list every round.",
            soft_wrap=True,
        )

    commands, errs = load_config(repo_root)
    if errs:
        for e in errs:
            console.print(f"[red]✗ {escape(e)}[/red]")
        return 1
    if not commands:
        console.print(
            "ℹ No definition of done configured — nothing to verify.\n"
            "  Add a `verify` list to wfctl.json."
        )
        return 0

    code = _run_and_record(agent_dir, repo_root, branch, commands, kind="full")
    if not light:
        notice, problems = light_notice(repo_root)
        for problem in problems:
            console.print(f"[red]✗ {escape(problem)}[/red]")
        for line in notice:
            console.print(escape(line), soft_wrap=True)
    return code


# Two lines, because the second names both choices and the first is what a
# repository reads in a scrolled log to know why every round ran the full list.
NOTICE = (
    "ℹ wfctl.json declares no verify_light, so every review round runs the full list.",
    '  Declare a light list to run between rounds, or set "verify_light": [] to keep full runs.',
)


def light_notice(repo_root: Path) -> tuple[list[str], list[str]]:
    """Return (notice lines, light-list problems) for `verify` and `check config`.

    The notice prints only when `verify` is a valid non-empty list and
    `verify_light` is missing, since otherwise its first line isn't true. A
    malformed `verify_light` gives its problems instead. A `verify_light`
    declared with no `verify` list is a problem too, since no step reads a light
    pass without a full list behind it.
    """
    commands, errs = load_config(repo_root)
    light, light_errs = load_light_config(repo_root)
    if light_errs:
        return [], light_errs
    if light and not commands and not errs:
        return [], [
            f"{CONFIG_PATH}: 'verify_light' is declared but there's no 'verify' "
            "list, so nothing reads a light pass"
        ]
    if light is None and commands and not errs:
        return list(NOTICE), []
    return [], []


def _run_and_record(
    agent_dir: Path, repo_root: Path, branch: str, commands: list[list[str]],
    *, kind: str,
) -> int:
    """Run one list with the worktree locked, or refuse if another run has it.

    A refusal returns before anything is written, since that run checked nothing.
    `kind` is `"full"` or `"light"`, and it picks the record file.
    """
    before = code_identity(repo_root)
    lock, refused = _lock_or_refuse(repo_root)
    if refused:
        return 1
    if lock is None:
        return _run_list(agent_dir, repo_root, branch, commands, kind=kind, before=before)
    record = light_record_path(agent_dir) if kind == "light" else record_path(agent_dir)
    held = _Held(lock.fd)
    try:
        _describe_run(lock, kind, before[0], record)
        return _run_list(
            agent_dir, repo_root, branch, commands, kind=kind, before=before, held=held
        )
    finally:
        # A command that outlives an interrupt has to keep the lock. Once every
        # command has ended, unlocking frees the worktree even from a background
        # process one of them left, and even if saving the result failed.
        if not held.command_running:
            with contextlib.suppress(OSError):
                lock.write(None)
        lock.release(unlock=not held.command_running)


def _run_list(
    agent_dir: Path, repo_root: Path, branch: str, commands: list[list[str]],
    *, kind: str, before: tuple[str, bool], held: _Held | None = None,
) -> int:
    """Run one list, write its record and event, and print the verdict.

    `kind` is `"full"` or `"light"`. It picks the record file, goes into the
    event for `wfctl timings`, and marks a light verdict as `(light)`. `before`
    is the code's identity from before the run, which the caller read first
    because the lock's details name the commit.

    Identity is captured before *and* after the run. A suite takes minutes and an
    agent edits while it runs; one capture cannot tell a clean run from a run
    whose tree moved underneath it, and a verdict against a moving tree describes
    neither state (FR-016).

    Identity is `(sha, dirty)` and `dirty` is a boolean, so a change made while
    the tree is *already* dirty leaves the pair unchanged and reads as
    conclusive. That is sound rather than a hole: a record taken on a dirty tree
    never reports complete, so the undetectable case is also the harmless one.
    The case that matters — a clean tree that stops being clean — flips the flag.

    Nothing is written until every command has finished (FR-017), so a record's
    existence is itself proof the run completed. An interrupt leaves the previous
    record untouched — `run_verification` raises straight through this function
    and the write below is never reached.
    """
    run_started = time.monotonic()
    sha_before, dirty_before = before
    results = run_verification(repo_root, commands, held)
    sha_after, dirty_after = code_identity(repo_root)
    total_seconds = time.monotonic() - run_started
    failed = [r.argv for r in results if r.exit != 0]
    exit_code = 1 if failed else 0
    inconclusive = (sha_before, dirty_before) != (sha_after, dirty_after)

    record = {
        "command": commands,
        "exit": exit_code,
        "failed": failed,
        "sha": sha_before,
        "dirty": dirty_before,
        "inconclusive": inconclusive,
        "at": _now(),
    }
    (write_light_record if kind == "light" else write_record)(agent_dir, record)
    # `branch` says whose the event is wherever the log ends up, as it does for
    # every other event that carries one.
    append_event(
        agent_dir, "verify", branch=branch, kind=kind, exit=exit_code, sha=sha_before,
        failed=[shlex.join(c) for c in failed], inconclusive=inconclusive,
        # `wfctl measure` reads the event, not the record, to tell whether the
        # run was on committed code. `inconclusive` doesn't say, since a tree
        # that was dirty before and after the run is conclusive.
        dirty=dirty_before,
        seconds=round(total_seconds, 1),
        # `wfctl timings` groups runs by this text, so it's `shlex.join`: with a
        # plain join, `["a b"]` and `["a", "b"]` would count as one command.
        commands=[
            {
                "command": shlex.join(r.argv),
                "exit": r.exit,
                "seconds": round(r.seconds, 1),
            }
            for r in results
        ],
    )

    short = sha_before[:7] or "no commit"
    total = len(commands)
    label = " (light)" if kind == "light" else ""
    if inconclusive:
        console.print("[red]✗ inconclusive — the tree changed while verifying; re-run[/red]")
        return 1
    if failed:
        console.print(f"[red]✗ failed{label} — {len(failed)} of {total} at {short}[/red]")
        for argv in failed:
            console.print(f"    {escape(shlex.join(argv))}")
        return 1

    console.print(f"[green]✓[/green] verified{label} — {total} of {total} passed at {short}")
    if dirty_before:
        console.print(
            "[yellow]⚠[/yellow] working tree has uncommitted changes — "
            "commit to reach ● implement"
        )
    return 0
