"""`wfctl fault`: run a patch against the tests in a copy of the commit, and
record what the tests did.

The `faults` key in `wfctl.json` declares the test command and which paths are
tests. wfctl reads it from the trunk, not the branch, so every fault in a batch
runs one command and the record names its ref (`review-commands-from-trunk.md`).
That records which command ran and doesn't protect the run: the command still
runs the branch's own code (`fault-outcome-from-test-report.md`).
"""
from __future__ import annotations

import hashlib
import json
import os
import platform
import re
import signal
import subprocess
import sys
from collections.abc import Callable, Iterable
from datetime import datetime, timezone
from importlib.metadata import PackageNotFoundError
from importlib.metadata import version as pkg_version
from pathlib import Path
from typing import NamedTuple

from wfctl.core import inherited_git_location, resolve_branch, write_atomic

from ._fault_copy import (
    STOP_SIGNALS,
    Busy,
    Copy,
    Ran,
    RunLock,
    Unreadable,
    empty_folder,
    group_alive,
    is_run_id,
    kill_group,
    leader_started,
    load_orphans,
    make_run_temp,
    peek,
    process_alive,
    remove_leftover,
    remove_own_temp,
    remove_run_temps,
    run_command,
    run_git,
    save_orphans,
    signals_blocked,
    sweep_orphans,
    usable_pgid,
)
from ._fault_outcome import (
    Outcome,
    RunResult,
    added_lines,
    classify_fault,
    classify_probe,
    test_paths,
)
from ._junit import UnreadableReport, parse_report

CONFIG_PATH = "wfctl.json"
DEFAULT_TIMEOUT = 600
MAX_TIMEOUT = 86400
REPORT_TOKEN = "{report}"
_FIELDS = ("command", "tests", "timeout")


class FaultsConfig(NamedTuple):
    command: tuple[str, ...]
    tests: tuple[str, ...]
    timeout: int


def parse_faults(value: object) -> tuple[FaultsConfig | None, list[str]]:
    """The key's value as a config, or None and the first problem found.

    `check config` and `fault run` both read the key here, so a key that
    `check config` passes can't crash `fault run`. One problem at a time keeps
    each message about one field.
    """
    if not isinstance(value, dict):
        return None, ["faults isn't an object"]
    unknown = sorted(set(value) - set(_FIELDS))
    if unknown:
        return None, [f"faults has an unknown field: {', '.join(unknown)}"]
    if "command" not in value:
        return None, ["faults.command is missing"]
    command = value["command"]
    if not isinstance(command, list) or not command or not all(
        isinstance(t, str) and t for t in command
    ):
        return None, ["faults.command isn't a list of non-empty strings"]
    if any("\0" in t for t in command):
        return None, ["faults.command holds a NUL character, which no command can take"]
    carrying = sum(1 for t in command if REPORT_TOKEN in t)
    if carrying == 0:
        return None, [
            "faults.command has no token carrying {report}, where the report goes"
        ]
    if carrying > 1:
        return None, [f"faults.command has {carrying} tokens carrying {{report}}; it needs exactly one"]
    tests = value.get("tests")
    if not isinstance(tests, list) or not tests:
        return None, ["faults.tests is missing or empty"]
    if not all(isinstance(p, str) and p for p in tests):
        return None, ["faults.tests holds a pattern that isn't a non-empty string"]
    # Patterns match the paths git prints, which never start with `./` or
    # `/`. Such a pattern matches nothing, so a fault that edits a test would
    # run as if it hadn't.
    rooted = next((p for p in tests if p.startswith(("./", "/"))), None)
    if rooted is not None:
        return None, [f"faults.tests pattern {rooted} starts with ./ or /, which matches nothing"]
    # Git prints file paths, never a folder, so `tests/` matches nothing too.
    folder = next((p for p in tests if p.endswith("/")), None)
    if folder is not None:
        return None, [f"faults.tests pattern {folder} ends with /, which matches nothing"]
    # `fnmatchcase` reads `**/` as two stars and a slash, so it needs a folder
    # there, and `tests/**/*.py` misses `tests/test_x.py`. A fault editing that
    # file would run as if it left the tests alone.
    starred = next((p for p in tests if "**/" in p), None)
    if starred is not None:
        return None, [f"faults.tests pattern {starred} uses **/; write * instead"]
    timeout = value.get("timeout", DEFAULT_TIMEOUT)
    # `bool` is an `int` in Python, and `"timeout": true` is a typo, not one
    # second.
    if isinstance(timeout, bool) or not isinstance(timeout, int) or timeout < 1:
        return None, ["faults.timeout isn't a positive whole number of seconds"]
    # A run longer than a day is a typo rather than a test suite.
    if timeout > MAX_TIMEOUT:
        return None, [f"faults.timeout is more than {MAX_TIMEOUT} seconds (one day)"]
    return FaultsConfig(tuple(command), tuple(tests), timeout), []


def faults_config_problems(repo_root: Path) -> list[str]:
    """The problems with the working tree's `faults` key, for `check config`.

    A file that doesn't parse is left to the other readers of `wfctl.json`,
    which already report it.
    """
    path = repo_root / CONFIG_PATH
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        return []
    if not isinstance(data, dict) or "faults" not in data:
        return []
    return parse_faults(data["faults"])[1]


# Running a batch --------------------------------------------------------

Emit = Callable[[str], None]

_REVIEWER_LINE = "  A testing reviewer decides whether this is a gap, an equivalent fault, or an escalation."
_BROKE_LINE = "  The fault broke the build or an import, so it says nothing about the tests."
_BASELINE_LINE = "  Fix the baseline first, since a fault can't be judged against failing tests."
_OUTCOMES = {
    "fault": ("killed", "survived", "invalid", "inconclusive"),
    "probe": ("passed", "failed", "invalid", "inconclusive"),
}


class Refused(Exception):
    """A run that can't start. The message is the one `✗` line to print."""


