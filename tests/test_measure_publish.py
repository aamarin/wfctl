"""What reaches the private repository, whatever state the user's clone is in (#1384).

The clone belongs to the user. An earlier sync staged and committed through its
files, and three reviews in a row found another state that changed what was
sent. Each test here compares the remote's files with this machine's, and most
also check that the sync changed nothing in the clone.
"""
from __future__ import annotations

import shutil
import subprocess
import threading
import time
from collections.abc import Iterator
from pathlib import Path

import pytest

from tests.fixtures.measure.builders import write_measurement
from tests.test_measure_concurrent import (
    BRANCH, RECORDS, REPORT, SUMMARY, Machine, contents, from_another_machine, whole,
)
from tests.test_measure_concurrent import machine as _machine
from tests.test_measure_sync import FILES, _git, sent_to
from wfctl.core import record_checkout

machine = _machine
WHERE = f"measurements/app/{BRANCH}"
ME = ("-c", "user.name=T", "-c", "user.email=t@example.com")


def clone_state(clone: Path) -> dict[str, object]:
    """Everything in the user's clone that a sync must leave as it was."""
    return {
        "head": _git(clone, "rev-parse", "HEAD"),
        "branch": _git(clone, "symbolic-ref", "HEAD"),
        "branches": _git(clone, "for-each-ref", "refs/heads", "refs/tags", "refs/stash"),
        "index": _git(clone, "ls-files", "--stage", "-v"),
        "merging": (clone / ".git" / "MERGE_HEAD").exists(),
        "files": {str(p.relative_to(clone)): p.read_bytes() for p in sorted(clone.rglob("*"))
                  if p.is_file() and ".git" not in p.relative_to(clone).parts},
    }


def hook(repo: Path, name: str, script: str) -> None:
    path = (repo / "hooks" if (repo / "HEAD").exists() else repo / ".git" / "hooks") / name
    path.parent.mkdir(exist_ok=True)
    path.write_text(f"#!/bin/sh\n{script}\n")
    path.chmod(0o755)


def newer(machine: Machine) -> dict[str, bytes]:
    """Measure again, with all three files different from the last ones."""
    machine.measure()
    folder = machine.folder(BRANCH)
    # A branch with no usage can get the same report twice.
    (folder / REPORT).write_bytes((folder / REPORT).read_bytes() + b"\nnewer\n")
    return contents(folder)


def put_clone_in(machine: Machine, state: str) -> None:
    clone = machine.private
    flag, _, name = state.partition(":")
    path = f"{WHERE}/{name or RECORDS}"
    # The files as an earlier sync or a `git pull` leaves them.
    _git(clone, "pull", "-q")
    if flag == "untracked-and-ignored":
        _git(clone, "rm", "-q", "--cached", path)
        (clone / ".gitignore").write_text(f"/{path}\n")
    elif flag == "ignored":
        (clone / ".gitignore").write_text(f"/{path}\n")
    elif flag in ("assume-unchanged", "skip-worktree"):
        _git(clone, "update-index", f"--{flag}", path)
    elif flag == "staged-half":
        (clone / path).write_text("half\n")
        _git(clone, "add", path)
    elif flag == "edited":
        (clone / path).write_text("half\n")
    elif flag == "deleted":
        shutil.rmtree(clone / WHERE)
    elif flag == "deletion-staged":
        _git(clone, "rm", "-rq", WHERE)
    elif flag == "unpushed-commit":
        (clone / "draft.md").write_text("mine\n")
        _git(clone, "add", "draft.md")
        _git(clone, *ME, "commit", "-qm", "draft")
    elif flag == "staged-draft":
        (clone / "draft.md").write_text("mine\n")
        _git(clone, "add", "draft.md")
    elif flag == "stashed":
        (clone / path).write_text("half\n")
        _git(clone, *ME, "stash", "-q")
    elif flag == "autocrlf":
        _git(clone, "config", "core.autocrlf", "true")
        _git(clone, "config", "core.safecrlf", "true")
    elif flag == "sparse":
        _git(clone, "sparse-checkout", "set", "--no-cone", "/*", "!/measurements/")
    elif flag == "behind":
        _git(clone, "reset", "-q", "--hard", "HEAD~1")
    elif flag == "conflicted-merge":
        _git(clone, "checkout", "-q", "-b", "side", "HEAD~1")
        (clone / WHERE).mkdir(parents=True, exist_ok=True)
        (clone / path).write_text("side\n")
        _git(clone, "add", "-f", path)
        _git(clone, *ME, "commit", "-qm", "side")
        _git(clone, "checkout", "-q", "main")
        merged = subprocess.run(["git", "-C", str(clone), *ME, "merge", "-q", "side"], capture_output=True)
        assert merged.returncode, "the merge has to stop on a conflict"
    else:
        assert flag == "clean"


