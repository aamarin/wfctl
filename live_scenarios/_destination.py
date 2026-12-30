"""Where a run's results can be pushed, and whether that place is private.

Another session's sync pushes the state folder with nobody looking first.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

_WEB = re.compile(r"(?:https|ssh)://(?:[^/]*@)?([^/@:]+)(?::\d+)?/(.+)")
# `git@github.com:owner/repo`, where the host can also be a name from the SSH
# configuration.
_SSH = re.compile(r"(?:[^/:]*@)?([^/@:]+):(?!//)(.+)")
_REPOSITORY = re.compile(r"\w[\w.-]*/[\w.-]+")


class _NoAnswer(Exception):
    """Git failed, so nobody knows where a push would go."""


@dataclass(frozen=True)
class Destination:
    # What the plan says.
    line: str
    # Why nothing can be stored there, or None when it can.
    problem: str | None = None


def check(state: Path) -> Destination:
    """Ask Git for every address a push from `state` could go to, and GitHub
    whether each one is private. Any other answer counts as public."""
    try:
        places = sorted({_place(address) for address in _addresses(state)})
    except _NoAnswer:
        problem = "Results can't be stored: Git can't say where the state folder can be pushed"
        return Destination(problem, problem)
    if not places:
        return Destination("Results stay on this machine, since the state folder has nowhere to push")
    for host, path in places:
        why = _why_not(host, path)
        if why is not None:
            problem = f"Results can't be stored: {'/'.join(filter(None, (host, path)))} {why}"
            return Destination(problem, problem)
    return Destination(f"Results go to: {', '.join(path for _, path in places)}, which GitHub reports as private")


def _addresses(state: Path) -> Iterator[str]:
    """Each address after Git's own rewrite rules."""
    names = _git(state, "remote")
    for name in names:
        yield from _git(state, "remote", "get-url", "--push", "--all", name)
    # These can hold an address that no remote has.
    set_directly = r"^(remote\.pushdefault|branch\..*\.(pushremote|remote))$"
    for row in _git(state, "config", "--get-regexp", set_directly):
        address = row.partition(" ")[2]
        if address and address != "." and address not in names:
            yield from _rewritten(state, address)


def _rewritten(state: Path, address: str) -> list[str]:
    """Where Git pushes for an address that no remote has. No command says, since
    `ls-remote --get-url` leaves out the rules that are only for a push."""
    rules = [row.partition(".pushinsteadof ") for row in _git(state, "config", "--get-regexp", r"^url\..*\.pushinsteadof$")]
    matching = [(start, base.removeprefix("url.")) for base, _, start in rules if address.startswith(start)]
    if not matching:
        return _git(state, "ls-remote", "--get-url", address)
    start, base = max(matching, key=lambda rule: len(rule[0]))
    return [base + address.removeprefix(start)]


def _git(state: Path, *args: str) -> list[str]:
    folder = next(folder for folder in (state, *state.parents) if folder.is_dir())
    # These would name another repository than the one the folder is in.
    env = {name: value for name, value in os.environ.items() if name not in ("GIT_DIR", "GIT_WORK_TREE")}
    try:
        ran = subprocess.run(["git", "-C", str(folder), *args], env={**env, "LC_ALL": "C"}, capture_output=True, text=True)
    except OSError:
        raise _NoAnswer from None
    # `git config` exits 1 when nothing matches. A folder in no repository has
    # nowhere to push. After any other error, there could be an address.
    nothing = args[0] == "config" and ran.returncode == 1 or "fatal: not a git repository" in ran.stderr
    if ran.returncode != 0 and not nothing:
        raise _NoAnswer
    return ran.stdout.splitlines()


def _place(address: str) -> tuple[str, str]:
    """An address's host and path, without any login in it."""
    found = _WEB.fullmatch(address) or _SSH.fullmatch(address)
    host, path = (found[1].lower(), found[2]) if found else ("", address.rpartition("@")[2])
    return host, re.split(r"[?#]", path)[0].strip("/").removesuffix(".git")


def _why_not(host: str, path: str) -> str | None:
    if host != "github.com":
        return "isn't on GitHub"
    # `GH_HOST`, or a login for only one other server, would ask that server
    # about a repository of the same name.
    env = {name: value for name, value in os.environ.items() if name != "GH_HOST"}
    try:
        if not _REPOSITORY.fullmatch(path):
            return "can't be checked"
        ran = subprocess.run(["gh", "repo", "view", f"{host}/{path}", "--json", "visibility"], env=env, capture_output=True,
                             text=True, timeout=30)
        visibility = str(json.loads(ran.stdout)["visibility"]).lower() if ran.returncode == 0 else ""
    except (OSError, subprocess.TimeoutExpired, ValueError, KeyError, TypeError):
        visibility = ""
    if visibility == "private":
        return None
    return f"is {visibility}" if visibility in ("public", "internal") else "can't be checked"
