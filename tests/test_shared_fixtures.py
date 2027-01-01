"""The shared fixtures in `conftest.py`, for what no other test would notice.

Tests get a copy of a repository built once per process (#942). A copy that led
back to the original would let one test change what a later one starts from, and
the later one would fail or pass for a reason nothing in it explains.
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
from collections.abc import Callable
from pathlib import Path
from types import SimpleNamespace

import pytest

from live_scenarios.fixtures._repository import Repository
from tests import conftest, live_scenarios_support, test_review_gate
from tests.conftest import from_template
from tests.live_scenarios_support import REPO_ROOT, WFCTL, build_small
from tests.state_repo import make_env
from tests.test_review_gate import Repos, git

repos = test_review_gate.repos

_REPOSITORIES: dict[str, Callable[[Path], object]] = {
    "init_git": conftest.init_git,
    "git_repo": conftest.git_repo,
    "agent_dir": lambda path: from_template(conftest.build_host_branch, path),
    "storyctl_dir": lambda path: from_template(conftest.build_ignoring_state, path),
    "repos": lambda path: from_template(test_review_gate._build_repos, path),
}


def _files(root: Path) -> dict[str, bytes]:
    return {str(p.relative_to(root)): p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()}


def _tidying(trace: str) -> list[str]:
    """The maintenance commands in what `GIT_TRACE` wrote."""
    return re.findall(r"git (?:maintenance|gc)\b.*", trace)


@pytest.mark.parametrize("name", _REPOSITORIES)
def test_a_change_to_one_copy_never_reaches_the_next(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, name: str,
) -> None:
    """Every file is compared, so a commit, a config line, and a stray file all
    count. No process may start for the second copy, since starting `git` for
    every test is the cost the copy is there to remove."""
    make = _REPOSITORIES[name]
    first, second = tmp_path / "first", tmp_path / "second"
    make(first)
    built = _files(first)
    for path in first.rglob("*"):
        if path.is_file():
            path.chmod(0o644)
            path.write_text("changed\n")

    def refuse(*args: object, **kwargs: object) -> None:
        pytest.fail(f"copying {name} started {args}")

    monkeypatch.setattr(subprocess, "Popen", refuse)
    make(second)

    assert _files(second) == built


@pytest.mark.parametrize(("name", "build"), [
    ("agent_dir", conftest.build_host_branch),
    ("storyctl_dir", conftest.build_ignoring_state),
    ("repos", test_review_gate._build_repos),
])
def test_a_fixture_copies_its_repository_instead_of_building_one(
    request: pytest.FixtureRequest, tmp_path_factory: pytest.TempPathFactory,
    monkeypatch: pytest.MonkeyPatch, name: str, build: Callable[[Path], object],
) -> None:
    """The test above calls the builders itself, so it would still pass if one of
    these fixtures went back to building a repository for every test."""
    from_template(build, tmp_path_factory.mktemp("built-once"))
    run = subprocess.Popen

    def refuse_a_build(args: list[str], *rest: object, **kwargs: object) -> object:
        if {"init", "commit", "clone"} & set(args):
            pytest.fail(f"{name} started {args}")
        return run(args, *rest, **kwargs)  # type: ignore[call-overload]

    monkeypatch.setattr(subprocess, "Popen", refuse_a_build)
    request.getfixturevalue(name)


@pytest.mark.parametrize("name", _REPOSITORIES)
def test_git_never_tidies_a_repository_a_test_copies(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, name: str,
) -> None:
    """Since Git 2.47, `git commit` returns while maintenance is still running,
    so the copy listed `maintenance.lock` and then couldn't read it (#1413).

    Checks that maintenance never starts, since a test that waited for the lock
    would pass whenever Git finished first. A push starts `git gc` in the bare
    `origin` on an older Git, so both commands count."""
    templates, trace = tmp_path / "templates", tmp_path / "trace"
    templates.mkdir()
    monkeypatch.setattr(conftest, "_TEMPLATES", SimpleNamespace(name=str(templates)))
    monkeypatch.setenv("GIT_TRACE", str(trace))

    _REPOSITORIES[name](tmp_path / "copy")

    ran = trace.read_text()
    assert "git init" in ran, "the trace doesn't cover the build, so it can't show what the build started"
    assert _tidying(ran) == []


def test_git_never_tidies_the_state_repository_a_push_reaches(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """`test_store_terminal.py` copies the bare repository right after a push to
    it, and doesn't use `from_template`, so the test above says nothing about it."""
    env, trace = make_env(tmp_path, monkeypatch), tmp_path / "trace"
    env.committed("later.md")
    monkeypatch.setenv("GIT_TRACE", str(trace))

    env.push()

    ran = trace.read_text()
    assert "receive-pack" in ran, "the trace doesn't reach the bare repository, so it can't show what ran there"
    assert _tidying(ran) == []


