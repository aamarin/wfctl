"""Whether the installed wfctl is current enough to run a cleanup's removals.

`workmux remove` runs the removal hook from the installed wfctl, so an older
install removes worktrees with an older hook, whatever the branch under test
ships. On 2026-12-17 a directory install of an older `main` carried the same
version number as the current one, so in wfctl's own repository this module
compares the installed files with the trunk's instead of versions. In any
other repository the trunk isn't wfctl's source, and the latest release is
the only thing to compare with (plan.md PR-005).

Every answer that isn't "current" carries a line and a remedy, and the
command prints both and runs neither. A check that couldn't look is never
read as current.
"""
from __future__ import annotations

import os
import shlex
import shutil
import subprocess
import sys
import tomllib
from collections.abc import Callable
from dataclasses import dataclass
from importlib.metadata import PackageNotFoundError
from importlib.metadata import version as _installed_version
from pathlib import Path

from ._provenance import Kind, Origin, read


@dataclass(frozen=True)
class Currency:
    """`current`, or the line saying why not and the command that fixes it."""

    current: bool
    line: str = ""
    remedy: str = ""


def _git(repo_root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", "-C", str(repo_root), *args], capture_output=True, text=True)


def _is_wfctls_repository(repo_root: Path) -> bool:
    try:
        data = tomllib.loads((repo_root / "pyproject.toml").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    project = data.get("project")
    return isinstance(project, dict) and project.get("name") == "wfctl"


def _main_checkout(repo_root: Path) -> Path:
    listed = _git(repo_root, "worktree", "list", "--porcelain").stdout.splitlines()
    first = next((line for line in listed if line.startswith("worktree ")), None)
    return Path(first.removeprefix("worktree ")) if first else repo_root


def _python_files(package: Path) -> dict[str, str]:
    """Each `.py` file under the installed package and its blob id.

    Only `.py` files on both sides, since an install also carries bytecode and
    package data that the trunk's tree lists differently or not at all, and the
    hook is Python code (plan-review PR-006).
    """
    paths = sorted(p for p in package.rglob("*.py") if "__pycache__" not in p.parts)
    if not paths:
        return {}
    ids = subprocess.run(
        ["git", "hash-object", "--", *map(str, paths)], capture_output=True, text=True,
        check=True,
    ).stdout.split()
    return {p.relative_to(package).as_posix(): blob for p, blob in zip(paths, ids)}


def _trunk_files(repo_root: Path, trunk: str) -> dict[str, str] | None:
    done = _git(repo_root, "ls-tree", "-r", f"refs/remotes/origin/{trunk}", "--", "wfctl/")
    if done.returncode != 0:
        return None
    found = {}
    for row in done.stdout.splitlines():
        meta, _, path = row.partition("\t")
        if path.endswith(".py"):
            found[path.removeprefix("wfctl/")] = meta.split()[2]
    return found


def _directory(repo_root: Path, trunk: str, package: Path) -> Currency:
    main = _main_checkout(repo_root)
    quoted = shlex.quote(str(main))
    remedy = f"git -C {quoted} pull --ff-only && uv tool install --force {quoted}"
    trunk_side = _trunk_files(repo_root, trunk)
    try:
        installed = _python_files(package)
    except (OSError, subprocess.CalledProcessError):
        installed = {}
    if trunk_side is None or not installed:
        return Currency(False, f"couldn't tell whether the installed wfctl matches origin/{trunk}",
                        remedy)
    differ = sorted(set(trunk_side) ^ set(installed)
                    | {p for p in set(trunk_side) & set(installed) if trunk_side[p] != installed[p]})
    if not differ:
        return Currency(True)
    count = f"{len(differ)} {'file differs' if len(differ) == 1 else 'files differ'}"
    return Currency(False, f"the installed wfctl's files don't match origin/{trunk} ({count})",
                    remedy)


def _vcs(repo_root: Path, trunk: str, origin: Origin) -> Currency:
    tip = _git(repo_root, "rev-parse", "--verify", "-q", f"refs/remotes/origin/{trunk}").stdout.strip()
    remedy = f"uv tool install --force {shlex.quote(origin.requirement)}"
    if not tip:
        return Currency(False, f"couldn't tell where origin/{trunk} is", remedy)
    if origin.commit == tip:
        return Currency(True)
    return Currency(False, f"the installed wfctl is {origin.commit[:7]}, and origin/{trunk}"
                           f" is at {tip[:7]}", remedy)


def _semver(text: str) -> tuple[int, ...] | None:
    try:
        return tuple(int(x) for x in text.lstrip("v").split("."))
    except ValueError:
        return None


def _release(version: str | None, latest: str | None, requirement: str) -> Currency:
    remedy = f"uv tool install --upgrade {shlex.quote(requirement)}"
    if latest is None:
        return Currency(False, "couldn't check the latest release of wfctl (offline?)",
                        "run `wfctl doctor` once the network is back")
    have, want = _semver(version or ""), _semver(latest)
    if have is None or want is None:
        return Currency(False, f"couldn't compare wfctl {version} with the latest release"
                               f" {latest}", remedy)
    if have >= want:
        return Currency(True)
    return Currency(False, f"the installed wfctl is {version}, and the latest release is"
                           f" {latest.lstrip('v')}", remedy)


def hook_runs_this_wfctl(*, found: str | None = None,
                        running: list[Path] | None = None) -> Currency:
    """Whether the `wfctl` the removal hook will run is the running one.

    The hook calls bare `wfctl`, so when another install comes first on PATH,
    checking the running one says nothing about what the removal runs. `found`
    and `running` default to this process's, and a test passes its own.
    """
    found = found or (shutil.which("wfctl") if running is None else None)
    if running is None:
        running = [Path(sys.argv[0]), Path(sys.executable).parent / "wfctl"]
    mine = {os.path.realpath(path) for path in running}
    if found and os.path.realpath(found) in mine:
        return Currency(True)
    return Currency(
        False,
        f"the removal hook would run {found or 'no wfctl on PATH'}, not the wfctl you ran",
        "run the cleanup with the `wfctl` on PATH, or put this one first on PATH",
    )


def installed_is_current(
    repo_root: Path, trunk: str, *, latest_release: Callable[[], str | None], requirement: str,
    origin: Origin | None = None, package: Path | None = None, version: str | None = None,
) -> Currency:
    """Whether the installed wfctl runs the code the trunk ships.

    `latest_release` returns the newest release tag, or None when it couldn't
    look. `requirement` is what the upgrade line installs when the install
    recorded no repository. `origin`, `package` and `version` default to the
    running wfctl's, and a test passes its own.
    """
    origin = origin or read()
    if version is None:
        try:
            version = _installed_version("wfctl")
        except PackageNotFoundError:
            version = None
    if _is_wfctls_repository(repo_root):
        if origin.kind is Kind.DIRECTORY:
            if package is None:
                import wfctl

                package = Path(wfctl.__file__).parent
            return _directory(repo_root, trunk, package)
        if origin.kind is Kind.VCS:
            return _vcs(repo_root, trunk, origin)
        if origin.kind is Kind.UNREADABLE:
            return Currency(False, "couldn't tell where the installed wfctl came from",
                            "run `wfctl doctor` to see the install")
    requested = origin.requirement if origin.kind is Kind.VCS else requirement
    return _release(version, latest_release(), requested)
