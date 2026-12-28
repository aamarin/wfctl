"""Worktrees that measure and send at the same time (#1384).

Several worktrees run on one machine, and each removal sends every branch's
measurement. A measurement is three files, so what reaches the private
repository has to come from one collection. Each test stops one process at a
chosen step and runs the other one there, so nothing depends on timing.
"""
from __future__ import annotations

import errno
import fcntl
import hashlib
import json
import os
import threading
from collections.abc import Callable, Iterator
from pathlib import Path

import pytest

from tests.fixtures.measure.builders import write_measurement
from tests.test_measure_sync import FILES, Sync, _git, sent_to
from wfctl.evidence import collect, sync_measurements
from wfctl.evidence._measure import _collect, _files, _records, _sources, _sync
from wfctl.evidence._measure._render import render
from wfctl.evidence._measure._summary import summarize

RECORDS, SUMMARY, REPORT = FILES
BRANCH = "41-x"


class Machine(Sync):
    """A project whose branches are measured by real collections."""

    def __init__(self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        super().__init__(tmp_path, monkeypatch)
        monkeypatch.setenv("HOME", str(tmp_path / "home"))
        self.threads: list[threading.Thread] = []
        self.errors: list[BaseException] = []

    def work(self, branch: str = BRANCH) -> str:
        """Commit on `branch`, so the next collection has a record the last one
        didn't, and return the commit."""
        tree = self.tmp / "wt" / branch
        if not tree.exists():
            _git(self.main, "worktree", "add", "-q", "-b", branch, str(tree))
        _git(tree, "-c", "user.name=T", "-c", "user.email=t@example.com",
             "commit", "-q", "--allow-empty", "-m", "work")
        return _git(tree, "rev-parse", "HEAD").strip()

    def measure(self, branch: str = BRANCH) -> dict[str, bytes]:
        self.work(branch)
        return whole(contents(collect(self.main, branch).folder))

    def sync(self) -> _sync.SyncResult:
        return sync_measurements(self.main, [str(self.state)])

    def meanwhile(self, action: Callable[[], object]) -> None:
        """Run `action` as another process would, and give it a second. One that
        has to wait for the caller is still running after that, and `settle`
        waits for it."""
        def run() -> None:
            try:
                action()
            except BaseException as exc:  # noqa: BLE001 — reported by `settle`
                self.errors.append(exc)

        thread = threading.Thread(target=run)
        self.threads.append(thread)
        thread.start()
        thread.join(1)

    def settle(self) -> None:
        for thread in self.threads:
            thread.join(30)
            assert not thread.is_alive()
        assert self.errors == []

    def remote_copies(self, branch: str = BRANCH) -> list[dict[str, bytes]]:
        """What each commit on the remote holds for `branch`, oldest first."""
        where = f"measurements/app/{branch}"
        found = []
        for commit in _git(self.remote, "rev-list", "--reverse", "main", "--", where).split():
            names = [Path(path).name for path in _git(
                self.remote, "ls-tree", "-r", "--name-only", commit, "--", where).splitlines()]
            # A commit that deletes the copy holds none.
            if names:
                found.append({name: _git(self.remote, "show", f"{commit}:{where}/{name}").encode()
                              for name in names})
        return found


@pytest.fixture
def machine(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[Machine]:
    found = Machine(tmp_path, monkeypatch)
    yield found
    for thread in found.threads:
        thread.join(30)


def contents(folder: Path) -> dict[str, bytes]:
    return {name: (folder / name).read_bytes() for name in FILES if (folder / name).exists()}


def whole(files: dict[str, bytes]) -> dict[str, bytes]:
    """`files`, once it's shown that one collection made all three."""
    assert sorted(files) == sorted(FILES)
    summary = json.loads(files[SUMMARY])
    assert summary["records"]["sha256"] == hashlib.sha256(files[RECORDS]).hexdigest(), \
        "the summary was made from other records"
    # The saved summary has its keys sorted, so its rows come out in another order.
    assert sorted(files[REPORT].decode().splitlines()) == sorted(render(summary).splitlines()), \
        "the report was made from another summary"
    return files


def once(monkeypatch: pytest.MonkeyPatch, owner: object, name: str,
         when: Callable[..., bool], then: Callable[[], None]) -> None:
    """Run `then` right after the first call of `owner.name` that `when` picks."""
    real, done = getattr(owner, name), []

    def wrapped(*args: object, **kwargs: object) -> object:
        result = real(*args, **kwargs)
        if not done and when(*args):
            done.append(True)
            then()
        return result

    monkeypatch.setattr(owner, name, wrapped)


# --- A collection and a sync --------------------------------------------------


@pytest.mark.parametrize("name", FILES)
def test_a_measurement_rewritten_while_it_is_sent_arrives_whole(machine: Machine, name: str) -> None:
    """The finding on PR #1429. The sync read the records, the branch was
    measured again, and the sync went on to read the new summary."""
    machine.choose()
    machine.measure()
    machine.work()
    folder = machine.folder(BRANCH)
    once(machine.monkeypatch, Path, "read_bytes", lambda path: path == folder / name,
         lambda: machine.meanwhile(lambda: collect(machine.main, BRANCH)))

    sent = machine.sync()
    machine.settle()

    assert (sent.state, sent.sent) == ("sent", 1)
    [copy] = machine.remote_copies()
    whole(copy)


def test_a_sync_during_a_collection_never_sends_half_of_it(machine: Machine) -> None:
    """The same mix from the other side: the collection had written its records
    and not its summary when another worktree's removal sent everything."""
    machine.choose()
    machine.measure()
    machine.work()
    results: list[_sync.SyncResult] = []
    once(machine.monkeypatch, _records, "write_records", lambda *_: True,
         lambda: machine.meanwhile(lambda: results.append(machine.sync())))

    collect(machine.main, BRANCH)
    machine.settle()

    assert [r.state for r in results] == ["sent"]
    [copy] = machine.remote_copies()
    assert whole(copy) == contents(machine.folder(BRANCH))


# --- Two syncs ----------------------------------------------------------------


@pytest.mark.parametrize("step", ["read", "written"])
def test_two_syncs_leave_the_newer_measurement_whole(machine: Machine, step: str) -> None:
    """Both copy into one clone, so the slower one could put back an older file
    after the faster one had sent the newer three."""
    machine.choose()
    machine.measure()
    machine.work()
    folder = machine.folder(BRANCH)

    def newer() -> None:
        collect(machine.main, BRANCH)
        assert machine.sync().state in ("sent", "current")

    if step == "read":
        once(machine.monkeypatch, Path, "read_bytes", lambda path: path == folder / RECORDS,
             lambda: machine.meanwhile(newer))
    else:
        once(machine.monkeypatch, os, "replace",
             lambda _, target: Path(target).is_relative_to(machine.private),
             lambda: machine.meanwhile(newer))

    machine.sync()
    machine.settle()

    copies = machine.remote_copies()
    for copy in copies:
        whole(copy)
    assert copies[-1] == contents(folder)


def test_a_copy_that_was_cut_short_is_not_sent_by_another_project(machine: Machine) -> None:
    """The clone holds every project's measurements. A sync killed between two
    files leaves a mix there, and only the project that made it can finish it."""
    machine.choose()
    machine.measure()
    machine.sync()
    theirs = machine.private / "measurements" / "other" / "9-y"
    theirs.mkdir(parents=True)
    (theirs / RECORDS).write_text("half\n")
    machine.measure()

    assert machine.sync().state == "sent"
    assert machine.sync().state == "current"

    assert not [path for path in sent_to(machine.remote) if "other" in path]
    assert (theirs / RECORDS).read_text() == "half\n"


# --- Two collections ----------------------------------------------------------


def test_two_collections_of_one_branch_keep_both_ones_records(machine: Machine) -> None:
    """A removal measures a branch whose session is measuring it too. Each one
    wrote what it had merged, so the later write could drop the other's
    records, or leave its summary beside them."""
    machine.choose()
    machine.measure()
    tree = machine.tmp / "wt" / BRANCH
    commits: list[str] = []

    def second() -> None:
        commits.append(machine.work())
        collect(machine.main, BRANCH)
        # The commit goes before the first collection ends, as a log can.
        _git(tree, "reset", "-q", "--hard", "HEAD~1")

    once(machine.monkeypatch, _records, "write_records", lambda *_: True,
         lambda: machine.meanwhile(second))
    collect(machine.main, BRANCH)
    machine.settle()

    folder = machine.folder(BRANCH)
    files = whole(contents(folder))
    assert commits[0].encode() in files[RECORDS]
    # The first collection used to name the second one's records in a summary
    # made from its own, so the hash alone can't show this one.
    saved = json.loads(files[SUMMARY])
    made = summarize(_records.read_records(folder / RECORDS), records_sha=saved["records"]["sha256"])
    assert saved == json.loads(json.dumps(made))


def test_a_collection_keeps_records_written_while_it_was_reading(machine: Machine) -> None:
    """The first collection read the stored records before the second one added
    to them. The records can be the only copy, so writing back what it had read
    would lose the second one's for good."""
    machine.choose()
    machine.measure()
    tree = machine.tmp / "wt" / BRANCH
    commits: list[str] = []

    def second() -> None:
        commits.append(machine.work())
        collect(machine.main, BRANCH)
        _git(tree, "reset", "-q", "--hard", "HEAD~1")

    once(machine.monkeypatch, _records, "read_records", lambda path: path.exists(),
         lambda: machine.meanwhile(second))
    collect(machine.main, BRANCH)
    machine.settle()

    files = whole(contents(machine.folder(BRANCH)))
    assert commits[0].encode() in files[RECORDS]


def test_a_slower_collection_keeps_the_findings_a_faster_one_saved(machine: Machine) -> None:
    """A run's finding table replaces the one stored for it. The slower
    collection had read the table before two findings were added, so writing it
    last dropped both, and the summary matched the records that were left."""
    machine.measure()
    now = "2026-12-28T10:00:00Z"
    rows = 1

    def tables(*_: object) -> list[dict]:
        about = {"ts": now, "source": "review", "group": "code", "run": 1}
        return [{"kind": "finding-table", "id": "code/1", "availability": "measured", "slots": [], **about},
                *({"kind": "finding", "id": f"code/1/c1/{n}", **about} for n in range(rows))]

    def second() -> None:
        nonlocal rows
        rows = 3
        collect(machine.main, BRANCH)

    machine.monkeypatch.setattr(_sources, "finding_records", tables)
    once(machine.monkeypatch, _sources, "pr_records", lambda *_: True, lambda: machine.meanwhile(second))
    collect(machine.main, BRANCH)
    machine.settle()

    whole(contents(machine.folder(BRANCH)))
    stored = _records.read_records(machine.folder(BRANCH) / RECORDS).by_id
    assert sum(kind == "finding" for kind, _ in stored) == 3


def test_a_slower_collection_does_not_put_an_older_verdict_back(machine: Machine) -> None:
    """The same overlap with a value that changed instead of one that was
    added. The review was finished between the two reads."""
    machine.choose()
    scan = machine.specs / BRANCH / "scans" / "plan-review.md"
    scan.parent.mkdir(parents=True)
    review = "## Review 2026-12-10T01:00Z\n\n- Verdict: {}\n- Open: BLOCKER {}\n"
    scan.write_text(review.format("unsatisfied", 2))
    machine.measure()

    def second() -> None:
        scan.write_text(review.format("satisfied", 0))
        collect(machine.main, BRANCH)

    once(machine.monkeypatch, _sources, "pr_records", lambda *_: True, lambda: machine.meanwhile(second))
    collect(machine.main, BRANCH)
    machine.settle()

    stored = _records.read_records(machine.folder(BRANCH) / RECORDS).by_id
    [section] = [r for (kind, _), r in stored.items() if kind == "scan-section"]
    assert (section["verdict"], section["severities"]) == ("satisfied", {"blocker": 0})
    assert machine.sync().state == "sent"
    assert whole(machine.remote_copies()[-1]) == contents(machine.folder(BRANCH))


def test_a_collection_that_is_always_overtaken_changes_nothing(machine: Machine) -> None:
    """Reading again ends, and it ends with an error rather than older values. A
    removal that gets it keeps the worktree."""
    machine.measure()
    folder = machine.folder(BRANCH)
    minute = 0
    real = _sources.pr_records

    def overtaken(*args: object) -> object:
        nonlocal minute
        minute += 1
        write_measurement(folder, BRANCH, at=f"2026-12-10T01:{minute:02d}:00Z")
        return real(*args)

    machine.monkeypatch.setattr(_sources, "pr_records", overtaken)
    with pytest.raises(TimeoutError, match="kept measuring"):
        collect(machine.main, BRANCH)

    whole(contents(folder))
    assert minute < 10
    assert ("extraction", f"2026-12-10T01:{minute:02d}:00Z") in _records.read_records(folder / RECORDS).by_id


# --- Two machines -------------------------------------------------------------


def from_another_machine(machine: Machine) -> dict[str, bytes]:
    """Replace `41-x` on the remote, as a second machine's sync does, and
    return what it sent."""
    clone = machine.tmp / "their-clone"
    _git(machine.tmp, "clone", "-q", str(machine.remote), str(clone))
    folder = clone / "measurements" / "app" / BRANCH
    for name in FILES:
        (folder / name).unlink(missing_ok=True)
    write_measurement(folder, BRANCH, at="2026-12-28T23:00:00Z")
    _git(clone, "add", "-A")
    _git(clone, "-c", "user.name=T", "-c", "user.email=t@example.com", "commit", "-qm", "theirs")
    _git(clone, "push", "-q", "origin", "HEAD:main")
    return contents(folder)


def test_a_sync_never_replaces_another_machines_measurement(machine: Machine) -> None:
    """A sync brings the other machine's copy into the clone. The next one saw
    that it differed from this machine's, put the older files back over it, and
    called that sent. The newer copy was then only in the Git history."""
    machine.choose()
    machine.measure()
    machine.sync()
    theirs = from_another_machine(machine)
    machine.measure("42-y")
    machine.sync()
    folder = machine.folder(BRANCH)
    ours = contents(folder)

    out = machine.send(code=1)

    assert "✗ 1 measurement not sent" in out and str(folder) in out
    assert f"measurements/app/{BRANCH}" in out
    assert machine.remote_copies()[-1] == theirs
    assert contents(folder) == ours
    # Measuring here again doesn't bring in what the other machine has.
    ours = machine.measure()
    assert machine.sync().unsent(folder)
    assert machine.remote_copies()[-1] == theirs

    # The way out that the message gives.
    _git(machine.private, "rm", "-rq", f"measurements/app/{BRANCH}")
    _git(machine.private, "-c", "user.name=T", "-c", "user.email=t@example.com", "commit", "-qm", "ours")
    machine.send()
    assert machine.remote_copies()[-1] == ours


def test_a_copy_in_a_newer_format_is_left_alone(machine: Machine) -> None:
    """A newer wfctl on the other machine can write records this one can't
    read, so it can't tell what replacing them would lose."""
    machine.choose()
    machine.measure()
    machine.sync()
    records = machine.private / "measurements" / "app" / BRANCH / RECORDS
    records.write_text('{"format": "wfctl-records/99"}\n')
    _git(machine.private, "-c", "user.name=T", "-c", "user.email=t@example.com", "commit", "-qam", "newer")
    machine.measure()

    assert machine.sync().unsent(machine.folder(BRANCH))
    assert machine.remote_copies()[-1][RECORDS] == records.read_bytes()


# --- What Git takes from the clone --------------------------------------------


@pytest.mark.parametrize("name", FILES)
@pytest.mark.parametrize("rules", [".gitignore", ".git/info/exclude"])
def test_a_measurement_with_an_ignored_file_is_not_sent_in_part(
    machine: Machine, rules: str, name: str,
) -> None:
    """Git pushed the two files it took, and the sync reported the third only
    afterward. The set on the remote then stayed incomplete on every run."""
    machine.choose()
    machine.measure()
    machine.measure("42-y")
    (machine.private / rules).write_text(f"/measurements/app/{BRANCH}/{name}\n")

    out = machine.send(code=1)

    assert "✓ sent 1 measurement" in out
    assert "✗ 1 measurement not sent" in out and f"ignores app/{BRANCH}/{name}" in out
    assert machine.remote_copies() == []
    whole(machine.remote_copies("42-y")[-1])

    (machine.private / rules).write_text("")
    machine.send()
    assert machine.remote_copies() == [contents(machine.folder(BRANCH))]


@pytest.mark.parametrize("name", FILES)
@pytest.mark.parametrize("flag", ["assume-unchanged", "skip-worktree"])
def test_a_measurement_with_a_flagged_file_is_not_sent_in_part(
    machine: Machine, flag: str, name: str,
) -> None:
    """Either flag tells Git to stop looking for changes in a file, so the sync
    sent the other two beside the older one and called it sent."""
    machine.choose()
    older = machine.measure()
    machine.sync()
    path = f"measurements/app/{BRANCH}/{name}"
    _git(machine.private, "update-index", f"--{flag}", path)
    assert machine.sync().state == "current", "nothing changed yet, so nothing is wrong"
    machine.measure()
    folder = machine.folder(BRANCH)
    # A branch with no usage can get the same report twice.
    (folder / REPORT).write_bytes((folder / REPORT).read_bytes() + b"\nnewer\n")
    newer = contents(folder)

    out = machine.send(code=1)

    assert "✗ 1 measurement not sent" in out and f"app/{BRANCH}/{name}" in out and flag in out
    assert machine.remote_copies() == [older]

    _git(machine.private, "update-index", f"--no-{flag}", path)
    machine.send()
    assert machine.remote_copies()[-1] == newer


def test_line_endings_git_converts_do_not_read_as_an_older_file(machine: Machine) -> None:
    """`core.autocrlf` makes the stored bytes differ from the ones on disk, so
    comparing them directly would hold a measurement back for good."""
    machine.choose()
    _git(machine.private, "config", "core.autocrlf", "input")
    machine.measure()
    folder = machine.folder(BRANCH)
    with (folder / REPORT).open("ab") as report:
        report.write(b"\r\n")

    assert machine.sync().state == "sent"
    again = machine.sync()

    assert (again.state, again.unready) == ("current", ())


# --- A measurement that doesn't match -----------------------------------------


@pytest.mark.parametrize("broken", ["older-summary", "no-summary", "no-report", "no-records", "unreadable-summary"])
def test_a_measurement_that_does_not_match_stays_here_and_is_sent_once_it_does(
    machine: Machine, broken: str,
) -> None:
    """A collection that was killed leaves a mix that no lock can prevent. The
    other branches still go, nothing on this machine changes, and the private
    repository keeps the last good copy."""
    machine.choose()
    good = machine.measure()
    machine.sync()
    machine.measure()
    machine.measure("42-y")
    folder = machine.folder(BRANCH)
    if broken == "older-summary":
        (folder / SUMMARY).write_bytes(good[SUMMARY])
    elif broken.startswith("no-"):
        (folder / {"no-summary": SUMMARY, "no-report": REPORT, "no-records": RECORDS}[broken]).unlink()
    else:
        (folder / SUMMARY).write_text("{")
    left = contents(folder)

    out = machine.send(code=1)

    assert "✓ sent 1 measurement to the private repository" in out
    assert "✗ 1 measurement not sent" in out and str(folder) in out
    assert machine.remote_copies() == [good]
    whole(machine.remote_copies("42-y")[-1])
    assert contents(folder) == left
    assert "every other measurement is already" in machine.send(code=1)

    again = machine.measure()
    if broken == "no-records":
        # What the lost records held is now only in the private repository.
        assert "has data this machine doesn't" in machine.send(code=1)
        assert machine.remote_copies() == [good]
        return
    machine.send()

    assert machine.remote_copies()[-1] == again


@pytest.mark.parametrize("first", [True, False], ids=["first", "later"])
def test_a_collection_killed_before_its_summary_is_not_sent(machine: Machine, first: bool) -> None:
    """The report has to be written before the summary. If it came last, a kill
    between them would leave a new summary that matches its records beside an
    old report, and nothing would show it. A branch's first collection leaves no
    summary at all, and the sync used to look for branches by that file."""
    machine.choose()
    if not first:
        machine.measure()
    machine.work()
    last: list[Path] = []
    real = _collect.write_atomic

    def killed(path: Path, content: str) -> None:
        if last:
            raise KeyboardInterrupt
        last.append(path)
        real(path, content)

    with machine.monkeypatch.context() as patched:
        patched.setattr(_collect, "write_atomic", killed)
        with pytest.raises(KeyboardInterrupt):
            collect(machine.main, BRANCH)

    out = machine.send(code=1)
    assert "✗ 1 measurement not sent" in out and str(machine.folder(BRANCH)) in out
    assert "sent 1 measurement" not in out
    assert machine.remote_copies() == []


@pytest.mark.parametrize("theirs", [True, False], ids=["another-project", "this-project"])
def test_files_left_staged_in_the_clone_do_not_count_as_sent(machine: Machine, theirs: bool) -> None:
    """A sync killed between git's add and its commit leaves its files staged.
    The next sync that didn't copy them doesn't commit them either, and it
    counted them as sent."""
    machine.choose()
    if theirs:
        machine.measure()
        machine.sync()
        left = machine.private / "measurements" / "other" / "9-y"
    else:
        machine.measure()
        left = machine.private / "measurements" / "app" / BRANCH
    left.mkdir(parents=True)
    for name in FILES:
        (left / name).write_text("half\n")
    _git(machine.private, "add", "measurements")
    if not theirs:
        (machine.folder(BRANCH) / SUMMARY).write_text("{")
    before = machine.commits()

    result = machine.sync()

    assert (result.state, result.sent) == ("current", 0)
    assert result.exit_code == (0 if theirs else 1)
    assert machine.commits() == before


@pytest.mark.parametrize("clone", ["nothing", "older-sent", "older-staged", "older-unpushed", "half-copied"])
@pytest.mark.parametrize("missing", [
    [n for i, n in enumerate(FILES) if bits & 1 << i] for bits in range(7)], ids=lambda m: "-".join(m) or "none")
def test_a_sync_never_calls_a_measurement_sent_that_is_not(
    machine: Machine, clone: str, missing: list[str],
) -> None:
    """Every set of files a branch can be left with here, against every state an
    earlier sync can leave the clone in. Either the remote has this machine's
    three files, or the sync names the branch and exits 1."""
    machine.choose()
    dest = machine.private / "measurements" / "app" / BRANCH
    if clone != "nothing":
        older = machine.measure()
        if clone == "older-sent":
            machine.sync()
        else:
            dest.mkdir(parents=True)
            for name in FILES[:1] if clone == "half-copied" else FILES:
                (dest / name).write_bytes(older[name])
        if clone in ("older-staged", "older-unpushed"):
            _git(machine.private, "add", "measurements")
        if clone == "older-unpushed":
            _git(machine.private, "-c", "user.name=T", "-c", "user.email=t@example.com", "commit", "-qm", "m")
    machine.measure()
    folder = machine.folder(BRANCH)
    for name in missing:
        (folder / name).unlink()
    before = machine.remote_copies()

    result = machine.sync()

    copies = machine.remote_copies()
    for copy in copies:
        whole(copy)
    if missing:
        assert result.exit_code == 1 and result.unsent(folder)
        assert not copies or copies[-1] != contents(folder)
    else:
        assert (result.state, result.exit_code, result.unsent(folder)) == ("sent", 0, None)
        assert copies[-1] == contents(folder)
    assert (result.sent > 0) == (copies != before)


# --- Who waits for whom -------------------------------------------------------


@pytest.fixture
def busy(machine: Machine) -> Iterator[Path]:
    """`41-x`'s measurement, held by a collection that doesn't finish."""
    machine.choose()
    machine.measure()
    folder = machine.folder(BRANCH)
    with _files.held(folder):
        yield folder


def test_the_lock_works_where_only_a_writable_file_can_be_locked(machine: Machine) -> None:
    """Not a reproduction, since no test here has an NFS disk. flock(2) says
    that Linux locks a file on one only if it's open for writing, and a folder
    never is, so this makes `flock` follow that rule. Without a lock, nothing
    could be measured there, and every removal would keep its worktree."""
    real = fcntl.flock

    def flock(fd: int, operation: int) -> None:
        if fcntl.fcntl(fd, fcntl.F_GETFL) & os.O_ACCMODE == os.O_RDONLY:
            raise OSError(errno.EBADF, os.strerror(errno.EBADF))
        real(fd, operation)

    machine.monkeypatch.setattr(fcntl, "flock", flock)
    machine.choose()

    ours = machine.measure()

    assert machine.sync().state == "sent"
    assert machine.remote_copies() == [ours]
    assert sent_to(machine.remote) == {f"measurements/app/{BRANCH}/{name}" for name in FILES}


def test_a_busy_branch_does_not_stop_another_from_being_measured(machine: Machine, busy: Path) -> None:
    """Worktrees that share nothing must not wait for each other."""
    machine.monkeypatch.setattr("wfctl.evidence._measure._files.LOCK_TIMEOUT", 0)

    machine.measure("42-y")
    with pytest.raises(TimeoutError):
        machine.measure()


def test_a_branch_that_stays_busy_is_named_and_the_others_are_sent(machine: Machine, busy: Path) -> None:
    """A removal sends every branch, so one stuck collection can't hold back the
    rest, and it can't read as sent either."""
    machine.measure("42-y")
    machine.monkeypatch.setattr("wfctl.evidence._measure._files.LOCK_TIMEOUT", 0)

    out = machine.send(code=1)

    assert "✓ sent 1 measurement to the private repository" in out
    assert "✗ 1 measurement not sent" in out and str(busy) in out
    assert machine.remote_copies() == []
    whole(machine.remote_copies("42-y")[-1])
    # What a removal prints about its own branch comes from this.
    again = machine.sync()
    assert again.unsent(busy) == "another wfctl is still writing it"
    assert again.unsent(machine.folder("42-y")) is None
