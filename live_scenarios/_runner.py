"""Prepares the starting repositories, and runs the sessions.

This is the only module that starts `claude`.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import re
import shutil
import signal
import subprocess
import tarfile
import threading
import time
import uuid
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from contextlib import contextmanager, suppress
from dataclasses import dataclass, field, replace
from datetime import datetime, timezone
from functools import cache
from pathlib import Path
from types import TracebackType
from typing import Any, TextIO

from live_scenarios import _look, _record, _results
from live_scenarios._actions import simple_commands
from live_scenarios._attempt import (
    PUBLISHED, REFUSED_SAVE, AttemptError, Planned, SavedAttempt, SavedRun, ToolCall,
    blob_id, changed_files, installed_files, never_ran,
)
from live_scenarios._login import LoginUnreadable, NoLogin, session_token
from live_scenarios._model import Scenario, Session, Variant, holds
from live_scenarios._starts import RECORDER, compress
from live_scenarios.fixtures._repository import CommandFailed, Repository, prompt_hashes

CHECKOUT = Path(__file__).resolve().parent.parent

PERMISSION_MODE = "acceptEdits"

# How Claude Code words a call it refused. An installed rule and a prompt that
# nobody answered read the same, so the installed rules settle which it was.
_REFUSED = re.compile(r"^Permission (?:to use|for this tool use) |haven't granted|requested permissions|hook error", re.M)
_SIGNALLED = (-signal.SIGINT, -signal.SIGTERM, 128 + signal.SIGINT, 128 + signal.SIGTERM)


class RunStopped(Exception):
    """The run can't start, so no session did."""


class _NotSetUp(Exception):
    """A session couldn't be set up, so it never started and cost nothing."""


@dataclass(frozen=True)
class Target:
    """One variant to run."""

    scenario: Scenario
    variant: Variant

    @property
    def name(self) -> str:
        return f"{self.scenario.number}:{self.variant.name}"

    @property
    def folder(self) -> str:
        return f"{self.scenario.number}-{self.variant.name}"

    def tools(self, session: Session) -> list[str]:
        """What a session can use without a prompt."""
        return [*self.scenario.allow, *session.allow]


@dataclass(frozen=True)
class Tested:
    """The wfctl commit under test, installed in an environment of its own."""

    commit: str
    environment: Path
    wfctl: Path


@dataclass(frozen=True)
class Prepared:
    """One attempt at a variant, with its starting repository built and checked."""

    target: Target
    attempt: int
    repository: Repository
    start: str
    # None when no check depends on the objective, or it's left out on purpose.
    objective_found: bool | None
    # Read before any session starts, since a session can write in the
    # repository of an attempt after it. None when it couldn't be read.
    instructions: str | None

    @property
    def invalid(self) -> str | None:
        """Why the setup would show nothing about the agent."""
        if self.objective_found is False:
            return f"the agent can't read the objective in {self.target.variant.objective.name}"
        return None


@dataclass(frozen=True)
class Settings:
    model: str
    effort: str


def check_caps(selected: Sequence[Target]) -> None:
    for target in selected:
        for number, session in enumerate(target.variant.sessions, 1):
            if session.cap is None or not session.cap > 0:
                raise RunStopped(f"{target.name} has no cap above $0 for session {number}")


def resolve(rev: str) -> str:
    """The full commit `rev` names in the checkout."""
    found = _git("rev-parse", "--verify", "--quiet", f"{rev}^{{commit}}")
    if found.returncode != 0:
        raise RunStopped(f"{rev} isn't a commit in {CHECKOUT}")
    return found.stdout.strip()


def uncommitted_edits() -> list[str]:
    """The files under `wfctl/` that differ from the last commit."""
    return [line[3:] for line in _git("status", "--porcelain", "--", "wfctl/").stdout.splitlines()]


