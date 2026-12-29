"""The spec store: its layout, which spec dirs are not stored, and the store.

Every fixture here builds a bare remote and its clones under `tmp_path` with
real git, because each claim this module makes is a claim about what git does
to a shared checkout, and a stub would only repeat the claim back.
"""

from __future__ import annotations

import fcntl
import json
import os
import re
import subprocess
import threading
import time
import types
from pathlib import Path

import pytest

from tests.conftest import git_repo, use_state_folder
from wfctl import _spec_store


def _git(cwd: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(cwd), *args], check=True, capture_output=True, text=True
    ).stdout


def _clone(remote: Path, path: Path) -> Path:
    """A clone of `remote` at `path` that can commit.

    `git clone` copies no identity, and CI has no global one, so the committer
    is set here the way `init_git` sets it in `conftest.py`.
    """
    subprocess.run(["git", "clone", str(remote), str(path)], check=True, capture_output=True)
    for key, val in (("user.email", "test@test.com"), ("user.name", "Test")):
        _git(path, "config", key, val)
    return path


def _remote_and_clones(tmp_path: Path) -> tuple[Path, Path, Path]:
    """A bare remote on `specs-trunk` and two clones of it, `here` and `there`.

    The remote starts with two folders, `100/spec.md` and `200/tasks.md`, the
    shape of two branches that have each stored once. Both clones track
    `origin/specs-trunk`, which is the layout a spec store has on two machines.
    """
    remote = tmp_path / "remote.git"
    subprocess.run(
        ["git", "init", "--bare", "--initial-branch=specs-trunk", str(remote)],
        check=True, capture_output=True,
    )
    there = _clone(remote, tmp_path / "there")
    for folder, name in (("100", "spec.md"), ("200", "tasks.md")):
        (there / folder).mkdir()
        (there / folder / name).write_text(f"{folder} as first stored\n")
    _git(there, "add", "-A")
    _git(there, "commit", "-m", "specs: first store")
    _git(there, "push", "-u", "origin", "specs-trunk")
    here = _clone(remote, tmp_path / "here")
    return remote, here, there


def _snapshot(folder: Path) -> dict[str, bytes]:
    return {
        str(p.relative_to(folder)): p.read_bytes()
        for p in sorted(folder.rglob("*")) if p.is_file()
    }


def test_merge_abort_leaves_another_branchs_edits_alone(tmp_path: Path) -> None:
    """The assumption `store-specs-merges-before-push.md` rests on, checked
    against git before any store code relies on it.

    The store aborts a conflicted merge in a checkout other branches are using.
    If `git merge --abort` reset their edits along with the conflict, a store
    in one folder would silently throw away another branch's unstored work,
    and the record's decision to merge rather than stop would have to be
    reopened.
    """
    _, here, there = _remote_and_clones(tmp_path)

    (here / "100" / "spec.md").write_text("100 as edited here\n")
    _git(here, "commit", "-am", "specs(100): here")
    (there / "100" / "spec.md").write_text("100 as edited there\n")
    _git(there, "commit", "-am", "specs(100): there")
    _git(there, "push")

    (here / "200" / "tasks.md").write_text("200 with a task ticked off\n")
    (here / "200" / "notes.md").write_text("200, not stored yet\n")
    before = _snapshot(here / "200")
    status_before = _git(here, "status", "--porcelain", "--", "200")

    _git(here, "fetch")
    merge = subprocess.run(
        ["git", "-C", str(here), "merge", "--no-edit", "@{u}"], capture_output=True, text=True
    )
    assert merge.returncode != 0, "the fixture was meant to conflict in 100/"
    assert (here / ".git" / "MERGE_HEAD").exists()

    _git(here, "merge", "--abort")

    assert not (here / ".git" / "MERGE_HEAD").exists()
    assert _snapshot(here / "200") == before
    assert _git(here, "status", "--porcelain", "--", "200") == status_before
    assert (here / "100" / "spec.md").read_text() == "100 as edited here\n"


@pytest.mark.parametrize("url", [
    "git@github.com:aamarin/wfctl-specs.git",
    "https://github.com/aamarin/wfctl-specs.git",
    "/Users/dev/project-specs.git",
    "../remote.git",
])
def test_a_store_in_a_test_refuses_a_remote_outside_the_tests_tmp_path(url: str) -> None:
    """A test that forgets `WFCTL_SPEC_DIR` would otherwise store into the
    developer's real spec store and push fixture commits to its remote.

    A local path outside `tmp_path` is refused as well as a network URL,
    because the developer's spec store can be a local bare repository too. A
    relative path is refused because git resolves it against the checkout,
    not against this process's working directory.
    """
    from wfctl import _spec_store

    with pytest.raises(pytest.fail.Exception, match="not under the test's tmp_path"):
        _spec_store.check_remote(url)


def test_a_store_in_a_test_reaches_a_remote_under_its_own_tmp_path(tmp_path: Path) -> None:
    """The other half of the guard: without it, a guard that refused every URL
    would pass the test above and fail every store test for the wrong reason."""
    from wfctl import _spec_store

    _spec_store.check_remote(str(tmp_path / "remote.git"))
    _spec_store.check_remote(f"file://{tmp_path / 'remote.git'}")


def test_the_spec_store_and_the_guard_keep_an_inherited_git_dir(monkeypatch: pytest.MonkeyPatch) -> None:
    """The worktree guard decides whether a command reaches the spec root with
    reads that run through `quiet_env`, and the agent's own git command obeys
    an inherited `GIT_DIR`. #982 once dropped the variable in `quiet_env`, and
    the guard then judged one repository while git wrote to another. It then
    dropped it in `Git` alone, and the spec store decided with the variable
    and committed without it. The security reviewers found both, so only the
    state store drops it, and the spec store reads and writes as one."""
    from wfctl import _spec_store

    monkeypatch.setenv("GIT_DIR", "/elsewhere/.git")

    assert _spec_store.quiet_env().get("GIT_DIR") == "/elsewhere/.git"
    assert _spec_store.Git("/nowhere").env.get("GIT_DIR") == "/elsewhere/.git"
    assert "GIT_DIR" not in _spec_store.Git("/nowhere", strip_location=True).env


@pytest.mark.real_remote
def test_the_real_remote_check_lets_every_url_through() -> None:
    """Outside the suite the store pushes wherever the spec store's upstream
    points. A check left in the shipped code would refuse every real push."""
    from wfctl import _spec_store

    assert _spec_store.check_remote("git@github.com:aamarin/wfctl-specs.git") is None


def _worktree(project: Path, path: Path, *options: str, start: str = "") -> Path:
    _git(project, "worktree", "add", *options, str(path), *([start] if start else []))
    return path


def _project_with_remote(tmp_path: Path) -> tuple[Path, Path]:
    """The code repository and the bare remote its spec store pushes to.

    The remote is the one `_remote_and_clones` builds, with `specs-trunk`
    already holding two folders, and the code repository has it as `origin`,
    which is pfms's shape: the spec store is a worktree of the code
    repository, on a branch that tracks `origin/specs-trunk`.
    """
    remote, _, _ = _remote_and_clones(tmp_path)
    project = git_repo(tmp_path / "project")
    _git(project, "remote", "add", "origin", str(remote))
    _git(project, "fetch", "origin")
    return project, remote


def test_a_worktree_tracking_the_spec_branch_is_a_store(tmp_path: Path) -> None:
    """pfms's layout, and the one kind the store pushes from. The upstream is
    carried so the output can name `origin/specs-trunk` without asking again."""
    project, _ = _project_with_remote(tmp_path)
    store = _worktree(project, tmp_path / "project-specs", "-b", "specs-trunk",
                      start="origin/specs-trunk")

    found = _spec_store.layout(store, project)

    assert found == _spec_store.Layout("store", str(store), "origin", "origin/specs-trunk")


def test_a_clone_of_its_own_with_an_upstream_is_a_store(tmp_path: Path) -> None:
    """A spec store in a repository of its own passes on the repository alone,
    whatever branch it has checked out, the same as the guard lets it commit."""
    _, here, _ = _remote_and_clones(tmp_path)
    project = git_repo(tmp_path / "project")

    assert _spec_store.layout(here, project).kind == "store"


def test_a_store_branch_with_no_upstream_is_store_no_upstream(tmp_path: Path) -> None:
    """It takes commits and has nowhere to push them, which the store has to
    say rather than report a push that never happened."""
    project = git_repo(tmp_path / "project")
    store = _worktree(project, tmp_path / "project-specs", "-b", "specs-trunk")

    assert _spec_store.layout(store, project) == _spec_store.Layout(
        "store_no_upstream", str(store)
    )


@pytest.mark.parametrize("shape", ["clone", "worktree"])
def test_a_spec_store_with_a_detached_head_is_detached(tmp_path: Path, shape: str) -> None:
    """The first draft of `layout` read a detached clone as
    `store_no_upstream`, so the store would have committed onto no branch.
    The second read it as `unmanaged`, and a detached worktree of the code
    repository as `in_repo`, so the store said "inside the code repository"
    about a folder outside it and the pass read `skipped`."""
    if shape == "clone":
        _, store, _ = _remote_and_clones(tmp_path)
        project = git_repo(tmp_path / "project")
    else:
        project, _ = _project_with_remote(tmp_path)
        store = _worktree(project, tmp_path / "project-specs", "-b", "specs-trunk",
                          start="origin/specs-trunk")
    _git(store, "checkout", "--detach")

    assert _spec_store.layout(store, project) == _spec_store.Layout("detached", str(store))


def test_a_detached_spec_store_fails_the_store_and_commits_nothing(tmp_path: Path) -> None:
    """A commit there sits on no branch, so nothing pushes it. Exit 0 with
    "not backed up" told a script there was nothing to do, when a person
    only has to check the branch out again."""
    env = _store_setup(tmp_path)
    _git(env.here, "checkout", "--detach")
    head = _git(env.here, "rev-parse", "HEAD")
    _write(env.spec_dir, "spec.md")

    result = _store(env)

    assert result.outcome == "git_failed"
    assert result.exit_code == 1
    assert _git(env.here, "rev-parse", "HEAD") == head
    assert _spec_store.report_lines(result) == [
        "✗ store failed: the spec store has no branch checked out",
        f"    check out its branch in {env.here}, then run `wfctl store specs` again",
    ]