class _Stopped(Exception):
    """Raised by the signal handler, so the batch unwinds through its
    `finally` blocks, which stop the test command and remove the copy. The
    batch's `signum` says which signal it was."""


def _quiet(emit: Emit) -> Emit:
    """`emit` that escapes each line's control characters and drops a line
    it can't print. After SIGHUP the terminal is gone, and a print that
    raises would skip the records still to write."""

    def say(line: str) -> None:
        try:
            emit(_shown(line))
        except OSError:
            pass

    return say


class _Pending(NamedTuple):
    id: str
    patch: str
    patch_file: Path
    sha256: str


def _git(repo_root: Path, *args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=repo_root, capture_output=True, text=True, check=True,
    ).stdout


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _clock(stamp: object) -> str:
    """`HH:MM` in local time, for a person reading a refusal."""
    try:
        return datetime.fromisoformat(str(stamp).replace("Z", "+00:00")).astimezone().strftime("%H:%M")
    # `started` comes from the agent-writable lock, and a date at the edge of
    # the calendar parses but can't move to local time.
    except (ValueError, OverflowError):
        return str(stamp)


def _wfctl_version() -> str:
    try:
        return pkg_version("wfctl")
    except PackageNotFoundError:
        return "unknown"


def _resolve(repo_root: Path, ref: str) -> str | None:
    """The commit the full trunk ref `ref` names now. A record keeps it
    beside the ref's short name, since a branch moves and a later reader
    needs the `faults` key the run used. The ref is the one `trunk_config`
    read the key from, and a full name that exists is never taken for a
    tag."""
    done = subprocess.run(
        ["git", "rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}"],
        cwd=repo_root, capture_output=True, text=True,
    )
    return done.stdout.strip() or None


def _in_commit(repo_root: Path, sha: str, name: str, patterns: Iterable[str]) -> bool:
    """Whether `name` is a whole word in a test path at `sha`, before the
    probe's patch. A name a probe's added line mentions that is already in
    a test names an existing test, not one the probe adds. A mention in the
    docs or a release note doesn't count. git lists every file that holds
    the name, and wfctl keeps the ones `faults.tests` matches, since those
    patterns use `fnmatch`, which git's pathspecs don't match the same way.

    Only exit 1 means the name isn't there. A `git grep` that fails counts
    as found, so the probe says to rename its test rather than count a test
    it may not have added."""
    done = run_git(repo_root, "grep", "-l", "-z", "-w", "-F", "-e", name, sha)
    if done.returncode == 1:
        return False
    if done.returncode != 0:
        return True
    prefix = f"{sha}:"
    paths = [
        os.fsdecode(raw).removeprefix(prefix) for raw in done.stdout.split(b"\0") if raw
    ]
    return bool(test_paths(paths, patterns))


def _faults_at(repo_root: Path, commit: str) -> object:
    """The `faults` key as `wfctl.json` holds it at `commit`, or None."""
    done = subprocess.run(
        ["git", "show", f"{commit}:{CONFIG_PATH}"], cwd=repo_root, capture_output=True,
    )
    try:
        data = json.loads(done.stdout.decode("utf-8")) if done.returncode == 0 else None
    except (UnicodeDecodeError, json.JSONDecodeError):
        return None
    return data.get("faults") if isinstance(data, dict) else None


def _check_clean(repo_root: Path) -> None:
    if _git(repo_root, "status", "--porcelain", "--untracked-files=no").strip():
        raise Refused(
            "✗ The worktree has uncommitted changes. A fault run tests a commit, so commit them first."
        )


def _trunk_faults(repo_root: Path) -> tuple[FaultsConfig, str, str | None, object]:
    """The trunk's config, the ref and the commit it came from, and the key
    as written.

    The commit is resolved here, beside the read, and the key is read again
    at that commit. A fetch from another worktree can move the ref at any
    point, and a record that names a commit whose key differs from the one
    that ran misleads the reader it exists for.

    The branch goes in so `trunk_config` refuses a trunk that is the branch
    itself, which a clone with no `origin/HEAD` lets the working tree name."""
    from wfctl._review import ReviewError, trunk_config

    try:
        ref, full, data, reason = trunk_config(repo_root, branch=resolve_branch(repo_root))
    except ReviewError as exc:
        raise Refused(f"✗ {exc}") from None
    if reason is not None:
        raise Refused(f"✗ can't read {CONFIG_PATH} on {ref} ({reason})")
    if data is None or "faults" not in data:
        raise Refused(
            f"✗ {CONFIG_PATH} on {ref} has no faults key. "
            "Add one with the test command and its report flag."
        )
    config, problems = parse_faults(data["faults"])
    if config is None:
        raise Refused(f"✗ {CONFIG_PATH} on {ref}: {problems[0]}")
    commit = _resolve(repo_root, full)
    if commit is not None and _faults_at(repo_root, commit) != data["faults"]:
        raise Refused(f"✗ {ref} moved while wfctl read its faults key, so run the command again.")
    return config, ref, commit, data["faults"]