PER_FILE = ["untracked-and-ignored", "ignored", "assume-unchanged", "skip-worktree", "staged-half", "edited"]
STATES = [*(f"{state}:{name}" for state in PER_FILE for name in FILES),
          "clean", "deleted", "deletion-staged", "unpushed-commit", "staged-draft", "stashed", "autocrlf",
          "sparse", "behind", "conflicted-merge"]


# --- The state of the clone ---------------------------------------------------


@pytest.mark.parametrize("state", STATES)
def test_the_state_of_the_clone_does_not_change_what_is_sent(machine: Machine, state: str) -> None:
    """The findings on this pull request, and the states the prototype was
    tried in. With `untracked-and-ignored`, the sync pushed two of the three
    files, printed "sent", and exited 0."""
    machine.choose()
    machine.measure()
    machine.sync()
    put_clone_in(machine, state)
    ours = newer(machine)
    before, commits = clone_state(machine.private), machine.commits()

    result = machine.sync()

    assert (result.state, result.sent, result.exit_code) == ("sent", 1, 0), result
    assert machine.remote_copies()[-1] == ours
    assert clone_state(machine.private) == before
    assert machine.commits() == commits + 1
    assert "draft.md" not in _git(machine.remote, "ls-tree", "--name-only", "main")
    assert machine.sync().state == "current"
    assert machine.commits() == commits + 1


@pytest.mark.parametrize("state", STATES)
def test_the_state_of_the_clone_does_not_let_a_newer_copy_be_replaced(machine: Machine, state: str) -> None:
    """The check for newer data read the clone's files. With the copy deleted
    there and not committed, or left out by a sparse checkout, the sync found
    nothing to protect and replaced the other machine's measurement."""
    machine.choose()
    machine.measure()
    machine.sync()
    theirs = from_another_machine(machine)
    put_clone_in(machine, state)
    ours = newer(machine)
    before, commits = clone_state(machine.private), machine.commits()

    out = machine.send(code=1)

    assert "✗ 1 measurement not sent" in out and WHERE in out
    assert machine.remote_copies()[-1] == theirs
    assert machine.commits() == commits
    assert clone_state(machine.private) == before
    assert contents(machine.folder(BRANCH)) == ours


@pytest.mark.parametrize("kind", ["shallow", "worktree", "partial"])
def test_every_kind_of_clone_can_send(machine: Machine, kind: str) -> None:
    """A shallow or partial clone lacks objects the commit builds on, and a
    linked worktree keeps its index in another folder."""
    _git(machine.remote, "config", "uploadpack.allowFilter", "true")
    clone = machine.tmp / "other-clone"
    if kind == "worktree":
        _git(machine.private, "worktree", "add", "-q", "--track", "-b", "wt", str(clone), "origin/main")
    else:
        how = ["--depth", "1"] if kind == "shallow" else ["--filter=blob:none"]
        _git(machine.tmp, "clone", "-q", *how, f"file://{machine.remote}", str(clone))
        _git(clone, "config", "user.name", "T")
        _git(clone, "config", "user.email", "t@example.com")
    machine.choose(clone)
    machine.measure()
    machine.sync()
    from_another_machine(machine, "9-z")
    ours = newer(machine)

    assert machine.sync().state == "sent"

    assert machine.remote_copies()[-1] == ours
    assert len(machine.remote_copies("9-z")) == 1