def test_git_missing_from_path_raises_rather_than_reading_unmanaged(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """`unmanaged` is a layout a repository chooses, and the pass reads it
    `skipped`. A machine with no git read that way finished `implement` with
    nothing stored and no word about why."""
    _, here, _ = _remote_and_clones(tmp_path)
    project = git_repo(tmp_path / "project")
    monkeypatch.setenv("PATH", str(tmp_path / "no-git-here"))

    with pytest.raises(OSError):
        _spec_store.layout(here, project)
    result = _spec_store.store(here / "100", BRANCH, project)

    assert result.outcome == "git_failed"
    assert "git" in (result.message or "")


def test_the_default_specs_folder_is_in_repo(tmp_path: Path) -> None:
    """`<repo>/specs` is the default spec root. A commit there lands on the
    feature branch, so the store must never make one."""
    project = git_repo(tmp_path / "project")
    (project / "specs").mkdir()

    assert _spec_store.layout(project / "specs", project).kind == "in_repo"


def test_a_worktree_on_the_codes_own_branch_is_in_repo(tmp_path: Path) -> None:
    """The case the top-of-checkout test alone lets through. The root is the
    top of its own worktree, but that worktree has the main checkout's branch,
    so a commit there lands on the code's history."""
    project = git_repo(tmp_path / "project")
    branch = _git(project, "symbolic-ref", "--short", "HEAD").strip()
    store = _worktree(project, tmp_path / "project-specs", "--force", start=branch)

    assert _spec_store.layout(store, project).kind == "in_repo"


def test_the_code_checkout_itself_is_in_repo(tmp_path: Path) -> None:
    """`"spec_root": "."` names the code checkout. `owns_branch` leaves the
    root's own worktree out of the branches already taken, so the checkout's
    branch looked unique to it and `layout` read it as a store. What the store
    then did is pinned by the linked-worktree store test below."""
    project = git_repo(tmp_path / "project")

    assert _spec_store.layout(project, project).kind == "in_repo"


def test_the_main_checkout_named_from_a_linked_worktree_is_in_repo(tmp_path: Path) -> None:
    """A relative `spec_root` is anchored to the manifest that declares it, and
    `install-skills` records it in the main checkout's. So from a feature
    worktree `"."` names the main checkout, not the worktree the store runs
    in. The check against the caller's own top missed it, `main` was held by
    no other worktree, and the store committed onto `main` and pushed it."""
    project = git_repo(tmp_path / "project")
    feature = _worktree(project, tmp_path / "project-42", "-b", "42-feature")

    assert _spec_store.layout(project, feature).kind == "in_repo"


def test_the_main_checkout_never_owns_a_branch(tmp_path: Path) -> None:
    """No other worktree has `main` checked out, so `owns_branch` read the main
    checkout as a store from any feature worktree. `layout` turned it away
    before asking, and the guard did not, so the guard vouched for a commit
    onto `main` and only an unrelated rule refused it (#603)."""
    project = git_repo(tmp_path / "project")
    feature = _worktree(project, tmp_path / "project-42", "-b", "42-feature")
    store = _worktree(project, tmp_path / "project-specs", "-b", "specs-trunk")

    assert not _spec_store.owns_branch(str(project), str(feature))
    assert _spec_store.owns_branch(str(store), str(feature))


def test_a_worktree_listing_git_cannot_give_owns_no_branch(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """With no listing, no branch is taken, so every branch read as one nobody
    else had and a store answered yes. The guard reads this before it lets a
    commit through, so an unanswered listing has to answer no."""
    project = git_repo(tmp_path / "project")
    feature = _worktree(project, tmp_path / "project-42", "-b", "42-feature")
    store = _worktree(project, tmp_path / "project-specs", "-b", "specs-trunk")
    read = _spec_store._read
    monkeypatch.setattr(
        _spec_store, "_read",
        lambda cwd, *args: None if args[:1] == ("worktree",) else read(cwd, *args),
    )

    assert not _spec_store.owns_branch(str(store), str(feature))


def test_a_store_from_a_linked_worktree_never_commits_on_the_main_checkout(
    tmp_path: Path,
) -> None:
    """The outcome the two tests above exist for: with the main checkout as the
    spec root, nothing is committed and the code's branch does not move."""
    project = git_repo(tmp_path / "project")
    feature = _worktree(project, tmp_path / "project-42", "-b", "42-feature")
    _write(project / "42-feature", "spec.md")
    head = _git(project, "rev-parse", "HEAD")

    result = _spec_store.store(project / "42-feature", "42-feature", feature)

    assert result.outcome == "not_applicable"
    assert _git(project, "rev-parse", "HEAD") == head


def test_a_folder_one_level_inside_a_store_is_not_a_store(tmp_path: Path) -> None:
    """It passes `owns_branch`, since git there finds the store's branch, and a
    commit from it would still take in the whole store. FR-010's
    top-of-checkout test is what turns it away."""
    project, _ = _project_with_remote(tmp_path)
    store = _worktree(project, tmp_path / "project-specs", "-b", "specs-trunk",
                      start="origin/specs-trunk")

    assert _spec_store.layout(store / "100", project).kind not in ("store", "store_no_upstream")


@pytest.mark.parametrize("where", ["plain", "missing", "nested"])
def test_a_folder_git_does_not_tie_to_the_code_is_unmanaged(tmp_path: Path, where: str) -> None:
    """A plain folder has no repository to commit in. A folder nested in some
    other repository has one, and a commit there would land on that
    repository's branch, which the store has no business writing to."""
    project = git_repo(tmp_path / "project")
    if where == "nested":
        root = git_repo(tmp_path / "other") / "specs"
        root.mkdir()
    else:
        root = tmp_path / "specs"
        if where == "plain":
            root.mkdir()

    assert _spec_store.layout(root, project) == _spec_store.Layout("unmanaged", str(root))


def test_a_new_untracked_spec_dir_counts_each_file(tmp_path: Path) -> None:
    """`--untracked-files=all` is what makes a new spec dir count its files.
    Without it git prints one line for the directory, and a branch that wrote
    four files would read as one."""
    _, here, _ = _remote_and_clones(tmp_path)
    new = here / "359-push-specs-to-trunk"
    (new / "checklists").mkdir(parents=True)
    for name in ("spec.md", "plan.md", "tasks.md", "checklists/requirements.md"):
        (new / name).write_text("x\n")

    found = _spec_store.unstored(here, ["."])

    assert found == [_spec_store.Unstored("359-push-specs-to-trunk", 4, False)]
    assert _spec_store.describe(found[0]) == "uncommitted: 4 files"


def test_a_commit_the_upstream_lacks_reads_unpushed(tmp_path: Path) -> None:
    """A store that committed and could not push leaves the spec dir looking
    clean to `git status`. Only the comparison with `@{u}` shows it is not on
    the remote."""
    _, here, _ = _remote_and_clones(tmp_path)
    (here / "100" / "spec.md").write_text("100 edited\n")
    _git(here, "commit", "-am", "specs(100): store spec.md")

    found = _spec_store.unstored(here, ["100"])

    assert found == [_spec_store.Unstored("100", 0, True)]
    assert _spec_store.describe(found[0]) == "committed, not pushed"


def test_an_unpushed_commit_and_new_edits_render_as_the_count(tmp_path: Path) -> None:
    """Both hold at once after a store that could not push and a session that
    kept writing. Committing is the next thing that has to happen, so the
    count is what prints."""
    _, here, _ = _remote_and_clones(tmp_path)
    (here / "100" / "spec.md").write_text("100 edited\n")
    _git(here, "commit", "-am", "specs(100): store spec.md")
    (here / "100" / "spec.md").write_text("100 edited again\n")
    (here / "100" / "plan.md").write_text("new\n")

    found = _spec_store.unstored(here, ["100"])

    assert found == [_spec_store.Unstored("100", 2, True)]
    assert _spec_store.describe(found[0]) == "uncommitted: 2 files"


def test_a_stored_spec_dir_is_not_listed(tmp_path: Path) -> None:
    """An empty list is how a caller learns everything is stored, so a spec dir
    whose commit reached the remote must not appear, and neither must one an
    unrelated folder's edits sit beside."""
    _, here, _ = _remote_and_clones(tmp_path)
    (here / "100" / "spec.md").write_text("100 edited\n")
    _git(here, "commit", "-am", "specs(100): store spec.md")
    _git(here, "push")
    (here / "200" / "tasks.md").write_text("200 edited\n")

    assert _spec_store.unstored(here, ["100"]) == []
    assert _spec_store.unstored(here, ["."]) == [_spec_store.Unstored("200", 1, False)]


def test_a_spec_dir_with_an_unusual_name_keeps_its_name(tmp_path: Path) -> None:
    """Without `-z`, git quotes a path holding a space or a non-ASCII
    character, and the opening quote would become part of the spec dir's
    name, which then matches no branch."""
    _, here, _ = _remote_and_clones(tmp_path)
    (here / "360-café").mkdir()
    (here / "360-café" / "spec.md").write_text("x\n")
    _git(here, "add", "-A")
    _git(here, "commit", "-m", "specs(360): store spec.md")
    (here / "361 two").mkdir()
    (here / "361 two" / "spec.md").write_text("x\n")

    assert _spec_store.unstored(here, ["."]) == [
        _spec_store.Unstored("360-café", 0, True),
        _spec_store.Unstored("361 two", 1, False),
    ]


def test_a_store_with_no_upstream_reports_only_uncommitted_files(tmp_path: Path) -> None:
    """With nothing to compare against, every commit would read as unpushed,
    and no command could ever clear it."""
    store = git_repo(tmp_path / "store")
    (store / "100").mkdir()
    (store / "100" / "spec.md").write_text("x\n")
    _git(store, "add", "-A")
    _git(store, "commit", "-m", "specs(100): store spec.md")
    (store / "200").mkdir()
    (store / "200" / "spec.md").write_text("x\n")

    assert _spec_store.unstored(store, ["."]) == [_spec_store.Unstored("200", 1, False)]


def test_a_file_at_the_top_of_the_store_is_not_a_spec_dir(tmp_path: Path) -> None:
    """The real store tracks a `.gitignore` at its top. An edit to it was
    listed as a spec dir named `.gitignore`, which failed `check specs` with
    nothing `store specs` would ever commit to clear it."""
    _, here, _ = _remote_and_clones(tmp_path)
    (here / ".gitignore").write_text("*.tmp\n")
    _git(here, "add", ".gitignore")
    _git(here, "commit", "-m", "ignore temp files")
    (here / "README.md").write_text("specs\n")
    (here / "200" / "tasks.md").write_text("200 edited\n")

    assert _spec_store.unstored(here, ["."]) == [_spec_store.Unstored("200", 1, False)]


def test_a_staged_rename_counts_in_both_folders(tmp_path: Path) -> None:
    """`-z` prints a rename as two paths, the new one first. Reading only the
    first would miss that the old folder lost a file, and that folder's store
    would never commit the deletion."""
    _, here, _ = _remote_and_clones(tmp_path)
    _git(here, "mv", "100/spec.md", "200/spec.md")

    assert _spec_store.unstored(here, ["."]) == [
        _spec_store.Unstored("100", 1, False),
        _spec_store.Unstored("200", 1, False),
    ]


BRANCH = "359-push-specs-to-trunk"


def _store_setup(tmp_path: Path) -> types.SimpleNamespace:
    """A spec store with an upstream, a code repository beside it, and an
    empty spec dir for `BRANCH` in the store.

    The store is `here` from `_remote_and_clones`, a clone of its own, so it
    reads `store` against the code repository. `there` is the second machine,
    which the tests use to move the remote.
    """
    remote, here, there = _remote_and_clones(tmp_path)
    project = git_repo(tmp_path / "project")
    spec_dir = here / BRANCH
    spec_dir.mkdir()
    return types.SimpleNamespace(
        remote=remote, here=here, there=there, project=project, spec_dir=spec_dir,
    )


def _write(folder: Path, *names: str, text: str = "x\n") -> None:
    for name in names:
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)


def _store(env: types.SimpleNamespace, branch: str = BRANCH) -> _spec_store.StoreResult:
    folder = env.here / branch
    return _spec_store.store(folder, branch, env.project)


def _remote_files(remote: Path) -> set[str]:
    return set(_git(remote, "ls-tree", "-r", "--name-only", "specs-trunk").split())


def _move_remote_away(env: types.SimpleNamespace) -> Path:
    away = env.remote.with_name("remote-away.git")
    env.remote.rename(away)
    return away


def test_the_commit_holds_only_this_folder_and_another_staged_path_stays_staged(
    tmp_path: Path,
) -> None:
    """FR-001. The spec store is shared, and another branch may have staged a
    file there. A plain `git commit` would carry that file into this branch's
    commit, and a store that reset the index would throw the staging away."""
    env = _store_setup(tmp_path)
    (env.here / "200" / "tasks.md").write_text("200 with a task ticked off\n")
    _git(env.here, "add", "200/tasks.md")
    _write(env.spec_dir, "spec.md", "plan.md")

    result = _store(env)

    assert result.outcome == "stored"
    committed = _git(env.here, "show", "--name-only", "--format=", "HEAD").split()
    assert committed == [f"{BRANCH}/plan.md", f"{BRANCH}/spec.md"]
    assert _git(env.here, "diff", "--cached", "--name-only").split() == ["200/tasks.md"]


def test_a_moved_remote_is_merged_and_pushed(tmp_path: Path) -> None:
    """`store-specs-merges-before-push.md`: the remote moves every time another
    machine stores, so a store that stopped on a moved remote would stop on
    the ordinary case."""
    env = _store_setup(tmp_path)
    (env.there / "100" / "spec.md").write_text("100 as edited there\n")
    _git(env.there, "commit", "-am", "specs(100): there")
    _git(env.there, "push")
    _write(env.spec_dir, "spec.md")

    result = _store(env)

    assert result.outcome == "stored"
    assert f"{BRANCH}/spec.md" in _remote_files(env.remote)
    assert _git(env.remote, "show", "specs-trunk:100/spec.md") == "100 as edited there\n"
    parents = _git(env.here, "rev-list", "--parents", "-n", "1", "HEAD").split()
    assert len(parents) == 3, "the store merges rather than rebasing"


def test_a_deleted_file_is_committed_as_a_deletion(tmp_path: Path) -> None:
    """`git commit -- <dir>` builds its commit from the paths it is given, and
    a file already gone from the working tree is one a careless pathspec
    leaves behind on the remote."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md", "notes.md")
    assert _store(env).outcome == "stored"
    (env.spec_dir / "notes.md").unlink()

    result = _store(env)

    assert result.outcome == "stored"
    assert result.files == ("notes.md",)
    assert f"{BRANCH}/notes.md" not in _remote_files(env.remote)
    assert f"{BRANCH}/spec.md" in _remote_files(env.remote)


def test_an_already_stored_spec_dir_creates_no_commit(tmp_path: Path) -> None:
    """FR-009. The pass names `/store-specs` once per finished `implement`, and
    a store that committed an empty change each time would fill the spec
    store's history with commits that say nothing."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md")
    _store(env)
    head = _git(env.here, "rev-parse", "HEAD")

    result = _store(env)

    assert result.outcome == "already_stored"
    assert _git(env.here, "rev-parse", "HEAD") == head


def _exclude_logs_here(env: types.SimpleNamespace) -> None:
    """A rule only this clone has, as `.git/info/exclude` and a global excludes
    file are. No other machine's store reads it."""
    exclude = env.here / ".git" / "info" / "exclude"
    exclude.parent.mkdir(exist_ok=True)
    exclude.write_text("*.log\n")


NOTE = "ℹ {} not stored, ignored by this machine's git excludes: {}"


def test_a_file_this_machines_excludes_hide_is_named_and_never_pushed(tmp_path: Path) -> None:
    """A personal rule leaves a file out of `git add` and out of `git status`,
    so the store printed "stored" for the dir with nothing to say that one file
    stayed behind, and another machine's store would have kept it. The file is
    still not pushed, since the rule is the person's own; the store says so."""
    env = _store_setup(tmp_path)
    _exclude_logs_here(env)
    _write(env.spec_dir, "spec.md", "notes.log")

    result = _store(env)

    assert result.outcome == "stored"
    assert result.ignored == ("notes.log",)
    assert f"{BRANCH}/notes.log" not in _remote_files(env.remote)
    assert _spec_store.report_lines(result)[-1] == NOTE.format("1 file", "notes.log")


def test_a_spec_dir_holding_only_hidden_files_is_already_stored_and_says_so(
    tmp_path: Path,
) -> None:
    """The case that read as complete: nothing to commit, so `already_stored`,
    for a dir whose only file was never stored."""
    env = _store_setup(tmp_path)
    _exclude_logs_here(env)
    _write(env.spec_dir, "notes.log")

    result = _store(env)

    assert result.outcome == "already_stored"
    assert result.exit_code == 0
    assert _spec_store.report_lines(result)[1:] == [NOTE.format("1 file", "notes.log")]


def test_a_file_the_stores_committed_gitignore_hides_is_not_named(tmp_path: Path) -> None:
    """The real store's `.gitignore` lists `.DS_Store`, and 15 of its spec dirs
    hold one. Every store of those would end with a line about a rule the
    store's owners wrote and share, which teaches the reader to skip the line
    that matters."""
    env = _store_setup(tmp_path)
    (env.here / ".gitignore").write_text("*.log\n")
    _git(env.here, "add", ".gitignore")
    _git(env.here, "commit", "-m", "ignore logs")
    _write(env.spec_dir, "spec.md", "notes.log")

    result = _store(env)

    assert result.ignored == ()
    assert not any(line.startswith("ℹ") for line in _spec_store.report_lines(result))


def test_a_long_list_of_hidden_files_is_cut_the_way_the_subject_is(tmp_path: Path) -> None:
    """An ignored `.venv` or `node_modules` lists every file under it, and the
    wrapper asks for the output word for word."""
    env = _store_setup(tmp_path)
    _exclude_logs_here(env)
    _write(env.spec_dir, "spec.md", *(f"{n}.log" for n in "abcdefg"))

    result = _store(env)

    assert _spec_store.report_lines(result)[-1] == NOTE.format(
        "7 files", "a.log, b.log, c.log, d.log, e.log and 2 others",
    )


def test_the_note_ends_a_failed_outcome_too() -> None:
    """The note is added after the outcome's own lines, so a failure keeps its
    remedy and gains the note."""
    result = _spec_store.StoreResult(
        "push_refused", BRANCH, "spec", False, ignored=("notes.log",),
    )

    lines = _spec_store.report_lines(result)

    assert lines[0].startswith("✗ committed")
    assert lines[-1] == NOTE.format("1 file", "notes.log")


@pytest.mark.parametrize("names, subject", [
    (("spec.md",), "specs(359): store spec.md"),
    (("spec.md", "plan.md", "tasks.md"), "specs(359): store plan.md and 2 others"),
])
def test_the_subject_names_the_issue_and_the_files(
    tmp_path: Path, names: tuple[str, ...], subject: str,
) -> None:
    """FR-002. The existing commits on the spec branch start `specs(<issue>):`,
    and `git log --oneline` is how a person finds which branch stored what."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, *names)

    _store(env)

    assert _git(env.here, "log", "-1", "--format=%s").strip() == subject


def test_the_count_takes_in_files_from_an_earlier_unpushed_commit(tmp_path: Path) -> None:
    """Research R9. "Stored 3 files" has to mean the three files that just
    reached the remote, and two of them were committed by a store that could
    not push."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md", "plan.md")
    away = _move_remote_away(env)
    assert _store(env).outcome == "not_pushed"
    away.rename(env.remote)
    _write(env.spec_dir, "tasks.md")

    result = _store(env)

    assert result.outcome == "stored"
    assert result.files == ("plan.md", "spec.md", "tasks.md")
    # The subject names this commit's one file. Built from the count's list,
    # it read "store plan.md and 2 others" over a commit holding only tasks.md.
    assert _git(env.here, "log", "-1", "--format=%s").strip() == "specs(359): store tasks.md"