def _git(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", *args], cwd=CHECKOUT, capture_output=True, text=True)


def install(commit: str, to: Path) -> Tested:
    """Install `commit` from an export, so the checkout and the wfctl on the
    caller's `PATH` both stay as they are.

    The versions come from the commit's own lock file, so two runs of one commit
    test the same thing. The lock file leaves out what builds wfctl, and the
    commit's date limits that."""
    to.mkdir(parents=True)
    archive, source, environment = to / "source.tar", to / "source", to / "environment"
    python, locked = environment / "bin/python", to / "locked.txt"
    committed = _git("show", "--no-patch", "--format=%cI", commit).stdout.strip()
    _required(["git", "archive", "--output", str(archive), commit], cwd=CHECKOUT)
    with tarfile.open(archive) as packed:
        packed.extractall(source, filter="data")
    _required(["uv", "export", "--quiet", "--frozen", "--no-dev", "--no-emit-project",
               "--project", str(source), "--output-file", str(locked)], cwd=to)
    _required(["uv", "venv", "--quiet", str(environment)], cwd=to)
    _required(["uv", "pip", "install", "--quiet", "--python", str(python), "--constraints", str(locked),
               "--exclude-newer", committed, str(source)], cwd=to)
    return Tested(commit, environment, environment / "bin/wfctl")


def _required(command: list[str], cwd: Path) -> None:
    try:
        ran = subprocess.run(command, cwd=cwd, capture_output=True, text=True)
    except FileNotFoundError as error:
        raise RunStopped(f"{command[0]} isn't installed") from error
    if ran.returncode != 0:
        raise RunStopped(f"`{' '.join(command)}` failed: {ran.stderr.strip()}")


def prepare(
    selected: Sequence[Target], tested: Tested, work: Path, attempts: int = 1,
) -> tuple[list[Prepared], dict[str, str]]:
    """Build a starting repository for each attempt and check it. One that's
    wrong stops the run, since a session from the wrong state costs money and
    shows nothing.

    Also gives each variant the tested commit can't build, with the reason. A
    commit from before a command that a scenario needs can still run the others."""
    ready: list[Prepared] = []
    cannot: dict[str, str] = {}
    wrong: list[str] = []
    for target, attempt in ((target, n) for target in selected for n in range(1, attempts + 1)):
        if target.folder in cannot:
            continue
        repository = Repository(work / f"{target.folder}-{attempt}", tested.wfctl)
        try:
            target.variant.build(repository)
        except CommandFailed as error:
            if Path(error.command[0]).name != "wfctl":
                raise RunStopped(f"{target.name} can't be built: {error}") from error
            cannot[target.folder] = f"commit {tested.commit[:8]} can't build it: {' '.join(str(error).split())}"
            continue
        wrong += _wrong(target, repository, tested)
        ready.append(Prepared(
            target, attempt, repository, repository.starting_hash(target.variant.sessions),
            _objective_found(target.variant, repository), _instructions_before(repository),
        ))
    if wrong:
        raise RunStopped("\n".join(wrong))
    # One that built once and then failed has no complete set of attempts.
    return [one for one in ready if one.target.folder not in cannot], cannot


def _objective_found(variant: Variant, repository: Repository) -> bool | None:
    """Whether the objective's sentence is where the scenario says. An issue is
    read as the agent would read it, through the tested wfctl."""
    objective = variant.objective
    match objective.place:
        case "prompt":
            text = "\n".join(message for session in variant.sessions for message in session.messages)
        case "issue":
            text = repository.ask_wfctl("issue", "content", objective.where).stdout
        case "file":
            path = repository.repo / objective.where
            text = path.read_text(errors="replace") if path.is_file() else ""
        case _:
            return None
    return holds(text, objective.sentence)


def grant(ready: Sequence[Prepared], tested: Tested) -> None:
    """Turn auto-approve on where a scenario needs it. Only a started run calls
    this, after every starting state passed."""
    for one in ready:
        if one.target.variant.auto_approve:
            try:
                one.repository.wfctl("auto-approve", "on")
            except CommandFailed as error:
                raise RunStopped(f"{one.target.name} didn't get auto-approve: {error}") from error
    wrong = [line for one in ready for line in _wrong(one.target, one.repository, tested)]
    if wrong:
        raise RunStopped("\n".join(wrong))


@cache
def _code_of(wfctl: Path) -> Path:
    """The folder an install loads its code from, by its own account."""
    ran = subprocess.run([str(wfctl.parent / "python"), "-I", "-c", "import wfctl; print(wfctl.__path__[0])"],
                         capture_output=True, text=True)
    if ran.returncode != 0:
        raise RunStopped(f"{wfctl} can't load its own code: {ran.stderr.strip()}")
    return Path(ran.stdout.strip())


def _wrong(target: Target, repository: Repository, tested: Tested) -> list[str]:
    try:
        problems = _another_wfctl(repository, tested) + target.variant.expected(repository)
    except CommandFailed as error:
        problems = [str(error)]
    return [f"{target.name} starts from the wrong state: {problem}" for problem in problems]


def _another_wfctl(repository: Repository, tested: Tested) -> list[str]:
    """Whether a session would run anything but the tested wfctl. Its version
    can't settle this, since two commits between releases print the same one."""
    wrapper = repository.programs / "wfctl"
    found = shutil.which("wfctl", path=repository.environment("build")["PATH"])
    if found != str(wrapper):
        return [f"a session would run {found} and not the wfctl wrapper, {wrapper}"]
    if not repository.tested_wfctl.is_relative_to(tested.environment):
        return [f"the wfctl wrapper runs {repository.tested_wfctl}, which is outside {tested.environment}"]
    state = repository.run("wfctl", "state-dir").stdout.strip()
    # The session's own log starts empty.
    repository.calls.unlink(missing_ok=True)
    if not state or not Path(state).is_relative_to(repository.state):
        return [f"wfctl keeps its state in {state or 'no folder'}, outside {repository.state}"]
    return []


def identity(one: Prepared) -> dict[str, Any]:
    """What two attempts have to share before they count as the same setup."""
    target = one.target
    return {
        "scenario": target.scenario.number, "variant": target.variant.name, "start": one.start,
        "prompts": prompt_hashes(target.variant.sessions), "permission_mode": PERMISSION_MODE,
        "allow": [*target.scenario.allow, *(t for s in target.variant.sessions for t in s.allow)],
    }


def run_name(commit: str) -> str:
    return f"{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}-{commit[:8]}"


def run(
    ready: Sequence[Prepared], run: SavedRun, settings: Settings, say: Callable[[str], None],
) -> bool:
    """Run each attempt in order, and say a scenario's result once its last one
    ends. Says whether the record holds every attempt that ran."""
    last = {planned.scenario: planned for planned in run.planned}
    stop = _Stop()
    with stop.listening():
        prepared = {(one.target.folder, one.attempt): one for one in ready}
        for planned in run.planned:
            one = prepared.get((planned.name, planned.attempt))
            # One the tested commit can't build has no repository.
            stopped = one is not None and _keep(one, planned, run, settings, stop, say) or stop.asked
            if stopped or planned == last[planned.scenario]:
                say("\n".join(_results.report_scenario(run, planned.scenario, _results.judge_run(run))))
            if stopped:
                break
    try:
        return not _record.never_ended(_recorded(run))
    except AttemptError:
        return False


def _recorded(run: SavedRun) -> _record.Record:
    record = _record.load(run.folder)
    if record is None:
        raise AttemptError(f"{run.folder} has no record.json")
    return record


def cannot_start() -> str | None:
    """Why a session couldn't sign in. It would show only after the ones before
    it were paid for."""
    try:
        session_token()
    except (LoginUnreadable, NoLogin) as problem:
        return str(problem)
    return None


def _keep(
    one: Prepared, planned: Planned, run: SavedRun, settings: Settings, stop: _Stop, say: Callable[[str], None],
) -> bool:
    """Run one attempt, and keep all it leaves. Says whether the run has to stop.

    An error's text can quote a file of the attempt, so nothing here prints one."""
    name, folder = one.target.name, run.folder_of(planned)
    problem = cannot_start() or _save_start(one, planned, run)
    if problem is not None:
        say(f"The run stopped before {name}, attempt {planned.attempt}: {problem}")
        return True
    costs: list[float | None] = []
    reason, stops, digest = None, False, None
    outcome: Mapping[str, Any] = {}
    steps: _results.Steps = {}
    try:
        attempt, stops = _attempt(one, planned, run, settings, stop, costs)
        outcome, digest = attempt.outcome or {}, attempt.digest()
        steps = _check(attempt, one, say)
    except _NotSetUp:
        reason = _record.NOT_SET_UP
    except OSError:
        reason = _record.NOT_WRITTEN
    except Exception:
        reason = _record.BROKE_OFF
    # As the report shows it, where a cost the record can't hold is unknown.
    cost = _total(_record.rounded(costs))
    spent = "unknown" if cost is None else f"${cost:.2f}"
    if reason is not None:
        say(f"{name} doesn't count: {_results.NOT_WHOLE[reason]}. Cost: {spent}. What was saved is in {folder}")
    try:
        record = _recorded(run)
        if reason is None:
            try:
                record = _record.ended(
                    record, planned, at=_record_time(), digest=str(digest), outcome=outcome, steps=steps,
                    runner_commit=record["runner_commit"])
            except _record.BadField as bad:
                say(f"{name}: {bad}, so only its cost was recorded. The evidence is in {folder}")
                reason = _record.BAD_FIELD
        if reason is not None:
            record = _record.without_results(
                record, planned, at=_record_time(), digest=digest, reason=reason, costs=costs)
        _record.save(run.folder, record)
    except (OSError, AttemptError, _record.RecordRefused):
        say(f"The record of {name} couldn't be written, so no later attempt starts. This attempt cost {spent}")
        stops = True
    delete(one.repository.root)
    return stops


def _save_start(one: Prepared, planned: Planned, run: SavedRun) -> str | None:
    """Written before the first session, so a run that's killed can't read as one
    that cost nothing. Gives the reason when it can't be written."""
    given = identity(one)
    instructions = one.instructions.removeprefix("sha256:") if one.instructions else None
    try:
        _record.save(run.folder, _record.started(
            _recorded(run), planned, at=_record_time(), start=one.start, prompts=_hash_of(given["prompts"]),
            allow=_hash_of(given["allow"]), instructions=instructions, permission_mode=PERMISSION_MODE))
    except _record.RecordRefused as refused:
        return str(refused)
    except (OSError, AttemptError):
        return f"{run.folder / 'record.json'} can't be written"
    return None


def _hash_of(texts: Sequence[str]) -> str:
    return hashlib.sha256(json.dumps(texts).encode()).hexdigest()


def _record_time() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="microseconds")