def test_a_branch_named_inside_another_does_not_stop_the_sync(machine: Machine) -> None:
    """Git can't hold `feat` and `feat/add` at once, but this machine keeps
    the measurement of a deleted branch. After `feat` was deleted and
    `feat/add` made, every sync failed on a folder that already existed."""
    machine.choose()
    for branch in ("feat", "feat/add"):
        write_measurement(machine.folder(branch), branch)
        record_checkout(machine.main, machine.folder(branch), has_reports=False)

    result = machine.sync()

    assert (result.state, result.sent, result.exit_code) == ("sent", 2, 0), result
    for branch in ("feat", "feat/add"):
        assert machine.remote_copies(branch)[-1] == contents(machine.folder(branch))


def test_a_replaced_commit_in_the_clone_does_not_change_what_is_sent(machine: Machine) -> None:
    """`git replace` shows one commit in place of another, in that clone only.
    With the remote's latest commit replaced by an older one, the sync built on
    the older files, and its commit deleted `keep.md` from the remote."""
    clone = machine.private
    (clone / "keep.md").write_text("keep\n")
    _git(clone, "add", "keep.md")
    _git(clone, *ME, "commit", "-qm", "keep")
    _git(clone, "push", "-q")
    _git(clone, "replace", "HEAD", "HEAD~1")
    machine.choose()
    ours = machine.measure()

    result = machine.sync()

    assert (result.state, result.sent, result.exit_code) == ("sent", 1, 0), result
    assert machine.remote_copies()[-1] == ours
    assert "keep.md" in _git(machine.remote, "ls-tree", "--name-only", "main")


def test_a_branch_the_remote_does_not_have_is_named(machine: Machine) -> None:
    """The clone still has an upstream after its branch is deleted on the
    remote. Creating the branch again would undo what someone did there."""
    machine.choose()
    machine.measure()
    _git(machine.remote, "branch", "-m", "main", "trunk")

    out = machine.send(code=1)

    assert "origin has no branch main" in out
    assert "main" not in _git(machine.remote, "branch", "--list")


# --- Several machines ---------------------------------------------------------


def push_during_ours(machine: Machine, clone: Path, *, every_time: bool = False) -> None:
    """Have another machine push from `clone` right before each of our pushes,
    or before the first one. Git runs `pre-push` after it has asked the remote
    for its commit, so our push is already on its way."""
    done = machine.tmp / "pushed"
    again = f"git -C '{clone}' {' '.join(ME)} commit -q --allow-empty -m theirs" if every_time else \
        f"[ -e '{done}' ] && exit 0; touch '{done}'"
    hook(machine.private, "pre-push",
         f"unset $(git rev-parse --local-env-vars)\n{again}\ngit -C '{clone}' push -q origin HEAD:main")


def test_two_machines_that_push_at_once_both_arrive(machine: Machine) -> None:
    """The remote refuses the later push, and the next attempt adds to what the
    first one sent."""
    machine.choose()
    ours = machine.measure()
    theirs = from_another_machine(machine, "9-z", push=False)
    push_during_ours(machine, machine.tmp / "their-clone")
    commits = machine.commits()

    result = machine.sync()

    assert (result.state, result.sent, result.exit_code) == ("sent", 1, 0), result
    assert machine.remote_copies() == [ours]
    assert machine.remote_copies("9-z") == [theirs]
    assert machine.commits() == commits + 2, "one commit for each machine, and no merge"