def test_the_review_repositories_lead_only_to_their_own_copy(repos: Repos) -> None:
    """A worktree's link to its repository is a full path, so a plain copy
    commits into the template that every later test is copied from."""
    here = str(repos.tmp.resolve()) + os.sep
    listed = git(repos.main, "worktree", "list", "--porcelain")
    folders = [line.removeprefix("worktree ") for line in listed.splitlines()
               if line.startswith("worktree ")]
    assert folders == [f"{here}widgets", f"{here}604-x", f"{here}630-x"]
    assert git(repos.main, "remote", "get-url", "origin") == f"{here}origin.git"
    for worktree in (repos.feature, repos.other):
        assert git(worktree, "rev-parse", "--absolute-git-dir").startswith(f"{here}widgets/.git/")


def test_a_bundle_folder_is_counted_without_listing_the_temp_folder(
    bundle: Path, tmp_path_factory: pytest.TempPathFactory, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """`mktemp` gave the same names by listing the temp folder, which holds a few
    folders for every test already run."""
    base = tmp_path_factory.getbasetemp()
    assert bundle.parent == base and re.fullmatch(r"bundle\d+", bundle.name)

    def refuse(*args: object) -> None:
        pytest.fail(f"listed {args}")

    monkeypatch.setattr(os, "scandir", refuse)
    monkeypatch.setattr(os, "listdir", refuse)
    following = conftest.new_bundle_folder(base)

    assert following == base / f"bundle{int(bundle.name.removeprefix('bundle')) + 1}"


# Two tests that need the small repository, in a process where nothing has built
# it yet. The first one redirects `tempfile`, and pytest then deletes its folder.
_TWO_TESTS = """
import os, shutil, sys, tempfile
from pathlib import Path
from unittest import mock

from live_scenarios.fixtures._repository import Repository
from tests import live_scenarios_support as support

first, second = Path(sys.argv[1]), Path(sys.argv[2])
with mock.patch.object(support, "_build", wraps=support._build) as build:
    with mock.patch.object(tempfile, "tempdir", str(first)):
        support.build_small(Repository(first / "attempt", support.WFCTL))
    shutil.rmtree(first)
    support.build_small(Repository(second / "attempt", support.WFCTL))
print(f"builds: {build.call_count}, shared folders: {len(os.listdir(os.environ['TMPDIR']))}")
"""


def test_the_small_repository_outlives_the_test_that_first_needed_it(tmp_path: Path) -> None:
    """It was built inside that test's own temporary folder, so pytest deleted it
    and up to 222 later tests failed with `FileNotFoundError` (#1507).

    Needs a process of its own, since an earlier test in this one may have built
    the repository already, and then nothing fails. The process also shows that
    the folder is gone once it ends."""
    first, second, shared = (tmp_path / name for name in ("first", "second", "shared"))
    for folder in (first, second, shared):
        folder.mkdir()

    ran = subprocess.run(
        [sys.executable, "-c", _TWO_TESTS, str(first), str(second)],
        cwd=REPO_ROOT, env={**os.environ, "TMPDIR": str(shared)}, capture_output=True, text=True,
    )

    assert ran.returncode == 0, ran.stderr
    assert ran.stdout == "builds: 1, shared folders: 1\n"
    assert (second / "attempt/repo/README.md").read_text() == "# ledger\n"
    assert os.listdir(shared) == []


def test_a_small_repository_that_fails_to_build_is_never_copied(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The next test would otherwise copy half a repository, or fail on the files
    left in its way, and neither one says why the build failed (#1507)."""
    def breaks(repository: Repository) -> None:
        repository.root.mkdir()
        (repository.root / "half").touch()
        raise RuntimeError("install-skills failed")

    monkeypatch.setattr(conftest, "_TEMPLATES", SimpleNamespace(name=str(tmp_path)))
    monkeypatch.setattr(live_scenarios_support, "_build", breaks)
    for name in ("first", "second"):
        with pytest.raises(RuntimeError, match="install-skills failed"):
            build_small(Repository(tmp_path / name, WFCTL))
    assert os.listdir(tmp_path) == []


def test_the_small_repository_is_never_copied_into_a_folder_in_use(tmp_path: Path) -> None:
    """`from_template` looks for `.git` in the folder it's given, and this
    repository keeps its own one level down, in `repo/`."""
    with pytest.raises(AssertionError, match="already exists"):
        build_small(Repository(tmp_path, WFCTL))
    assert os.listdir(tmp_path) == []
