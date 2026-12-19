"""Tests for the installed-wfctl check `wfctl cleanup --remove` runs first.

The hook `workmux remove` runs is the installed wfctl, not the one under
test, so a stale install removes worktrees with an older hook. On 2026-12-17 a
directory install of an older `main` carried the same version number as the
current one, which is why, in wfctl's own repository, the check compares files
rather than versions (plan.md PR-005).
"""
from __future__ import annotations

import subprocess
from pathlib import Path

import pytest

from wfctl.install import Kind
from wfctl.install._currency import installed_is_current
from wfctl.install._provenance import Origin

REQUIREMENT = "git+https://example.invalid/wfctl.git"


def git(cwd: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(cwd), *args], check=True, capture_output=True, text=True,
    ).stdout.strip()


def repo(tmp_path: Path, name: str = "wfctl") -> Path:
    """A checkout whose `origin/main` holds `wfctl/__init__.py` and `wfctl/a.py`,
    with `pyproject.toml` naming the project `name`."""
    origin = tmp_path / "origin.git"
    git(tmp_path, "init", "-q", "--bare", "-b", "main", str(origin))
    root = tmp_path / "main"
    git(tmp_path, "init", "-q", "-b", "main", str(root))
    for key, val in (("user.email", "test@test.com"), ("user.name", "Test")):
        git(root, "config", key, val)
    (root / "pyproject.toml").write_text(f'[project]\nname = "{name}"\n')
    (root / "wfctl").mkdir()
    (root / "wfctl" / "__init__.py").write_text("")
    (root / "wfctl" / "a.py").write_text("A = 1\n")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "init")
    git(root, "remote", "add", "origin", str(origin))
    git(root, "push", "-q", "-u", "origin", "main")
    return root


def installed(tmp_path: Path, **files: str) -> Path:
    """An installed package folder holding `files`, with the bytecode and
    package data an install carries beside them, which the check ignores."""
    package = tmp_path / "site" / "wfctl"
    (package / "__pycache__").mkdir(parents=True)
    (package / "__pycache__" / "a.cpython-313.pyc").write_bytes(b"\0")
    (package / "agents").mkdir()
    (package / "agents" / "SKILL.md").write_text("not compared\n")
    for name, text in files.items():
        (package / name).write_text(text)
    return package


def directory(path: Path) -> Origin:
    return Origin(Kind.DIRECTORY, path.as_uri())


def check(root: Path, origin: Origin, *, package: Path | None = None, version: str = "0.33.0",
          latest: str | None = "0.33.0") -> object:
    return installed_is_current(
        root, "main", latest_release=lambda: latest, requirement=REQUIREMENT,
        origin=origin, package=package, version=version,
    )


def test_a_directory_install_matching_the_trunk_is_current(tmp_path: Path) -> None:
    """C9. The ordinary case after `uv tool install --force` from an up-to-date
    main checkout, which must let the cleanup go on."""
    root = repo(tmp_path)
    package = installed(tmp_path, **{"__init__.py": "", "a.py": "A = 1\n"})

    answer = check(root, directory(root), package=package)

    assert answer.current, answer.line


@pytest.mark.parametrize("files", [
    {"__init__.py": "", "a.py": "A = 0\n"},
    {"__init__.py": ""},
    {"__init__.py": "", "a.py": "A = 1\n", "b.py": "B = 1\n"},
], ids=["edited", "missing", "extra"])
def test_a_directory_install_that_differs_from_the_trunk_stops_with_the_reinstall(
    tmp_path: Path, files: dict[str, str],
) -> None:
    """C9. The 2026-12-17 failure: an older build with the same version number.
    A file on one side only is a difference too, since an install from before
    a module was added or removed runs different code."""
    root = repo(tmp_path)
    package = installed(tmp_path, **files)

    answer = check(root, directory(root), package=package)

    assert not answer.current
    assert "don't match origin/main" in answer.line
    assert f"uv tool install --force {root}" in answer.remedy


def test_a_directory_install_from_another_path_is_compared_the_same_way(tmp_path: Path) -> None:
    """C9. A build installed from a feature worktree is current only if its
    files are the trunk's, whichever folder it came from (plan.md PR-005)."""
    root = repo(tmp_path)
    elsewhere = directory(tmp_path / "wt" / "1-feature")
    matching = installed(tmp_path, **{"__init__.py": "", "a.py": "A = 1\n"})

    assert check(root, elsewhere, package=matching).current
    (matching / "a.py").write_text("A = 2\n")
    assert not check(root, elsewhere, package=matching).current