def _cli(monkeypatch: pytest.MonkeyPatch, spec_root: Path, project: Path,
         branch: str = BRANCH) -> tuple[int, str, Path]:
    """`wfctl store specs` run the way a session runs it, with every root
    pinned so nothing resolves the developer's own spec store."""
    from typer.testing import CliRunner

    from wfctl.cli import app

    state = use_state_folder(monkeypatch, project.parent / "state", project, branch)
    monkeypatch.setenv("WFCTL_SPEC_DIR", str(spec_root))
    monkeypatch.setenv("WFCTL_REPO_ROOT", str(project))
    monkeypatch.setenv("WFCTL_BRANCH", branch)
    result = CliRunner().invoke(app, ["store", "specs"])
    return result.exit_code, result.output, state


def _recorded_actions(state: Path) -> list[str]:
    events = state / "events.jsonl"
    if not events.exists():
        return []
    return [
        e["action"] for e in map(json.loads, events.read_text().splitlines())
        if e.get("event") == "notify-action"
    ]


def test_the_success_output_is_two_lines_counting_files(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """FR-008 and `contracts/cli.md`. The noun is asserted rather than "specs"
    being absent, because the same line names `origin/specs-trunk`, and the
    first draft counted "specs" where it meant files."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md", "plan.md")

    code, out, state = _cli(monkeypatch, env.here, env.project)

    sha = _git(env.here, "rev-parse", "--short", "HEAD").strip()
    assert code == 0
    assert out.splitlines() == [
        f"✓ stored 2 files → origin/specs-trunk ({sha})",
        "    plan.md, spec.md",
    ]
    assert _recorded_actions(state) == ["store-specs"]


def test_an_unreachable_remote_keeps_the_commit_and_reads_not_pushed(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """FR-006 and PR-007. The files are committed, so nothing is lost, and the
    spec dir is still not backed up, which is why this exits 1. The remedy
    line has to hold for a branch with nothing new to store, which pushes
    nothing, so it names the next store with files to push."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md", "plan.md")
    _move_remote_away(env)

    code, out, state = _cli(monkeypatch, env.here, env.project)

    assert code == 1
    assert out.splitlines() == [
        "⚠ committed 2 files, not pushed — origin/specs-trunk is unreachable",
        "    plan.md, spec.md",
        "    the next `wfctl store specs` with files to push sends it",
    ]
    assert _git(env.here, "log", "-1", "--format=%s").startswith("specs(359):")
    assert _spec_store.unstored(env.here, [BRANCH]) == [_spec_store.Unstored(BRANCH, 0, True)]
    assert _recorded_actions(state) == []


def test_the_next_store_from_another_branch_pushes_both_commits(tmp_path: Path) -> None:
    """`store-specs-merges-before-push.md`, decision 1. A push sends every
    local commit on the branch, so the commit an offline store left behind
    goes out with the next branch's."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md")
    away = _move_remote_away(env)
    assert _store(env).outcome == "not_pushed"
    away.rename(env.remote)
    _write(env.here / "360-other", "spec.md")

    result = _store(env, "360-other")

    assert result.outcome == "stored"
    assert result.files == ("spec.md",)
    assert {f"{BRANCH}/spec.md", "360-other/spec.md"} <= _remote_files(env.remote)
    assert _spec_store.unstored(env.here, ["."]) == []


def test_a_push_refused_after_the_merge_keeps_the_merge_commit(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Decision 3. The remote can move again between the merge and the push.
    The merge commit is the work the next run builds on, and a store that
    reset it would have to merge the same changes twice."""
    env = _store_setup(tmp_path)
    (env.there / "100" / "spec.md").write_text("100, first move\n")
    _git(env.there, "commit", "-am", "specs(100): first move")
    _git(env.there, "push")
    _write(env.spec_dir, "spec.md")

    real = subprocess.run
    moved = []

    def move_before_the_push(args: list[str], *a: object, **kw: object) -> object:
        if not moved and args[:1] == ["git"] and "push" in args and str(env.here) in args:
            moved.append(True)
            (env.there / "100" / "spec.md").write_text("100, second move\n")
            real(["git", "-C", str(env.there), "commit", "-qam", "second"], check=True, capture_output=True)
            real(["git", "-C", str(env.there), "push", "-q"], check=True, capture_output=True)
        return real(args, *a, **kw)  # type: ignore[call-overload]

    monkeypatch.setattr(subprocess, "run", move_before_the_push)

    result = _store(env)

    assert result.outcome == "push_refused"
    assert result.exit_code == 1
    parents = _git(env.here, "rev-list", "--parents", "-n", "1", "HEAD").split()
    assert len(parents) == 3, "the merge commit is kept"
    assert not (env.here / ".git" / "MERGE_HEAD").exists()


def test_an_authentication_failure_reads_git_failed_with_gits_message(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """PR-010. "Unreachable" sends a person to check their network, and a
    rejected key is not fixed by waiting. The `ssh` here is a stand-in on
    `PATH` that refuses the way GitHub refuses a key it does not know."""
    env = _store_setup(tmp_path)
    url = "ssh://git@example.invalid/specs.git"
    _git(env.here, "remote", "set-url", "origin", url)
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    fake = bin_dir / "ssh"
    fake.write_text("#!/bin/sh\necho 'git@example.invalid: Permission denied (publickey).' >&2\nexit 255\n")
    fake.chmod(0o755)
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    monkeypatch.delenv("GIT_SSH_COMMAND", raising=False)
    monkeypatch.delenv("GIT_SSH", raising=False)
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)

    def only_the_stand_in(seen: str) -> None:
        assert seen == url

    monkeypatch.setattr(_spec_store, "check_remote", only_the_stand_in)
    _write(env.spec_dir, "spec.md")

    result = _store(env)

    assert result.outcome == "git_failed"
    assert result.exit_code == 1
    assert result.message is not None
    assert "Permission denied (publickey)" in result.message
    lines = _spec_store.report_lines(result)
    assert lines[0].startswith("✗ store failed: ")
    assert not any("unreachable" in line for line in lines)