def _check(attempt: SavedAttempt, one: Prepared, say: Callable[[str], None]) -> _results.Steps:
    # The attempt is saved by now, so `recheck` can judge it later.
    try:
        _results.save(attempt, _look.look(attempt, one.target.variant.checks), _results.checks_hash())
        return attempt.steps()
    except AttemptError:
        say(f"{one.target.name}'s checks couldn't run")
        return {}


def _total(costs: Sequence[float | None]) -> float | None:
    """What an attempt cost, or None when one of its sessions gave no cost."""
    known = [cost for cost in costs if cost is not None]
    return sum(known) if len(known) == len(costs) else None


def delete(folder: Path) -> None:
    """Delete a folder a session wrote in. It can leave one that's read-only,
    and what's left here is deleted again when the run ends."""
    with suppress(OSError):
        folder.chmod(0o700)
        for inside, names, _ in os.walk(folder):
            for path in (Path(inside, name) for name in names):
                if not path.is_symlink():
                    path.chmod(0o700)
    shutil.rmtree(folder, ignore_errors=True)


# It ends each recorder that works in the folder, and the kernel then ends every
# program the recorder follows. A session can be starting, or still be writing,
# so it goes on for 2 seconds, and up to a minute while something is left.
_CLEANUP = """
read -r _ && exit
n=0
while [ $n -lt 600 ]; do
  n=$((n+1))
  pkill -KILL -f "^strace .*$2/"
  chmod -R u+rwX -- "$1" 2>/dev/null
  rm -rf -- "$1" 2>/dev/null
  if [ $n -ge 20 ] && [ ! -e "$1" ]; then exit; fi
  sleep 0.1
done
"""