def test_a_newer_copy_that_arrives_during_a_push_is_kept(machine: Machine) -> None:
    """The comparison passed before the other machine's push, so it has to be
    made again and not only the commit."""
    machine.choose()
    machine.measure()
    machine.sync()
    theirs = from_another_machine(machine, push=False)
    push_during_ours(machine, machine.tmp / "their-clone")
    machine.measure()

    out = machine.send(code=1)

    assert "✗ 1 measurement not sent" in out and "has data this machine doesn't" in out
    assert machine.remote_copies()[-1] == theirs


def test_a_sync_that_is_always_overtaken_ends_with_a_failure(machine: Machine) -> None:
    """Trying again ends, and it never replaces what the others sent."""
    machine.choose()
    machine.measure()
    from_another_machine(machine, "9-z", push=False)
    push_during_ours(machine, machine.tmp / "their-clone", every_time=True)
    commits = machine.commits()

    result = machine.sync()

    assert result.state == "failed" and "kept" in result.reason
    assert machine.remote_copies() == []
    # The first of theirs brings its measurement along in a second commit.
    assert 2 <= machine.commits() - commits <= 11
    (machine.private / ".git" / "hooks" / "pre-push").unlink()
    assert machine.sync().state == "sent"


def test_syncs_that_run_at_once_on_one_machine_all_succeed(machine: Machine) -> None:
    """C36 (O34). Two worktrees removed at once both sync, and neither may
    report a failure or send a second copy."""
    machine.choose()
    ours = {branch: machine.measure(branch) for branch in ("41-x", "42-y", "43-z")}
    commits = machine.commits()
    results: list[object] = []
    threads = [threading.Thread(target=lambda: results.append(machine.sync())) for _ in range(3)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(60)

    assert [r.exit_code for r in results] == [0, 0, 0], results  # type: ignore[attr-defined]
    assert {branch: machine.remote_copies(branch) for branch in ours} == {b: [f] for b, f in ours.items()}
    assert machine.commits() == commits + 1


# --- Rejected pushes and lost answers -----------------------------------------


def test_a_download_that_was_cut_off_is_finished_by_the_next_sync(machine: Machine) -> None:
    """Git writes a small download's commit before its files. After a download
    was cut off, the clone had the remote's latest commit without them, and
    every sync failed until someone ran `git fetch` there."""
    machine.choose()
    theirs = from_another_machine(machine, "9-z")
    tip = _git(machine.remote, "rev-parse", "main").strip()
    commit = subprocess.run(["git", "-C", str(machine.remote), "cat-file", "commit", tip],
                            capture_output=True, check=True).stdout
    subprocess.run(["git", "-C", str(machine.private), "hash-object", "-t", "commit", "-w", "--stdin"],
                   input=commit, capture_output=True, check=True)
    cut_off = subprocess.run(["git", "-C", str(machine.private), "ls-tree", tip], capture_output=True)
    assert cut_off.returncode, "the clone has to have the commit without its files"
    ours = machine.measure()

    result = machine.sync()

    assert (result.state, result.sent, result.exit_code) == ("sent", 1, 0), result
    assert machine.remote_copies() == [ours]
    assert machine.remote_copies("9-z") == [theirs]
    assert machine.sync().state == "current"


def test_a_sync_never_waits_on_the_clones_record_of_the_remote(machine: Machine) -> None:
    """Syncs that ran at once in a clone that was behind failed about half the
    time. Each fetch also updated `origin/main` in the clone, and Git lets one
    process at a time do that. The lock file here stands for the other process."""
    machine.choose()
    ours = machine.measure()
    theirs = from_another_machine(machine, "9-z")
    lock = machine.private / ".git" / "refs" / "remotes" / "origin" / "main.lock"
    lock.parent.mkdir(parents=True, exist_ok=True)
    lock.touch()

    result = machine.sync()

    assert (result.state, result.sent, result.exit_code) == ("sent", 1, 0), result
    assert machine.remote_copies() == [ours]
    assert machine.remote_copies("9-z") == [theirs]


@pytest.fixture
def lost_answer(machine: Machine) -> Iterator[Machine]:
    """The first push arrives, and the connection drops before Git hears so."""
    real, lost = subprocess.run, []

    def run(cmd: list[str], *args: object, **kwargs: object) -> object:
        done = real(cmd, *args, **kwargs)  # type: ignore[call-overload]
        if "push" in cmd and not lost:
            lost.append(True)
            text = "fatal: the remote end hung up unexpectedly\n"
            return subprocess.CompletedProcess(cmd, 128, type(done.stdout)(), 
                                               text if isinstance(done.stdout, str) else text.encode())
        return done

    machine.monkeypatch.setattr(subprocess, "run", run)
    yield machine
    assert lost


def test_a_push_whose_answer_is_lost_is_not_sent_twice(lost_answer: Machine) -> None:
    """The remote has the commit, so the measurement was sent, and the next
    sync has nothing to add."""
    machine = lost_answer
    machine.choose()
    ours = machine.measure()
    commits = machine.commits()

    first, second = machine.sync(), machine.sync()

    assert (first.state, first.sent, second.state) == ("sent", 1, "current")
    assert machine.remote_copies() == [ours]
    assert machine.commits() == commits + 1


def test_a_second_push_address_that_refuses_is_reported(machine: Machine) -> None:
    """The first address has the commit, so the branch looks sent from there.
    Only the run that pushed knows that the other address refused it. The run
    after it doesn't, which #1436 describes."""
    second = machine.tmp / "remotes" / "second.git"
    _git(machine.tmp, "clone", "-q", "--bare", str(machine.remote), str(second))
    hook(second, "pre-receive", "echo 'full disk' >&2; exit 1")
    for url in (machine.remote, second):
        _git(machine.private, "remote", "set-url", "--add", "--push", "origin", str(url))
    machine.choose()
    machine.measure()

    out = machine.send(code=1)

    assert "✗ measurements not sent" in out and "full disk" in out


def test_a_refused_push_leaves_nothing_behind_and_is_tried_again(machine: Machine) -> None:
    """A protected branch refuses every time, so trying again in the same run
    gains nothing. The next run starts over, and adds one commit."""
    machine.choose()
    ours = machine.measure()
    before, commits = clone_state(machine.private), machine.commits()
    count = machine.tmp / "pushes"
    hook(machine.remote, "pre-receive", f"echo x >> '{count}'; echo 'protected branch' >&2; exit 1")

    out = machine.send(code=1)

    assert "protected branch" in out
    assert count.read_text() == "x\n"
    assert clone_state(machine.private) == before
    (machine.remote / "hooks" / "pre-receive").unlink()
    machine.send()
    assert machine.remote_copies() == [ours]
    assert machine.commits() == commits + 1


# --- A copy that can't be compared --------------------------------------------


@pytest.mark.parametrize("copy", ["not-records", "empty-records", "no-records"])
def test_a_copy_that_cannot_be_read_is_left_alone(machine: Machine, copy: str) -> None:
    """wfctl can't tell what replacing it would lose, so the user decides."""
    clone = machine.tmp / "their-clone"
    from_another_machine(machine, push=False)
    records = clone / WHERE / RECORDS
    if copy == "no-records":
        records.unlink()
    else:
        records.write_text("half\n" if copy == "not-records" else "")
    _git(clone, *ME, "commit", "-qa", "--amend", "-m", "theirs")
    _git(clone, "push", "-q", "origin", "HEAD:main")
    theirs = machine.remote_copies()[-1]
    machine.choose()
    machine.measure()
    machine.measure("42-y")

    out = machine.send(code=1)

    assert "✓ sent 1 measurement" in out and "✗ 1 measurement not sent" in out and WHERE in out
    assert machine.remote_copies() == [theirs]


# --- Signing, hooks, and filters ----------------------------------------------


@pytest.mark.skipif(not shutil.which("ssh-keygen"), reason="signs with a real SSH key")
@pytest.mark.parametrize("key", ["there", "missing"])
def test_the_commit_is_signed_when_the_clone_signs(machine: Machine, key: str) -> None:
    """A repository can require signatures, and Git leaves them out of a commit
    made this way unless it's told. An unsigned commit is never sent instead."""
    private = machine.tmp / "key"
    subprocess.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", str(private)], check=True)
    if key == "missing":
        private.unlink()
        private.with_suffix(".pub").unlink()
    for name, value in (("gpg.format", "ssh"), ("user.signingKey", f"{private}.pub"), ("commit.gpgSign", "true")):
        _git(machine.private, "config", name, value)
    machine.choose()
    machine.measure()

    if key == "missing":
        assert "key" in machine.send(code=1)
        assert sent_to(machine.remote) == set()
    else:
        machine.send()
        assert "gpgsig -----BEGIN SSH SIGNATURE" in _git(machine.remote, "cat-file", "commit", "main")


@pytest.mark.parametrize("refuses", [True, False], ids=["refuses", "allows"])
def test_the_clones_push_hook_runs_and_its_commit_hooks_do_not(machine: Machine, refuses: bool) -> None:
    """`pre-push` checks what leaves the machine. The commit hooks check the
    clone's files, which the commit isn't made from, and some of them edit
    those files."""
    ran = machine.tmp / "ran"
    names = ("pre-commit", "prepare-commit-msg", "commit-msg", "post-commit", "post-index-change")
    for name in names:
        hook(machine.private, name, f"echo {name} >> '{ran}'")
    hook(machine.private, "pre-push", f"echo pre-push >> '{ran}'; echo 'not today' >&2; exit {int(refuses)}")
    machine.choose()
    machine.measure()

    out = machine.send(code=int(refuses))

    assert ran.read_text() == "pre-push\n"
    assert ("not today" in out) is refuses
    assert len(sent_to(machine.remote)) == (0 if refuses else 3)


def test_a_push_hook_that_never_ends_does_not_hang_the_sync(machine: Machine) -> None:
    """A worktree removal sends too, and nobody is there to stop it."""
    hook(machine.private, "pre-push", "sleep 30")
    machine.choose()
    machine.measure()
    machine.monkeypatch.setattr("wfctl._spec_store.NETWORK_TIMEOUT", 3)
    started = time.monotonic()

    result = machine.sync()

    assert result.state == "failed" and "took longer than 3 seconds" in result.reason
    assert time.monotonic() - started < 25
    assert sent_to(machine.remote) == set()


def encrypt_on_the_remote(machine: Machine, clean: str, smudge: str) -> None:
    """Have the remote's `.gitattributes` name a filter that the clone hasn't
    pulled yet, as it is after `git-crypt` is set up on another machine."""
    clone = machine.tmp / "filters"
    _git(machine.tmp, "clone", "-q", str(machine.remote), str(clone))
    (clone / ".gitattributes").write_text("measurements/** filter=secret\n")
    _git(clone, "add", ".")
    _git(clone, *ME, "commit", "-qm", "encrypt")
    _git(clone, "push", "-q", "origin", "HEAD:main")
    for name, value in (("clean", clean), ("smudge", smudge), ("required", "true")):
        _git(machine.private, "config", f"filter.secret.{name}", value)


SWAP = "tr 'a-zA-Z' 'n-za-mN-ZA-M'"


def test_a_filter_the_remote_names_is_applied(machine: Machine) -> None:
    """Without it, a repository that encrypts its files would get this one in
    plain text. The newer copy also has to be recognized through the filter."""
    encrypt_on_the_remote(machine, SWAP, SWAP)
    machine.choose()
    ours = machine.measure()

    assert machine.sync().state == "sent"
    assert machine.sync().state == "current"

    [stored] = machine.remote_copies()
    assert ours[RECORDS] not in stored.values()
    assert subprocess.run(["sh", "-c", SWAP], input=stored[RECORDS], capture_output=True).stdout == ours[RECORDS]
    # A newer measurement from here replaces it, since nothing there is missing here.
    machine.measure()
    assert machine.sync().state == "sent"
    # One from another machine doesn't get replaced.
    clone = machine.tmp / "filters"
    for name in ("clean", "smudge"):
        _git(clone, "config", f"filter.secret.{name}", SWAP)
    _git(clone, "pull", "-q", "origin", "main")
    write_measurement(clone / WHERE, BRANCH, at="2026-12-28T23:00:00Z")
    _git(clone, *ME, "commit", "-qam", "theirs")
    _git(clone, "push", "-q", "origin", "HEAD:main")
    machine.measure()
    assert "has data this machine doesn't" in (machine.sync().unsent(machine.folder(BRANCH)) or "")


def test_a_filter_that_never_stores_the_same_bytes_twice_adds_no_commits(machine: Machine) -> None:
    """Some encryption adds random bytes, so the stored file differs on every
    run even though the measurement doesn't."""
    encrypt_on_the_remote(machine, "sh -c 'date +%N; cat'", "sed 1d")
    machine.choose()
    machine.measure()
    machine.sync()
    commits = machine.commits()

    assert machine.sync().state == "current"
    assert machine.commits() == commits


def test_a_required_filter_that_fails_sends_nothing(machine: Machine) -> None:
    """Sending the plain file would publish what the user meant to encrypt. A
    clone that doesn't define the filter isn't covered, since encrypted
    repositories aren't supported (#1443)."""
    encrypt_on_the_remote(machine, "false", "false")
    machine.choose()
    machine.measure()

    assert "✗ measurements not sent" in machine.send(code=1)
    assert sent_to(machine.remote) == set()


def test_a_measurement_deleted_on_the_remote_can_be_sent_again(machine: Machine) -> None:
    """The way out that the message about a newer copy gives."""
    machine.choose()
    machine.measure()
    machine.sync()
    from_another_machine(machine)
    machine.measure()
    delete_as_told(machine, WHERE, machine.send(code=1))

    machine.send()

    assert whole(machine.remote_copies()[-1]) == contents(machine.folder(BRANCH))
    assert (machine.folder(BRANCH) / SUMMARY).exists()


def delete_as_told(machine: Machine, where: str, out: str) -> None:
    """Do what the message says to do in the clone, and nothing else."""
    said = " ".join(out.split())
    assert f"delete only {RECORDS}, {SUMMARY}, and {REPORT} from {where} there, commit, and push" in said
    _git(machine.private, "pull", "-q")
    _git(machine.private, "rm", "-q", *(f"{where}/{name}" for name in (RECORDS, SUMMARY, REPORT)))
    _git(machine.private, *ME, "commit", "-qm", "ours")
    _git(machine.private, "push", "-q")


def test_deleting_a_measurement_as_told_keeps_the_branches_inside_its_folder(machine: Machine) -> None:
    """The message said to delete the branch's folder. For `feat`, that folder
    also holds `feat/add`, and this machine can't send that one again when
    another machine measured it."""
    machine.choose()
    machine.measure("feat")
    machine.sync()
    from_another_machine(machine, "feat", push=False)
    clone = machine.tmp / "their-clone"
    write_measurement(clone / "measurements" / "app" / "feat" / "add", "feat/add")
    nested = contents(clone / "measurements" / "app" / "feat" / "add")
    _git(clone, "add", "-A")
    _git(clone, *ME, "commit", "-qm", "nested")
    _git(clone, "push", "-q", "origin", "HEAD:main")
    ours = machine.measure("feat")
    delete_as_told(machine, "measurements/app/feat", machine.send(code=1))

    assert machine.sync().state == "sent"

    assert machine.remote_copies("feat")[-1] == ours
    assert machine.remote_copies("feat/add")[-1] == nested
    kept = _git(machine.remote, "ls-tree", "-r", "--name-only", "main", "--", "measurements/app/feat/add/")
    assert len(kept.splitlines()) == len(FILES)