def test_a_git_install_is_current_only_at_the_trunk_tip(tmp_path: Path) -> None:
    """C9. A git install records its commit, and only the trunk's tip runs the
    hook this branch ships."""
    root = repo(tmp_path)
    tip = git(root, "rev-parse", "origin/main")
    behind = Origin(Kind.VCS, "https://example.invalid/wfctl.git", "0" * 40, vcs="git")
    at_tip = Origin(Kind.VCS, "https://example.invalid/wfctl.git", tip, vcs="git")

    stale = check(root, behind)

    assert check(root, at_tip).current
    assert not stale.current
    assert "origin/main" in stale.line
    assert stale.remedy == f"uv tool install --force {REQUIREMENT}"


def test_an_unreadable_origin_stops_because_nothing_could_be_compared(tmp_path: Path) -> None:
    """C9. A check that couldn't look must not read as one that passed."""
    root = repo(tmp_path)

    answer = check(root, Origin(Kind.UNREADABLE))

    assert not answer.current
    assert "couldn't tell" in answer.line
    assert answer.remedy


@pytest.mark.parametrize("kind", [Kind.INDEX, Kind.DIRECTORY])
def test_outside_wfctls_repository_only_the_latest_release_is_current(
    tmp_path: Path, kind: Kind,
) -> None:
    """C9. Another repository's trunk isn't wfctl's source, so there the check
    compares the installed version with the latest release, whatever the
    install kind. The walkthroughs take this path."""
    root = repo(tmp_path, name="someone-else")
    origin = Origin(kind, (tmp_path / "anywhere").as_uri() if kind is Kind.DIRECTORY else "")

    old = check(root, origin, version="0.32.0", latest="0.33.0")

    assert check(root, origin, version="0.33.0", latest="0.33.0").current
    assert not old.current
    assert "0.32.0" in old.line and "0.33.0" in old.line
    assert "uv tool install --upgrade" in old.remedy


def test_a_release_check_that_cannot_reach_the_network_stops(tmp_path: Path) -> None:
    """C9. Offline, the latest release is unknown, and going on would let a
    stale install run the removal."""
    root = repo(tmp_path, name="someone-else")

    answer = check(root, Origin(Kind.INDEX), latest=None)

    assert not answer.current
    assert "couldn't check the latest release" in answer.line


def test_a_trunk_tree_that_cannot_be_read_stops_the_directory_check(tmp_path: Path) -> None:
    """C37 (O9). With no `origin/<trunk>` tree to compare with, an empty
    comparison would find no file that differs and read as current."""
    root = repo(tmp_path)
    package = installed(tmp_path, **{"__init__.py": "", "a.py": "A = 1\n"})

    answer = installed_is_current(
        root, "gone", latest_release=lambda: "0.33.0", requirement=REQUIREMENT,
        origin=directory(root), package=package, version="0.33.0",
    )

    assert not answer.current
    assert "couldn't tell whether the installed wfctl matches origin/gone" in answer.line
    assert "uv tool install --force" in answer.remedy


def test_a_git_install_with_no_trunk_tip_to_compare_stops(tmp_path: Path) -> None:
    """C37 (O9). A git install is current only at the trunk's tip, so a trunk
    that can't be found leaves nothing to call current."""
    root = repo(tmp_path)
    origin = Origin(Kind.VCS, "https://example.invalid/wfctl.git", "0" * 40, vcs="git")

    answer = installed_is_current(
        root, "gone", latest_release=lambda: "0.33.0", requirement=REQUIREMENT,
        origin=origin, version="0.33.0",
    )

    assert not answer.current
    assert "couldn't tell where origin/gone is" in answer.line
    assert answer.remedy == f"uv tool install --force {origin.requirement}"


def test_a_version_that_cannot_be_compared_stops_the_release_check(tmp_path: Path) -> None:
    """C37 (O9). A local build's version, such as `0.33.0.dev1+g1234`, has no
    order against a release tag, and the check must not guess one."""
    root = repo(tmp_path, name="someone-else")

    answer = check(root, Origin(Kind.INDEX), version="0.33.0.dev1+g1234", latest="0.33.0")

    assert not answer.current
    assert "couldn't compare wfctl 0.33.0.dev1+g1234 with the latest release 0.33.0" in answer.line


@pytest.mark.parametrize("on_path, ok", [("same", True), ("other", False), ("missing", False)])
def test_the_wfctl_on_path_must_be_the_one_that_was_checked(
    tmp_path: Path, on_path: str, ok: bool,
) -> None:
    """The removal hook runs bare `wfctl`, so checking the running one says
    nothing when another install comes first on PATH."""
    from wfctl.install import hook_runs_this_wfctl

    mine = tmp_path / "mine"
    other = tmp_path / "other"
    mine.write_text("")
    other.write_text("")
    found = {"same": str(mine), "other": str(other), "missing": None}[on_path]

    answer = hook_runs_this_wfctl(found=found, running=[mine])

    assert answer.current is ok