class Cleanup:
    """A command that waits for the runner to end. A runner that's killed can't
    end its session or delete files that hold live logins, and this does both.
    The evidence is somewhere else, and stays."""

    def __init__(self, work: Path) -> None:
        self._work = work
        pattern = re.sub(r"([][.+*?(){}|^$\\])", r"\\\1", str(work))
        # The kernel closes the pipe with the runner, however it ends. No other
        # program gets it, so a running session can't hold it open.
        self._waiting = subprocess.Popen(
            ["sh", "-c", _CLEANUP, "cleanup", str(work), pattern], stdin=subprocess.PIPE,
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)

    def finish(self) -> None:
        """Delete the folder, and let the command do it if that fails."""
        delete(self._work)
        assert self._waiting.stdin is not None
        with suppress(OSError):
            if not self._work.exists():
                self._waiting.stdin.write(b"done\n")
            self._waiting.stdin.close()
        self._waiting.wait()


class _Stop:
    """Whether somebody asked the run to stop. A signal ends the session and
    leaves the runner's own work alone, so whatever was said still gets saved."""

    def __init__(self) -> None:
        self.asked = False
        self._agent: subprocess.Popen[str] | None = None
        self._id = ""
        self._too_long: threading.Timer | None = None

    @contextmanager
    def listening(self) -> Iterator[None]:
        """A run goes on in the background, where a signal is how it's stopped,
        and the session would go on spending without this."""
        # `nohup` ignores one of them on purpose.
        before = {each: signal.getsignal(each) for each in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP)
                  if signal.getsignal(each) is not signal.SIG_IGN}
        for each in before:
            signal.signal(each, self._ask)
        try:
            yield
        finally:
            for each, handler in before.items():
                signal.signal(each, handler)

    @contextmanager
    def ending(self, agent: subprocess.Popen[str], id: str) -> Iterator[None]:
        """End `agent` when somebody asks, or now if they already did. It never
        outlives this, since nothing would save what it does or stop it."""
        self._agent, self._id = agent, id
        if self.asked:
            self.end_session()
        try:
            yield
        finally:
            # Still running here means that saving its output failed. A command
            # it started can outlive it either way.
            _kill(agent, id)
            agent.wait()
            _finish_recording(id)
            self._agent = None
            if self._too_long is not None:
                self._too_long.cancel()
                self._too_long = None

    def _ask(self, *_: object) -> None:
        self.asked = True
        self.end_session()

    def end_session(self) -> None:
        """End the session that's running, if there is one. The run goes on."""
        agent = self._agent
        if agent is None:
            return
        with suppress(ProcessLookupError):
            os.killpg(agent.pid, signal.SIGINT)
        # It can still have something to say, such as its cost.
        if self._too_long is None:
            self._too_long = threading.Timer(10, _kill, [agent, self._id])
            self._too_long.daemon = True
            self._too_long.start()


def _kill(agent: subprocess.Popen[str], id: str) -> None:
    """End the session and every process it started. Claude Code gives each
    shell command a group of its own, so those are found by the session's ID,
    which is in the environment they got from it."""
    with suppress(ProcessLookupError):
        os.killpg(agent.pid, signal.SIGKILL)
    # One that's found can have started another since.
    for _ in range(5):
        left = _started_by(id)
        for process in left:
            with suppress(ProcessLookupError, PermissionError):
                os.kill(process, signal.SIGKILL)
        if not left:
            return


def _finish_recording(id: str) -> None:
    """Let the recorder write its last lines. It ends with the last process it
    follows, so one that `_kill` missed would keep it going for good."""
    for _ in range(50):
        if not _started_by(id, recorder=True):
            return
        time.sleep(0.1)
    for process in _started_by(id, recorder=True):
        with suppress(ProcessLookupError, PermissionError):
            os.kill(process, signal.SIGKILL)


def _started_by(id: str, recorder: bool = False) -> list[int]:
    """The session's processes, or only the recorder that follows them."""
    try:
        listed = subprocess.run(["ps", "axeww", "-o", "pid=,stat=,command="], capture_output=True, text=True,
                                errors="replace")
    except FileNotFoundError:
        return []
    rows = [line.split(None, 2) for line in listed.stdout.splitlines() if f"WFCTL_SESSION_ID={id}" in line]
    return [int(row[0]) for row in rows
            if not row[1].startswith("Z") and row[2].startswith(" ".join(RECORDER)) == recorder]


