"""Sending measurements to the private repository the user names (#1384).

Every repository here is a real one with a bare remote under `tmp_path`, since
what's refused and what's sent both come from what git reports.
"""
from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

import click
import pytest
from typer.testing import CliRunner

from tests.conftest import git_repo
from tests.fixtures.measure.builders import write_measurement
from wfctl import evidence
from wfctl.cli import app
from wfctl.core import private_dir, record_checkout
from wfctl.evidence._measure import _publish

runner = CliRunner()
FILES = ("measurement-records.jsonl", "measurement.json", "measurement.md")
MANIFEST = ".wf-skills-manifest.json"


def _git(cwd: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(cwd), *args], check=True, capture_output=True, text=True,
    ).stdout


def with_remote(tmp_path: Path, name: str) -> tuple[Path, Path]:
    """A checkout on `main` that tracks a bare remote, as `(checkout, remote)`."""
    remote = tmp_path / "remotes" / f"{name}.git"
    remote.mkdir(parents=True)
    _git(remote, "init", "-q", "--bare", "-b", "main")
    checkout = git_repo(tmp_path / name)
    # `git_repo` copies one commit into every repository, and two that share a
    # commit read as copies of each other.
    _git(checkout, "commit", "-q", "--amend", "-m", f"start {name}")
    _git(checkout, "remote", "add", "origin", str(remote))
    _git(checkout, "push", "-q", "-u", "origin", "main")
    return checkout, remote


def set_private_repo(main: Path, path: object) -> None:
    """Write the setting by hand, as a file from before a check would have it."""
    manifest = main / MANIFEST
    held = json.loads(manifest.read_text()) if manifest.exists() else {}
    held["measurement_repo"] = str(path) if isinstance(path, Path) else path
    manifest.write_text(json.dumps(held))


def sent_to(remote: Path) -> set[str]:
    return {p for p in _git(remote, "ls-tree", "-r", "--name-only", "main").splitlines()
            if p.startswith("measurements/")}