def _branch_differs(repo_root: Path, ref: str, trunk_value: object) -> list[str]:
    """The warning for a branch whose own key differs from the trunk's. The
    trunk's runs either way, since the branch is what the agent edits."""
    try:
        data = json.loads((repo_root / CONFIG_PATH).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        return []
    if not isinstance(data, dict) or "faults" not in data or data["faults"] == trunk_value:
        return []
    return [
        f"⚠ This branch's faults key differs from {ref}'s, so wfctl runs {ref}'s.",
        f"  this branch: {json.dumps(data['faults'])}",
        f"  {ref}: {json.dumps(trunk_value)}",
    ]


def _read_patches(patches: list[Path]) -> list[bytes]:
    out = []
    for path in patches:
        try:
            out.append(path.read_bytes())
        except OSError as exc:
            raise Refused(f"✗ Can't read {path}: {exc.strerror}") from None
    return out


def _busy_line(content: dict | None) -> str:
    if content and "pid" in content and "started" in content:
        return (
            "✗ Another fault run is in progress for this branch "
            f"(pid {content['pid']}, started {_clock(content['started'])})."
        )
    return "✗ Another fault run is in progress for this branch."


_ID = re.compile(r"([FP])(\d+)\.(?:json|patch)")


def _next_number(faults: Path, prefix: str) -> int:
    """One past the highest number any record or kept patch has used, so no
    ID is handed out twice. A reservation always has its kept patch on disk,
    since a run writes the patch before the lock's content."""
    highest = 0
    for path in faults.iterdir():
        m = _ID.fullmatch(path.name)
        if m and m.group(1) == prefix:
            highest = max(highest, int(m.group(2)))
    return highest + 1


def _substitute(command: tuple[str, ...], report: Path) -> list[str]:
    return [t.replace(REPORT_TOKEN, str(report)) for t in command]


def _read_run(ran: Ran, report: Path, limit: int | None) -> RunResult:
    if not report.exists():
        return RunResult(ran.exit, ran.timed_out, None, limit=limit)
    try:
        return RunResult(ran.exit, ran.timed_out, parse_report(report), limit=limit)
    except UnreadableReport as exc:
        return RunResult(ran.exit, ran.timed_out, None, unreadable=str(exc), limit=limit)


def _plural(n: int, word: str) -> str:
    return f"{n} {word}" if n == 1 else f"{n} {word}s"


def _baseline_problem(run: RunResult) -> str | None:
    """Why the baseline can't judge a fault, or None when it can."""
    if run.timed_out:
        return f"the selected tests passed the {run.limit}s limit without the fault"
    if run.unreadable is not None:
        return f"the selected tests' JUnit report couldn't be read without the fault ({run.unreadable})"
    if run.cases is None:
        return f"the selected tests reported no result without the fault (exit {run.exit})"
    bad = sum(1 for c in run.cases if c.status in ("failed", "errored"))
    if bad:
        return f"the selected tests failed without the fault ({_plural(bad, 'failure')})"
    if not any(c.status == "passed" for c in run.cases):
        return "no selected test passed without the fault"
    # A coverage threshold or a session teardown can fail after every test
    # passed. The faults would then be judged against a run that failed.
    if run.exit != 0:
        return f"the selected tests passed without the fault, but the run exited {run.exit}"
    return None


def _outcome_lines(fid: str, outcome: Outcome, sha7: str, *, no_report: bool = False) -> list[str]:
    """The lines `fault run` prints for one fault's outcome."""
    kind, reason = outcome.outcome, outcome.reason
    if kind == "killed":
        failed = outcome.failed
        more = f", and {len(failed) - 1} more" if len(failed) > 1 else ""
        return [f"✓ {fid} killed at {sha7}: {reason}", f"  {_shown(failed[0])}{more}"]
    if kind == "survived":
        return [f"⚠ {fid} survived at {sha7}: {reason}", _REVIEWER_LINE]
    if kind == "invalid":
        return [f"✗ {fid} invalid: {reason}"] + ([_BROKE_LINE] if no_report else [])
    return [f"? {fid} {kind}: {reason}"]


class _Batch:
    """One locked run: the lock's content, the reserved IDs, and the copy."""

    def __init__(
        self, repo_root: Path, state: Path, config: FaultsConfig, ref: str, commit: str | None,
        emit: Emit,
    ) -> None:
        self.repo_root = repo_root
        self.emit = emit
        self.current: str | None = None
        # Every stop signal, kept because the handler doesn't always raise and
        # the exception it raises can be lost. `stop_if_signalled` reads it.
        self.noted: list[int] = []
        # Absolute, since the command runs in the copy.
        self.faults = state.resolve() / "faults"
        self.work = self.faults / "work"
        self.config = config
        self.ref = ref
        self.config_commit = commit
        # Set once the baseline ran, so a record written after an error stops
        # the batch names the report its faults would have been judged by.
        self.baseline_report: str | None = None
        self.tmp: Path | None = None
        self.lock = RunLock(self.faults / "run.lock")
        self.content: dict = {}
        self.copy: Copy | None = None
        self.run_id = ""
        # Read before the stop handlers go in, since Python runs `uname` for it
        # and a signal can't stop that.
        self.platform = platform.platform()

    @property
    def signum(self) -> int | None:
        """The first stop signal, which the exit code and the records name."""
        return self.noted[0] if self.noted else None

    def start(self, kind: str, prefix: str, patches: list[Path], data: list[bytes], tests: list[str]) -> list[_Pending]:
        # Every write and delete below runs under `faults/`, so a link there
        # would send them to another folder.
        if self.faults.is_symlink():
            raise Refused(
                f"✗ {self.faults} is a link, and wfctl writes and deletes only in a real folder there, "
                "so remove the link and run the command again."
            )
        self.faults.mkdir(parents=True, exist_ok=True)
        if self.lock.path.is_symlink():
            raise Refused(
                f"✗ {self.lock.path} is a link, and wfctl writes and deletes only real files there, "
                "so remove the link and run the command again."
            )
        self.lock.acquire()
        self._clean_leftover()
        head = run_git(self.repo_root, "rev-parse", "HEAD", noted=self.noted)
        if head.returncode != 0:
            raise OSError(f"git rev-parse failed: {head.stderr.decode(errors='replace').strip()}")
        sha = head.stdout.decode().strip()
        # The last point where a stop leaves nothing to record. The handler only
        # notes a signal during the steps above, and each of them can finish.
        self.stop_if_signalled()
        started = datetime.now(timezone.utc)
        self.run_id = f"{started:%Y%m%dT%H%M%SZ}-{os.getpid()}"
        n = _next_number(self.faults, prefix)
        pending = []
        entries = {}
        for i, (path, raw) in enumerate(zip(patches, data)):
            fid = f"{prefix}{n + i}"
            kept = self.faults / f"{fid}.patch"
            kept.write_bytes(raw)
            digest = hashlib.sha256(raw).hexdigest()
            pending.append(_Pending(fid, str(path), kept, digest))
            entries[fid] = {
                "kind": kind, "patch": str(path), "patch_file": kept.name,
                "patch_sha256": digest, "tests": list(tests),
            }
        self.content = {
            "pid": os.getpid(), "started": _now(), "run": self.run_id, "commit": sha,
            "command": list(self.config.command), "config_ref": self.ref,
            "config_commit": self.config_commit,
            "pending": entries, "child_pgid": None, "child_started": None,
        }
        self.lock.write(self.content)
        return pending

    def _clean_leftover(self) -> None:
        """Clean up after a run that was killed before it could, in the order
        research R6 gives: stop its test command, record its reserved IDs,
        then delete its copy. Only the run holding the lock gets here, so two
        runs can't both clean up after the same one."""
        orphans_path = self.faults / "orphans.json"
        # Every delete below runs inside `work/`, so a `work` that is a link
        # would send them to another folder. The link is removed, not followed.
        if self.work.is_symlink():
            self.work.unlink()
        orphans, skipped = sweep_orphans(orphans_path, self.work)
        for left in skipped:
            self._name_left(left)
        content = self.lock.read()
        if content is None:
            return
        if isinstance(content, Unreadable):
            self.emit(
                "⚠ An earlier fault run's lock couldn't be read, so its reserved faults have no record."
            )
            keep = {str(o.get("run")) for o in orphans}
            paths = list(self.work.iterdir()) if self.work.is_dir() else []
            runs = {p.name.split(".")[0] for p in paths} - keep
            for run_id in runs:
                if is_run_id(run_id):
                    kept = remove_run_temps(self.work, run_id)
                    if kept is not None:
                        self._name_left(kept)
            for path in paths:
                if path.name.split(".")[0] in runs:
                    remove_leftover(path)
            return
        run = content.get("run")
        orphaned = False
        pgid = content.get("child_pgid")
        if usable_pgid(pgid):
            now = leader_started(pgid, self.noted)
            recorded = content.get("child_started")
            if now is not None and recorded is not None:
                # A leader with another start time is a process wfctl didn't
                # start, after a reboot or a reused PID, so it is left alone.
                if now == recorded:
                    kill_group(pgid)
            elif group_alive(pgid):
                # With either start time missing, wfctl can't tell its group
                # from another one, so it neither kills the group nor deletes
                # the copy the group may still be running in.
                why = "" if process_alive(pgid) else "its leader has exited, so "
                self.emit(
                    f"⚠ Left process group {pgid} from an earlier fault run running: "
                    f"{why}wfctl can't confirm it started it."
                )
                save_orphans(orphans_path, load_orphans(orphans_path) + [{"run": run, "child_pgid": pgid}])
                orphaned = True
        pending = content.get("pending")
        for fid, entry in pending.items() if isinstance(pending, dict) else ():
            if not isinstance(entry, dict) or not _ID.fullmatch(f"{fid}.json"):
                continue
            if (self.faults / f"{fid}.json").exists():
                continue
            try:
                self._write(fid, self._leftover_record(fid, entry, content))
            except OSError as exc:
                raise Refused(
                    f"✗ Couldn't record {fid} from an earlier fault run ({exc.strerror or exc}). "
                    "Its reservation is kept for the next run."
                ) from None
        if not orphaned and isinstance(run, str) and is_run_id(run):
            kept = remove_run_temps(self.work, run)
            if kept is not None:
                self._name_left(kept)
            remove_leftover(self.work / run)
            for path in self.work.glob(f"{run}.*"):
                remove_leftover(path)

    def _name_left(self, path: Path) -> None:
        """Name a killed run's temp folder that cleanup left, since its path
        file is deleted next and nothing else records where it is."""
        self.emit(
            f"⚠ Left {path}, an earlier fault run's temp folder, because others can read it. "
            "Remove it yourself if nothing else uses it."
        )

    def _leftover_record(self, fid: str, entry: dict, content: dict) -> dict:
        """The record for an ID a killed run reserved. Each field comes from
        the place research R6 names: the pending entry, the run's content, or
        this cleanup."""
        report = str(self.faults / f"{fid}.xml")
        command = content.get("command")
        kind = entry.get("kind", "fault")
        return {
            "id": fid, "kind": kind, "outcome": "inconclusive",
            "reason": f"the run was stopped before this {kind} finished; a later run recorded it",
            "commit": content.get("commit"), "patch": entry.get("patch"),
            "patch_file": entry.get("patch_file"), "patch_sha256": entry.get("patch_sha256"),
            "tests": entry.get("tests", []),
            "command": [str(t).replace(REPORT_TOKEN, report) for t in command]
            if isinstance(command, list) else None,
            "config_ref": content.get("config_ref"), "config_commit": content.get("config_commit"),
            "report_file": None, "failed": [], "errored": [], "baseline": None,
            "baseline_report": None, "exit": None, "seconds": None,
            "started": content.get("started"), "finished": _now(), "wfctl": _wfctl_version(),
            "platform": self.platform,
        }

    def _write(self, fid: str, record: dict) -> None:
        write_atomic(self.faults / f"{fid}.json", json.dumps(record, indent=2) + "\n")

    @property
    def sha(self) -> str:
        return str(self.content["commit"])

    def make_copy(self) -> Copy:
        self.copy = Copy.make(self.repo_root, self.work / self.run_id, self.sha)
        return self.copy

    def run(self, argv: list[str], log: Path, limit: int | None) -> Ran:
        assert self.copy is not None

        def started(pgid: int, when: str | None) -> None:
            self.content.update(child_pgid=pgid, child_started=when)
            self.lock.write(self.content)

        def ended() -> None:
            self.content.update(child_pgid=None, child_started=None)
            self.lock.write(self.content)

        # The command gets its own temp folder, emptied before each run, so a
        # test that writes a fixed name under `/tmp` reaches neither another
        # run's files nor the last fault's. `finish` removes it with the
        # copy, and the next run's cleanup reads its path from `work/<run>.tmpdir`.
        if self.tmp is not None:
            try:
                empty_folder(self.tmp)
            except FileNotFoundError:
                self.tmp = None
        if self.tmp is None:
            self.tmp = make_run_temp(self.work, self.run_id)
        tmp = self.tmp
        env = {**os.environ, "TMPDIR": str(tmp), "TMP": str(tmp), "TEMP": str(tmp)}
        # Starting the command is the step that can take minutes, so a signal
        # lost in the short git steps before it has to stop the batch here.
        self.stop_if_signalled()
        return run_command(argv, self.copy.path, limit, log, started, ended, env=env)

    def record(self, entry: _Pending, outcome: Outcome, **fields: object) -> bool:
        """Write the record and drop the ID from the lock's content. A write
        that fails leaves the ID in the content, so the next run records it,
        and prints why. Returns whether the record was written."""
        pending = self.content["pending"].get(entry.id, {})
        record = {
            "id": entry.id, "kind": pending.get("kind"), "outcome": outcome.outcome,
            "reason": outcome.reason, "commit": self.sha, "patch": entry.patch,
            "patch_file": entry.patch_file.name, "patch_sha256": entry.sha256,
            "tests": pending.get("tests", []), "command": None, "config_ref": self.ref,
            "config_commit": self.content.get("config_commit"),
            "report_file": None, "failed": list(outcome.failed), "errored": list(outcome.errored),
            "baseline": None, "baseline_report": self.baseline_report, "exit": None, "seconds": None,
            "started": fields.pop("started", self.content["started"]), "finished": _now(),
            "wfctl": _wfctl_version(), "platform": self.platform,
        }
        record.update(fields)
        try:
            self._write(entry.id, record)
        except OSError as exc:
            self.emit(
                f"✗ {entry.id}: wfctl couldn't write its record ({exc.strerror or exc}), "
                "so the next run records it as inconclusive."
            )
            return False
        self.content["pending"].pop(entry.id, None)
        try:
            self.lock.write(self.content)
        except OSError:
            # The record is on disk, and the next run skips an ID that has
            # one, so a lock still listing it changes nothing.
            pass
        return True

    def stop_if_signalled(self) -> None:
        """Raise `_Stopped` for a signal the handler only noted, or whose own
        `_Stopped` was lost.

        Python prints and drops an exception raised while it frees an object,
        such as the `Popen` of a git step that just ended."""
        if self.signum is not None:
            raise _Stopped

    def stopped(self, pending: list[_Pending], signum: int) -> None:
        """Record every reserved ID that has no record as `inconclusive`,
        after a signal stopped the batch."""
        name = signal.Signals(signum).name

        def reason(entry: _Pending, kind: str) -> str:
            when = "while" if entry.id == self.current else "before"
            return f"wfctl was stopped by {name} {when} this {kind} ran"

        self._unfinished(pending, reason)

    def failed(self, pending: list[_Pending], error: Exception) -> None:
        """Record every reserved ID that has no record as `inconclusive`,
        after an error stopped the batch, such as git failing in the copy.
        The next run would otherwise record them as stopped by a signal,
        which names the wrong cause."""
        self._unfinished(pending, lambda _entry, _kind: str(error))

    def _unfinished(self, pending: list[_Pending], reason: Callable[[_Pending, str], str]) -> None:
        for entry in pending:
            # A signal between writing a record and clearing its reservation
            # leaves both, and the record holds the real outcome.
            if entry.id not in self.content["pending"] or (self.faults / f"{entry.id}.json").exists():
                continue
            why = reason(entry, self.content["pending"][entry.id].get("kind", "fault"))
            if self.record(entry, Outcome("inconclusive", why)):
                self.emit(f"? {entry.id} inconclusive: {why}")

    def finish(self) -> None:
        try:
            if self.copy is not None:
                self.copy.remove()
            if self.tmp is not None:
                # The path this run made, held in memory. The path file is
                # only for the next run after a kill: a test can rewrite it,
                # so reading it back here could name another run's folder.
                remove_own_temp(self.tmp)
            if self.run_id:
                # A clone that failed partway leaves its folder with no `Copy`
                # to remove it.
                remove_leftover(self.work / self.run_id)
                for leftover in self.work.glob(f"{self.run_id}.*"):
                    remove_leftover(leftover)
        finally:
            self._release()

    def _release(self) -> None:
        if self.lock.fd is not None:
            # Emptied only once every reserved ID has a record. Content left
            # here is how the next run finds IDs this one never recorded. A
            # batch with no run ID reserved nothing, so whatever the lock
            # holds is an earlier run's, and only that run's records clear it.
            try:
                if self.run_id and not self.content.get("pending"):
                    self.lock.write(None)
            finally:
                self.lock.release()


# C0 controls, DEL, and C1 controls. The fault commands print with plain
# `print`, so a newline, a carriage return, or 0x9B, which starts an escape
# sequence in some terminals, could print a line that looks like wfctl's own
# result. A test ID from the report and a file name from the patch can each
# carry one, so every printed line is escaped where it is printed, rather than
# each field where a line is built. Records and comparisons keep the text as
# it came.
_CONTROL = re.compile(r"[\x00-\x1f\x7f-\x9f]")


def _shown(text: str) -> str:
    """`text` as it is printed, with each control character written as its
    escape, such as `\\n`. Escaping twice changes nothing, since an escape
    is printable. A path git printed that isn't UTF-8 arrives with lone
    surrogates, which `print` can't encode, so each is written as its escape
    too."""
    escaped = _CONTROL.sub(lambda m: m.group().encode("unicode_escape").decode("ascii"), text)
    return escaped.encode("utf-8", "backslashreplace").decode("utf-8")


def _check_git_location() -> None:
    # Every git call in the copy, and the test command, inherits the
    # environment. A variable naming the worktree would point the copy's
    # checkout and `clean -fd` at it, so the run refuses rather than strip the
    # variable from some calls and leave it on the test command's.
    inherited = inherited_git_location()
    if inherited:
        raise Refused(
            f"✗ {inherited} is set, so git could act on a repository other than the copy. "
            "Unset it and run the command again."
        )


def _prepare(
    repo_root: Path, patches: list[Path], emit: Emit,
) -> tuple[FaultsConfig, str, str | None, list[bytes]]:
    _check_git_location()
    _check_clean(repo_root)
    config, ref, commit, raw = _trunk_faults(repo_root)
    data = _read_patches(patches)
    for line in _branch_differs(repo_root, ref, raw):
        emit(line)
    return config, ref, commit, data


def run_faults(
    repo_root: Path, state: Path, patches: list[Path], tests: list[str], emit: Emit,
) -> int:
    """Run each patch as a fault against unchanged tests and record each
    outcome. Returns the exit code: 1 for a refusal, 0 otherwise, since an
    outcome isn't an error."""
    emit = _quiet(emit)
    try:
        config, ref, commit, data = _prepare(repo_root, patches, emit)
        batch = _Batch(repo_root, state, config, ref, commit, emit)
        return _guarded(
            batch,
            lambda: _start(batch, "fault", "F", patches, data, tests),
            lambda pending: _run_batch(batch, pending, tests, emit),
        )
    except Refused as refused:
        emit(str(refused))
        return 1


def _start(
    batch: _Batch, kind: str, prefix: str, patches: list[Path], data: list[bytes], tests: list[str],
) -> list[_Pending]:
    try:
        return batch.start(kind, prefix, patches, data, tests)
    except Busy as busy:
        raise Refused(_busy_line(busy.content)) from None
    except OSError as exc:
        reason = f"{exc.strerror}: {exc.filename}" if exc.strerror and exc.filename else exc.strerror or exc
        raise Refused(f"✗ Couldn't start the fault run ({reason}).") from None


def _guarded(
    batch: _Batch, start: Callable[[], list[_Pending]], body: Callable[[list[_Pending]], None],
) -> int:
    """Reserve the batch's IDs with `start` and run `body` on them, with
    SIGINT, SIGTERM, and SIGHUP turned into `_Stopped`.

    A stopped batch records every reserved ID before it exits, so a pane
    restart or Ctrl-C never leaves an ID without a record. It exits 130 for
    SIGINT and 143 otherwise, as a shell reports a process stopped by
    SIGTERM.

    The handler raises at most once, and only while `body` runs. Everywhere
    else it only notes the signal, so none can interrupt the reservation, the
    records, or the cleanup.
    """
    running = False

    def stop(signum: int, _frame: object) -> None:
        nonlocal running
        batch.noted.append(signum)
        if running:
            running = False
            raise _Stopped

    with signals_blocked():
        previous = {sig: signal.signal(sig, stop) for sig in STOP_SIGNALS}
    pending: list[_Pending] = []
    try:
        try:
            try:
                pending = start()
                running = True
                batch.stop_if_signalled()
                body(pending)
            finally:
                running = False
            batch.stop_if_signalled()
            return 0
        except (_Stopped, OSError, Refused) as error:
            # git fails when a signal stops it, and `start` can refuse after one
            # it only noted, so a noted signal is the reason whichever came out.
            if batch.signum is not None:
                batch.stopped(pending, batch.signum)
                return 130 if batch.signum == signal.SIGINT else 143
            if isinstance(error, Refused):
                raise
            # `Copy.make` and `Copy.reset` raise it when git fails. The run can't
            # go on without a clean copy, so what's left is recorded, not run.
            batch.failed(pending, error)
            return 1
        finally:
            batch.finish()
    finally:
        with signals_blocked():
            for sig, handler in previous.items():
                signal.signal(sig, handler)


def _run_batch(batch: _Batch, pending: list[_Pending], tests: list[str], emit: Emit) -> None:
    config = batch.config
    sha7 = batch.sha[:7]
    copy = batch.make_copy()
    limit = config.timeout
    counts = dict.fromkeys(_OUTCOMES["fault"], 0)

    def tally(entry: _Pending, outcome: Outcome, written: bool, no_report: bool = False) -> None:
        # A record that couldn't be written is inconclusive, and `record`
        # already printed why.
        if not written:
            counts["inconclusive"] += 1
            return
        counts[outcome.outcome] += 1
        for line in _outcome_lines(entry.id, outcome, sha7, no_report=no_report):
            emit(line)

    # A patch that doesn't apply or changes a test is invalid without running
    # (FR-006), whatever the baseline does. Checking before the baseline also
    # skips the baseline when no patch is left to run.
    runnable: list[tuple[_Pending, list[tuple[str, str]]]] = []
    for entry in pending:
        checked = _fault_paths(batch, copy, entry)
        if isinstance(checked, Outcome):
            tally(entry, checked, batch.record(entry, checked))
        else:
            runnable.append((entry, checked))
    if runnable:
        # Kept beside the records, so a reviewer can check which tests each
        # fault was judged against.
        report = batch.faults / f"{batch.run_id}.baseline.xml"
        remove_leftover(report)
        log = batch.work / f"{batch.run_id}.baseline.log"
        ran = batch.run(_substitute(config.command, report) + tests, log, limit)
        base = _read_run(ran, report, limit)
        problem = _baseline_problem(base)
        base_report = batch.baseline_report = report.name if report.exists() else None
        if problem is not None:
            for entry, _ in runnable:
                outcome = Outcome("inconclusive", problem)
                tally(entry, outcome, batch.record(entry, outcome, baseline_report=base_report))
            emit(_BASELINE_LINE)
            # Everything under `work/` goes with the copy. The output is the only
            # way to see which tests failed, such as after a mistyped `--tests`.
            if log.exists():
                kept = batch.faults / "baseline.log"
                remove_leftover(kept)
                os.replace(log, kept)
                emit(f"  The baseline's output is in {kept}.")
        else:
            baseline = tuple(c.id for c in base.cases or [] if c.status == "passed")
            # A test can rewrite a tracked file, and the first fault must not
            # start from that. Untracked build output stays for it, and each
            # reset puts the ignored files back to what the baseline left.
            copy.restore()
            copy.keep_ignored()
            for entry, paths in runnable:
                outcome, no_report, written = _run_one(
                    batch, copy, entry, paths, baseline, tests, limit, base_report,
                )
                tally(entry, outcome, written, no_report)
    n = len(pending)
    emit(f"{_plural(n, 'fault')} at {sha7}: " + ", ".join(f"{counts[k]} {k}" for k in counts))
    emit("No threshold applies. A reviewer reads each survivor.")


_CHANGED = "the patch changed after wfctl checked it"


def _kept(entry: _Pending) -> bytes | None:
    """The kept patch's bytes, or None when they no longer match the hash its
    record carries. A deleted file counts as changed, rather than stopping
    the batch.

    The test command runs as the user and can rewrite the kept file, so the
    check and the apply each use bytes read here, never the file by path.
    """
    try:
        raw = entry.patch_file.read_bytes()
    except OSError:
        return None
    return raw if hashlib.sha256(raw).hexdigest() == entry.sha256 else None


def _fault_paths(batch: _Batch, copy: Copy, entry: _Pending) -> list[tuple[str, str]] | Outcome:
    """The `(status, path)` pairs a fault's patch changes, or the invalid
    outcome it gets without running."""
    raw = _kept(entry)
    if raw is None:
        return Outcome("invalid", _CHANGED)
    paths = copy.patch_paths(raw)
    if paths is None:
        return Outcome("invalid", f"the patch doesn't apply to {batch.sha[:7]}")
    touched_tests = test_paths([p for _, p in paths], batch.config.tests)
    if touched_tests:
        return Outcome(
            "invalid", f"the patch changes {touched_tests[0]}, and a fault must leave the tests unchanged",
        )
    return paths


def _run_one(
    batch: _Batch, copy: Copy, entry: _Pending, paths: list[tuple[str, str]],
    baseline: tuple[str, ...], tests: list[str], limit: int | None, baseline_report: str | None,
) -> tuple[Outcome, bool, bool]:
    """Run one fault `_fault_paths` passed and record it. Returns the
    outcome, whether the run wrote no report, which adds a line to the
    output, and whether the record was written."""
    sha7 = batch.sha[:7]
    names = [p for _, p in paths]
    started = _now()
    batch.current = entry.id
    # `git apply` writes nothing when it fails, so a path the patch would have
    # created is still the baseline's, such as an ignored build output the
    # index check couldn't see. Deleting it would take the build from every
    # later fault in the batch.
    created: list[str] = []
    try:
        # `_fault_paths` checked this patch before the baseline ran, and the
        # baseline's test code, or an earlier fault's, can rewrite the kept
        # file in between, so it is read and compared with the hash again.
        raw = _kept(entry)
        if raw is None:
            outcome = Outcome("invalid", _CHANGED)
            return outcome, False, batch.record(entry, outcome)
        if not copy.apply(raw, names):
            outcome = Outcome("invalid", f"the patch doesn't apply to {sha7}")
            return outcome, False, batch.record(entry, outcome)
        created = [p for s, p in paths if s == "A"]
        report = batch.faults / f"{entry.id}.xml"
        remove_leftover(report)
        argv = _substitute(batch.config.command, report) + tests
        ran = batch.run(argv, batch.faults / f"{entry.id}.log", limit)
        result = _read_run(ran, report, limit)
        outcome = classify_fault(baseline, result)
        written = batch.record(
            entry, outcome, command=argv, started=started,
            report_file=report.name if report.exists() else None,
            baseline=len(baseline), baseline_report=baseline_report,
            exit=ran.exit, seconds=round(ran.seconds, 2),
        )
    finally:
        if sys.exception() is None:
            copy.reset(created, names)
        else:
            # A signal or an error is already on its way out, and git failing
            # here would replace it with git's message. The batch stops
            # either way, so the copy is never used again.
            try:
                copy.reset(created, names)
            except OSError:
                pass
    # Cleared only after a normal finish. A signal leaves it set, so the
    # record says the fault was running when wfctl stopped.
    batch.current = None
    no_report = result.cases is None and result.unreadable is None and outcome.outcome == "invalid"
    return outcome, no_report, written


_CANDIDATE_LINES = (
    "  This is a candidate finding, not a confirmed defect. Reproduce it with a committed",
    "  test in the worktree, or ask the maintainer.",
)


def run_probe(repo_root: Path, state: Path, patch: Path, tests: list[str], emit: Emit) -> int:
    """Run one patch that adds tests, with no baseline, and record what its
    tests did. A probe may change only test paths, the inverse of a fault.
    It shares `fault run`'s lock, time limit, signal handling, and cleanup."""
    emit = _quiet(emit)
    try:
        config, ref, commit, data = _prepare(repo_root, [patch], emit)
        batch = _Batch(repo_root, state, config, ref, commit, emit)
        return _guarded(
            batch,
            lambda: _start(batch, "probe", "P", [patch], data, tests),
            lambda pending: _run_probe(batch, pending[0], tests, emit),
        )
    except Refused as refused:
        emit(str(refused))
        return 1


def _run_probe(batch: _Batch, entry: _Pending, tests: list[str], emit: Emit) -> None:
    sha7 = batch.sha[:7]
    outcome, fields = _probe(batch, batch.make_copy(), entry, tests, sha7)
    written = batch.record(entry, outcome, **fields)
    # Cleared only after the record, as in `_run_one`.
    batch.current = None
    if written:
        for line in _probe_lines(entry.id, outcome, sha7):
            emit(line)


def _probe(
    batch: _Batch, copy: Copy, entry: _Pending, tests: list[str], sha7: str,
) -> tuple[Outcome, dict[str, object]]:
    """The probe's outcome, and the record fields its run adds."""
    raw = _kept(entry)
    if raw is None:
        return Outcome("invalid", _CHANGED), {}
    paths = copy.patch_paths(raw)
    if paths is None:
        return Outcome("invalid", f"the patch doesn't apply to {sha7}"), {}
    names = [p for _, p in paths]
    allowed = set(test_paths(names, batch.config.tests))
    source = [n for n in names if n not in allowed]
    if source:
        return Outcome(
            "invalid", f"the patch changes {source[0]}, and a probe must leave the source unchanged",
        ), {}
    added = added_lines(raw)
    if not added:
        return Outcome("invalid", "the patch adds no line, so the probe has no test of its own to run"), {}
    started = _now()
    batch.current = entry.id
    if not copy.apply(raw, names):
        return Outcome("invalid", f"the patch doesn't apply to {sha7}"), {}
    limit = batch.config.timeout
    report = batch.faults / f"{entry.id}.xml"
    remove_leftover(report)
    argv = _substitute(batch.config.command, report) + tests
    ran = batch.run(argv, batch.faults / f"{entry.id}.log", limit)
    return classify_probe(
        _read_run(ran, report, limit), added, lambda name: _in_commit(batch.repo_root, batch.sha, name, batch.config.tests),
    ), {
        "command": argv, "started": started,
        "report_file": report.name if report.exists() else None,
        "exit": ran.exit, "seconds": round(ran.seconds, 2),
    }


def _probe_lines(fid: str, outcome: Outcome, sha7: str) -> list[str]:
    """The lines `fault probe` prints for its outcome."""
    reason = outcome.reason
    if outcome.outcome == "passed":
        return [f"✓ {fid} passed at {sha7}: {reason}"]
    if outcome.outcome == "failed":
        return [f"⚠ {fid} failed at {sha7}: {reason}", *(f"  {_shown(t)}" for t in outcome.candidates), *_CANDIDATE_LINES]
    if outcome.outcome == "invalid":
        return [f"✗ {fid} invalid: {reason}"]
    return [f"? {fid} inconclusive: {reason}"]


# Listing ----------------------------------------------------------------

# Every field a record carries. A record missing one wasn't written by wfctl,
# or was edited since, so `fault list` shows it as unreadable.
_RECORD_FIELDS = (
    "id", "kind", "outcome", "reason", "commit", "patch", "patch_file", "patch_sha256",
    "tests", "command", "config_ref", "report_file", "failed", "errored", "baseline",
    "exit", "seconds", "started", "finished", "wfctl",
)
_RECORD = re.compile(r"([FP])(\d+)\.json")


def _problem(record: object) -> str | None:
    if not isinstance(record, dict):
        return "it isn't a JSON object"
    for name in _RECORD_FIELDS:
        if name not in record:
            return f"it has no {name}"
    outcomes = _OUTCOMES.get(str(record["kind"]))
    if outcomes is None:
        return f"kind {record['kind']!r} isn't one wfctl records"
    if record["outcome"] not in outcomes:
        return f"outcome {record['outcome']!r} isn't one wfctl records"
    if not isinstance(record["commit"], str) or not isinstance(record["failed"], list):
        return "its commit or failed field has the wrong type"
    return None


def _detail(record: dict) -> str:
    outcome = record["outcome"]
    if outcome == "killed":
        return f"{_plural(len(record['failed']), 'test')} failed"
    if outcome == "survived":
        return f"0 of {record['baseline']} failed"
    if outcome == "failed":
        return f"candidate finding: {record['reason']}"
    return str(record["reason"])


def _row(fid: str, outcome: str, commit: str, detail: str) -> str:
    return f"{fid:<4}{outcome:<14}{commit[:7]}  {detail}"


def list_faults(repo_root: Path, state: Path) -> list[str]:
    """The lines `fault list` prints, faults first and then probes, each in
    number order. It reads the records and the lock and writes nothing."""
    faults = state / "faults"
    head = _git(repo_root, "rev-parse", "HEAD").strip()
    found: list[tuple[str, int, str]] = []
    if faults.is_dir():
        for path in faults.iterdir():
            m = _RECORD.fullmatch(path.name)
            if m:
                found.append((m.group(1), int(m.group(2)), path.name))
    rows: list[tuple[str, int, str]] = []
    unreadable: list[tuple[str, int, str]] = []
    recorded = set()
    for prefix, n, name in found:
        try:
            record = json.loads((faults / name).read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError):
            unreadable.append((prefix, n, f"✗ {name} is unreadable: it isn't valid JSON"))
            continue
        problem = _problem(record)
        if problem is not None:
            unreadable.append((prefix, n, f"✗ {name} is unreadable: {problem}"))
            continue
        recorded.add(f"{prefix}{n}")
        commit = record["commit"]
        detail = _detail(record) if commit == head else f"older commit, HEAD is now {head[:7]}"
        rows.append((prefix, n, _row(f"{prefix}{n}", record["outcome"], commit, detail)))
    free, content = peek(faults / "run.lock")
    # A held lock means a live run, whose pending IDs are still running. Only
    # content left with no run holding the lock is an interrupted run.
    if free and isinstance(content, dict) and isinstance(content.get("pending"), dict):
        for fid in content["pending"]:
            if fid in recorded or not _ID.fullmatch(f"{fid}.json"):
                continue
            detail = f"started {_clock(content.get('started'))}, never finished, no outcome recorded"
            rows.append((fid[0], int(fid[1:]), _row(fid, "inconclusive", str(content.get("commit", "")), detail)))
    lines = [_shown(line) for _, _, line in sorted(rows, key=lambda r: (r[0] != "F", r[1]))]
    lines += [_shown(line) for _, _, line in sorted(unreadable, key=lambda r: (r[0] != "F", r[1]))]
    return lines or ["No faults or probes recorded for this branch."]