def _attempt(
    one: Prepared, planned: Planned, run: SavedRun, settings: Settings, stop: _Stop,
    costs: list[float | None],
) -> tuple[SavedAttempt, bool]:
    """Run one attempt's sessions and save everything a check reads. Also says
    whether the run has to stop."""
    repository, sessions = one.repository, one.target.variant.sessions
    objective = one.target.variant.objective
    with _setting_up():
        instructions = _instructions(repository)
        if instructions != one.instructions:
            raise AttemptError("an earlier session changed which instructions this attempt says it has")
        attempt = SavedAttempt.create(run.folder_of(planned), {
            **identity(one), "attempt": planned.attempt,
            "planned": sum(other.name == planned.name for other in run.planned),
            "wfctl_commit": run.record["commit"], "instructions": instructions,
            "model": settings.model, "effort": settings.effort,
            "caps": [session.cap for session in sessions],
            "objective": {"place": objective.place, "where": objective.where,
                          "sentence": objective.sentence, "found": one.objective_found},
            "claude_version": agent_version(repository),
        })
        _save_state(attempt, "start", repository, ())
    if one.invalid:
        attempt.save_outcome({
            "finished": False, "stopped": None, "invalid": {"kind": "setup", "detail": one.invalid},
            "model": None, "costs": [], "ended": [], "refused": [], "locked_out": [],
            "changed_installed": [], "warnings": [], "longest_gap": 0.0,
        })
        return attempt, False

    ended = _Ended()
    changed: set[str] = set()
    warnings: list[str] = []
    normal: list[int] = []
    invalid = None
    for number, session in enumerate(sessions, 1):
        try:
            with _setting_up():
                ready = _set_up(one, number, session, session_token())
        except (LoginUnreadable, NoLogin, _NotSetUp) as problem:
            # The earlier sessions were paid for, and their evidence is whole.
            if number == 1:
                raise _NotSetUp from None
            ended = replace(ended, stopped={"kind": "no setup" if isinstance(problem, _NotSetUp) else "no login"})
            break
        ended = _session(attempt, ready, repository, settings, ended, stop, costs)
        now_changed = changed_files(ready.installed, installed_files(repository.root))
        changed.update(now_changed)
        _save_state(attempt, f"after-{number}", repository, now_changed)
        warnings += _extra_skills(attempt, number, repository)
        # With no agent, there's no session to prove anything about.
        no_agent = ended.stopped is not None and ended.stopped["kind"] == "no agent"
        why = None if no_agent else attempt.unproven(number)
        invalid = {"kind": "another wfctl", "detail": why} if why else None
        if ended.stopped is None:
            normal.append(number)
        if ended.stopped or invalid:
            break
    refused_save = repository.root / f"{REFUSED_SAVE}.tar.gz"
    if refused_save.exists():
        shutil.copy(refused_save, attempt.folder)
    refused = _refusals(attempt, _denied(repository))
    attempt.save_outcome({
        "finished": ended.stopped is None and invalid is None, "stopped": ended.stopped, "ended": normal,
        "invalid": invalid, "model": ended.model, "costs": costs,
        "refused": refused, "locked_out": _locked_out(refused), "changed_installed": sorted(changed),
        "warnings": warnings, "longest_gap": round(ended.longest_gap, 3),
    })
    return attempt, ended.stopped is not None and ended.stopped["kind"] in ("interrupted", "no login")


@contextmanager
def _setting_up() -> Iterator[None]:
    """Any failure in here happens before a session starts, so it cost nothing."""
    try:
        yield
    except (LoginUnreadable, NoLogin):
        raise
    except Exception:
        raise _NotSetUp from None


def _instructions_before(repository: Repository) -> str | None:
    # `_attempt` finds the same problem, and says that nothing was set up.
    with suppress(Exception):
        return _instructions(repository)
    return None


def _instructions(repository: Repository) -> str:
    """Which skills the agent reads, as `install-skills` recorded them."""
    manifest = json.loads((repository.repo / ".wf-skills-manifest.json").read_text())
    return f"sha256:{manifest['base']['content_hash']}"


def agent_version(repository: Repository) -> str | None:
    try:
        return repository.run("claude", "--version").stdout.strip()
    except FileNotFoundError:
        return None


def _save_state(
    attempt: SavedAttempt, name: str, repository: Repository, installed: Sequence[str],
) -> None:
    status = repository.ask_wfctl("status", "--json")
    try:
        attempt.save_status(name, json.loads(status.stdout))
    except ValueError:
        attempt.save_status(name, {"failed": status.stdout + status.stderr})
    attempt.save_snapshot(name, repository.root, installed)


def _settings_file(repository: Repository) -> Path:
    return repository.repo / ".claude/settings.json"


def _allow(repository: Repository, tools: Sequence[str]) -> None:
    """Add a session's tools to the rules and hooks `install-skills` wrote.
    They can't go in `settings.local.json`, which these sessions don't read."""
    path = _settings_file(repository)
    settings = json.loads(path.read_text())
    settings["permissions"]["allow"] = list(tools)
    path.write_text(json.dumps(settings, indent=2) + "\n")


