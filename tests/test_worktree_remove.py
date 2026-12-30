"""Tests for `wfctl hook worktree-remove`, the command workmux runs before it deletes a worktree.

Every test builds a real repository and worktree, since what the hook decides
comes from what git reports.
"""
from __future__ import annotations

import os
import shlex
import types
from pathlib import Path

import pytest
from typer.testing import CliRunner

from tests.test_archive_unsaved import Repo, make_repo
from tests.test_measure_sync import sent_to, set_private_repo, with_remote
from tests.test_spec_copy import make_bare_worktree
from tests.test_spec_store import (
    BRANCH, _commit_after_the_check, _git, _held, _remote_files, _replace, _store_setup, _write,
)
from tests.test_spec_store import _store as store_once
from wfctl.cli import app
from wfctl.core import private_dir, resolve_agent_dir

runner = CliRunner()


@pytest.fixture
def state_dir(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """The branch's state dir, outside the worktree being removed."""
    # `make_repo` builds the repository after this, so the path is spelled out.
    d = tmp_path / "state" / "main" / "40-feature"
    d.mkdir(parents=True)
    monkeypatch.setenv("WFCTL_STATE_DIR", str(tmp_path / "state"))
    monkeypatch.setenv("NO_COLOR", "1")
    monkeypatch.delenv("WFCTL_SPEC_DIR", raising=False)
    monkeypatch.delenv("WM_WORKTREE_PATH", raising=False)
    monkeypatch.delenv("WM_HANDLE", raising=False)
    return d


def _spec(worktree: Path, **files: str) -> Path:
    spec_dir = worktree / "specs" / "40-feature"
    spec_dir.mkdir(parents=True)
    for name, text in files.items():
        (spec_dir / name).write_text(text)
    return spec_dir


def _remove(repo: Repo, *extra: str, name: str = "worktree-remove") -> tuple[int, str]:
    args = ["hook", name] if name == "worktree-remove" else [name]
    result = runner.invoke(app, [*args, str(repo.worktree), repo.branch, *extra])
    return result.exit_code, result.output


def test_a_clean_worktree_copies_its_spec_files_and_saves_untracked_files(
    tmp_path: Path, state_dir: Path
) -> None:
    """The ordinary removal: both copies are made and the hook lets workmux go on (FR-001)."""
    repo = make_repo(tmp_path)
    _spec(repo.worktree, **{"spec.md": "s\n"})
    (repo.worktree / "notes.md").write_text("notes\n")

    code, out = _remove(repo)

    assert code == 0, out
    assert (repo.main / "specs" / "40-feature" / "spec.md").read_text() == "s\n"
    assert (state_dir / "unsaved" / "notes.md").read_text() == "notes\n"
    assert "✓ copied 1 spec file" in out
    assert "✓ saved" in out


def test_differing_spec_files_and_an_uncommitted_edit_are_both_listed(
    tmp_path: Path, state_dir: Path
) -> None:
    """A person who fixes the first finding and reruns to meet the second has been refused twice."""
    repo = make_repo(tmp_path)
    _spec(repo.worktree, **{"spec.md": "mine\n", "plan.md": "p\n"})
    dest = repo.main / "specs" / "40-feature"
    dest.mkdir(parents=True)
    (dest / "spec.md").write_text("theirs\n")
    (repo.worktree / "README.md").write_text("edited\n")
    (repo.worktree / "notes.md").write_text("notes\n")

    code, out = _remove(repo)

    assert code == 1
    assert "uncommitted edits:" in out and "README.md" in out
    assert "holds different spec files:" in out
    assert "wfctl store specs --overwrite" in out
    assert "git worktree remove --force" in out
    assert not (dest / "plan.md").exists(), "a stopped removal must copy nothing (FR-002)"
    assert not (state_dir / "unsaved").exists()


def test_the_stop_block_names_differing_files_whatever_store_specs_prints(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The hook once built this block by trimming the lines `store specs` prints.

    Rewording those lines then changed what the hook printed when it stopped a
    removal, and no test of the hook noticed (#610). The block is now built from
    the result's fields, so reworded lines must leave it as it was.
    """
    from wfctl.session import _spec_copy

    real = _spec_copy.copy_out

    def reworded(*args: object, **kwargs: object) -> _spec_copy.CopyResult:
        result = real(*args, **kwargs)  # type: ignore[arg-type]
        result.lines = ["✗ something else entirely"]
        return result

    # The package, not `_spec_copy`: the removal command calls `copy_out`
    # through `wfctl.session`, which keeps its own reference once read, so a
    # patch on the module would be skipped here and outlive this test there.
    monkeypatch.setattr("wfctl.session.copy_out", reworded)
    repo = make_repo(tmp_path)
    _spec(repo.worktree, **{"spec.md": "mine\n"})
    dest = repo.main / "specs" / "40-feature"
    dest.mkdir(parents=True)
    (dest / "spec.md").write_text("theirs\n")

    code, out = _remove(repo)

    assert code == 1
    assert f"  {dest} holds different spec files:" in out
    assert "\n    spec.md\n" in out
    assert "      -theirs" in out and "      +mine" in out
    assert "something else entirely" not in out


def test_an_empty_spec_dir_is_not_reported_as_already_copied(
    tmp_path: Path, state_dir: Path
) -> None:
    """Nothing was copied because there was nothing to copy, and "already" claimed a copy nobody made (#612)."""
    repo = make_repo(tmp_path)
    spec_dir = _spec(repo.worktree)

    code, out = _remove(repo)

    assert code == 0, out
    assert f"ℹ spec dir {spec_dir} is empty, nothing to copy" in out
    assert "already" not in out


def test_an_uncommitted_edit_alone_copies_no_spec_files(tmp_path: Path, state_dir: Path) -> None:
    """Copying before the other checks run would leave files behind for a removal that never happened (FR-002)."""
    repo = make_repo(tmp_path)
    _spec(repo.worktree, **{"spec.md": "s\n"})
    (repo.worktree / "README.md").write_text("edited\n")

    code, out = _remove(repo)

    assert code == 1
    assert "wfctl store specs --overwrite" not in out, "the keep route is for differing spec files only"
    assert not (repo.main / "specs").exists()


def test_a_layout_with_no_main_checkout_saves_the_spec_dir_under_unsaved(
    tmp_path: Path, state_dir: Path
) -> None:
    """With nowhere to copy to, the spec files travel with the unsaved work (FR-032)."""
    worktree = make_bare_worktree(tmp_path)
    # A bare repository has no checkout, so the project takes its parent's name.
    state_dir = resolve_agent_dir(worktree, "40-feature")
    _spec(worktree, **{"spec.md": "s\n"})
    repo = Repo(remote=tmp_path, main=tmp_path, worktree=worktree, branch="40-feature")

    code, out = _remove(repo)

    assert code == 0, out
    assert (state_dir / "unsaved" / "specs" / "40-feature" / "spec.md").read_text() == "s\n"


def test_a_listed_specs_folder_leaves_the_spec_dir_to_the_copy_out(
    tmp_path: Path, state_dir: Path
) -> None:
    """The spec dir goes to the main checkout, and the rest of `specs/` to `unsaved/` (#611).

    Leaving it out of `unsaved/` is safe only because the copy-out puts it in
    the main checkout first, so the two halves are asserted together.
    """
    repo = make_repo(tmp_path)
    (repo.worktree / "wfctl.json").write_text('{"save_on_remove": ["specs/"]}')
    (repo.worktree / ".gitignore").write_text("specs/\n")
    _git(repo.worktree, "add", "wfctl.json", ".gitignore")
    _git(repo.worktree, "commit", "-m", "chore: declare save_on_remove")
    _git(repo.worktree, "push", "origin", repo.branch)
    _spec(repo.worktree, **{"spec.md": "s\n"})
    (repo.worktree / "specs" / "scratch.md").write_text("scratch\n")

    code, out = _remove(repo)

    assert code == 0, out
    assert (repo.main / "specs" / "40-feature" / "spec.md").read_text() == "s\n"
    assert (state_dir / "unsaved" / "specs" / "scratch.md").read_text() == "scratch\n"
    assert not (state_dir / "unsaved" / "specs" / "40-feature").exists()


def test_a_listed_specs_folder_keeps_the_spec_dir_when_there_is_no_main_checkout(
    tmp_path: Path, state_dir: Path
) -> None:
    """A listed `specs/` leaves the spec dir out of its copy, since the spec dir is saved separately (#611).

    With no main checkout, that separate save is this same `unsaved/` copy, so
    leaving it out of both would delete the spec files with the worktree.
    """
    worktree = make_bare_worktree(tmp_path)
    # A bare repository has no checkout, so the project takes its parent's name.
    state_dir = resolve_agent_dir(worktree, "40-feature")
    _spec(worktree, **{"spec.md": "s\n"})
    (worktree / "specs" / "scratch.md").write_text("scratch\n")
    (worktree / "wfctl.json").write_text('{"save_on_remove": ["specs/"]}')
    repo = Repo(remote=tmp_path, main=tmp_path, worktree=worktree, branch="40-feature")

    code, out = _remove(repo)

    assert code == 0, out
    assert (state_dir / "unsaved" / "specs" / "40-feature" / "spec.md").read_text() == "s\n"
    assert (state_dir / "unsaved" / "specs" / "scratch.md").read_text() == "scratch\n"


@pytest.mark.parametrize("name", ["archive-specs", "archive-story"])
def test_the_former_names_do_the_same_work(tmp_path: Path, state_dir: Path, name: str) -> None:
    """Repositories whose `.workmux.yaml` predates the rename must still be able to remove a worktree."""
    repo = make_repo(tmp_path)
    _spec(repo.worktree, **{"spec.md": "s\n"})
    (repo.worktree / "notes.md").write_text("notes\n")

    code, out = _remove(repo, name=name)

    assert code == 0, out
    assert (repo.main / "specs" / "40-feature" / "spec.md").is_file()
    assert (state_dir / "unsaved" / "notes.md").is_file()
    assert ("invoked as `archive-story`" in out) == (name == "archive-story")
    assert "wfctl hook worktree-remove" in out or name == "archive-specs"


def test_archive_specs_prints_no_notice(tmp_path: Path, state_dir: Path) -> None:
    repo = make_repo(tmp_path)

    _, out = _remove(repo, name="archive-specs")

    assert "invoked as" not in out


def test_an_unexpected_error_warns_and_lets_the_removal_go_on(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A bug here must not strand a worktree, since a failing hook is what aborts a removal."""
    repo = make_repo(tmp_path)

    def boom(*_a: object, **_k: object) -> None:
        raise RuntimeError("disk on fire")

    monkeypatch.setattr("wfctl.session.check_unsaved", boom)

    code, out = _remove(repo)

    assert code == 0
    assert "worktree-remove failed (disk on fire) — continuing so the removal is not blocked" in out


def test_a_state_dir_that_cannot_be_created_stops_the_removal(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Creating the state dir ran outside the save's `try`, so a failure there fell into the catch-all.

    The catch-all exits 0, which let the removal delete untracked files that had
    not been saved.
    """
    repo = make_repo(tmp_path)
    (repo.worktree / "notes.md").write_text("notes\n")

    def unwritable(*_a: object, **_k: object) -> Path:
        raise OSError("read-only file system")

    monkeypatch.setattr("wfctl.cli.resolve_agent_dir", unwritable)

    code, out = _remove(repo)

    assert code == 1, out
    assert "couldn't save unsaved files (read-only file system)" in out
    assert "continuing so the removal is not blocked" not in out


def test_a_manifest_that_will_not_parse_does_not_skip_the_checks(
    tmp_path: Path, state_dir: Path
) -> None:
    """Looking up the spec dir reads the manifest, and it raised before any check ran.

    The catch-all exits 0, so a worktree with an uncommitted edit was removed
    unchecked because of a lookup the checks don't need.
    """
    repo = make_repo(tmp_path)
    (repo.worktree / ".wf-skills-manifest.json").write_text("{not json")
    (repo.worktree / "README.md").write_text("edited, never committed\n")

    code, out = _remove(repo)

    assert code == 1, out
    assert "couldn't find the spec dir" in out
    assert "uncommitted edits:" in out
    assert "README.md" in out


def test_a_comparison_that_fails_is_listed_beside_the_refusals_already_found(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """An exception from the dry-run copy-out reached the catch-all and threw the refusals away."""
    repo = make_repo(tmp_path)
    (repo.worktree / "README.md").write_text("edited, never committed\n")

    def boom(*_a: object, **_k: object) -> None:
        raise RuntimeError("cannot compare")

    monkeypatch.setattr("wfctl.session.copy_out", boom)

    code, out = _remove(repo)

    assert code == 1, out
    assert "uncommitted edits:" in out
    assert "couldn't compare spec files:" in out
    assert "cannot compare" in out


def test_a_folder_git_cannot_read_stops_the_removal(
    state_dir: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """`get_repo_root` raises SystemExit, which `except Exception` alone does not
    catch. It raises the same one for a git that failed, so the folder can still
    be a worktree with a branch nobody measured."""

    def not_a_repo() -> Path:
        raise SystemExit("wfctl: not a git repository")

    monkeypatch.setattr("wfctl.cli.get_repo_root", not_a_repo)

    result = runner.invoke(app, ["hook", "worktree-remove"])

    assert result.exit_code == 1
    assert "wfctl couldn't tell which branch this worktree is on (wfctl: not a git repository)" in result.output


def test_a_missing_worktree_is_reported_and_does_not_fail(tmp_path: Path, state_dir: Path) -> None:
    result = runner.invoke(app, ["hook", "worktree-remove", str(tmp_path / "gone")])

    assert result.exit_code == 0
    assert "no worktree" in result.output


def test_explicit_arguments_win_over_the_environment(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """workmux passes both positionally, and they must beat `WM_*` and the current directory."""
    repo = make_repo(tmp_path)
    (tmp_path / "other").mkdir()
    other = make_repo(tmp_path / "other")
    _spec(repo.worktree, **{"spec.md": "s\n"})
    monkeypatch.setenv("WM_WORKTREE_PATH", str(other.worktree))
    monkeypatch.setenv("WM_HANDLE", "999-other")

    code, out = _remove(repo)

    assert code == 0, out
    assert (repo.main / "specs" / "40-feature" / "spec.md").is_file()


def test_the_manual_route_survives_a_path_with_spaces(tmp_path: Path, state_dir: Path) -> None:
    """The route is meant to be pasted, so a space in the path has to arrive as one argument."""
    spaced = tmp_path / "a dir with spaces"
    spaced.mkdir()
    repo = make_repo(spaced)
    (repo.worktree / "README.md").write_text("edited\n")

    _, out = _remove(repo)

    line = next(ln for ln in out.splitlines() if "git worktree remove" in ln)
    parsed = shlex.split(line.split("git worktree remove --force", 1)[1].split("&&")[0])
    assert parsed == [str(repo.worktree)]


def test_a_path_with_brackets_is_printed_intact(tmp_path: Path, state_dir: Path) -> None:
    """`[draft]` is legal in a file name, and rich would read it as a style tag and drop it."""
    repo = make_repo(tmp_path)
    (repo.worktree / "[draft] notes.md").write_text("n\n")

    code, out = _remove(repo)

    assert code == 0, out
    assert "[draft] notes.md" in out


def test_a_numbered_archive_from_an_earlier_removal_is_left_alone(
    tmp_path: Path, state_dir: Path
) -> None:
    """The old `archive/` folder is history now, and nothing reads or rewrites it (FR-033)."""
    repo = make_repo(tmp_path)
    old = state_dir / "archive"
    old.mkdir()
    (old / "2-spec.md").write_text("old\n")

    code, _ = _remove(repo)

    assert code == 0
    assert (old / "2-spec.md").read_text() == "old\n"


def test_neither_former_name_is_listed_but_the_hook_group_lists_worktree_remove() -> None:
    """The aliases are a compatibility shim, not a second supported spelling (FR-008)."""
    top = runner.invoke(app, ["--help"]).output
    hook = runner.invoke(app, ["hook", "--help"]).output

    assert "archive-specs" not in top
    assert "archive-story" not in top
    assert "worktree-remove" in hook


# --- Removal stores a spec dir that lives outside the worktree ----------------
#
# The fixtures are a real spec store with a bare remote, from
# `test_spec_store.py`, and a code repository beside it. Everything sits under
# `tmp_path`, and the worktree is passed by path, so the spec store is outside
# it without leaving the directory the remote guard in `conftest.py` allows.


def _removal(monkeypatch: pytest.MonkeyPatch, env: types.SimpleNamespace) -> tuple[int, str]:
    """The removal hook run the way `pre_remove` runs it, with the worktree and
    handle as arguments and the spec store pinned."""
    monkeypatch.setenv("WFCTL_SPEC_DIR", str(env.here))
    monkeypatch.setenv("WFCTL_BRANCH", BRANCH)
    result = runner.invoke(app, ["hook", "worktree-remove", str(env.project), BRANCH])
    return result.exit_code, result.output


def test_removal_stores_what_the_branch_wrote_after_its_last_store(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """FR-022 and User Story 2. Removal used to call a spec dir outside the
    worktree durable without asking git, so a review report written after the
    last store was left uncommitted and the output said it was safe."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md")
    assert store_once(env).outcome == "stored"
    _write(env.spec_dir, "reviews/panel-1.md")

    code, out = _removal(monkeypatch, env)

    sha = _git(env.here, "rev-parse", "--short", "HEAD").strip()
    assert code == 0, out
    assert f"✓ stored 1 file → origin/specs-trunk ({sha})" in out
    assert f"{BRANCH}/reviews/panel-1.md" in _remote_files(env.remote)
    assert "durable" not in out.lower()


def test_removal_of_a_stored_spec_dir_says_so_and_pushes_nothing(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """User Story 2, scenario 2. Most removals come after `/store-specs` ran,
    and one that committed or pushed again would add an empty commit to the
    spec store's history every time a worktree goes."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md")
    store_once(env)
    remote_head = _git(env.remote, "rev-parse", "specs-trunk")

    code, out = _removal(monkeypatch, env)

    assert code == 0, out
    assert "✓ spec dir already stored on origin/specs-trunk" in out
    assert _git(env.remote, "rev-parse", "specs-trunk") == remote_head


def test_a_failed_push_at_removal_warns_and_lets_removal_go_ahead(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """FR-021. `store specs` exits 1 here, and the `pre_remove` hook stops a
    removal on any non-zero exit. The commit stays in the spec store on disk,
    so stopping the removal would protect nothing and strand the worktree."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md")
    env.remote.rename(env.remote.with_name("remote-away.git"))

    code, out = _removal(monkeypatch, env)

    assert code == 0, out
    assert "⚠ committed 1 file, not pushed — origin/specs-trunk is unreachable" in out
    assert _git(env.here, "log", "-1", "--format=%s").startswith("specs(359):")


def test_a_merge_refused_at_removal_warns_and_leaves_the_local_edit(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """FR-021. Another branch's unstored edit to a file the remote changed
    stops the merge, which no retry of this removal can fix. The edit is that
    branch's work, so the store must leave it exactly as it was."""
    env = _store_setup(tmp_path)
    (env.there / "100" / "spec.md").write_text("100 as edited there\n")
    _git(env.there, "commit", "-am", "specs(100): there")
    _git(env.there, "push")
    (env.here / "100" / "spec.md").write_text("100, not stored yet\n")
    _write(env.spec_dir, "spec.md")

    code, out = _removal(monkeypatch, env)

    assert code == 0, out
    assert any(line.startswith("✗ ") for line in out.splitlines()), out
    assert (env.here / "100" / "spec.md").read_text() == "100, not stored yet\n"
    assert not (env.here / ".git" / "MERGE_HEAD").exists()


def test_a_lock_timeout_at_removal_warns_and_lets_removal_go_ahead(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """FR-021. Another store holding the lock is the ordinary case when two
    worktrees are removed together, and the files wait in the spec store for
    the next store either way. The result is built by hand, since this test
    is about what removal does with a `locked` outcome and not about the lock."""
    from wfctl import _spec_store

    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md")
    found = _spec_store.layout(env.here, env.project)

    def locked(spec_dir: object, branch: str, repo_root: object) -> _spec_store.StoreResult:
        return _spec_store.StoreResult("locked", branch, str(spec_dir), False, found)

    monkeypatch.setattr(_spec_store, "store", locked)

    code, out = _removal(monkeypatch, env)

    assert code == 0, out
    assert locked(env.spec_dir, BRANCH, env.project).exit_code == 1
    assert any(line.startswith("✗ ") for line in out.splitlines()), out


def test_a_stored_spec_dir_still_leaves_the_untracked_files_saved(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The store and the save of untracked files both run on one removal. A
    later edit that moved the save under the copy-out branch would leave a
    spec store user's untracked files to be deleted with the worktree."""
    env = _store_setup(tmp_path)
    state_dir = resolve_agent_dir(env.project, BRANCH)
    _write(env.spec_dir, "spec.md")
    (env.project / "notes.md").write_text("notes\n")

    code, out = _removal(monkeypatch, env)

    assert code == 0, out
    assert "✓ stored 1 file → origin/specs-trunk" in out
    assert (state_dir / "unsaved" / "notes.md").read_text() == "notes\n"
    assert not (state_dir / "unsaved" / "specs").exists()


def test_a_store_that_raises_still_saves_the_untracked_files(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The store runs git and the network before the save. An exception it
    does not catch, such as a decode error on a file name, reached the hook's
    catch-all, which exits 0 without saving, and workmux then deleted the
    untracked files."""
    from wfctl import _spec_store

    env = _store_setup(tmp_path)
    state_dir = resolve_agent_dir(env.project, BRANCH)
    _write(env.spec_dir, "spec.md")
    (env.project / "notes.md").write_text("notes\n")

    def raises(spec_dir: object, branch: str, repo_root: object) -> _spec_store.StoreResult:
        raise UnicodeDecodeError("utf-8", b"\xff", 0, 1, "invalid start byte")

    monkeypatch.setattr(_spec_store, "store", raises)

    code, out = _removal(monkeypatch, env)

    assert code == 0, out
    assert f"⚠ couldn't store {env.spec_dir}" in out
    assert (state_dir / "unsaved" / "notes.md").read_text() == "notes\n"


def test_a_removal_run_in_the_main_checkout_goes_ahead(tmp_path: Path, state_dir: Path) -> None:
    """The main checkout is never removed, so its own spec dir is safe. The
    copy-out and the store once disagreed about it, and the hook stopped with
    a route ending in `git branch -D main`."""
    repo = make_repo(tmp_path)
    _spec(repo.main, **{"spec.md": "s\n"})

    result = runner.invoke(app, ["hook", "worktree-remove", str(repo.main), repo.branch])

    assert result.exit_code == 0, result.output
    assert "git worktree remove" not in result.output


def test_the_spec_dir_line_survives_a_path_containing_markup(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """`[` is legal in a directory name, and rich reads it as a style tag. The
    line exists to name a location, so a silently truncated path is worse
    than no line at all."""
    repo = make_repo(tmp_path)
    outside = tmp_path / "outside[bold]root"
    spec_dir = outside / repo.branch
    _write(spec_dir, "spec.md")
    monkeypatch.setenv("WFCTL_SPEC_DIR", str(outside))

    code, out = _remove(repo)

    assert code == 0, out
    assert str(spec_dir) in out, "the path was mangled by markup parsing"


def test_a_plain_folder_outside_the_worktree_is_copied_whole_into_the_state_dir(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """#56. A spec root that is no git repository survives the removal, but no
    other copy of it exists. The copy keeps the folder's structure so it can be
    copied back, and the line names the path so it can't be told apart from a
    failed lookup (FR-022)."""
    repo = make_repo(tmp_path)
    outside = tmp_path / "outside-specs"
    spec_dir = outside / repo.branch
    _write(spec_dir, "spec.md")
    _write(spec_dir, "checklists/review.md")
    monkeypatch.setenv("WFCTL_SPEC_DIR", str(outside))

    code, out = _remove(repo)

    assert code == 0, out
    assert f"ℹ {spec_dir} is not in a spec store — copying it with the unsaved work" in out
    assert "not backed up anywhere" not in out
    assert "durable" not in out.lower()
    saved = state_dir / "unsaved" / repo.branch
    assert (saved / "spec.md").read_text() == (spec_dir / "spec.md").read_text()
    assert (saved / "checklists" / "review.md").is_file()
    assert (spec_dir / "spec.md").is_file(), "the copy must leave the original where it was"


def test_a_plain_folder_that_cannot_be_copied_stops_the_removal(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """#56. The copy is a local step, so a failure means something is wrong on
    this machine. It also shares one save with the untracked files, which the
    removal would delete, so letting it go ahead loses them too."""
    repo = make_repo(tmp_path)
    outside = tmp_path / "outside-specs"
    spec_dir = outside / repo.branch
    _write(spec_dir, "spec.md")
    (repo.worktree / "notes.md").write_text("notes\n")
    monkeypatch.setenv("WFCTL_SPEC_DIR", str(outside))
    (spec_dir / "spec.md").chmod(0)
    try:
        code, out = _remove(repo)
    finally:
        (spec_dir / "spec.md").chmod(0o644)

    assert code == 1, out
    assert "couldn't save unsaved files" in out and "removal stopped" in out
    assert not (state_dir / "unsaved").exists()


def test_a_relative_spec_root_is_copied_into_unsaved_and_nowhere_else(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """`WFCTL_SPEC_DIR` is used as written, so `../specs` gives a relative spec
    dir. The save read it as a path inside the worktree and copied it beside
    `unsaved/`, where the next removal of the branch failed on the folder it
    left behind."""
    repo = make_repo(tmp_path)
    spec_dir = tmp_path / "outside-specs" / repo.branch
    _write(spec_dir, "spec.md")
    monkeypatch.chdir(repo.worktree)
    monkeypatch.setenv("WFCTL_SPEC_DIR", "../outside-specs")

    code, out = _remove(repo)

    assert code == 0, out
    assert (state_dir / "unsaved" / repo.branch / "spec.md").is_file()
    assert not (state_dir / "outside-specs").exists()


def test_an_unreadable_plain_folder_stops_the_removal(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """`os.walk` skips a folder it can't read, so without a check the folder
    reads as empty and is left out of the save with nothing said."""
    repo = make_repo(tmp_path)
    outside = tmp_path / "outside-specs"
    spec_dir = outside / repo.branch
    _write(spec_dir, "spec.md")
    monkeypatch.setenv("WFCTL_SPEC_DIR", str(outside))
    spec_dir.chmod(0)
    try:
        code, out = _remove(repo)
    finally:
        spec_dir.chmod(0o755)

    assert code == 1, out
    assert "removal stopped" in out


def test_an_empty_plain_folder_saves_nothing(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """An `unsaved/` holding one empty folder reads as a save, and writing it
    moves the branch's earlier save aside (FR-022)."""
    repo = make_repo(tmp_path)
    outside = tmp_path / "outside-specs"
    (outside / repo.branch / "checklists").mkdir(parents=True)
    monkeypatch.setenv("WFCTL_SPEC_DIR", str(outside))

    code, out = _remove(repo)

    assert code == 0, out
    assert "no unsaved files to keep" in out
    assert not (state_dir / "unsaved").exists()


def test_a_state_dir_under_a_symlink_loop_still_stops_the_removal(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Before Python 3.13 `resolve()` raises RuntimeError on a symlink loop.
    Raised from the overlap check, it reached the hook's catch-all, which let
    the removal go ahead and delete the untracked files the save never got to."""
    repo = make_repo(tmp_path)
    outside = tmp_path / "outside-specs"
    _write(outside / repo.branch, "spec.md")
    (repo.worktree / "notes.md").write_text("notes\n")
    (tmp_path / "loop-a").symlink_to(tmp_path / "loop-b")
    (tmp_path / "loop-b").symlink_to(tmp_path / "loop-a")
    monkeypatch.setenv("WFCTL_SPEC_DIR", str(outside))
    monkeypatch.setenv("WFCTL_STATE_DIR", str(tmp_path / "loop-a" / "state"))

    code, out = _remove(repo)

    assert code == 1, out
    assert "removal stopped" in out


def test_a_state_dir_inside_the_plain_folder_is_named_and_not_copied(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The copy would land inside the folder it is copying."""
    monkeypatch.setenv("NO_COLOR", "1")
    monkeypatch.delenv("WM_WORKTREE_PATH", raising=False)
    monkeypatch.delenv("WM_HANDLE", raising=False)
    repo = make_repo(tmp_path)
    outside = tmp_path / "outside-specs"
    spec_dir = outside / repo.branch
    _write(spec_dir, "spec.md")
    state = spec_dir / "state"
    monkeypatch.setenv("WFCTL_SPEC_DIR", str(outside))
    monkeypatch.setenv("WFCTL_STATE_DIR", str(state))

    code, out = _remove(repo)

    assert code == 0, out
    assert f"⚠ {spec_dir} is not backed up anywhere, and no copy is saved" in out
    assert not list(state.rglob("unsaved"))


def test_a_plain_folder_inside_the_state_dir_is_named_and_not_copied(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """#56. The save clears `unsaved.staging/` and moves `unsaved/` aside, so a
    spec dir under either would be deleted or moved by its own backup. The line
    says why nothing was copied, so the folder is not mistaken for backed up."""
    repo = make_repo(tmp_path)
    outside = state_dir / "specs"
    spec_dir = outside / repo.branch
    _write(spec_dir, "spec.md")
    monkeypatch.setenv("WFCTL_SPEC_DIR", str(outside))

    code, out = _remove(repo)

    assert code == 0, out
    assert f"⚠ {spec_dir} is not backed up anywhere, and no copy is saved" in out
    assert not (state_dir / "unsaved").exists()


@pytest.mark.parametrize("folder", ["unsaved", "unsaved.staging"])
def test_a_plain_folder_inside_the_save_folders_stops_the_removal(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch, folder: str,
) -> None:
    """#56, from review. Leaving the spec dir out of the save was not enough:
    the worktree's untracked files still run the save, which clears
    `unsaved.staging/` and moves `unsaved/` aside, taking the spec dir with it
    while the hook said no copy was saved."""
    repo = make_repo(tmp_path)
    outside = state_dir / folder / "specs"
    spec_dir = outside / repo.branch
    _write(spec_dir, "spec.md")
    (repo.worktree / "notes.md").write_text("notes\n")
    monkeypatch.setenv("WFCTL_SPEC_DIR", str(outside))

    code, out = _remove(repo)

    assert code == 1, out
    assert f"✗ {spec_dir} is inside the folder wfctl saves into" in out
    assert (spec_dir / "spec.md").is_file()


def test_a_spec_dir_inside_the_worktree_is_copied_out_and_never_committed(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Research R11. A spec dir inside the worktree is #40's copy-out. A commit
    there would find the code repository and land on the code's branch, so the
    spec store must never run for it."""
    from wfctl import _spec_store

    def no_store(*args: object) -> None:
        pytest.fail("removal ran the store for a spec dir inside the worktree")

    monkeypatch.setattr(_spec_store, "store", no_store)
    repo = make_repo(tmp_path)
    _spec(repo.worktree, **{"spec.md": "s\n"})

    code, out = _remove(repo)

    assert code == 0, out
    assert (repo.main / "specs" / "40-feature" / "spec.md").read_text() == "s\n"


# --- the worktree-span event (#828) -------------------------------------------

def _spans(state: Path) -> list[dict]:
    import json

    log = state / "events.jsonl"
    if not log.exists():
        return []
    lines = [json.loads(line) for line in log.read_text().splitlines()]
    return [e for e in lines if e["event"] == "worktree-span"]


def _creation(repo: Repo) -> str:
    """The worktree's `commondir` modified time, floored, in the event's format."""
    from datetime import datetime, timezone

    admin = Path(_git(repo.worktree, "rev-parse", "--absolute-git-dir").strip())
    stamp = int((admin / "commondir").stat().st_mtime)
    return datetime.fromtimestamp(stamp, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def test_an_allowed_removal_writes_one_span(tmp_path: Path, state_dir: Path) -> None:
    """A removal that goes ahead records when the worktree was made and when it left.

    Without the span, nothing in a consumer repo says how long a feature kept its
    worktree open, since no wfctl code runs at creation (#828).
    """
    repo = make_repo(tmp_path)

    code, out = _remove(repo)

    assert code == 0, out
    (span,) = _spans(state_dir)
    assert span["created"] == _creation(repo)
    assert span["removed"] == span["ts"]
    # `wfctl timings` groups events by this field, so a span without it lands
    # under a nameless branch.
    assert span["branch"] == repo.branch


def test_an_unexpected_error_still_writes_the_span(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The catch-all lets the removal go ahead, so it has to record it too (FR-007)."""
    import wfctl.cli as cli

    repo = make_repo(tmp_path)

    def boom(*args: object, **kwargs: object) -> None:
        raise RuntimeError("disk on fire")

    monkeypatch.setattr(cli, "_save_unsaved", boom)

    code, out = _remove(repo)

    assert code == 0
    assert "worktree-remove failed (disk on fire)" in out
    assert len(_spans(state_dir)) == 1


def test_a_refused_removal_writes_no_span(tmp_path: Path, state_dir: Path) -> None:
    """A span for a removal the hook stopped would describe a worktree still there."""
    repo = make_repo(tmp_path)
    (repo.worktree / "README.md").write_text("edited\n")

    code, _ = _remove(repo)

    assert code == 1
    assert _spans(state_dir) == []


def test_the_main_checkout_writes_no_span(tmp_path: Path, state_dir: Path) -> None:
    """The main checkout has no `commondir`, so it has no creation time to record."""
    repo = make_repo(tmp_path)

    result = runner.invoke(app, ["hook", "worktree-remove", str(repo.main), "main"])

    assert result.exit_code == 0, result.output
    assert _spans(state_dir) == []


def test_an_error_before_the_branch_is_known_writes_no_span_and_no_name_error(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The catch-all runs when `branch` was never assigned, and must not raise on it (PR-008)."""
    import wfctl.cli as cli

    repo = make_repo(tmp_path)

    def fail(*args: object, **kwargs: object) -> str:
        raise SystemExit("not a git repository")

    monkeypatch.setattr(cli, "checked_out_branch", fail)

    code, out = _remove(repo)

    assert code == 1
    assert "NameError" not in out and "UnboundLocalError" not in out
    assert "(not a git repository)" in out
    assert _spans(state_dir) == []


@pytest.mark.parametrize("path", ["success", "catch-all"])
def test_a_span_failure_warns_and_changes_nothing_else(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch, path: str
) -> None:
    """A bug in the span code can't strand a worktree, so it warns and exits as before (FR-010).

    Run on both paths that write a span, and compared against a run with no
    failure, so any other line the hook prints would show up as a difference.
    """
    import wfctl.cli as cli
    import wfctl.evidence as evidence

    def make(sub: str) -> Repo:
        (tmp_path / sub).mkdir()
        return make_repo(tmp_path / sub)

    if path == "catch-all":
        def boom(*args: object, **kwargs: object) -> None:
            raise RuntimeError("disk on fire")

        monkeypatch.setattr(cli, "_save_unsaved", boom)

    baseline_code, baseline_out = _remove(make("one"))

    def fail(*args: object, **kwargs: object) -> bool:
        raise OSError("no space left")

    monkeypatch.setattr(evidence, "record_worktree_span", fail)
    code, out = _remove(make("two"))

    warning = "⚠ couldn't record this worktree's lifetime (no space left)"
    assert code == baseline_code == 0
    assert warning in out
    assert [ln for ln in out.splitlines() if warning not in ln] == [
        ln for ln in baseline_out.splitlines()
    ]


def test_a_detached_worktree_writes_its_span_beside_its_other_saves(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A worktree detached mid-rebase has no branch, so `resolve_branch` names it by short SHA.

    The span follows the hook's other writes into that folder. `wfctl timings`
    matches a span to an open worktree by creation time alone, so the folder's
    name doesn't affect the drop (PR-009).
    """
    from wfctl.core._paths import resolve_agent_dir
    from wfctl.cli import resolve_branch

    state_root = tmp_path / "xdg"
    monkeypatch.setenv("XDG_STATE_HOME", str(state_root))
    monkeypatch.delenv("WFCTL_STATE_DIR", raising=False)
    monkeypatch.delenv("WFCTL_SPEC_DIR", raising=False)
    monkeypatch.delenv("WM_WORKTREE_PATH", raising=False)
    monkeypatch.delenv("WM_HANDLE", raising=False)
    monkeypatch.setenv("NO_COLOR", "1")

    repo = make_repo(tmp_path)
    _git(repo.worktree, "checkout", "--detach", "-q")
    (repo.worktree / "notes.md").write_text("notes\n")
    folder = resolve_agent_dir(repo.worktree, resolve_branch(repo.worktree))

    code, out = _remove(repo)

    assert code == 0, out
    assert len(_spans(folder)) == 1
    assert (folder / "unsaved" / "notes.md").exists()


# --- storing the state dir (#982) ---------------------------------------------


def _state_repo(tmp_path: Path, state_dir: Path) -> Path:
    """Make the shared state folder a Git repository with a bare remote, the way a
    user who syncs their state sets it up."""
    folder = tmp_path / "state"
    remote = tmp_path / "state-remote.git"
    _git(tmp_path, "init", "--bare", "-b", "main", str(remote))
    _git(folder, "init", "-b", "main")
    for key, val in (("user.email", "test@test.com"), ("user.name", "Test")):
        _git(folder, "config", key, val)
    _write(state_dir, "session-summary.md")
    _git(folder, "add", "-A")
    _git(folder, "commit", "-m", "init")
    _git(folder, "remote", "add", "origin", str(remote))
    _git(folder, "push", "-u", "origin", "main")
    return remote


def test_removal_stores_the_state_after_the_span_event(tmp_path: Path, state_dir: Path) -> None:
    """User Story 1 and FR-009. `workmux remove` can end the session before
    Claude's `SessionEnd` push runs, so the hook pushes the state itself, after
    its last write, so the span event reaches the remote too."""
    repo = make_repo(tmp_path)
    remote = _state_repo(tmp_path, state_dir)

    code, out = _remove(repo)

    assert code == 0, out
    assert "✓ committed 1 file in the state dir and pushed it to origin/main" in out
    log = _git(remote, "show", "main:main/40-feature/events.jsonl")
    assert '"worktree-span"' in log
    assert out.rstrip().splitlines()[-1].startswith("✓ committed")


@pytest.mark.parametrize("outcome", sorted(
    ["not_repo", "foreign_repo", "up_to_date", "pushed", "stored", "no_upstream",
     "push_failed", "conflict", "rebase_stopped", "unfinished", "detached", "busy",
     "commit_failed"]
))
def test_no_store_outcome_changes_the_removals_exit_code(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch, outcome: str,
) -> None:
    """FR-009 and SC-003. A failed push exits 1 from `wfctl store state`, and
    the hook printing that line must not pass the 1 on, since a failing
    `pre_remove` hook stops the removal."""
    from wfctl.session import StateStoreResult, report_line

    repo = make_repo(tmp_path)
    result = StateStoreResult(outcome, path=str(state_dir), top=str(state_dir), sha="a1b2c3d",  # type: ignore[arg-type]
                              upstream="origin/main", files=1, reason="r", file="f")
    monkeypatch.setattr("wfctl.session.store_state", lambda *_a: result)

    code, out = _remove(repo)

    assert code == 0, out
    assert report_line(result)[0] in out


def test_a_store_that_raises_warns_and_the_removal_goes_on(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Research R5. The store runs git, and an error it doesn't expect must not
    be the reason a worktree is stranded or the unsaved files are lost."""
    repo = make_repo(tmp_path)
    (repo.worktree / "notes.md").write_text("notes\n")

    def boom(*_a: object) -> None:
        raise RuntimeError("git vanished")

    monkeypatch.setattr("wfctl.session.store_state", boom)

    code, out = _remove(repo)

    assert code == 0, out
    assert "⚠ couldn't store the state dir (git vanished)" in out
    assert (state_dir / "unsaved" / "notes.md").read_text() == "notes\n"
    assert "worktree-remove failed" not in out


def test_the_catch_all_still_stores_the_state(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Research R5. A hook that failed for another reason still lets the
    removal go ahead, so it still backs up what it wrote."""
    import wfctl.cli as cli

    repo = make_repo(tmp_path)
    remote = _state_repo(tmp_path, state_dir)

    def boom(*_a: object, **_k: object) -> None:
        raise RuntimeError("disk on fire")

    monkeypatch.setattr(cli, "_save_unsaved", boom)

    code, out = _remove(repo)

    assert code == 0
    assert "worktree-remove failed (disk on fire)" in out
    assert '"worktree-span"' in _git(remote, "show", "main:main/40-feature/events.jsonl")


def _dropped_head(repo: Repo, state_dir: Path) -> str:
    """A commit a review read, which the branch then dropped (#1121)."""
    (repo.worktree / "dropped").write_text("x\n")
    _git(repo.worktree, "add", "dropped")
    _git(repo.worktree, "commit", "-q", "-m", "dropped")
    head = _git(repo.worktree, "rev-parse", "HEAD").strip()
    run = state_dir / "reviews" / "code" / "runs" / "001"
    run.mkdir(parents=True)
    (run / "run.json").write_text(f'{{"head": "{head}"}}')
    _git(repo.worktree, "reset", "-q", "--hard", "origin/main")
    return head


def test_a_refused_removal_keeps_no_review_commits(tmp_path: Path, state_dir: Path) -> None:
    """The worktree is still there, so a list of what its removal kept would
    describe something that didn't happen (#1121)."""
    from wfctl.core import private_root

    repo = make_repo(tmp_path)
    _dropped_head(repo, state_dir)
    (repo.worktree / "README.md").write_text("edited\n")

    code, _ = _remove(repo)

    assert code == 1
    assert not (state_dir / "kept-review-heads.json").exists()
    assert not private_root().exists()


@pytest.mark.parametrize("catch_all", [False, True])
def test_an_error_while_keeping_review_commits_costs_nothing_else(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch, catch_all: bool,
) -> None:
    """A bug in this step can't be the reason a worktree is stranded or the
    files every removal already saves are lost (#1121)."""
    import wfctl.cli as cli

    repo = make_repo(tmp_path)
    remote = _state_repo(tmp_path, state_dir)
    (repo.worktree / "notes.md").write_text("notes\n")

    def boom(*_a: object, **_k: object) -> None:
        raise RuntimeError("[red]disk on fire")

    monkeypatch.setattr("wfctl.evidence.keep_review_heads", boom)
    if catch_all:
        monkeypatch.setattr(cli, "_save_unsaved", boom)

    code, out = _remove(repo)

    assert code == 0, out
    assert "⚠ couldn't keep the review commits ([red]disk on fire)" in out
    assert (state_dir / "unsaved" / "notes.md").exists() is not catch_all
    assert '"worktree-span"' in _git(remote, "show", "main:main/40-feature/events.jsonl")


def test_a_list_that_cant_be_written_is_reported(tmp_path: Path, state_dir: Path) -> None:
    """Without the line, a removal that kept the commits and lost the list of
    them looks the same as one that worked (#1121)."""
    repo = make_repo(tmp_path)
    _dropped_head(repo, state_dir)
    in_the_way = state_dir / "kept-review-heads.json"
    in_the_way.mkdir()

    code, out = _remove(repo)

    assert code == 0, out
    assert "✓ kept 1 discarded review commit in " in out
    assert f"⚠ couldn't write {in_the_way}, so nothing records what was kept" in out


# --- The hook measures the branch and keeps the measurement private (#1384) ---

MEASUREMENT = ("measurement-records.jsonl", "measurement.json", "measurement.md")
_COLLECT = "wfctl.evidence._measure._collect"


def _tracker(project: Path, *command: str) -> None:
    """A tracker whose label history is what `command` prints, so measuring reads
    no network."""
    import json

    folder = project / ".agents" / "trackers"
    folder.mkdir(parents=True)
    (folder / "fake.json").write_text(json.dumps({"verbs": {"label-events": [*command, "{id}", "{label}"]}}))
    (project / ".wf-skills-manifest.json").write_text(json.dumps({"tracker": "fake"}))


_NO_LABEL = ("sh", "-c", "true")
_LABEL = ("sh", "-c", r"printf 'labeled\t2026-12-18T01:00:00Z\n'")
_UNREADABLE = ("sh", "-c", "exit 1")


@pytest.fixture
def no_logs(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """A home folder with no agent logs, so nothing reads this machine's."""
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    monkeypatch.delenv("CLAUDE_CONFIG_DIR", raising=False)


def _private(root: Path, branch: str) -> Path:
    return private_dir(root, branch) / "measurement"


def _is_saved(folder: Path) -> bool:
    """The three files are there, and the summary was made from these records."""
    import hashlib
    import json

    if not all((folder / name).is_file() for name in MEASUREMENT):
        return False
    records = (folder / "measurement-records.jsonl").read_bytes()
    summary = json.loads((folder / "measurement.json").read_text())
    return summary["records"]["sha256"] == hashlib.sha256(records).hexdigest()


def _on_remote(remote: Path, ref: str) -> list[str]:
    """Every measurement file any commit on `ref` holds."""
    named = _git(remote, "log", "--name-only", "--format=", ref).splitlines()
    return [path for path in named if Path(path).name in MEASUREMENT]


def _code_remote(tmp_path: Path, project: Path) -> Path:
    """A bare remote for the code repository, which has the project's commits."""
    remote = tmp_path / "code-remote.git"
    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(remote))
    _git(project, "remote", "add", "origin", str(remote))
    _git(project, "push", "-q", "origin", "HEAD:refs/heads/main")
    return remote


GAPS = ("a replaced commit", "a commit after the check")


def _open_gap(monkeypatch: pytest.MonkeyPatch, here: Path, gap: str) -> list[str]:
    """Put another branch's measurement in the spec store at `here` in a way its
    check once missed. Returns the commit that holds it, once there is one."""
    env = types.SimpleNamespace(here=here)
    if gap == "a commit after the check":
        return _commit_after_the_check(monkeypatch, env)[1]
    held = _held(env, "another folder")
    _replace(here, held, f"{held}^")
    return [held]


def _breaks(monkeypatch: pytest.MonkeyPatch, how: str) -> str:
    """Make the next measurement fail in one way, and return part of the reason."""
    import wfctl.evidence._measure._collect as collecting

    if how == "raises":
        def fails(*_a: object, **_k: object) -> dict:
            raise RuntimeError("no logs to read")

        monkeypatch.setattr(f"{_COLLECT}.summarize", fails)
        return "no logs to read"
    write, summarize = collecting.write_atomic, collecting.summarize
    if how == "empty":
        monkeypatch.setattr(f"{_COLLECT}.write_atomic", lambda path, text: write(
            path, "" if path.name == "measurement.json" else text))
        return "measurement.json"
    assert how == "mismatch"
    monkeypatch.setattr(f"{_COLLECT}.summarize", lambda *a, **k: summarize(
        *a, **{**k, "records_sha": "0" * 64}))
    return "measurement.json"


@pytest.mark.real_removal_measure
@pytest.mark.parametrize("answer", [_LABEL, _NO_LABEL, _UNREADABLE],
                         ids=["label", "no-label", "unreadable-label"])
def test_removal_saves_the_measurement_on_this_machine_and_sends_it_nowhere(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch, no_logs: None,
    answer: tuple[str, ...],
) -> None:
    """C3 and C7, for O2, O6, O8, and O16. The spec store can be public, and
    the `measure` label says only that the maintainer wants the figures. So
    neither the label nor a tracker that can't answer sends a measurement
    anywhere, and the removal still finishes."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md")
    _tracker(env.project, *answer)
    state_remote = _state_repo(tmp_path, state_dir)
    code_remote = _code_remote(tmp_path, env.project)

    code, out = _removal(monkeypatch, env)

    assert code == 0, out
    for remote in (env.remote, state_remote, code_remote):
        assert _on_remote(remote, "--all") == []
    # A commit here would go out with the user's next push.
    assert _on_remote(env.project, "--all") == []
    assert _is_saved(_private(env.project, BRANCH)), out
    assert f"✓ measured {BRANCH}, saved on this machine" in out
    assert f"{BRANCH}/spec.md" in _remote_files(env.remote)


@pytest.mark.real_removal_measure
@pytest.mark.parametrize("gap", GAPS)
def test_a_removal_publishes_no_measurement_the_spec_store_holds(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch, no_logs: None, gap: str,
) -> None:
    """O2 and O5, for #1384's first criterion. The hook stores the spec folder,
    and that push sends every branch's commits. So a measurement that the
    store's check misses is published by any removal."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md")
    _tracker(env.project, *_NO_LABEL)
    remotes = (env.remote, _state_repo(tmp_path, state_dir), _code_remote(tmp_path, env.project))
    held = _open_gap(monkeypatch, env.here, gap)

    code, out = _removal(monkeypatch, env)

    assert code == 0, out
    assert held and _git(env.here, "merge-base", "--is-ancestor", held[0], "HEAD") == ""
    for remote in remotes:
        assert _on_remote(remote, "--all") == []
    assert _is_saved(_private(env.project, BRANCH)), out
    refused = gap == "a replaced commit"
    assert (f"commit {held[0]} holds a measurement" in out) is refused
    assert (f"{BRANCH}/spec.md" in _remote_files(env.remote)) is not refused


@pytest.mark.real_removal_measure
@pytest.mark.parametrize("measured, again", [(BRANCH, False), ("another-branch", True), (None, True)])
def test_the_hook_does_not_measure_a_branch_the_cleanup_already_measured(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch, no_logs: None,
    measured: str | None, again: bool,
) -> None:
    """The cleanup saves the measurement before it asks workmux to remove the
    worktree, so a second one in the hook repeats work already done. A manual
    `workmux remove` sets nothing, and measures."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md")
    _tracker(env.project, *_NO_LABEL)
    if measured:
        monkeypatch.setenv("WFCTL_MEASURED", measured)

    code, out = _removal(monkeypatch, env)

    assert code == 0, out
    assert _private(env.project, BRANCH).exists() is again


def _worktree(tmp_path: Path) -> Repo:
    repo = make_repo(tmp_path)
    _tracker(repo.worktree, *_NO_LABEL)
    return repo


def _commands_come_last(out: str, repo: Repo) -> None:
    """The way out is the last thing on screen, and removing comes after it."""
    last = out.rstrip().splitlines()[-3:]  # the third says a tmux window stays
    assert last[0].split() == ["Try", "again:", "wfctl", "measure", repo.branch], out
    assert last[1].strip().startswith("Remove anyway:"), out
    assert "git worktree remove --force" in last[1]


@pytest.mark.real_removal_measure
@pytest.mark.parametrize("earlier", [False, True], ids=["first", "earlier-measurement"])
@pytest.mark.parametrize("how", ["raises", "unwritable", "empty", "mismatch"])
def test_a_measurement_that_is_not_saved_keeps_the_worktree(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch, no_logs: None,
    how: str, earlier: bool,
) -> None:
    """C10 and C11, for O9. Once the worktree is gone, part of what a
    measurement reads is gone too. An earlier measurement doesn't stand in for
    this one, and neither does a file that's there but can't be used. The
    untracked files are saved first, so removing the worktree by hand then
    costs only the measurement."""
    repo = _worktree(tmp_path)
    (repo.worktree / "notes.md").write_text("notes\n")
    folder = _private(repo.worktree, repo.branch)
    if earlier:
        assert _remove(repo)[0] == 0
        assert _is_saved(folder)
    if how == "unwritable":
        import shutil

        shutil.rmtree(folder, ignore_errors=True)
        folder.parent.mkdir(parents=True, exist_ok=True)
        folder.write_text("in the way\n")
        reason = str(folder)
    else:
        reason = _breaks(monkeypatch, how)

    code, out = _remove(repo)

    assert code == 1, out
    line = next((ln for ln in out.splitlines() if "couldn't save the measurement" in ln), "")
    assert line.startswith(f"✗ couldn't save the measurement for {repo.branch} (")
    assert reason in line
    assert (state_dir / "unsaved" / "notes.md").read_text() == "notes\n"
    assert "Save the other files first:" not in out
    _commands_come_last(out, repo)


@pytest.mark.real_removal_measure
def test_a_measurement_and_an_unsaved_copy_that_both_fail_print_both_reasons(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch, no_logs: None,
) -> None:
    """C45, for O9. The failed copy stops the hook partway, and the user would
    fix it and only then learn that the measurement failed too."""
    repo = _worktree(tmp_path)
    (repo.worktree / "notes.md").write_text("notes\n")
    _breaks(monkeypatch, "raises")
    monkeypatch.setattr("wfctl.session.save_unsaved", _raise(OSError("read-only file system")))

    code, out = _remove(repo)

    assert code == 1, out
    assert f"✗ couldn't save the measurement for {repo.branch} (no logs to read)" in out
    assert "couldn't save unsaved files (read-only file system)" in out
    assert f"wfctl measure {repo.branch}" in out
    assert out.rstrip().splitlines()[-1].strip().startswith("Remove anyway:")


def _raise(error: Exception) -> object:
    def raises(*_a: object, **_k: object) -> None:
        raise error

    return raises


@pytest.mark.real_removal_measure
def test_a_spec_folder_inside_the_worktree_is_measured_too(
    tmp_path: Path, state_dir: Path, no_logs: None,
) -> None:
    """C26, for O23. A measurement in the spec folder would differ from the
    `main` checkout's copy and stop the removal, so this layout used to go
    unmeasured. The private folder is in neither."""
    repo = _worktree(tmp_path)
    _spec(repo.worktree, **{"spec.md": "s\n"})

    code, out = _remove(repo)

    assert code == 0, out
    assert _is_saved(_private(repo.main, repo.branch))
    assert [p.name for p in (repo.main / "specs" / repo.branch).iterdir()] == ["spec.md"]
    assert "not measured" not in out


@pytest.mark.real_removal_measure
def test_a_worktree_with_no_branch_checked_out_has_nothing_to_measure(
    tmp_path: Path, state_dir: Path, no_logs: None,
) -> None:
    """C31, for O28. A measurement belongs to a branch, and a worktree left
    partway through a rebase has none. Its short commit hash isn't a name to
    file one under."""
    repo = _worktree(tmp_path)
    _git(repo.worktree, "checkout", "--detach", "-q")
    head = _git(repo.worktree, "rev-parse", "--short", "HEAD").strip()

    code, out = _remove(repo)

    assert code == 0, out
    assert "ℹ no branch checked out, so there's nothing to measure" in out
    assert not _private(repo.main, head).exists()


@pytest.mark.real_removal_measure
def test_an_error_elsewhere_in_the_hook_does_not_skip_the_measurement(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch, no_logs: None,
) -> None:
    """C32, for O29. Any other error in the hook lets the removal go on, so
    without a measurement there, an unrelated bug would lose one."""
    repo = _worktree(tmp_path)
    monkeypatch.setattr("wfctl.session.check_unsaved", _raise(RuntimeError("disk on fire")))

    code, out = _remove(repo)

    assert code == 0, out
    assert "worktree-remove failed (disk on fire)" in out
    assert _is_saved(_private(repo.main, repo.branch))
    assert f"✓ measured {repo.branch}, saved on this machine" in out


@pytest.mark.real_removal_measure
def test_an_error_and_a_failed_measurement_print_how_to_save_the_files_first(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch, no_logs: None,
) -> None:
    """C32's exit 1 half, for O29. The error came before anything was saved, so
    the command that removes the worktree would delete the untracked file and
    the spec folder. The commands printed ahead of it have to save both, so the
    test runs them from the `main` checkout as a person would."""
    repo = _worktree(tmp_path)
    (repo.worktree / "notes.md").write_text("notes\n")
    _spec(repo.worktree, **{"spec.md": "new\n"})
    kept = repo.main / "specs" / repo.branch / "spec.md"
    kept.parent.mkdir(parents=True)
    kept.write_text("old\n")
    with monkeypatch.context() as broken:
        broken.setattr("wfctl.session.check_unsaved", _raise(RuntimeError("disk on fire")))
        _breaks(broken, "raises")
        code, out = _remove(repo)

    assert code == 1, out
    assert "continuing so the removal is not blocked" not in out
    archive = f"wfctl archive unsaved {repo.worktree}"
    store = f"cd {repo.worktree} && wfctl store specs --overwrite"
    assert (out.index("Try again:") < out.index("Save the other files first:")
            < out.index(archive) < out.index(store) < out.index("Remove anyway:")), out

    monkeypatch.chdir(repo.main)
    assert runner.invoke(app, shlex.split(archive)[1:]).exit_code == 0
    monkeypatch.chdir(repo.worktree)
    assert runner.invoke(app, ["store", "specs", "--overwrite"]).exit_code == 0
    assert (state_dir / "unsaved" / "notes.md").read_text() == "notes\n"
    assert kept.read_text() == "new\n"


@pytest.mark.real_removal_measure
def test_a_spec_folder_that_cannot_be_looked_up_still_gets_its_command(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch, no_logs: None,
) -> None:
    """O29. The same broken manifest can be why the hook failed. Leaving the
    command out would tell the user everything else is saved when it isn't."""
    repo = _worktree(tmp_path)
    monkeypatch.setattr("wfctl.session.check_unsaved", _raise(RuntimeError("disk on fire")))
    monkeypatch.setattr("wfctl.cli.resolve_spec_dir", _raise(ValueError("bad manifest")))
    _breaks(monkeypatch, "raises")

    code, out = _remove(repo)

    assert code == 1, out
    assert f"cd {repo.worktree} && wfctl store specs --overwrite" in out


@pytest.mark.real_removal_measure
def test_an_earlier_measurement_does_not_pass_for_this_one(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch, no_logs: None,
) -> None:
    """C11 (O9). The earlier files are valid and match each other, so only their
    time shows that nothing was written now."""
    import wfctl.evidence._measure._saved as saving

    repo = _worktree(tmp_path)
    folder = _private(repo.main, repo.branch)
    assert _remove(repo)[0] == 0
    monkeypatch.setattr(f"{_COLLECT}.collect", lambda *_a, **_k: types.SimpleNamespace(folder=folder))
    later = saving.datetime.now(saving.timezone.utc).replace(year=2100)
    monkeypatch.setattr(saving, "datetime", types.SimpleNamespace(now=lambda _tz: later))

    code, out = _remove(repo)

    assert code == 1, out
    assert "(measurement-records.jsonl is from an earlier run)" in out


def _git_fails(monkeypatch: pytest.MonkeyPatch, tmp_path: Path, on: str) -> None:
    """Put a git ahead of the real one that exits 128 for the calls `on` names,
    as git does for a folder it doesn't trust or a HEAD it can't read."""
    import shutil

    real = shutil.which("git")
    folder = tmp_path / "failing-git"
    folder.mkdir()
    (folder / "git").write_text(
        f'#!/bin/sh\nfor a in "$@"; do case "$a" in {on}) echo "fatal: detected dubious ownership" >&2;'
        f' exit 128;; esac; done\nexec {real} "$@"\n')
    (folder / "git").chmod(0o755)
    monkeypatch.setenv("PATH", f"{folder}:{os.environ['PATH']}")


@pytest.mark.real_removal_measure
@pytest.mark.parametrize("how", ["every-branch-call", "symbolic-ref", "no-git", "broken-head", "missing-commit"])
def test_a_worktree_whose_branch_git_cannot_say_is_kept(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch, no_logs: None, how: str,
) -> None:
    """O9. wfctl read a failing git as a worktree on no branch, said there was
    nothing to measure, and let the removal delete it. In one case it saved the
    measurement under the name `detached`, where nobody would look."""
    repo = _worktree(tmp_path)
    head = Path(_git(repo.worktree, "rev-parse", "--absolute-git-dir").strip()) / "HEAD"
    with monkeypatch.context() as broken:
        if how == "every-branch-call":
            _git_fails(broken, tmp_path, "--show-current|symbolic-ref")
        elif how == "symbolic-ref":
            _git_fails(broken, tmp_path, "symbolic-ref")
        elif how == "no-git":
            (tmp_path / "empty").mkdir()
            broken.setenv("PATH", str(tmp_path / "empty"))
        elif how == "broken-head":
            head.write_text("not a ref\n")
        else:
            head.write_text("1" * 40 + "\n")
        code, out = _remove(repo)

    assert code == 1, out
    assert "✗ removal stopped: wfctl couldn't tell which branch this worktree is on (" in out
    assert "nothing to measure" not in out
    assert "continuing so the removal is not blocked" not in out
    assert not _private(repo.main, "detached").exists()
    last = out.rstrip().splitlines()[-2]  # the one after it says a tmux window stays
    assert f"git -C {repo.worktree} status" in out
    assert f"wfctl archive unsaved {repo.worktree}" in out
    assert last.split() == ["Remove", "anyway:", "git", "worktree", "remove", "--force", str(repo.worktree)]


def test_only_a_confirmed_answer_from_git_reads_as_no_branch(tmp_path: Path) -> None:
    """The two answers git can confirm. Anything else has to raise, since a
    caller that took it for "no branch" would delete a branch's measurement."""
    from wfctl.core import BranchUnknown, checked_out_branch

    repo = make_repo(tmp_path)
    assert checked_out_branch(repo.worktree) == repo.branch
    _git(repo.worktree, "checkout", "--detach", "-q")
    assert checked_out_branch(repo.worktree) is None
    with pytest.raises(BranchUnknown):
        checked_out_branch(tmp_path)


@pytest.mark.real_removal_measure
@pytest.mark.parametrize("named", [False, True], ids=["from-git", "WFCTL_BRANCH"])
def test_a_worktree_inside_the_main_checkout_that_lost_its_git_file_is_kept(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch, no_logs: None, named: bool,
) -> None:
    """Git looks in the folders above when a worktree has no `.git` file, so it
    answered for the main checkout. The hook measured `main`, said nothing of the
    worktree's own files, and let the removal go on (security review s1 and s2
    on #1384)."""
    repo = _worktree(tmp_path)
    nested = repo.main / "wt" / "77-nested"
    with (repo.main / ".git" / "info" / "exclude").open("a") as exclude:
        exclude.write("wt/\n")
    _git(repo.main, "worktree", "add", "-q", "-b", "77-nested", str(nested))
    (nested / "notes.md").write_text("notes\n")
    (nested / ".git").unlink()
    if named:
        monkeypatch.setenv("WFCTL_BRANCH", "77-nested")

    code, out = _remove(Repo(remote=repo.remote, main=repo.main, worktree=nested, branch="77-nested"))

    assert code == 1, out
    assert "✗ removal stopped: wfctl couldn't tell which branch this worktree is on (" in out
    assert f"Git answers for {repo.main}" in out
    assert "measured main" not in out
    assert (nested / "notes.md").read_text() == "notes\n"


def test_a_worktree_inside_the_main_checkout_is_read_as_its_own(tmp_path: Path) -> None:
    """The check for a lost `.git` file compares folders, so it must not refuse an
    intact worktree in the same place, or one reached through a link."""
    from wfctl.core import checked_out_branch

    repo = make_repo(tmp_path)
    nested = repo.main / "wt" / "77-nested"
    _git(repo.main, "worktree", "add", "-q", "-b", "77-nested", str(nested))
    (tmp_path / "link").symlink_to(nested)

    assert checked_out_branch(nested) == "77-nested"
    assert checked_out_branch(tmp_path / "link") == "77-nested"
    _git(nested, "checkout", "--detach", "-q")
    assert checked_out_branch(nested) is None


@pytest.mark.real_removal_measure
@pytest.mark.parametrize("layout", ["plain-folder", "no-main-checkout", "save-on-remove"])
def test_an_older_measurement_copied_to_unsaved_stays_on_this_machine(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch, no_logs: None, layout: str,
) -> None:
    """C33, for O30. An older wfctl left measurements in spec folders, and the
    removal copies some of those folders into the state repository. The copy
    has to stay, since it can be the only one, and no push may carry it."""
    if layout == "no-main-checkout":
        worktree = make_bare_worktree(tmp_path)
        repo = Repo(remote=tmp_path, main=tmp_path, worktree=worktree, branch="40-feature")
        _tracker(worktree, *_NO_LABEL)
    else:
        repo = _worktree(tmp_path)
    old = {
        "plain-folder": tmp_path / "outside-specs" / repo.branch,
        "no-main-checkout": repo.worktree / "specs" / repo.branch,
        "save-on-remove": repo.worktree / "scratch",
    }[layout]
    old.mkdir(parents=True)
    # Empty but for its header, as a branch with nothing to count leaves it.
    (old / "measurement-records.jsonl").write_text(_records_header())
    (old / "measurement.json").write_text("{}\n")
    (old / "notes.md").write_text("n\n")
    if layout == "plain-folder":
        monkeypatch.setenv("WFCTL_SPEC_DIR", str(old.parent))
    if layout == "save-on-remove":
        (repo.worktree / "wfctl.json").write_text('{"save_on_remove": ["scratch/"]}')
    state = resolve_agent_dir(repo.worktree, repo.branch)
    state_remote = _state_repo(tmp_path, state)

    code, out = _remove(repo)

    assert code == 0, out
    kept = state / "unsaved" / (repo.branch if layout == "plain-folder"
                                else old.relative_to(repo.worktree))
    assert (kept / "measurement.json").read_text() == "{}\n"
    pushed = _git(state_remote, "ls-tree", "-r", "--name-only", "main")
    assert f"{kept.relative_to(tmp_path / 'state')}/notes.md" in pushed
    assert _on_remote(state_remote, "main") == []


def _records_header() -> str:
    import json

    from wfctl.evidence._measure._records import FORMAT

    return json.dumps({"format": FORMAT, "skipped": {}}) + "\n"


# --- The removal sends the measurement to the private repository -------------


@pytest.mark.real_removal_measure
def test_a_removal_sends_the_measurement_to_the_private_repository(
    tmp_path: Path, state_dir: Path, no_logs: None,
) -> None:
    """C18 (O15), through the hook."""
    repo = _worktree(tmp_path)
    private, remote = with_remote(tmp_path, "notes")
    set_private_repo(repo.main, private)

    code, out = _remove(repo)

    assert code == 0, out
    assert sent_to(remote) == {f"measurements/main/{repo.branch}/{name}" for name in MEASUREMENT}
    assert f"✓ measured {repo.branch}, saved and sent to the private repository" in out


@pytest.mark.real_removal_measure
@pytest.mark.parametrize("problem", ["push-fails", "raises", "not-text", "refused", "another-checkout"])
def test_a_measurement_that_could_not_be_sent_does_not_stop_the_removal(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch, no_logs: None, problem: str,
) -> None:
    """C19 and C41 (O17), through the hook. The measurement is safe on this
    machine by then, so a network or a setting that's wrong can't be what
    strands a worktree or costs its untracked files."""
    repo = _worktree(tmp_path)
    (repo.worktree / "notes.md").write_text("notes\n")
    private, remote = with_remote(tmp_path, "notes")
    set_private_repo(repo.main, private)
    reason = "unreachable"
    if problem == "push-fails":
        remote.rename(tmp_path / "away.git")
    elif problem == "raises":
        monkeypatch.setattr("wfctl.evidence._measure._publish.publish", _raise(RuntimeError("disk on fire")))
        reason = "disk on fire"
    elif problem == "not-text":
        set_private_repo(repo.main, 7)
        reason = "measurement_repo"
    elif problem == "refused":
        set_private_repo(repo.main, repo.main)
        reason = "it's the code repository"
    else:
        marks = _private(repo.main, repo.branch) / ".written-by"
        marks.mkdir(parents=True)
        (marks / "another-1").write_text("/home/someone/oss/main\n")
        reason = "another checkout"

    code, out = _remove(repo)

    assert code == 0, out
    line = next((ln for ln in out.splitlines() if "saved on this machine but not sent (" in ln), "")
    assert line.startswith(f"⚠ measured {repo.branch}, "), out
    assert reason in line
    # The command never sends a measurement two checkouts wrote to.
    assert ("    run `wfctl store measurements` to send it" in out) is (problem != "another-checkout")
    if problem == "another-checkout":
        assert f"    it stays in {_private(repo.main, repo.branch)}" in out
    assert _is_saved(_private(repo.main, repo.branch))
    assert (state_dir / "unsaved" / "notes.md").read_text() == "notes\n"


@pytest.mark.real_removal_measure
def test_the_hook_does_not_send_what_the_cleanup_already_sent(
    tmp_path: Path, state_dir: Path, monkeypatch: pytest.MonkeyPatch, no_logs: None,
) -> None:
    """C43 (O38). The cleanup has just reported what it sent, and a second try
    could add a minute of waiting on a network that's down."""
    repo = _worktree(tmp_path)
    assert _remove(repo)[0] == 0
    private, remote = with_remote(tmp_path, "notes")
    set_private_repo(repo.main, private)
    monkeypatch.setenv("WFCTL_MEASURED", repo.branch)

    code, out = _remove(repo)

    assert code == 0, out
    assert sent_to(remote) == set()
    assert "measured" not in out
