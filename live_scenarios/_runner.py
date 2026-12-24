"""Prepares the starting repositories, and runs the sessions.

This is the only module that starts `claude`.
"""
from __future__ import annotations

import shutil
import subprocess
import tarfile
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from live_scenarios._model import Scenario, Variant
from live_scenarios.fixtures._repository import CommandFailed, Repository, prompt_hashes

CHECKOUT = Path(__file__).resolve().parent.parent

PERMISSION_MODE = "acceptEdits"


class RunStopped(Exception):
    """The run can't start, so no session did."""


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


@dataclass(frozen=True)
class Tested:
    """The wfctl commit under test, installed in an environment of its own."""

    commit: str
    environment: Path
    wfctl: Path


@dataclass(frozen=True)
class Prepared:
    """A variant with its starting repository built and checked."""

    target: Target
    repository: Repository
    start: str


def refuse_start(selected: Sequence[Target], repeat: int) -> None:
    """Only scenario 5 has its checks so far, so a paid run of any other one
    would show nothing."""
    if repeat != 1 or [target.scenario.number for target in selected] != [5]:
        raise RunStopped("--start can only run one attempt at scenario 5 so far")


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
    caller's `PATH` both stay as they are."""
    to.mkdir(parents=True)
    archive, source, environment = to / "source.tar", to / "source", to / "environment"
    python = environment / "bin/python"
    _required(["git", "archive", "--output", str(archive), commit], cwd=CHECKOUT)
    with tarfile.open(archive) as packed:
        packed.extractall(source, filter="data")
    _required(["uv", "venv", "--quiet", str(environment)], cwd=to)
    _required(["uv", "pip", "install", "--quiet", "--python", str(python), str(source)], cwd=to)
    return Tested(commit, environment, environment / "bin/wfctl")


def _required(command: list[str], cwd: Path) -> None:
    try:
        ran = subprocess.run(command, cwd=cwd, capture_output=True, text=True)
    except FileNotFoundError as error:
        raise RunStopped(f"{command[0]} isn't installed") from error
    if ran.returncode != 0:
        raise RunStopped(f"`{' '.join(command)}` failed: {ran.stderr.strip()}")


def prepare(selected: Sequence[Target], tested: Tested, work: Path) -> list[Prepared]:
    """Build every starting repository and check it. One that's wrong stops the
    run, since a session from the wrong state costs money and shows nothing."""
    ready, wrong = [], []
    for target in selected:
        repository = Repository(work / target.folder, tested.wfctl)
        try:
            target.variant.build(repository)
        except CommandFailed as error:
            raise RunStopped(f"{target.name} can't be built: {error}") from error
        wrong += _wrong(target, repository, tested)
        ready.append(Prepared(target, repository, repository.starting_hash(target.variant.sessions)))
    if wrong:
        raise RunStopped("\n".join(wrong))
    return ready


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