# One session


@dataclass(frozen=True)
class _Ended:
    """How the sessions so far ended."""

    stopped: dict[str, str] | None = None
    model: str | None = None
    # The longest the watcher went without a look, in seconds.
    longest_gap: float = 0.0


@dataclass(frozen=True)
class _Ready:
    """A session that can start."""

    number: int
    id: str
    session: Session
    tools: list[str]
    # The installed files as they were before it, with their hashes.
    installed: dict[str, str]
    token: str = field(repr=False)


def _set_up(one: Prepared, number: int, session: Session, token: str) -> _Ready:
    repository, id = one.repository, str(uuid.uuid4())
    if session.before is not None:
        repository.commit(session.before.message, dict(session.before.files))
    tools = one.target.tools(session)
    _allow(repository, tools)
    installed = installed_files(repository.root)
    # An earlier session can't have put anything there.
    repository.home(str(number)).mkdir()
    # It takes the branch over for this session, and it's the first line of the
    # call log, so an empty log can only mean that the logging broke.
    registered = repository.run("wfctl", "start", "--session-id", id, session=id)
    if registered.returncode != 0:
        raise CommandFailed(("wfctl", "start"), registered.stdout + registered.stderr)
    return _Ready(number, id, session, tools, installed, token)


def _session(
    attempt: SavedAttempt, ready: _Ready, repository: Repository, settings: Settings, before: _Ended,
    stop: _Stop, costs: list[float | None],
) -> _Ended:
    """Send a session's messages. Its cost is the last one in `costs`, and stays
    unknown until Claude Code reports it."""
    number, id, session = ready.number, ready.id, ready.session
    assert session.cap is not None  # `check_caps` ran before anything was built.
    cost: float | None = 0.0
    stopped, model = None, before.model
    with _Watcher(attempt, number, repository, stop) as watcher:
        for at, message in enumerate(session.messages):
            if watcher.failed is not None:
                break
            if stop.asked:
                stopped = {"kind": "interrupted"}
                break
            # The caps count each message alone, and the reported cost counts
            # them all, so each message gets only what's left (R4).
            left = round(session.cap - (cost or 0), 4)
            if left <= 0:
                stopped = {"kind": "cap", "detail": f"${session.cap:.2f} with messages left to send"}
                break
            resume = "--session-id" if at == 0 else "--resume"
            record = attempt.expect_starts(
                number, at, repository.programs / "wfctl", repository.tested_wfctl, _code_of(repository.tested_wfctl))
            # An error partway must not leave only the earlier messages' cost.
            earlier = cost
            if at:
                costs[-1] = None
            sent = _message(attempt, ready, repository, costs if at == 0 else None, [
                *RECORDER, "-o", str(record), "claude", "-p", message, resume, id, "--max-budget-usd", str(left),
                "--model", settings.model, "--effort", settings.effort,
                "--output-format", "stream-json", "--verbose", "--include-hook-events",
                # Claude Code ignores the project file's allowed tools in a
                # folder nobody trusted, and a session's folder is always new.
                "--settings", json.dumps({"permissions": {"allow": ready.tools}}),
                "--setting-sources", "project", "--strict-mcp-config", "--no-chrome",
                "--permission-mode", PERMISSION_MODE, "--permission-prompts", "none",
                "--add-dir", str(repository.scratch),
            ], stop)
            compress(record)
            model = sent.model or model
            cost, stopped = sent.cost, sent.stopped
            if stopped is None or stopped["kind"] != "no agent":
                costs[-1] = cost
            elif at:
                costs[-1] = earlier
            if stopped is None and cost is None:
                stopped = {"kind": "error", "detail": "it gave no cost, so the cap can't be kept"}
            if stopped is not None:
                break
    # `calls.jsonl` is written in the work folder, where the wrapper finds it.
    shutil.copy(repository.calls, attempt.calls_path)
    _save_subagents(attempt, number, id, repository)
    return _Ended(stopped, model, max(before.longest_gap, watcher.longest_gap))


@dataclass(frozen=True)
class _Sent:
    stopped: dict[str, str] | None
    cost: float | None = None
    model: str | None = None


def _message(
    attempt: SavedAttempt, ready: _Ready, repository: Repository, costs: list[float | None] | None,
    command: list[str], stop: _Stop,
) -> _Sent:
    """Send one message, and save each line of the stream as it comes. `costs`
    is given for a session's first message, and gets its unknown cost."""
    number, id = ready.number, ready.id
    # Only the agent gets the login, so no other command here can print it.
    environment = {**repository.environment(id, home=str(number)), "CLAUDE_CODE_OAUTH_TOKEN": ready.token}
    # The recorder would only say that it couldn't start it.
    if shutil.which("claude", path=environment["PATH"]) is None:
        return _Sent({"kind": "no agent"})
    if costs is not None:
        costs.append(None)
    with attempt.errors(number).open("a") as errors:
        agent = subprocess.Popen(
            command, cwd=repository.repo, env=environment,
            stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=errors,
            text=True, encoding="utf-8", errors="replace",
            # A group of its own, so `_kill` ends what it started too.
            start_new_session=True,
        )
        assert agent.stdout is not None
        stream = _Stream(attempt, number, errors)
        with stop.ending(agent, id):
            stream.read(agent.stdout)
            agent.wait()
        stream.end()
    cost = _cost(stream.result.get("total_cost_usd")) if stream.result else None
    return _Sent(_why_stopped(agent.returncode, stream.result, stop.asked), cost, stream.model)