class Sync:
    """A project, its spec store and state repository, and a private repository."""

    def __init__(self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        self.tmp, self.monkeypatch = tmp_path, monkeypatch
        self.main, self.code_remote = with_remote(tmp_path, "app")
        self.specs, self.spec_remote = with_remote(tmp_path, "specs")
        self.state, self.state_remote = with_remote(tmp_path, "state")
        self.private, self.remote = with_remote(tmp_path, "notes")
        # The manifest is ignored in a real project, and `git status` says so.
        (self.main / ".git" / "info" / "exclude").write_text(f"{MANIFEST}\n")
        monkeypatch.setenv("WFCTL_SPEC_DIR", str(self.specs))
        monkeypatch.setenv("WFCTL_STATE_DIR", str(self.state))
        monkeypatch.setenv("NO_COLOR", "1")
        monkeypatch.chdir(self.main)

    @property
    def manifest(self) -> Path:
        return self.main / MANIFEST

    def folder(self, branch: str) -> Path:
        return private_dir(self.main, branch) / "measurement"

    def saved(self, *branches: str) -> None:
        for branch in branches:
            write_measurement(self.folder(branch), branch)
            record_checkout(self.main, self.folder(branch), has_reports=False)

    def run(self, *args: str, code: int = 0) -> str:
        result = runner.invoke(app, [*args])
        assert result.exit_code == code, result.output
        return result.output

    def choose(self, path: Path | str | None = None, code: int = 0) -> str:
        return self.run("measurement-repo", str(path or self.private), code=code)

    def send(self, code: int = 0) -> str:
        return self.run("store", "measurements", code=code)

    def commits(self) -> int:
        return int(_git(self.remote, "rev-list", "--count", "main"))


@pytest.fixture
def sync(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Sync:
    return Sync(tmp_path, monkeypatch)


# --- The setting --------------------------------------------------------------


def test_the_path_can_be_set_shown_and_cleared(sync: Sync) -> None:
    """C14 (O12). The path names a private repository, so it must never show up
    in the project's own changes."""
    sync.manifest.write_text('{"tracker": "github"}')
    before = _git(sync.main, "status", "--porcelain")

    assert "no private repository set" in sync.run("measurement-repo")
    sync.choose()
    assert str(sync.private) in sync.run("measurement-repo")
    assert json.loads(sync.manifest.read_text())["measurement_repo"] == str(sync.private)
    assert _git(sync.main, "status", "--porcelain") == before
    sync.run("measurement-repo", "--unset")
    assert "no private repository set" in sync.run("measurement-repo")
    assert json.loads(sync.manifest.read_text()) == {"tracker": "github"}
    sync.run("measurement-repo", str(sync.private), "--unset", code=2)


def test_the_path_is_not_saved_in_a_manifest_git_tracks(sync: Sync) -> None:
    """C14 (O12). The next commit would publish where the private repository is."""
    sync.manifest.write_text("{}")
    _git(sync.main, "add", "-f", MANIFEST)

    out = sync.choose(code=1)

    assert "Git tracks" in out and MANIFEST in out
    assert sync.manifest.read_text() == "{}"


def test_a_path_in_a_manifest_git_tracks_is_ignored(sync: Sync) -> None:
    """C15 (O13). A manifest someone else committed can name any repository, and
    using it would send this user's measurements there."""
    sync.saved("41-x")
    set_private_repo(sync.main, sync.private)
    _git(sync.main, "add", "-f", MANIFEST)

    out = sync.send(code=1)

    assert "✗ measurements not sent (" in out
    assert "Git tracks" in out
    assert sent_to(sync.remote) == set()


def test_a_path_set_from_a_worktree_is_saved_in_the_main_checkout(sync: Sync) -> None:
    """C38 (O12). A worktree's manifest goes when the worktree does, and the
    removal that needs the setting is what deletes it."""
    worktree = sync.tmp / "wt"
    _git(sync.main, "worktree", "add", "-q", "-b", "41-x", str(worktree))
    (worktree / MANIFEST).write_text('{"tracker": "github"}')
    sync.monkeypatch.chdir(worktree)

    sync.choose()

    assert (worktree / MANIFEST).read_text() == '{"tracker": "github"}'
    assert json.loads(sync.manifest.read_text())["measurement_repo"] == str(sync.private)
    assert str(sync.private) in sync.run("measurement-repo")


@pytest.mark.parametrize("which, reason", [
    ("main", "it's the code repository"),
    ("code-worktree", "it's the code repository"),
    ("specs", "it's the spec store"),
    ("state", "it's the state repository"),
    ("link", "it's the spec store"),
    ("inside", "it isn't the top of a Git checkout"),
    ("plain", "it isn't the top of a Git checkout"),
    ("missing", "it isn't the top of a Git checkout"),
    ("no-upstream", "its branch has no upstream to push to"),
])
def test_a_folder_that_cannot_hold_private_measurements_is_refused(
    sync: Sync, which: str, reason: str,
) -> None:
    """C16 (O14). The spec store can be public, and a folder with nowhere to
    push would leave the user thinking the measurements are backed up."""
    path = {
        "main": sync.main, "code-worktree": sync.tmp / "wt", "specs": sync.specs, "state": sync.state,
        "link": sync.tmp / "link", "inside": sync.private / "sub",
        "plain": sync.tmp / "plain", "missing": sync.tmp / "nowhere", "no-upstream": sync.private,
    }[which]
    if which == "link":
        path.symlink_to(sync.specs)
    if which == "code-worktree":
        _git(sync.main, "worktree", "add", "-q", "-b", "notes", str(path))
        _git(sync.main, "remote", "remove", "origin")
    if which in ("inside", "plain"):
        path.mkdir()
    if which == "no-upstream":
        _git(path, "branch", "--unset-upstream")

    out = sync.choose(path, code=1)

    assert reason in out
    assert not sync.manifest.exists()


_SAME = [
    ("https://github.com/acme/app.git", "git@github.com:acme/app.git"),
    ("https://github.com/acme/app", "ssh://git@github.com/acme/app.git"),
    ("git@github.com:acme/app.git", "git@work-alias:acme/app"),
    ("https://github.com/acme/app.git", "https://github.com/ACME/App/"),
    ("https://github.com/acme/app.git", "https://me:secret@github.com/acme/app.git"),
    ("https://acme@dev.azure.com/acme/web/_git/app", "git@ssh.dev.azure.com:v3/acme/web/app"),
]


@pytest.mark.parametrize("theirs, ours", _SAME, ids=["ssh", "suffix", "alias", "case", "login", "azure"])
@pytest.mark.parametrize("owner", ["code", "spec store", "state repository"])
def test_a_second_checkout_of_a_repository_wfctl_already_uses_is_refused(
    sync: Sync, owner: str, theirs: str, ours: str,
) -> None:
    """C16 (O14). A second clone of the public spec store is a different folder
    with the same remote, and one address can be written several ways."""
    repo = {"code": sync.main, "spec store": sync.specs, "state repository": sync.state}[owner]
    _git(repo, "remote", "set-url", "origin", theirs)
    _git(sync.private, "remote", "add", "other", ours)

    out = sync.choose(code=1)

    assert f"its remote is the same repository as the {owner}'s" in out
    assert "secret" not in out


@pytest.mark.parametrize("side", ["theirs", "ours"])
def test_a_remote_that_matches_only_where_it_pushes_is_refused(sync: Sync, side: str) -> None:
    """C16 (O14). A remote can fetch from one address and push to another, and
    the push is what publishes."""
    same = "git@github.com:acme/app.git"
    fetches, pushes = (sync.private, sync.main) if side == "theirs" else (sync.main, sync.private)
    _git(fetches, "remote", "add", "other", same)
    _git(pushes, "remote", "set-url", "--push", "origin", same)

    assert "its remote is the same repository as the code's" in sync.choose(code=1)


def test_a_commit_no_branch_holds_any_more_does_not_count_as_shared(sync: Sync) -> None:
    """O14. Git keeps the commits of a remote the user fetched once and
    removed. No push sends them, so they don't make the repository a copy."""
    _git(sync.private, "fetch", "-q", str(sync.main), "main:refs/heads/tried")
    assert "it shares commits with the code" in sync.choose(code=1)
    _git(sync.private, "branch", "-qD", "tried")

    sync.choose()


@pytest.mark.parametrize("theirs, ours", [
    ("https://github.com/acme/app.git", "https://github.com/acme/app-internal.git"),
    ("https://dev.azure.com/acme/public/_git/specs", "https://dev.azure.com/acme/private/_git/specs"),
], ids=["github", "azure"])
def test_another_repository_of_the_same_owner_is_accepted(sync: Sync, theirs: str, ours: str) -> None:
    """C16 (O14). The usual setup is one account with a public repository and a
    private one."""
    _git(sync.main, "remote", "set-url", "origin", theirs)
    _git(sync.private, "remote", "add", "other", ours)

    sync.choose()


@pytest.mark.parametrize("how", ["local clone", "clone of a clone", "unknown address", "shallow"])
@pytest.mark.parametrize("owner", ["code", "spec store", "state repository"])
def test_a_copy_whose_address_gives_nothing_away_is_refused(sync: Sync, owner: str, how: str) -> None:
    """O14. A clone made from a local folder pushes into that folder, and its
    address is a path that matches none of the folder's own remotes. The
    commits the two share are what show it, whatever the address looks like."""
    repo = {"code": sync.main, "spec store": sync.specs, "state repository": sync.state}[owner]
    _git(repo, "commit", "-q", "--allow-empty", "-m", "second")
    _git(repo, "branch", "side")
    _git(repo, "remote", "set-url", "origin", f"https://github.com/acme/{repo.name}.git")
    copy = sync.tmp / "copies" / "notes"
    copy.parent.mkdir()
    source = str(repo)
    if how == "clone of a clone":
        source = str(sync.tmp / "copies" / "first")
        _git(sync.tmp, "clone", "-q", "-b", "side", str(repo), source)
    depth = ["--depth", "1"] if how == "shallow" else []
    _git(sync.tmp, "clone", "-q", "-b", "side", *depth, f"file://{source}", str(copy))
    if how == "unknown address":
        _git(copy, "remote", "set-url", "origin", "ssh://me@gerrit.example:29418/x")
    sync.saved("41-x")

    assert f"it shares commits with the {owner}" in sync.choose(copy, code=1)
    set_private_repo(sync.main, copy)
    assert "it shares commits with" in sync.send(code=1)
    assert "measurement" not in _git(repo, "ls-tree", "-r", "--name-only", "side")


def test_a_sync_run_from_another_repositorys_git_hook_writes_nothing(sync: Sync) -> None:
    """Git gives its hooks the path of the index it's using, and every git call
    under one writes there. The measurement would be staged in that repository,
    and its next commit would hold it."""
    sync.saved("41-x")
    sync.choose()
    index = sync.main / ".git" / "index"
    sync.monkeypatch.setenv("GIT_INDEX_FILE", str(index))

    out = sync.send(code=1)
    sync.monkeypatch.delenv("GIT_INDEX_FILE")

    assert "GIT_INDEX_FILE" in out
    assert "measurement" not in _git(sync.main, "diff", "--cached", "--name-only")


@pytest.mark.parametrize("change, reason", [
    ("remote", "its remote is the same repository as the spec store's"),
    ("upstream", "its branch has no upstream to push to"),
])
def test_a_path_that_stopped_being_private_is_refused_when_it_is_used(
    sync: Sync, change: str, reason: str,
) -> None:
    """C17 (O14, O36). The checkout is the user's, so its remote can change
    after the path was checked and saved."""
    sync.saved("41-x")
    sync.choose()
    if change == "remote":
        _git(sync.private, "remote", "set-url", "origin", str(sync.spec_remote))
    else:
        _git(sync.private, "branch", "--unset-upstream")

    out = sync.send(code=1)

    assert f"✗ measurements not sent ({sync.private}: {reason})" in out
    assert sent_to(sync.remote) == sent_to(sync.spec_remote) == set()


# --- The sync -----------------------------------------------------------------


def test_one_sync_sends_every_branch_and_a_second_adds_nothing(sync: Sync) -> None:
    """C20 (O18, O36). Measurements that couldn't be sent at a removal wait on
    the machine, so any later sync has to take all of them."""
    sync.saved("41-x", "fix/41-x")
    sync.choose()
    before = sync.commits()

    out = sync.send()

    assert "✓ sent 2 measurements to the private repository" in out
    assert sent_to(sync.remote) == {
        f"measurements/app/{branch}/{name}" for branch in ("41-x", "fix/41-x") for name in FILES}
    assert "✓ every measurement is already in the private repository" in sync.send()
    assert sync.commits() == before + 1


def test_a_sync_leaves_the_private_repositorys_other_changes_alone(sync: Sync) -> None:
    """C21 (O19). The repository holds the user's own notes, and a commit they
    didn't make would push work in progress."""
    sync.saved("41-x")
    sync.choose()
    (sync.private / "README.md").write_text("edited\n")
    (sync.private / "draft.md").write_text("staged\n")
    (sync.private / "measurements").mkdir()
    (sync.private / "measurements" / "notes.md").write_text("mine\n")
    _git(sync.private, "add", "draft.md")

    sync.send()

    assert _git(sync.private, "status", "--porcelain").splitlines() == [
        " M README.md", "A  draft.md", "?? measurements/"]
    changed = _git(sync.remote, "show", "--name-only", "--format=", "main").split()
    assert sorted(changed) == sorted(f"measurements/app/41-x/{name}" for name in FILES)


@pytest.mark.parametrize("staged", [True, False], ids=["staged", "not-staged"])
def test_a_measurement_the_user_deletes_there_carries_nothing_else_along(sync: Sync, staged: bool) -> None:
    """O19. The user is cleaning up their own repository. A commit made for the
    deletion took everything else they had staged, such as a private draft."""
    sync.saved("41-x", "42-y")
    sync.choose()
    sync.send()
    _git(sync.private, "pull", "-q")
    shutil.rmtree(sync.folder("41-x"))
    gone = sync.private / "measurements" / "app" / "41-x"
    if staged:
        _git(sync.private, "rm", "-rq", str(gone))
    else:
        shutil.rmtree(gone)
    (sync.private / "draft.md").write_text("mine\n")
    _git(sync.private, "add", "draft.md")
    before = sync.commits()

    out = sync.send()

    assert "every measurement is already in the private repository" in out
    assert sync.commits() == before
    assert _git(sync.private, "diff", "--cached", "--name-only", "--", "draft.md") == "draft.md\n"


def test_a_send_the_remote_refuses_says_why(sync: Sync) -> None:
    """O17. Git prints the remote's address first and the reason below it. The
    message kept the first line, so no wfctl command showed the reason."""
    hook = sync.remote / "hooks" / "pre-receive"
    hook.parent.mkdir(exist_ok=True)
    hook.write_text("#!/bin/sh\nexit 1\n")
    hook.chmod(0o755)
    sync.saved("41-x")
    sync.choose()

    assert "pre-receive hook declined" in sync.send(code=1)


# The ssh command is a script that only prints, so nothing leaves the machine.
@pytest.mark.real_remote
@pytest.mark.parametrize("reason", [
    "git@example.com: Permission denied (publickey).", "ERROR: Repository not found.",
    "Host key verification failed.",
])
def test_a_send_ssh_refuses_says_why(sync: Sync, reason: str) -> None:
    """O17. SSH prints the reason first, and git's own error after it says only
    that it couldn't read from the remote."""
    ssh = sync.tmp / "ssh"
    ssh.write_text(f"#!/bin/sh\necho '{reason}' >&2\nexit 255\n")
    ssh.chmod(0o755)
    _git(sync.private, "config", "core.sshCommand", str(ssh))
    _git(sync.private, "remote", "set-url", "origin", "ssh://git@example.com/acme/notes.git")
    sync.saved("41-x")
    sync.choose()

    assert reason in sync.send(code=1)


def test_an_empty_private_repository_asks_for_a_first_commit(sync: Sync) -> None:
    """O14. A clone of a new repository has an upstream but nothing in it, so
    saying it has no upstream sends the user the wrong way."""
    _git(sync.tmp, "init", "-q", "--bare", "new.git")
    _git(sync.tmp, "clone", "-q", "new.git", "new")

    assert "it has no commits yet, so make one and push it" in sync.choose(sync.tmp / "new", code=1)


@pytest.mark.parametrize("marks", ["theirs", "both", "none"])
def test_a_measurement_another_checkout_wrote_is_not_sent(sync: Sync, marks: str) -> None:
    """C34 (O31). `~/work/app` and `~/oss/app` share one private folder, and
    this project's repository may not be where the other's times belong."""
    sync.saved("41-x", "42-y")
    written_by = sync.folder("42-y") / ".written-by"
    if marks != "both":
        for mark in written_by.iterdir():
            mark.unlink()
    if marks != "none":
        (written_by / "another-1").write_text("/home/someone/oss/app\n")
    sync.choose()

    out = sync.send()

    assert "✓ sent 1 measurement to the private repository" in out
    assert (f"ℹ 1 measurement not sent, since another checkout of this project wrote to it:"
            f" {sync.folder('42-y')}") in out
    assert sent_to(sync.remote) == {f"measurements/app/41-x/{name}" for name in FILES}


@pytest.mark.parametrize("login", ["user:hunter2@", "hunter2@", "user:hunter2@odd@"])
def test_a_printed_reason_leaves_out_the_login_in_an_address(sync: Sync, login: str) -> None:
    """C35 (O32). Git quotes the remote's address when a push fails, and that
    line ends up in a terminal log or a pasted bug report."""
    sync.saved("41-x")
    sync.choose()
    said = f"fatal: unable to access 'https://{login}host.example/x/': The requested URL returned error: 403"

    def fails(*_args: object) -> int:
        raise _publish.Failed(said)

    sync.monkeypatch.setattr(_publish, "publish", fails)

    out = sync.send(code=1)

    assert "https://host.example/x/" in out
    assert "hunter2" not in out and "user" not in out


@pytest.mark.parametrize("rules", [".gitignore", ".git/info/exclude"])
def test_a_file_the_private_repository_ignores_is_sent_with_the_others(sync: Sync, rules: str) -> None:
    """C39 (O36, O37). Git once pushed the other two files and reported success,
    and the records are the file nothing else can rebuild."""
    sync.saved("41-x")
    (sync.private / rules).write_text("measurement-records.jsonl\n")
    sync.choose()

    assert "✓ sent 1 measurement to the private repository" in sync.send()
    assert sent_to(sync.remote) == {f"measurements/app/41-x/{name}" for name in FILES}


def test_the_help_names_each_way_a_send_exits_1(sync: Sync) -> None:
    """A measurement that isn't sent makes the command exit 1 even when the
    rest were sent, and a script reading the exit code needs to know why."""
    # GitHub Actions makes typer style its help, whatever `NO_COLOR` says.
    out = " ".join(click.unstyle(sync.run("store", "measurements", "--help")).split())

    assert "Exits 1 when" in out and "any measurement is left unsent" in out


def test_with_no_path_set_the_command_says_how_to_set_one(sync: Sync) -> None:
    """C40 (O36). Keeping measurements on the machine is a choice, not a failure."""
    sync.saved("41-x")

    out = sync.send()

    assert "ℹ no private repository set, so measurements stay on this machine" in out
    assert "wfctl measurement-repo <path>" in out


def test_a_measurement_whose_push_failed_is_sent_by_the_next_sync(sync: Sync) -> None:
    """C44 (O18). A failed sync leaves nothing to resume from, so the next one
    has to notice that the measurement still isn't there."""
    sync.saved("41-x")
    sync.choose()
    before = sync.commits()
    away = sync.remote.with_name("away.git")
    sync.remote.rename(away)
    out = sync.send(code=1)
    assert "✗ measurements not sent (" in out and "unreachable" in out
    away.rename(sync.remote)

    sync.send()
    sync.send()

    assert len(sent_to(sync.remote)) == 3
    assert sync.commits() == before + 1


# --- Files from another part of wfctl's repository ------------------------------


def _another_remote(sync: Sync, owner: Path) -> None:
    _git(sync.private, "remote", "add", "other", _git(owner, "remote", "get-url", "origin").strip())


@pytest.mark.parametrize("which", [
    "code", "spec store", "state repository", "worktree", "inside", "plain", "missing", "no-upstream", "no-commits",
    "code remote", "spec store remote", "state repository remote", "code commits", "spec store commits",
    "state repository commits", "tracked", "not absolute", "hook"])
def test_a_repository_refused_for_measurements_is_refused_for_other_files(sync: Sync, which: str) -> None:
    """One check decides for both, so a repository that isn't private enough for
    one can't get the other (#1432, C30)."""
    owners = {"code": sync.main, "spec store": sync.specs, "state repository": sync.state}
    chosen: Path | str = owners.get(which, sync.private)
    owner = owners.get(which.rpartition(" ")[0])
    if owner and which.endswith("remote"):
        _another_remote(sync, owner)
    elif owner and which.endswith("commits"):
        _git(sync.private, "fetch", "-q", str(owner), "main:copy")
    match which:
        case "worktree":
            chosen = sync.tmp / "wt"
            _git(sync.main, "worktree", "add", "-q", "-b", "notes", str(chosen))
        case "inside" | "plain":
            chosen = (sync.private if which == "inside" else sync.tmp) / "sub"
            chosen.mkdir()
        case "missing":
            chosen = sync.tmp / "nowhere"
        case "not absolute":
            chosen = "notes"
        case "no-upstream":
            _git(sync.private, "branch", "--unset-upstream")
        case "no-commits":
            chosen = sync.tmp / "empty"
            _git(sync.tmp, "init", "-q", str(chosen))
        case "hook":
            sync.monkeypatch.setenv("GIT_DIR", str(sync.main / ".git"))
    set_private_repo(sync.main, chosen)
    if which == "tracked":
        _git(sync.main, "add", "-f", MANIFEST)
    repos = [str(sync.state)]
    offered: list[str] = []

    def offer() -> dict[str, dict[str, bytes]]:
        offered.append(which)
        return {"notes/a": {"a.json": b"{}"}}

    measured = evidence.sync_measurements(sync.main, repos)
    other = evidence.send_private_files(sync.main, repos, offer, lambda *_: True, lambda folders: "notes")

    assert other.state == measured.state == "refused" and other.reason == measured.reason != ""
    assert offered == []
    with pytest.raises(evidence.MeasurementRepoRefused) as refused:
        evidence.private_repo(sync.main, repos)
    assert str(refused.value) == other.reason
    sync.monkeypatch.delenv("GIT_DIR", raising=False)
    assert sync.commits() == 1


def test_other_files_go_to_the_repository_measurements_go_to(sync: Sync) -> None:
    assert evidence.private_repo(sync.main, []) is None
    given: dict[str, dict[str, bytes]] = {"notes/a": {"a.json": b"{}"}}

    def send() -> evidence.SyncResult:
        return evidence.send_private_files(sync.main, [], lambda: given, lambda *_: True, lambda folders: f"add {folders[0]}")

    assert send().state == "unset"
    sync.choose()
    assert evidence.private_repo(sync.main, []) == sync.private
    assert (send().state, send().state) == ("sent", "current")
    assert _git(sync.remote, "show", "main:notes/a/a.json") == "{}"
    assert _git(sync.remote, "log", "-1", "--format=%s", "main").strip() == "add notes/a"