def test_every_git_call_runs_without_a_prompt(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """PR-003 and research R7. The store runs from a removal hook and from an
    unattended pass, where nobody is at the terminal, and a credential prompt
    there hangs with no output. Fetch and push also carry a timeout, since a
    dead network hangs the same way."""
    env = _store_setup(tmp_path)
    (env.there / "100" / "spec.md").write_text("100 as edited there\n")
    _git(env.there, "commit", "-am", "specs(100): there")
    _git(env.there, "push")
    _write(env.spec_dir, "spec.md")

    real = subprocess.run
    calls: list[tuple[list[str], dict[str, object]]] = []

    def record(args: list[str], *a: object, **kw: object) -> object:
        if args[:1] == ["git"]:
            calls.append((list(args), kw))
        return real(args, *a, **kw)  # type: ignore[call-overload]

    monkeypatch.setattr(subprocess, "run", record)

    assert _store(env).outcome == "stored"

    verbs = {args[3] for args, _ in calls}
    assert {"update-index", "commit", "fetch", "merge", "push"} <= verbs
    for args, kw in calls:
        env_ = kw.get("env")
        assert isinstance(env_, dict), args
        assert env_.get("GIT_TERMINAL_PROMPT") == "0", args
        assert "-o BatchMode=yes" in env_.get("GIT_SSH_COMMAND", ""), args
        if args[3] in ("fetch", "push"):
            assert kw.get("timeout") == 60, args


def test_a_spec_dir_outside_the_worktree_never_stops_removal(tmp_path: Path) -> None:
    """Research R6. A spec dir in a spec store survives the worktree's
    removal whatever the store did, so every outcome there, a failed push
    included, has to let removal go ahead."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md")
    away = _move_remote_away(env)
    not_pushed = _store(env)
    away.rename(env.remote)
    stored = _store(env)
    already = _store(env)

    assert [r.outcome for r in (not_pushed, stored, already)] == [
        "not_pushed", "stored", "already_stored",
    ]
    assert not any(r.stops_removal for r in (not_pushed, stored, already))


def test_a_spec_dir_inside_a_worktree_stops_removal_and_still_exits_0(tmp_path: Path) -> None:
    """Research R6. Inside a worktree, deleting the worktree deletes the only
    copy, so `not_applicable` there has to stop removal. The store has
    nothing it can do in that layout, and an exit of 1 would fail every run in
    every repository on the default layout."""
    project = git_repo(tmp_path / "project")
    worktree = tmp_path / "wt"
    _git(project, "worktree", "add", "-b", BRANCH, str(worktree))
    spec_dir = worktree / "specs" / BRANCH
    _write(spec_dir, "spec.md")

    result = _spec_store.store(spec_dir, BRANCH, worktree)

    assert result.outcome == "not_applicable"
    assert result.stops_removal is True
    assert result.exit_code == 0


def test_the_main_checkouts_own_spec_dir_never_stops_removal(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The main checkout is never removed, so its spec dir is not inside a
    worktree being removed. The store once judged that by path alone while
    the copy-out left the main checkout out, so a removal run in the main
    checkout stopped and printed a route ending in `git branch -D main`."""
    project = git_repo(tmp_path / "project")
    spec_dir = project / "specs" / BRANCH
    _write(spec_dir, "spec.md")

    result = _spec_store.store(spec_dir, BRANCH, project)
    code, out, state = _cli(monkeypatch, project / "specs", project)

    assert result.outcome == "not_applicable"
    assert result.stops_removal is False
    assert code == 0
    assert out.startswith(f"ℹ {spec_dir} is inside the code repository")
    assert _git(project, "log", "--format=%s").splitlines() == ["init"]
    assert _recorded_actions(state) == []


def test_a_spec_store_checked_out_inside_the_worktree_is_committed_and_not_copied(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """wfctl asks git whether a spec dir is in a spec store, and the path
    alone does not decide it. Copying this one out to the main checkout would
    leave it uncommitted, and the `/store-specs` pass would then ask for
    `store specs` again until the stall count stopped the run."""
    remote, _, _ = _remote_and_clones(tmp_path / "store")
    project = git_repo(tmp_path / "project")
    worktree = tmp_path / "wt"
    _git(project, "worktree", "add", "-b", BRANCH, str(worktree))
    store_root = _clone(remote, worktree / "specstore")
    _write(store_root / BRANCH, "spec.md")

    code, out, _ = _cli(monkeypatch, store_root, worktree)

    assert code == 0, out
    assert f"{BRANCH}/spec.md" in _remote_files(remote)
    assert not (project / "specs").exists()


@pytest.mark.parametrize("outcome, code", [
    ("stored", 0), ("already_stored", 0), ("not_applicable", 0), ("no_spec_dir", 0),
    ("committed_not_backed_up", 0), ("not_pushed", 1), ("push_refused", 1),
    ("conflict", 1), ("merge_blocked_staged", 1), ("merge_refused", 1),
    ("merge_in_progress", 1), ("locked", 1), ("git_failed", 1), ("holds_measurement", 1),
])
def test_each_outcome_carries_the_exit_code_the_data_model_gives_it(
    outcome: _spec_store.Outcome, code: int,
) -> None:
    """`data-model.md §Store result`. The pass reads `in_progress` in every
    exit-1 case, so a 0 there would tell a script the store worked when the
    pipeline says it did not (research R6)."""
    result = _spec_store.StoreResult(outcome, BRANCH, "/specs/x", False)

    assert result.exit_code == code


def test_already_stored_exits_0_and_records_no_action(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Research R15. The action event says a push happened, and the log is the
    only record a restarted session reads, so a store that pushed nothing
    must not write one."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md")
    _store(env)

    code, out, state = _cli(monkeypatch, env.here, env.project)

    assert code == 0
    assert out.splitlines() == ["✓ spec dir already stored on origin/specs-trunk"]
    assert _recorded_actions(state) == []


def test_a_refused_push_exits_1_and_records_no_action(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The CLI half of `push_refused`: the exact lines, the exit code, and no
    action recorded for a push that did not land."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md")
    real = subprocess.run
    moved = []

    def move_before_the_push(args: list[str], *a: object, **kw: object) -> object:
        if not moved and args[:1] == ["git"] and "push" in args and str(env.here) in args:
            moved.append(True)
            (env.there / "100" / "spec.md").write_text("100 moved\n")
            real(["git", "-C", str(env.there), "commit", "-qam", "moved"], check=True, capture_output=True)
            real(["git", "-C", str(env.there), "push", "-q"], check=True, capture_output=True)
        return real(args, *a, **kw)  # type: ignore[call-overload]

    monkeypatch.setattr(subprocess, "run", move_before_the_push)

    code, out, state = _cli(monkeypatch, env.here, env.project)

    assert code == 1
    assert out.splitlines() == [
        "✗ committed 1 file, push refused — origin/specs-trunk moved again",
        "    spec.md",
        "    run `wfctl store specs` again to merge and push",
    ]
    assert _recorded_actions(state) == []


@pytest.mark.parametrize("branch", ["361-never-specified", "main"])
def test_a_branch_with_no_spec_dir_says_so_and_commits_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, branch: str,
) -> None:
    """Spec §Edge Cases. The removal hook runs on every worktree, including
    one that never wrote a spec, and `main` has no spec dir at all. Neither
    is a failure, and neither may commit."""
    env = _store_setup(tmp_path)
    head = _git(env.here, "rev-parse", "HEAD")

    code, out, state = _cli(monkeypatch, env.here, env.project, branch)

    assert code == 0
    assert out.splitlines() == [f"ℹ no spec dir for {branch}"]
    assert _git(env.here, "rev-parse", "HEAD") == head
    assert _recorded_actions(state) == []


def _move_remote(env: types.SimpleNamespace, folder: str, name: str, text: str) -> None:
    """Another machine stores `folder/name`, so the remote is one commit ahead."""
    _write(env.there / folder, name, text=text)
    _git(env.there, "add", "-A")
    _git(env.there, "commit", "-m", f"specs({folder}): there")
    _git(env.there, "push")


def test_a_merge_and_push_leaves_another_branchs_edits_and_new_folder_alone(
    tmp_path: Path,
) -> None:
    """SC-005, and the scratch test `store-specs-merges-before-push.md` asks
    for in the suite. The merge writes into a checkout other branches are
    using, and an edited `tasks.md` or a folder nobody stored yet is unstored
    work that only exists there."""
    env = _store_setup(tmp_path)
    _move_remote(env, "100", "spec.md", "100 as edited there\n")
    (env.here / "200" / "tasks.md").write_text("200 with a task ticked off\n")
    _write(env.here / "400", "spec.md", "notes/one.md", text="400, never stored\n")
    before = {f: _snapshot(env.here / f) for f in ("200", "400")}
    status_before = _git(env.here, "status", "--porcelain", "--untracked-files=all", "--", "200", "400")
    _write(env.spec_dir, "spec.md")

    result = _store(env)

    assert result.outcome == "stored"
    assert len(_git(env.here, "rev-list", "--parents", "-n", "1", "HEAD").split()) == 3
    assert {f: _snapshot(env.here / f) for f in ("200", "400")} == before
    assert _git(env.here, "status", "--porcelain", "--untracked-files=all", "--", "200", "400") == status_before
    assert not any(p.startswith("400/") for p in _remote_files(env.remote))
    assert _git(env.remote, "show", "specs-trunk:200/tasks.md") == "200 as first stored\n"


def test_a_conflict_in_this_folder_is_aborted_and_named_even_though_the_index_lists_paths(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """FR-007 and research R8. A started merge stages what it merged, so a
    store that read the index first would call this a staged file, skip the
    abort, and leave the spec store mid-merge, which stops every branch's
    store. The spy proves the index really does list paths at that moment,
    so the outcome comes from the `MERGE_HEAD` check and not from luck."""
    env = _store_setup(tmp_path)
    _write(env.there / BRANCH, "spec.md", text="as written there\n")
    _move_remote(env, "100", "spec.md", "100 as edited there\n")
    _write(env.spec_dir, "spec.md", text="as written here\n")
    real = subprocess.run
    staged_mid_merge: list[str] = []

    def look_at_the_index_after_the_merge(args: list[str], *a: object, **kw: object) -> object:
        out = real(args, *a, **kw)  # type: ignore[call-overload]
        if args[:1] == ["git"] and args[3:5] == ["merge", "--no-edit"]:
            staged_mid_merge.extend(_git(env.here, "diff", "--cached", "--name-only").split())
        return out

    monkeypatch.setattr(subprocess, "run", look_at_the_index_after_the_merge)

    result = _store(env)

    assert staged_mid_merge, "the fixture was meant to leave paths in the index"
    assert result.outcome == "conflict"
    assert result.exit_code == 1
    assert result.folders == (BRANCH,)
    assert not (env.here / ".git" / "MERGE_HEAD").exists()
    assert _git(env.here, "log", "-1", "--format=%s").startswith("specs(359):")
    assert _git(env.here, "show", f"HEAD:{BRANCH}/spec.md") == "as written here\n"
    assert _spec_store.report_lines(result) == [
        f"✗ committed 1 file, merge conflicts in {BRANCH}/",
        "    the merge was aborted and your commit is kept",
        "    every branch's store fails until a person resolves this conflict",
        f"    to resolve it, run `git merge @{{u}}` in {env.here}, fix the files, run"
        " `git commit`, then `wfctl store specs`",
    ]


def test_a_file_staged_in_another_folder_blocks_the_merge_until_its_branch_stores(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Research R8, kind 2. Git refuses any merge that is not a fast-forward
    while the index differs from `HEAD`, and FR-001 leaves another branch's
    staged file in place on purpose. "Local edits" would send a person
    looking for an unstaged change that is not there, and the remedy has to
    actually work: the owning branch's store commits the staged file and
    carries the first branch's kept commit out with its own."""
    env = _store_setup(tmp_path)
    _move_remote(env, "100", "spec.md", "100 as edited there\n")
    (env.here / "200" / "tasks.md").write_text("200 with a task ticked off\n")
    _git(env.here, "add", "200/tasks.md")
    _write(env.spec_dir, "spec.md")

    code, out, _ = _cli(monkeypatch, env.here, env.project)

    assert code == 1
    assert out.splitlines() == [
        "✗ committed 1 file, merge blocked by files staged in 200/",
        "    run `wfctl store specs` from the branch that owns that folder, or unstage",
        "    the files, then run `wfctl store specs` again",
    ]
    assert _git(env.here, "log", "-1", "--format=%s").startswith("specs(359):")
    assert not (env.here / ".git" / "MERGE_HEAD").exists()

    owner = _store(env, "200")

    assert owner.outcome == "stored"
    assert _git(env.here, "diff", "--cached", "--name-only") == ""
    assert f"{BRANCH}/spec.md" in _remote_files(env.remote)
    assert _git(env.remote, "show", "specs-trunk:200/tasks.md") == "200 with a task ticked off\n"
    assert _store(env).outcome == "already_stored"


@pytest.mark.parametrize("kind", ["edited", "untracked"])
def test_a_merge_refused_for_a_file_in_the_way_names_the_file_and_says_why(
    tmp_path: Path, kind: str,
) -> None:
    """Research R8 kind 3, and PR-015. With nothing staged, git refuses a merge
    that would overwrite a file the upstream changed. An edited file and an
    untracked one need different remedies, and calling a new file an edit
    sends a person looking for a change that was never made."""
    env = _store_setup(tmp_path)
    if kind == "edited":
        _move_remote(env, "200", "tasks.md", "200 as edited there\n")
        (env.here / "200" / "tasks.md").write_text("200 as edited here\n")
        blocked = "200/tasks.md"
    else:
        _move_remote(env, "300", "notes.md", "300 as written there\n")
        _write(env.here / "300", "notes.md", text="300 as written here\n")
        blocked = "300/notes.md"
    before = (env.here / blocked).read_bytes()
    _write(env.spec_dir, "spec.md")

    result = _store(env)

    assert result.outcome == "merge_refused"
    assert result.exit_code == 1
    assert (env.here / blocked).read_bytes() == before
    assert not (env.here / ".git" / "MERGE_HEAD").exists()
    expected = {
        "edited": [
            f"✗ committed 1 file, merge blocked by local edits to {blocked}",
            "    store or discard that edit, then run `wfctl store specs` again",
        ],
        "untracked": [
            f"✗ committed 1 file, merge blocked by untracked files the upstream adds: {blocked}",
            "    move those files aside, then run `wfctl store specs` again",
        ],
    }
    assert _spec_store.report_lines(result) == expected[kind]


def test_merge_autostash_in_the_store_config_does_not_stash_another_branchs_edit(
    tmp_path: Path,
) -> None:
    """FR-004 and SC-005. With `merge.autoStash` set, a plain `git merge`
    stashed the other branch's edit, popped it back as conflict markers, and
    the store still printed ✓. Every later store then failed at `git commit`
    on the unmerged file, with nothing saying why."""
    env = _store_setup(tmp_path)
    _git(env.here, "config", "merge.autoStash", "true")
    _move_remote(env, "200", "tasks.md", "200 as edited there\n")
    (env.here / "200" / "tasks.md").write_text("200 as edited here\n")
    _write(env.spec_dir, "spec.md")

    result = _store(env)

    assert result.outcome == "merge_refused"
    assert (env.here / "200" / "tasks.md").read_text() == "200 as edited here\n"
    assert _git(env.here, "stash", "list") == ""
    assert _git(env.here, "diff", "--name-only", "--diff-filter=U") == ""


def test_merge_ff_only_in_the_store_config_still_merges_a_moved_remote(tmp_path: Path) -> None:
    """With `merge.ff=only` set, every store failed with git's hint about
    diverging branches as soon as another machine had stored anything."""
    env = _store_setup(tmp_path)
    _git(env.here, "config", "merge.ff", "only")
    _move_remote(env, "100", "spec.md", "100 as edited there\n")
    _write(env.spec_dir, "spec.md")

    result = _store(env)

    assert result.outcome == "stored"
    assert f"{BRANCH}/spec.md" in _remote_files(env.remote)


def test_reading_the_store_leaves_its_index_alone(tmp_path: Path) -> None:
    """A plain `git status` refreshes the index under `index.lock`, and the
    pass runs one on every `wfctl status`. A store whose `git add` landed in
    that window failed with "index.lock: File exists", which at removal left
    the branch's last files uncommitted."""
    _, here, _ = _remote_and_clones(tmp_path)
    tracked = here / "100" / "spec.md"
    later = time.time() + 5
    os.utime(tracked, (later, later))
    index = here / ".git" / "index"
    before = index.stat().st_mtime_ns

    _spec_store.unstored(here, ["."])
    _spec_store.layout(here, git_repo(tmp_path / "project"))

    assert index.stat().st_mtime_ns == before


def test_a_merge_already_in_progress_is_reported_and_left_for_the_person(
    tmp_path: Path,
) -> None:
    """PR-011. A store killed mid-merge, or a person partway through resolving
    a conflict by hand, leaves `MERGE_HEAD`, and `git commit -- <dir>` fails
    there with a message that names neither cause. The store does not abort
    it either, since that would throw away a resolution a person is making."""
    env = _store_setup(tmp_path)
    (env.here / "100" / "spec.md").write_text("100 as edited here\n")
    _git(env.here, "commit", "-am", "specs(100): here")
    _move_remote(env, "100", "spec.md", "100 as edited there\n")
    _git(env.here, "fetch")
    merge = subprocess.run(
        ["git", "-C", str(env.here), "merge", "--no-edit", "@{u}"], capture_output=True, text=True,
    )
    assert merge.returncode != 0, "the fixture was meant to conflict in 100/"
    head = _git(env.here, "rev-parse", "HEAD")
    _write(env.spec_dir, "spec.md")

    result = _store(env)

    assert result.outcome == "merge_in_progress"
    assert result.exit_code == 1
    assert _git(env.here, "rev-parse", "HEAD") == head
    assert (env.here / ".git" / "MERGE_HEAD").exists()
    assert _spec_store.unstored(env.here, [BRANCH]) == [_spec_store.Unstored(BRANCH, 1, False)]
    assert _spec_store.report_lines(result) == [
        f"✗ nothing committed, a merge is already in progress in {env.here}",
        "    every branch's store fails until that merge is finished or aborted",
        f"    to finish it, fix the files and run `git commit` in {env.here},"
        " or run `git merge --abort` there",
    ]


def _hold_the_lock(env: types.SimpleNamespace) -> int:
    """The lock as another store holds it. flock locks belong to an open file
    description, so a second `open` in this process contends like another
    process would."""
    fd = os.open(env.here / ".git" / "wfctl-store.lock", os.O_RDWR | os.O_CREAT, 0o644)
    fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    return fd


def test_a_second_store_gives_up_after_the_timeout_and_commits_nothing(tmp_path: Path) -> None:
    """FR-027. Two removals finishing together would otherwise interleave in
    one index, and a store waiting forever would hang the removal hook."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md")
    head = _git(env.here, "rev-parse", "HEAD")
    fd = _hold_the_lock(env)
    try:
        started = time.monotonic()
        result = _spec_store.store(env.spec_dir, BRANCH, env.project, lock_timeout=0.5)
        waited = time.monotonic() - started
    finally:
        os.close(fd)

    assert result.outcome == "locked"
    assert result.exit_code == 1
    assert waited >= 0.5
    assert _git(env.here, "rev-parse", "HEAD") == head
    assert _spec_store.report_lines(result) == [f"✗ another store is running in {env.here}"]


def test_a_second_store_waits_for_the_first_and_then_stores(tmp_path: Path) -> None:
    """Research R5. The other half of the timeout: a store that gave up at
    once would fail every time two worktrees are removed together."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md")
    fd = _hold_the_lock(env)
    threading.Timer(0.3, os.close, [fd]).start()

    started = time.monotonic()
    result = _spec_store.store(env.spec_dir, BRANCH, env.project, lock_timeout=5)

    assert result.outcome == "stored"
    assert time.monotonic() - started >= 0.3
    assert (env.here / ".git" / "wfctl-store.lock").exists()
    assert "wfctl-store.lock" not in _git(env.here, "status", "--porcelain", "--ignored")


def test_a_store_with_no_upstream_commits_and_exits_0_by_hand(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """FR-012, research R6 and PR-029. The commit is all the store can do
    there, since choosing a remote is the person's call. An exit of 1 would
    fail every run in that layout with no command that could ever pass, and
    a second run with nothing new must not claim a commit it did not make."""
    project = git_repo(tmp_path / "project")
    store = git_repo(tmp_path / "store")
    store_branch = _git(store, "symbolic-ref", "--short", "HEAD").strip()
    _write(store / BRANCH, "spec.md", "plan.md")

    code, out, state = _cli(monkeypatch, store, project)

    assert code == 0
    assert out.splitlines() == [
        f"⚠ committed 2 files, not backed up — {store_branch} has no upstream branch",
    ]
    assert _git(store, "log", "-1", "--format=%s").strip() == "specs(359): store plan.md and 1 other"
    assert _spec_store.unstored(store, [BRANCH]) == []
    assert _recorded_actions(state) == []

    code, out, _ = _cli(monkeypatch, store, project)

    assert code == 0
    assert out.splitlines() == [
        f"⚠ nothing new to commit, not backed up — {store_branch} has no upstream branch",
    ]


@pytest.mark.parametrize("kind", ["in_repo", "unmanaged"])
def test_a_layout_with_nowhere_to_commit_says_where_the_files_are_and_commits_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, kind: str,
) -> None:
    """FR-011 and FR-013. Inside the code repository a commit would land on
    the feature branch, and a plain folder has no repository at all, so the
    store only says where the files are. Both exit 0, for the reason the
    no-upstream layout does."""
    project = git_repo(tmp_path / "project")
    root = project / "specs" if kind == "in_repo" else tmp_path / "notes" / "specs"
    spec_dir = root / BRANCH
    _write(spec_dir, "spec.md")
    head = _git(project, "rev-parse", "HEAD")

    code, out, _ = _cli(monkeypatch, root, project)

    assert code == 0
    assert out.splitlines() == [{
        "in_repo": f"ℹ {spec_dir} is inside the code repository — not committed, not backed up",
        "unmanaged": f"ℹ {spec_dir} is not backed up anywhere",
    }[kind]]
    assert _git(project, "rev-parse", "HEAD") == head
    assert _git(project, "diff", "--cached", "--name-only") == ""
    assert not (tmp_path / "notes" / ".git").exists()


def test_local_branch_names_the_branch_when_a_tag_shares_its_name(tmp_path: Path) -> None:
    """`symbolic-ref --short` prints `heads/specs-trunk` when a tag is also named
    `specs-trunk`. The guard then allowed only a rebase onto
    `origin/heads/specs-trunk`, and the store looked up the wrong merge ref."""
    repo = git_repo(tmp_path / "repo")
    subprocess.run(["git", "-C", str(repo), "checkout", "-q", "-b", "specs-trunk"], check=True)
    subprocess.run(["git", "-C", str(repo), "tag", "specs-trunk"], check=True)
    assert _spec_store.local_branch(str(repo)) == "specs-trunk"


def test_local_branch_is_empty_on_a_detached_head(tmp_path: Path) -> None:
    """A detached head names no branch, so a rebase in the spec root may name
    no upstream."""
    repo = git_repo(tmp_path / "repo")
    subprocess.run(["git", "-C", str(repo), "checkout", "-q", "--detach"], check=True)
    assert _spec_store.local_branch(str(repo)) == ""


# Measurements stay private (#1384) ------------------------------------------

_DATA = "measurement.json"


def _commit(repo: Path, message: str = "by hand") -> str:
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", message)
    return _git(repo, "rev-parse", "HEAD").strip()


def _remote_paths(remote: Path) -> set[str]:
    """Every path in every commit the remote's branch holds, so a file one
    commit added and the next deleted still shows."""
    listed = _git(remote, "log", "-m", "-z", "--format=", "--name-only", "--no-renames", "specs-trunk")
    return {p.strip("\n") for p in listed.split("\0") if p.strip("\n")}


def _measurements_in(paths: set[str]) -> set[str]:
    return {p for p in paths if p.rsplit("/", 1)[-1].lower() in _spec_store.MEASUREMENT_FILES}


@pytest.mark.parametrize("name", [
    "measurement.json", "measurement-records.jsonl", "measurement.md",
    "measurements/42-child/measurement.json", "Measurement.JSON",
])
def test_a_store_leaves_a_measurement_out_and_says_so(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, name: str,
) -> None:
    """C5, for O4. The spec store can be public. Without the line, the user
    would think the file is backed up."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md", "measurement-notes.md", name)

    code, out, _ = _cli(monkeypatch, env.here, env.project)

    assert code == 0, out
    assert _measurements_in(_remote_paths(env.remote)) == set()
    assert {f"{BRANCH}/spec.md", f"{BRANCH}/measurement-notes.md"} <= _remote_files(env.remote)
    assert out.splitlines()[0].startswith("✓ stored 2 files")
    assert "ℹ left out 1 measurement file, which stays private" in out.splitlines()
    assert (env.spec_dir / name).read_text() == "x\n"


@pytest.mark.parametrize("staged", [False, True])
def test_a_local_edit_to_a_stored_measurement_stays_on_this_machine(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, staged: bool,
) -> None:
    """C5, for O4. An older wfctl stored measurements, so Git tracks some of
    them, and the next edit would be published with the specs. A staged one
    would also block the merge for every branch."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md", _DATA)
    _commit(env.here)
    _git(env.here, "push")
    _git(env.there, "pull")
    _move_remote(env, "100", "spec.md", "moved\n")
    _write(env.spec_dir, "plan.md")
    _write(env.spec_dir, _DATA, text="newer figures\n")
    if staged:
        _git(env.here, "add", "-A")

    code, out, _ = _cli(monkeypatch, env.here, env.project)

    assert code == 0, out
    assert "ℹ left out 1 measurement file, which stays private" in out.splitlines()
    assert _git(env.remote, "show", f"specs-trunk:{BRANCH}/{_DATA}") == "x\n"
    assert "newer figures" not in _git(env.here, "log", "-p", "--format=")
    assert (env.spec_dir / _DATA).read_text() == "newer figures\n"
    assert f"{BRANCH}/plan.md" in _remote_files(env.remote)


def _held(env: types.SimpleNamespace, shape: str) -> str:
    """An unpushed commit that holds a measurement, and its short id."""
    folder = {"another folder": "360-other", "a non-ASCII folder": "361-café"}.get(shape, BRANCH)
    name = "Measurement.JSON" if shape == "another letter case" else _DATA
    if shape == "a copy":
        # Git lists a copy by its new name and its source, and hides neither
        # only when renames and copies aren't looked for.
        _git(env.here, "config", "diff.renames", "copies")
        _write(env.here / folder, "notes.md", text="line\n" * 40)
        _commit(env.here)
        _git(env.here, "push")
        _write(env.here / folder, "notes.md", text="line\n" * 40 + "more\n")
        _write(env.here / folder, name, text="line\n" * 40)
    else:
        _write(env.here / folder, name)
    sha = _commit(env.here)
    if shape == "added and then deleted":
        (env.here / folder / name).unlink()
        _commit(env.here)
    return _git(env.here, "rev-parse", "--short", sha).strip()


@pytest.mark.parametrize("shape", [
    "this branch's folder", "another folder", "added and then deleted", "another letter case",
    "a non-ASCII folder", "a copy",
])
def test_a_store_refuses_to_push_a_commit_that_holds_a_measurement(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, shape: str,
) -> None:
    """C6, for O5. A push sends every unpushed commit, so one an older wfctl
    made for any branch would publish its measurement. wfctl keeps the commit,
    since it can hold specs nobody else has."""
    env = _store_setup(tmp_path)
    held = _held(env, shape)
    remote = _git(env.remote, "rev-parse", "specs-trunk")
    _write(env.spec_dir, "spec.md")

    code, out, state = _cli(monkeypatch, env.here, env.project)

    assert code == 1, out
    assert out.splitlines()[0] == f"✗ not pushed: commit {held} holds a measurement"
    assert _git(env.remote, "rev-parse", "specs-trunk") == remote
    _git(env.here, "merge-base", "--is-ancestor", held, "HEAD")
    assert _recorded_actions(state) == []


def _replace(here: Path, commit: str, tree: str) -> None:
    """Make Git show `commit` as one that holds `tree`, as `git replace` does."""
    _git(here, "replace", commit, _git(
        here, "commit-tree", f"{tree}^{{tree}}", "-p", f"{commit}^", "-m", "a replacement").strip())


def _commit_after_the_check(
    monkeypatch: pytest.MonkeyPatch, env: types.SimpleNamespace, check: int = 1,
) -> tuple[list[str], list[str]]:
    """Commit a measurement for another branch right after the store's nth check
    for one, as another worktree can. Returns the commit each check read and the
    late one, both filled in while the store runs."""
    real = subprocess.run
    checked: list[str] = []
    late: list[str] = []

    def run(argv: list[str], **kwargs: object) -> object:
        done = real(argv, **kwargs)  # type: ignore[call-overload]
        if not late and "log" in argv and "--diff-filter=d" in argv:
            checked.append(_git(env.here, "rev-parse", "HEAD").strip())
            if len(checked) == check:
                late.append("")  # so the calls `_held` makes aren't counted
                late[0] = _held(env, "another folder")
        return done

    monkeypatch.setattr(_spec_store.subprocess, "run", run)
    return checked, late


@pytest.mark.parametrize("address", ["the upstream", "a second push address"])
def test_a_replaced_commit_still_shows_the_measurement_it_holds(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, address: str,
) -> None:
    """O5. Git shows the replacement of a commit made with `git replace`, but a
    push sends the original. So a replacement with no measurement hid one from
    the check, and the store published it."""
    env = _store_setup(tmp_path)
    if address == "a second push address":
        # The upstream already has the commit, so only the second check can find it.
        second = _second_push_address(env, tmp_path, current=True)
    held = _held(env, "another folder")
    if address == "a second push address":
        _git(env.here, "push", str(env.remote), "HEAD:refs/heads/specs-trunk")
        _git(env.here, "fetch")
    _replace(env.here, held, f"{held}^")
    before = _git(env.remote, "rev-parse", "specs-trunk")
    _write(env.spec_dir, "spec.md")

    code, out, _ = _cli(monkeypatch, env.here, env.project)

    assert code == 1, out
    assert f"commit {held} holds a measurement" in out.splitlines()[0]
    assert _git(env.remote, "rev-parse", "specs-trunk") == before
    if address == "a second push address":
        assert _measurements_in(_remote_paths(second)) == set()


def test_a_replacement_that_holds_a_measurement_does_not_stop_a_store(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """O5. The push sends the original commit, which holds no measurement, so
    there is nothing for the user to undo."""
    env = _store_setup(tmp_path)
    _write(env.here / "360-other", "spec.md")
    clean = _commit(env.here)
    held = _held(env, "another folder")
    _git(env.here, "reset", "-q", "--hard", clean)
    _write(env.here / "360-other", "plan.md")
    _commit(env.here)
    _replace(env.here, clean, held)
    _write(env.spec_dir, "spec.md")

    code, out, _ = _cli(monkeypatch, env.here, env.project)

    assert code == 0, out
    assert f"{BRANCH}/spec.md" in _remote_files(env.remote)
    assert _measurements_in(_remote_paths(env.remote)) == set()


def test_a_store_sends_no_tag_that_holds_a_measurement(tmp_path: Path) -> None:
    """O5. With `push.followTags` set, a push also sends each annotated tag the
    branch can reach, and Git follows a `git replace --graft` to find them. The
    check reads the original commits, so it never saw the tagged one, and the
    store published its measurement."""
    env = _store_setup(tmp_path)
    base = _git(env.here, "rev-parse", "HEAD").strip()
    held = _held(env, "another folder")
    _git(env.here, "tag", "-a", "old", "-m", "old", held)
    _git(env.here, "reset", "-q", "--hard", base)
    _write(env.here / "360-other", "spec.md")
    clean = _commit(env.here)
    _git(env.here, "replace", "--graft", clean, held)
    _git(env.here, "config", "push.followTags", "true")
    _write(env.spec_dir, "spec.md")

    result = _store(env)

    assert result.outcome == "stored", result.message
    refs = _git(env.remote, "for-each-ref", "--format=%(refname)").split()
    assert refs == ["refs/heads/specs-trunk"]
    assert _measurements_in(_remote_paths(env.remote)) == set()


@pytest.mark.parametrize("check", [1, 2], ids=["the-upstream", "a-second-push-address"])
def test_the_commit_a_store_checks_is_the_one_it_pushes(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, check: int,
) -> None:
    """O5. Other worktrees commit to the same spec store, and an older wfctl
    commits measurements. One that lands after the check was pushed unread. It
    stays on this machine, and the next store refuses it."""
    env = _store_setup(tmp_path)
    remotes = [env.remote]
    if check == 2:
        remotes.append(_second_push_address(env, tmp_path, current=True))
    _write(env.spec_dir, "spec.md")
    checked, late = _commit_after_the_check(monkeypatch, env, check)

    result = _store(env)

    assert late, "nothing was committed after the check"
    assert result.outcome == "stored", result.message
    for remote in remotes:
        assert _git(remote, "rev-parse", "specs-trunk").strip() == checked[-1]
        assert _measurements_in(_remote_paths(remote)) == set()
    assert result.sha and checked[-1].startswith(result.sha)

    _write(env.spec_dir, "plan.md")
    again = _store(env)

    assert again.outcome == "holds_measurement" and again.commits == (late[0],)
    assert _measurements_in(_remote_paths(env.remote)) == set()


def test_the_printed_commands_clear_every_branchs_held_commit(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C6, for O5. The other branch's worktree can be long gone, so telling
    the user to store from there would leave its specs unpushed for good."""
    env = _store_setup(tmp_path)
    other = "361-café"
    _write(env.here / other, "spec.md", _DATA, text="theirs\n")
    _commit(env.here)
    _write(env.spec_dir, "spec.md", _DATA)
    _commit(env.here)
    before = _snapshot(env.here / other) | _snapshot(env.spec_dir)

    code, out, _ = _cli(monkeypatch, env.here, env.project)

    assert code == 1, out
    assert out.splitlines()[0].startswith("✗ not pushed: commits ")
    undo = re.search(r"`(git -C .* reset @\{u\})`", out)
    assert undo, out
    subprocess.run(["bash", "-c", undo.group(1)], check=True, capture_output=True)
    branches = re.findall(r"^      WFCTL_BRANCH=(\S+) wfctl store specs$", out, re.M)
    for quoted in branches:
        named = subprocess.run(["bash", "-c", f"printf %s {quoted}"], check=True, capture_output=True, text=True)
        code, out, _ = _cli(monkeypatch, env.here, env.project, named.stdout)
        assert code == 0, out
    pushed = _git(env.remote, "ls-tree", "-r", "-z", "--name-only", "specs-trunk").split("\0")
    assert {f"{other}/spec.md", f"{BRANCH}/spec.md"} <= set(pushed)
    assert _measurements_in(_remote_paths(env.remote)) == set()
    assert _snapshot(env.here / other) | _snapshot(env.spec_dir) == before


@pytest.mark.parametrize("shape", ["deletes one", "a similar name", "merges one in"])
def test_a_commit_that_publishes_no_measurement_is_pushed(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, shape: str,
) -> None:
    """C6, for O5. A user who removes an old measurement from the store has to
    be able to push that, and an upstream that already holds one sends
    nothing new."""
    env = _store_setup(tmp_path)
    if shape == "deletes one":
        _write(env.here / "100", _DATA)
        _commit(env.here)
        _git(env.here, "push")
        (env.here / "100" / _DATA).unlink()
        _commit(env.here)
    elif shape == "a similar name":
        _write(env.here / "100", "measurement-notes.md")
        _commit(env.here)
    else:
        _write(env.there / "100", _DATA)
        _commit(env.there)
        _git(env.there, "push")
    _write(env.spec_dir, "spec.md")

    code, out, _ = _cli(monkeypatch, env.here, env.project)

    assert code == 0, out
    assert f"{BRANCH}/spec.md" in _remote_files(env.remote)
    assert (f"100/{_DATA}" in _remote_files(env.remote)) is (shape == "merges one in")


@pytest.mark.parametrize("tracked", [False, True])
def test_a_folder_whose_only_change_is_a_measurement_reads_as_stored(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, tracked: bool,
) -> None:
    """C25, for O22. The store never commits the file, so a folder that read
    as not stored would hold the pipeline for good."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md", *([_DATA] if tracked else []))
    _commit(env.here)
    _git(env.here, "push")
    _write(env.spec_dir, _DATA, "measurements/42-child/Measurement.md", text="newer\n")

    assert _spec_store.unstored(env.here, [BRANCH]) == []
    assert _spec_store.unstored(env.here, ["."]) == []
    code, out, _ = _cli(monkeypatch, env.here, env.project)
    assert code == 0, out
    assert out.splitlines() == [
        "✓ spec dir already stored on origin/specs-trunk",
        "ℹ left out 2 measurement files, which stay private",
        *(["ℹ the spec store still has an older copy of measurement.json; to take it out, "
           "move the file out of the folder and store again"] if tracked else []),
    ]


def test_untracking_a_stored_measurement_says_the_old_copy_is_still_there(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """O4. A user who untracks an old measurement and keeps the file expects it
    gone from the public store. Git commits what's on disk, so the store can't
    send that deletion, and saying only that it stays private would be false."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md", _DATA)
    _commit(env.here)
    _git(env.here, "push")
    _git(env.here, "rm", "-q", "--cached", f"{BRANCH}/{_DATA}")

    _, out, _ = _cli(monkeypatch, env.here, env.project)

    assert "the spec store still has an older copy of measurement.json" in out
    (env.spec_dir / _DATA).unlink()
    assert _store(env).outcome == "stored"
    assert f"{BRANCH}/{_DATA}" not in _remote_files(env.remote)


@pytest.mark.parametrize("untracked", [True, False], ids=["untracked", "tracked"])
@pytest.mark.parametrize("rule, name", [
    (_DATA, _DATA), (_DATA, f"measurements/42-child/{_DATA}"),
    ("measurements/", f"measurements/42-child/{_DATA}"),
])
@pytest.mark.parametrize("where", [".gitignore", "info/exclude"])
def test_an_ignored_measurement_stays_out_and_the_rest_is_stored(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, where: str, rule: str, name: str, untracked: bool,
) -> None:
    """O4. Git status lists an untracked and ignored file only as deleted, and
    `git commit` with a path takes it from disk anyway, so the store committed
    the private figures. And `git add` refuses to be given a file in an
    ignored folder, so a rule for the folder failed the store every time."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md", name)
    _commit(env.here)
    _git(env.here, "push")
    if untracked:
        _git(env.here, "rm", "-q", "--cached", f"{BRANCH}/{name}")
    ignore = env.spec_dir / where if where == ".gitignore" else env.here / ".git" / where
    ignore.write_text(f"{rule}\n")
    _write(env.spec_dir, name, text="private figures\n")
    _write(env.spec_dir, "plan.md")

    code, out, _ = _cli(monkeypatch, env.here, env.project)

    assert code == 0, out
    assert f"{BRANCH}/plan.md" in _remote_files(env.remote)
    assert "private figures" not in _git(env.here, "log", "-p", "--format=")
    assert f"the spec store still has an older copy of {name}" in out
    assert _git(env.here, "diff", "--cached", "--name-only") == ""
    assert _store(env).outcome == "already_stored"
    assert _spec_store.unstored(env.here, ["."]) == []


@pytest.mark.parametrize("measurement", ["new", "tracked", "hidden from git status"])
@pytest.mark.parametrize("stopped_by, outcome", [
    ("nothing", "stored"), ("ignored folder", "stored"), ("add", "git_failed"),
    ("commit", "git_failed"), ("merge", "merge_blocked_staged"), ("push", "git_failed"),
])
def test_a_measurement_is_never_staged_or_committed_wherever_a_store_stops(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
    stopped_by: str, outcome: str, measurement: str,
) -> None:
    """O4. The store staged the whole folder and then unstaged the measurements,
    so a `git add` that failed partway left one staged, and the user's next
    commit there would have held it. The index is read after every git command,
    since a store can also be killed between two of them."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md", *([] if measurement == "new" else [_DATA]))
    _commit(env.here)
    _git(env.here, "push")
    if measurement == "hidden from git status":
        _git(env.here, "update-index", "--assume-unchanged", f"{BRANCH}/{_DATA}")
    _write(env.spec_dir, _DATA, text="private figures\n")
    _write(env.spec_dir, "spec.md", text="edited\n")
    _write(env.here / "200", "tasks.md", text="staged by the user\n")
    _git(env.here, "add", "200/tasks.md")
    _write(env.here / "100", "spec.md", text="edited by the user\n")
    if stopped_by == "ignored folder":
        (env.here / ".git" / "info" / "exclude").write_text(f"{BRANCH}/\n")
    if stopped_by == "add":
        (env.here / ".git" / "info" / "attributes").write_text("spec.md filter=broken\n")
        _git(env.here, "config", "filter.broken.clean", "false")
        _git(env.here, "config", "filter.broken.required", "true")
    if stopped_by in ("commit", "push"):
        hooks = env.here / ".git" / "hooks" if stopped_by == "commit" else env.remote / "hooks"
        hook = hooks / ("pre-commit" if stopped_by == "commit" else "pre-receive")
        hook.parent.mkdir(exist_ok=True)
        hook.write_text("#!/bin/sh\nexit 1\n")
        hook.chmod(0o755)
    if stopped_by == "merge":
        _git(env.there, "pull", "-q")
        _write(env.there / "300", "moved.md")
        _commit(env.there)
        _git(env.there, "push")
    real = subprocess.run
    staged_after: list[str] = []

    def checked(argv: list[str], **kwargs: object) -> object:
        done = real(argv, **kwargs)  # type: ignore[call-overload]
        index = real(["git", "-C", str(env.here), "diff", "--cached", "--name-only"],
                     capture_output=True, text=True, check=True).stdout
        if _DATA in index:
            staged_after.append(" ".join(argv))
        return done

    with monkeypatch.context() as patched:
        patched.setattr(subprocess, "run", checked)
        result = _store(env)

    assert result.outcome == outcome, result.message
    assert staged_after == []
    assert "private figures" not in _git(env.here, "log", "--all", "-p", "--format=")
    if (stopped_by, measurement) != ("merge", "hidden from git status"):
        # There, git restores the hidden file itself when it refuses the merge.
        assert (env.spec_dir / _DATA).read_text() == "private figures\n"
    assert _git(env.here, "show", ":200/tasks.md") == "staged by the user\n"
    assert (env.here / "100" / "spec.md").read_text() == "edited by the user\n"
    assert "200/tasks.md" in _git(env.here, "diff", "--cached", "--name-only")
    assert "100/spec.md" not in _git(env.here, "diff", "--cached", "--name-only")


@pytest.mark.parametrize("ignored", [False, True], ids=["listed", "ignored"])
def test_a_file_that_became_a_folder_brings_no_measurement_with_it(tmp_path: Path, ignored: bool) -> None:
    """O4. Git takes a name as everything under it, so naming the old file to
    store its deletion also staged a measurement in the new folder."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "notes", "spec.md")
    _commit(env.here)
    _git(env.here, "push")
    (env.spec_dir / "notes").unlink()
    _write(env.spec_dir, f"notes/{_DATA}", text="private figures\n")
    if ignored:
        (env.here / ".git" / "info" / "exclude").write_text(f"{_DATA}\n")

    _store(env)

    assert _DATA not in _git(env.here, "diff", "--cached", "--name-only")
    assert "private figures" not in _git(env.here, "log", "--all", "-p", "--format=")


@pytest.mark.parametrize("edited", [True, False], ids=["edited", "unedited"])
@pytest.mark.parametrize("rule", [".gitignore", "info/exclude"])
def test_an_untracked_and_ignored_measurement_is_never_committed(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, rule: str, edited: bool,
) -> None:
    """O4. Git status lists the file only as deleted, and `git commit` with a
    path takes it from disk anyway. The store committed the private figures,
    and every branch's push then failed until someone undid the commit."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md", _DATA)
    _commit(env.here)
    _git(env.here, "push")
    _git(env.here, "rm", "-q", "--cached", f"{BRANCH}/{_DATA}")
    ignore = env.spec_dir / rule if rule == ".gitignore" else env.here / ".git" / rule
    ignore.write_text(f"{_DATA}\n")
    if edited:
        _write(env.spec_dir, _DATA, text="private figures\n")
    _write(env.spec_dir, "plan.md")

    code, out, _ = _cli(monkeypatch, env.here, env.project)

    assert code == 0, out
    assert "private figures" not in _git(env.here, "log", "-p", "--format=")
    assert "the spec store still has an older copy of measurement.json" in out
    assert _store(env).outcome == "already_stored"
    assert _spec_store.unstored(env.here, ["."]) == []


def test_a_staged_measurement_that_is_ignored_does_not_fail_the_store(tmp_path: Path) -> None:
    """O4. Unstaging it leaves an ignored file, and git refuses a command that
    names one, so the store has to stop naming it."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md", _DATA)
    (env.spec_dir / ".gitignore").write_text(f"{_DATA}\n")
    _git(env.here, "add", "-f", f"{BRANCH}/{_DATA}")

    assert _store(env).outcome == "stored"
    assert _measurements_in(_remote_paths(env.remote)) == set()
    assert _git(env.here, "status", "--porcelain") == ""


def test_a_moved_measurement_reads_as_not_stored(tmp_path: Path) -> None:
    """O4 and O22. Git lists the move as a rename, so the folder read as stored
    while the old file was still on the remote."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md", _DATA, "sub/notes.md")
    _commit(env.here)
    _git(env.here, "push")
    _git(env.here, "mv", f"{BRANCH}/{_DATA}", f"{BRANCH}/sub/{_DATA}")

    assert [d.name for d in _spec_store.unstored(env.here, ["."])] == [BRANCH]
    assert _store(env).outcome == "stored"
    assert _measurements_in(_remote_files(env.remote)) == set()
    assert _spec_store.unstored(env.here, ["."]) == []


def test_a_refused_push_gives_one_way_out(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """O5. The commit has to be undone. Moving the file out and storing again,
    which the line about an older copy says, fails with the same refusal."""
    env = _store_setup(tmp_path)
    _held(env, "this branch's folder")
    _write(env.spec_dir, _DATA, text="newer\n")

    code, out, _ = _cli(monkeypatch, env.here, env.project)

    assert code == 1 and "holds a measurement" in out
    assert "older copy" not in out


def test_a_store_that_cannot_list_the_unpushed_commits_pushes_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """O5. One of those commits can hold a measurement, and reading a failed
    listing as "none does" would publish it."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, "spec.md")
    real = subprocess.run

    def fails_to_list(argv: list[str], **kwargs: object) -> object:
        if "log" in argv and "-c" in argv:
            return subprocess.CompletedProcess(argv, 128, "", "fatal: bad object")
        return real(argv, **kwargs)  # type: ignore[call-overload]

    monkeypatch.setattr(_spec_store.subprocess, "run", fails_to_list)

    result = _store(env)

    assert result.outcome == "git_failed"
    assert "bad object" in (result.message or "")
    monkeypatch.undo()
    assert f"{BRANCH}/spec.md" not in _remote_files(env.remote)


def _second_push_address(env: types.SimpleNamespace, tmp_path: Path, *, current: bool) -> Path:
    """A repository the store also pushes to. With `current`, it already has
    everything the first one has."""
    second = tmp_path / "second.git"
    subprocess.run(["git", "init", "-q", "--bare", str(second)], check=True)
    if current:
        _git(env.here, "push", str(second), "HEAD:refs/heads/specs-trunk")
    for address in (env.remote, second):
        _git(env.here, "remote", "set-url", "--add", "--push", "origin", str(address))
    return second


@pytest.mark.parametrize("current", [False, True], ids=["new-address", "current-address"])
def test_an_old_measurement_is_not_sent_to_another_push_address(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, current: bool,
) -> None:
    """O5. The upstream already has the measurement an older wfctl stored, so
    comparing with it alone finds nothing, and the push would give the whole
    history to an address that doesn't have it yet."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, _DATA)
    _commit(env.here)
    _git(env.here, "push")
    second = _second_push_address(env, tmp_path, current=current)
    _write(env.spec_dir, "spec.md")

    code, out, _ = _cli(monkeypatch, env.here, env.project)

    pushed = f"{BRANCH}/spec.md" in _remote_files(env.remote)
    if current:
        assert code == 0, out
        assert pushed and f"{BRANCH}/spec.md" in _remote_files(second)
    else:
        assert code == 1, out
        assert "holds a measurement, and a push address of origin doesn't have it" in out.splitlines()[0]
        assert "remote get-url --push --all origin" in out
        assert not pushed and _git(second, "for-each-ref") == ""


def test_a_push_address_that_cannot_be_read_gets_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """O5. wfctl can't tell what the address already has, so it can't tell
    whether the push would publish a measurement."""
    env = _store_setup(tmp_path)
    second = _second_push_address(env, tmp_path, current=True)
    second.rename(tmp_path / "gone.git")
    _write(env.spec_dir, "spec.md")

    assert _store(env).outcome in ("not_pushed", "git_failed")
    assert f"{BRANCH}/spec.md" not in _remote_files(env.remote)


def test_a_rewritten_push_address_is_checked_where_git_sends_to(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """O5. Git applies its `insteadOf` rules once to a push address. wfctl asked
    for the rewritten address and gave it back to Git, which rewrote it again.
    So with two rules in a row, wfctl checked one repository and the push went to
    another, along with an old measurement that one didn't have."""
    env = _store_setup(tmp_path)
    target = _second_push_address(env, tmp_path, current=True)
    before = _git(target, "rev-parse", "specs-trunk")
    _held(env, "another folder")
    _git(env.here, "push", str(env.remote), "HEAD:refs/heads/specs-trunk")
    _git(env.here, "fetch")
    checked = tmp_path / "checked.git"
    subprocess.run(["git", "clone", "-q", "--bare", str(env.remote), str(checked)], check=True)
    _git(env.here, "config", "--replace-all", "remote.origin.pushurl", str(env.remote))
    _git(env.here, "remote", "set-url", "--add", "--push", "origin", "alias:specs")
    _git(env.here, "config", f"url.{target}.insteadOf", "alias:specs")
    _git(env.here, "config", f"url.{checked}.insteadOf", str(target))
    _write(env.spec_dir, "spec.md")

    code, out, _ = _cli(monkeypatch, env.here, env.project)

    assert code == 1, out
    assert "holds a measurement, and a push address of origin doesn't have it" in out.splitlines()[0]
    assert _git(target, "rev-parse", "specs-trunk") == before
    assert f"{BRANCH}/spec.md" not in _remote_files(env.remote)


def test_a_measurement_deleted_since_is_not_sent_to_another_push_address(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """O5. The latest files hold no measurement, but a push sends every commit
    the address lacks, and the one that added it is still in the history."""
    env = _store_setup(tmp_path)
    second = _second_push_address(env, tmp_path, current=True)
    before = _git(second, "rev-parse", "specs-trunk")
    held = _held(env, "added and then deleted")
    _git(env.here, "push", str(env.remote), "HEAD:refs/heads/specs-trunk")
    _git(env.here, "fetch")
    _write(env.spec_dir, "spec.md")

    code, out, _ = _cli(monkeypatch, env.here, env.project)

    assert code == 1, out
    assert out.splitlines()[0].startswith(f"✗ not pushed: commit {held} holds a measurement, and a push address")
    assert _git(second, "rev-parse", "specs-trunk") == before


def _pre_push_hook(env: types.SimpleNamespace, tmp_path: Path) -> Path:
    """A `pre-push` hook that commits a measurement in the store, as a hook that
    generates files could, and writes a line to the log this returns."""
    log = tmp_path / "hook.log"
    hook = env.here / ".git" / "hooks" / "pre-push"
    hook.parent.mkdir(exist_ok=True)
    hook.write_text(
        f"#!/bin/sh\necho ran >> '{log}'\nmkdir -p 360-other\necho '{{}}' > 360-other/{_DATA}\n"
        f"git add -f 360-other/{_DATA}\ngit commit -q -m hook 2>/dev/null\nexit 0\n")
    hook.chmod(0o755)
    return log


@pytest.mark.parametrize("held", [False, True], ids=["clean", "holds-a-measurement"])
def test_a_pre_push_hook_runs_only_for_the_push_and_changes_nothing_in_it(
    tmp_path: Path, held: bool,
) -> None:
    """O5. Git runs `pre-push` for a dry run too. A hook can upload files or
    commit, so it must not run before the check has passed. What it commits
    during the push wasn't checked, so that can't go out with it."""
    env = _store_setup(tmp_path)
    second = _second_push_address(env, tmp_path, current=not held)
    if held:
        _held(env, "another folder")
        _git(env.here, "push", "--no-verify", str(env.remote), "HEAD:refs/heads/specs-trunk")
        _git(env.here, "fetch")
    log = _pre_push_hook(env, tmp_path)
    _write(env.spec_dir, "spec.md")

    result = _store(env)

    if held:
        assert result.outcome == "holds_measurement"
        assert not log.exists()
        return
    assert result.outcome == "stored", result.message
    assert log.read_text().split() == ["ran", "ran"]  # once for each address
    for remote in (env.remote, second):
        assert f"{BRANCH}/spec.md" in _remote_files(remote)
        assert _measurements_in(_remote_paths(remote)) == set()


@pytest.mark.parametrize("reported", [
    "", "one address missing", "another commit", "a flag wfctl doesn't know", "no range",
])
def test_nothing_is_pushed_when_git_does_not_say_what_would_go_where(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, reported: str,
) -> None:
    """O5. The check is only as good as the report it reads. One that leaves out
    an address, or that wfctl can't read, says nothing about what would be sent."""
    env = _store_setup(tmp_path)
    second = _second_push_address(env, tmp_path, current=True)
    before = [_git(remote, "rev-parse", "specs-trunk") for remote in (env.remote, second)]
    _write(env.spec_dir, "spec.md")
    real = subprocess.run

    def run(argv: list[str], **kwargs: object) -> object:
        done = real(argv, **kwargs)  # type: ignore[call-overload]
        if "--dry-run" not in argv:
            return done
        first, _, rest = done.stdout.partition("Done\n")
        done.stdout = {
            "": "",
            "one address missing": first + "Done\n",
            "another commit": re.sub(r"\.\.[0-9a-f]+", ".." + "0" * 40, done.stdout),
            "a flag wfctl doesn't know": first + "Done\n" + rest.replace("\n \t", "\n?\t"),
            "no range": re.sub(r"[0-9a-f]+\.\.[0-9a-f]+", "[updated]", done.stdout),
        }[reported]
        return done

    monkeypatch.setattr(_spec_store.subprocess, "run", run)

    code, out, _ = _cli(monkeypatch, env.here, env.project)

    monkeypatch.undo()
    assert code == 1, out
    assert "git didn't say what this push would send to each address of origin" in out
    assert [_git(remote, "rev-parse", "specs-trunk") for remote in (env.remote, second)] == before


def test_a_grafts_file_does_not_hide_a_measurement(tmp_path: Path) -> None:
    """O5. A grafts file changes a commit's parents for `git log`, so one can
    leave the commit that added a measurement out of the history wfctl reads."""
    env = _store_setup(tmp_path)
    base = _git(env.here, "rev-parse", "HEAD").strip()
    held = _held(env, "added and then deleted")
    _write(env.here / "360-other", "spec.md")
    top = _commit(env.here)
    (env.here / ".git" / "info").mkdir(exist_ok=True)
    (env.here / ".git" / "info" / "grafts").write_text(f"{top} {base}\n")
    _write(env.spec_dir, "spec.md")

    result = _store(env)

    assert result.outcome == "holds_measurement", result.message
    assert result.commits == (held,)


def test_a_store_pushes_no_submodule(tmp_path: Path) -> None:
    """O5. With `push.recurseSubmodules` set, a push also sends a submodule's
    commits to the submodule's own remote, and wfctl never reads those."""
    env = _store_setup(tmp_path)
    inner_remote = tmp_path / "inner.git"
    subprocess.run(["git", "clone", "-q", "--bare", str(env.remote), str(inner_remote)], check=True)
    _git(env.here, "-c", "protocol.file.allow=always", "submodule", "add", "-q", str(inner_remote), "inner")
    inner = env.here / "inner"
    for key, value in (("user.email", "t@example.com"), ("user.name", "T")):
        _git(inner, "config", key, value)
    _write(inner, _DATA)
    _commit(inner)
    _commit(env.here)
    _git(env.here, "config", "push.recurseSubmodules", "on-demand")
    before = _git(inner_remote, "for-each-ref")
    _write(env.spec_dir, "spec.md")

    result = _store(env)

    assert result.outcome == "stored", result.message
    assert _git(inner_remote, "for-each-ref") == before


def test_the_command_that_lists_addresses_quotes_the_remotes_name() -> None:
    """Git allows `;` in a remote's name, and the user pastes this command."""
    assert _spec_store._list_addresses("/a b", "x;y") == "git -C '/a b' remote get-url --push --all 'x;y'"


def test_a_staged_measurement_does_not_block_another_branchs_store(tmp_path: Path) -> None:
    """O4. Git refuses a merge while anything is staged, and the message sends
    the user to the branch that owns the folder. Its store found nothing to
    commit and left the file staged, so no store could ever go through."""
    env = _store_setup(tmp_path)
    _write(env.here / "360-other", "spec.md")
    _store(env, "360-other")
    _write(env.here / "360-other", _DATA)
    _git(env.here, "add", "-f", f"360-other/{_DATA}")
    _git(env.there, "pull", "-q")
    _write(env.there / "100", "moved.md")
    _commit(env.there)
    _git(env.there, "push")
    _write(env.spec_dir, "spec.md")
    assert _store(env).outcome == "merge_blocked_staged"

    assert _store(env, "360-other").outcome == "already_stored"

    assert _store(env).outcome == "stored"
    assert (env.here / "360-other" / _DATA).is_file()
    assert _measurements_in(_remote_paths(env.remote)) == set()


@pytest.mark.parametrize("how", ["rm", "git-rm", "added-then-deleted"])
def test_a_deleted_measurement_is_stored_and_blocks_no_other_branch(tmp_path: Path, how: str) -> None:
    """O4 and O5. A user who takes an old measurement out of a public store was
    told it was stored, while the file stayed on the remote. A staged deletion
    also blocked the merge for every other branch."""
    env = _store_setup(tmp_path)
    old = env.here / "360-other" / _DATA
    _write(env.here / "360-other", "spec.md", *([] if how == "added-then-deleted" else [_DATA]))
    _commit(env.here)
    _git(env.here, "push")
    if how == "added-then-deleted":
        _write(env.here / "360-other", _DATA)
        _git(env.here, "add", "-f", str(old))
    if how == "git-rm":
        _git(env.here, "rm", "-q", str(old))
    else:
        old.unlink()
    _git(env.there, "pull", "-q")
    _write(env.there / "100", "moved.md")
    _commit(env.there)
    _git(env.there, "push")

    result = _store(env, "360-other")

    assert result.outcome == ("already_stored" if how == "added-then-deleted" else "stored")
    assert result.files == (() if how == "added-then-deleted" else (_DATA,))
    assert f"360-other/{_DATA}" not in _remote_files(env.remote)
    _write(env.spec_dir, "spec.md")
    assert _store(env).outcome == "stored"


def test_a_push_address_ahead_of_this_machine_is_not_said_to_lack_a_commit(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """O5. wfctl can't compare with a commit it doesn't have. The message said
    the address lacked one it had, and told the user to remove the address."""
    env = _store_setup(tmp_path)
    _write(env.spec_dir, _DATA)
    _commit(env.here)
    _git(env.here, "push")
    second = _second_push_address(env, tmp_path, current=True)
    _git(env.there, "pull", "-q")
    _write(env.there / "100", "moved.md")
    _commit(env.there)
    _git(env.there, "push", str(second), "HEAD:refs/heads/specs-trunk")
    _write(env.spec_dir, "spec.md")

    code, out, _ = _cli(monkeypatch, env.here, env.project)

    assert code == 1, out
    assert "a push address of origin has commits this machine doesn't" in out
    assert "doesn't have it" not in out
    assert f"{BRANCH}/spec.md" not in _remote_files(env.remote)