def _cost(reported: Any) -> float | None:
    """A cost, or None for anything else. A program in the session can write to
    the stream, so this could be any text."""
    if isinstance(reported, bool) or not isinstance(reported, int | float):
        return None
    try:
        cost = float(reported)
    except OverflowError:
        return None
    return cost if math.isfinite(cost) and cost >= 0 else None


class _Stream:
    """What Claude Code prints for one message, saved line by line."""

    def __init__(self, attempt: SavedAttempt, number: int, errors: TextIO) -> None:
        self._attempt, self._number, self._errors = attempt, number, errors
        self._not_an_event = ""
        self.result: dict[str, Any] | None = None
        self.model: str | None = None

    def read(self, lines: Iterable[str]) -> None:
        for line in lines:
            # Only the last line can be an event that was cut off, so one with
            # more after it was something else.
            self._errors.write(self._not_an_event)
            self._not_an_event = ""
            try:
                event = json.loads(line)
            except ValueError:
                self._not_an_event = line
                continue
            if not isinstance(event, dict):
                self._errors.write(line)
                continue
            self._attempt.add_event(self._number, _now(), line)
            if event.get("type") == "result":
                self.result = event
            elif event.get("subtype") == "init":
                self.model = event.get("model")

    def end(self) -> None:
        # After a result, nothing was cut off, and the next message's events
        # follow in the same transcript.
        if self.result is not None:
            self._errors.write(self._not_an_event)
        elif self._not_an_event:
            self._attempt.add_event(self._number, _now(), self._not_an_event)


def _why_stopped(
    code: int, result: Mapping[str, Any] | None, interrupted: bool,
) -> dict[str, str] | None:
    """Nothing, when the message ended normally. Every other ending has a
    reason, so one nobody has seen before can't read as finished."""
    if interrupted or code in _SIGNALLED:
        return {"kind": "interrupted"}
    if result is None:
        return {"kind": "no result", "detail": f"exit code {code}"}
    if result.get("subtype") == "error_max_budget_usd":
        return {"kind": "cap"}
    if result.get("subtype") != "success":
        return {"kind": "error", "detail": str(result.get("subtype"))}
    if result.get("is_error"):
        return {"kind": "error", "detail": str(result.get("result"))}
    if code != 0:
        return {"kind": "error", "detail": f"exit code {code} after a result"}
    return None


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds")


def _settings_of(repository: Repository, number: int) -> Path:
    """Where Claude Code keeps its own files for a session."""
    return repository.home(str(number)) / ".claude"


def _save_subagents(attempt: SavedAttempt, number: int, id: str, repository: Repository) -> None:
    """Copy what a background subagent did, which may not reach the stream."""
    for folder in _settings_of(repository, number).glob(f"projects/*/{id}/subagents"):
        shutil.copytree(folder, attempt.subagents(number), dirs_exist_ok=True)


class _Watcher:
    """Records what each file in the published folders said, each time one
    changes. The files at the end can't show one that was written and then
    removed. An attempt that lost a change can't show the order either, so a
    failed save ends the session and raises its error once the session is over."""

    # The report promises 0.1 seconds, so this leaves time for the look itself.
    _WAIT = 0.05

    def __init__(self, attempt: SavedAttempt, session: int, repository: Repository, stop: _Stop) -> None:
        self._specs = f"repo/specs/{repository.build('git', 'branch', '--show-current')}"
        self._root = repository.root
        self._attempt = attempt
        self._session = session
        self._stop = stop
        self.failed: Exception | None = None
        # The longest time between two looks, in seconds.
        self.longest_gap = 0.0
        self._looked: float | None = None
        self._last: dict[str, str] = {}
        self._ended = threading.Event()
        self._thread = threading.Thread(target=self._watch, daemon=True)

    def __enter__(self) -> _Watcher:
        self._look()
        self._thread.start()
        return self

    def __exit__(
        self, kind: type[BaseException] | None, error: BaseException | None,
        trace: TracebackType | None,
    ) -> None:
        self._ended.set()
        self._thread.join()
        if self.failed is not None:
            raise self.failed
        self._look()

    def _watch(self) -> None:
        while self.failed is None and not self._ended.wait(self._WAIT):
            try:
                self._look()
            except Exception as error:
                self.failed = error
        # The save can fail just before a message starts its session, so one
        # signal isn't enough.
        while not self._ended.wait(0.1):
            self._stop.end_session()

    def _look(self) -> None:
        now, first = time.monotonic(), self._looked is None
        if self._looked is not None:
            self.longest_gap = max(self.longest_gap, now - self._looked)
        self._looked = now
        texts = dict(self._read())
        found = {name: blob_id(text) for name, text in texts.items()}
        changed: dict[str, str | None] = {name: id for name, id in found.items() if self._last.get(name) != id}
        changed.update(dict.fromkeys(self._last.keys() - found.keys()))
        if not first and not changed:
            return
        for name, id in changed.items():
            if id is not None:
                self._attempt.save_version(texts[name])
        reviewed = re.search(rb"^\| plan\.md \| ([0-9a-f]{40}) \|", texts.get(f"{self._specs}/plan-review.md", b""), re.M)
        self._attempt.add_file_change({
            "at": _now(), **({"session": self._session} if first else {}),
            "plan": found.get(f"{self._specs}/plan.md"), "test_plan": found.get(f"{self._specs}/test-plan.md"),
            "tasks": found.get(f"{self._specs}/tasks.md"), "reviewed": reviewed[1].decode() if reviewed else None,
            "changed": changed,
        })
        self._last = found

    def _read(self) -> Iterator[tuple[str, bytes]]:
        root = self._root.resolve()
        for place in PUBLISHED:
            for folder, _, names in os.walk(self._root / place.watched) if place.watched else ():
                for path in (Path(folder, name) for name in sorted(names)):
                    # A session can remove a file partway through a look, and a
                    # pipe would never finish. A link can point at the
                    # maintainer's own files.
                    with suppress(OSError):
                        if path.is_file() and path.resolve().is_relative_to(root):
                            yield str(path.relative_to(self._root)), path.read_bytes()


# What the transcript shows about the session itself


def _extra_skills(attempt: SavedAttempt, number: int, repository: Repository) -> list[str]:
    """A skill from a plugin, or one an earlier message put in the session's home,
    could change what the agent does. A session lists Claude Code's own commands
    too, and nothing there tells them apart, so this names only a skill whose
    file is in the home, or one with a plugin's name in front. Claude Code uses
    the home's copy when both have a skill of that name."""
    installed, own = _skills_in(repository.repo / ".claude"), _skills_in(_settings_of(repository, number))
    listed = {
        str(name) for row in attempt.events(number) if row["event"].get("subtype") == "init"
        for key in ("skills", "slash_commands") for name in row["event"].get(key) or []
    }
    extra = sorted(name for name in listed - installed if name in own or ":" in name)
    replaced = sorted(listed & installed & own)
    return [
        *([f"session {number} listed skills this repository doesn't have: {', '.join(extra)}"] if extra else []),
        *([f"session {number} may have used another copy of these skills: {', '.join(replaced)}"] if replaced else []),
    ]


def _skills_in(folder: Path) -> set[str]:
    """The names Claude Code gives the skills and commands in a settings
    folder. A command in a folder of its own is listed as `folder:command`."""
    commands = [path.relative_to(folder / "commands").with_suffix("").parts for path in folder.glob("commands/**/*.md")]
    return {path.name.removesuffix(".md") for path in folder.glob("skills/*")} | {":".join(parts) for parts in commands}


def _denied(repository: Repository) -> list[str]:
    """How each command an installed rule refuses begins, such as `cd`."""
    rules = json.loads(_settings_file(repository).read_text())["permissions"].get("deny", [])
    found = (re.fullmatch(r"Bash\((.*?)(?::\*| \*)?\)", rule) for rule in rules)
    return [match[1] for match in found if match]


def _refusals(attempt: SavedAttempt, denied: Sequence[str]) -> list[dict[str, Any]]:
    """Each call Claude Code refused, and whether the session went on after it."""
    refused = []
    for session in attempt.sessions:
        said: dict[str, str] = {}
        for row in attempt.events(session):
            event = row["event"]
            for denial in event.get("permission_denials") or []:
                said.setdefault(denial["tool_use_id"], "")
            if event.get("subtype") == "permission_denied" and event.get("tool_use_id"):
                said[event["tool_use_id"]] = str(event.get("message") or "")
        calls = [call for call in attempt.tool_calls if call.session == session]
        for call in calls:
            if never_ran(call) or call.is_error and _REFUSED.search(call.result or ""):
                said[call.id] = call.result or said.get(call.id, "")
        for at, call in enumerate(calls):
            if call.id in said:
                refused.append({
                    "session": session, "call": call.id, "tool": call.name, "text": _text(call),
                    "reason": said[call.id], "by": _refused_by(call, said[call.id], denied),
                    "later_success": any(
                        later.result is not None and not later.is_error for later in calls[at + 1:]),
                })
    return refused


def _locked_out(refused: Sequence[Mapping[str, Any]]) -> list[int]:
    """The sessions where nothing worked after Claude Code refused a command. An
    installed rule gives the agent an answer, so its refusal doesn't count."""
    return sorted({one["session"] for one in refused if not one["later_success"] and one["by"] not in ("rule", "hook")})


def _text(call: ToolCall) -> str:
    return call.command or f"{call.name}({', '.join(str(value) for value in call.input.values())})"


def _refused_by(call: ToolCall, reason: str, denied: Sequence[str]) -> str:
    if "hook error" in reason:
        return "hook"
    # A command that isn't written out can still show how it starts.
    commands = [" ".join(words) for words in simple_commands(call.command)] or [call.command.lstrip()]
    if any(command == rule or command.startswith(f"{rule} ") for command in commands for rule in denied):
        return "rule"
    return "prompt" if _REFUSED.search(reason) else "unknown"
