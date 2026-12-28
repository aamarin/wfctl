"""Tests for `wfctl cleanup`, which lists the worktrees that can go and removes
the ones the user confirms after saving their measurement on this machine and
their spec folder in its store.

Every test builds a real repository with an `origin`, since the merge rule
comes from what git reports. Workmux is a fake on `PATH` that serves
`list --json` from a file and logs every call, so a test can tell what the
command asked workmux to do. The real workmux runs in the walkthroughs.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import types
from pathlib import Path

import pytest
from typer.testing import CliRunner

from tests.fixtures.measure.builders import write_measurement
from tests.test_measure_sync import sent_to, set_private_repo, with_remote
from tests.test_spec_store import _remote_and_clones
from tests.test_worktree_remove import (
    _LABEL, _NO_LABEL, GAPS, _is_saved, _on_remote, _open_gap, _tracker,
)
from wfctl.cli import app
from wfctl.core import private_dir, record_checkout

runner = CliRunner()

# Serves `list --json` from `FAKE_WM_LIST` and logs each call's arguments as one
# JSON line in `FAKE_WM_LOG`. `remove -k <handle>` does what `FAKE_WM_PLAN`
# names for that handle: `remove` removes the worktree with git, as workmux
# does, `fail` exits 1, `stay` exits 0 and leaves the worktree, which is what
# workmux does when it aborts, `move` moves the branch before removing, and
# `sleep` waits before removing and then writes a marker file. `say` lists lines
# to print first, the way the removal hook's output reaches workmux's.
_FAKE = """#!{python}
import json, os, subprocess, sys, time
args = sys.argv[1:]
with open(os.environ["FAKE_WM_LOG"], "a") as log:
    log.write(json.dumps(args) + "\\n")
if args == ["list", "--json"]:
    sys.stdout.write(open(os.environ["FAKE_WM_LIST"]).read())
    sys.exit(0)
if len(args) == 3 and args[:2] == ["remove", "-k"]:
    with open(os.environ["FAKE_WM_LOG"] + ".env", "a") as env:
        env.write(os.environ.get("WFCTL_MEASURED", "") + "\\n")
    plan = json.load(open(os.environ["FAKE_WM_PLAN"]))
    step = plan.get(args[2], {{}})
    do = step.get("do", "remove")
    for line in step.get("say", []):
        print(line)
    if do == "fail":
        print("workmux: something went wrong")
        sys.exit(1)
    if do == "stay":
        print("Aborted.")
        sys.exit(0)
    if do == "sleep":
        time.sleep(step["seconds"])
    if do == "move":
        subprocess.run(["git", "-C", step["main"], "update-ref", "refs/heads/" + step["branch"],
                        step["to"]], check=True)
    subprocess.run(["git", "-C", step["main"], "worktree", "remove", "--force", step["path"]],
                   check=True)
    if do == "sleep":
        open(step["marker"], "w").write("done")
    sys.exit(0)
sys.exit(2)
"""


def git(cwd: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(cwd), *args], check=True, capture_output=True, text=True,
    ).stdout.strip()


class Workspace:
    """A main checkout on `main` with a bare `origin`, its worktrees, a spec
    store and a state repository, each with a bare remote of its own, and the
    fake workmux.

    `add` makes a worktree and lists it the way workmux would, and the test
    then sets the listing's flags or the fake's plan for that handle.
    `measured` holds every branch the stubbed measurement was asked about.
    """

    def __init__(self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        self.tmp = tmp_path
        self.monkeypatch = monkeypatch
        self.origin = tmp_path / "origin.git"
        git(tmp_path, "init", "-q", "--bare", "-b", "main", str(self.origin))
        self.main = tmp_path / "main"
        git(tmp_path, "init", "-q", "-b", "main", str(self.main))
        for key, val in (("user.email", "test@test.com"), ("user.name", "Test")):
            git(self.main, "config", key, val)
        (self.main / "README.md").write_text("x\n")
        git(self.main, "add", "README.md")
        git(self.main, "commit", "-q", "-m", "init")
        git(self.main, "remote", "add", "origin", str(self.origin))
        git(self.main, "push", "-q", "-u", "origin", "main")

        self.spec_remote, self.specs, _ = _remote_and_clones(tmp_path / "spec-store")
        self.state = tmp_path / "state"
        self.state_remote = tmp_path / "state-remote.git"
        self._state_repo()

        self.bin = tmp_path / "bin"
        self.bin.mkdir()
        fake = self.bin / "workmux"
        fake.write_text(_FAKE.format(python=sys.executable))
        fake.chmod(0o755)
        self.log = tmp_path / "workmux.log"
        self.log.write_text("")
        self.listing = tmp_path / "workmux-list.json"
        self.plan_file = tmp_path / "workmux-plan.json"
        self.entries: list[dict] = [{
            "handle": "main", "branch": "main", "path": str(self.main), "is_main": True,
            "has_uncommitted_changes": False, "agent_statuses": [],
        }]
        self.plan: dict[str, dict] = {}
        self.measured: list[str] = []
        self.write()

        monkeypatch.setenv("PATH", f"{self.bin}:{_path()}")
        monkeypatch.setenv("FAKE_WM_LOG", str(self.log))
        monkeypatch.setenv("FAKE_WM_LIST", str(self.listing))
        monkeypatch.setenv("FAKE_WM_PLAN", str(self.plan_file))
        monkeypatch.setenv("WFCTL_SPEC_DIR", str(self.specs))
        monkeypatch.setenv("WFCTL_STATE_DIR", str(self.state))
        monkeypatch.setenv("NO_COLOR", "1")
        monkeypatch.delenv("WFCTL_BRANCH", raising=False)
        monkeypatch.chdir(self.main)
        from wfctl.evidence._measure._collect import collect

        self.real_collect = collect
        self._stub_measurement()
        self.current(True)

    def _state_repo(self) -> None:
        git(self.tmp, "init", "-q", "--bare", "-b", "main", str(self.state_remote))
        git(self.tmp, "init", "-q", "-b", "main", str(self.state))
        for key, val in (("user.email", "test@test.com"), ("user.name", "Test")):
            git(self.state, "config", key, val)
        (self.state / "README.md").write_text("state\n")
        git(self.state, "add", "-A")
        git(self.state, "commit", "-q", "-m", "init")
        git(self.state, "remote", "add", "origin", str(self.state_remote))
        git(self.state, "push", "-q", "-u", "origin", "main")

    def _stub_measurement(self) -> None:
        """Measuring reads the tracker and the agent's logs, which a test of the
        cleanup has no use for, so it writes the files `wfctl measure` writes."""
        def collect(repo_root: Path, branch: str, *args: object, **kwargs: object) -> object:
            self.measured.append(branch)
            write_measurement(self.private(branch), branch)
            return types.SimpleNamespace(folder=self.private(branch), warnings=[], summary={})

        self.collects_with(collect)

    def collects_with(self, collect: object) -> None:
        self.monkeypatch.setattr("wfctl.evidence._measure._collect.collect", collect)

    def private(self, branch: str) -> Path:
        return private_dir(self.main, branch) / "measurement"

    def marked(self, branch: str) -> Path:
        self.private(branch).mkdir(parents=True, exist_ok=True)
        return self.private(branch)

    def current(self, current: bool, line: str = "", remedy: str = "") -> None:
        """Stand in for the installed-wfctl checks, which `test_currency.py` tests."""
        answer = types.SimpleNamespace(current=current, line=line, remedy=remedy)
        self.monkeypatch.setattr(
            "wfctl.install.hook_runs_this_wfctl",
            lambda *a, **k: types.SimpleNamespace(current=True), raising=False,
        )
        self.monkeypatch.setattr(
            "wfctl.install.installed_is_current", lambda *a, **k: answer, raising=False,
        )

    def spec_dir(self, branch: str) -> Path:
        return self.specs / branch

    def write(self) -> None:
        self.listing.write_text(json.dumps(self.entries))
        self.plan_file.write_text(json.dumps(self.plan))

    def commit(self, where: Path, name: str) -> str:
        (where / f"{name}.txt").write_text(f"{name}\n")
        git(where, "add", f"{name}.txt")
        git(where, "commit", "-q", "-m", name)
        return git(where, "rev-parse", "HEAD")

    def merge(self, branch: str) -> None:
        """Merge `branch` into `main` with a merge commit and push it, as a PR does."""
        git(self.main, "merge", "-q", "--no-ff", "-m", f"Merge {branch}", branch)
        git(self.main, "push", "-q", "origin", "main")

    def add(
        self, handle: str, *, commits: int = 1, merged: bool = False, later: int = 0,
        spec: bool = True,
    ) -> Path:
        """A worktree on branch `handle` with `commits` commits, merged or not,
        then `later` commits after the merge, and a spec folder in the store."""
        path = self.tmp / "wt" / handle
        git(self.main, "worktree", "add", "-q", "-b", handle, str(path), "main")
        for i in range(commits):
            self.commit(path, f"{handle}-{i}")
        if merged:
            self.merge(handle)
        for i in range(later):
            self.commit(path, f"{handle}-later-{i}")
        if spec:
            self.spec_dir(handle).mkdir(parents=True, exist_ok=True)
            (self.spec_dir(handle) / "spec.md").write_text(f"{handle}\n")
        self.entries.append({
            "handle": handle, "branch": handle, "path": str(path), "is_main": False,
            "has_uncommitted_changes": False, "agent_statuses": ["done"],
        })
        self.plan[handle] = {"path": str(path), "main": str(self.main), "branch": handle}
        self.write()
        return path

    def entry(self, handle: str) -> dict:
        return next(e for e in self.entries if e["handle"] == handle)

    def set(self, handle: str, **fields: object) -> None:
        self.entry(handle).update(fields)
        self.write()

    def on_remove(self, handle: str, **step: object) -> None:
        self.plan[handle].update(step)
        self.write()

    def calls(self) -> list[list[str]]:
        return [json.loads(line) for line in self.log.read_text().splitlines()]

    def listed(self) -> list[str]:
        """Every worktree path git still lists."""
        out = git(self.main, "worktree", "list", "--porcelain")
        return [line.removeprefix("worktree ") for line in out.splitlines()
                if line.startswith("worktree ")]

    def has_branch(self, branch: str) -> bool:
        return subprocess.run(
            ["git", "-C", str(self.main), "rev-parse", "--verify", "-q", f"refs/heads/{branch}"],
            capture_output=True,
        ).returncode == 0

    def run(self, *args: str) -> tuple[int, str]:
        result = runner.invoke(app, ["cleanup", *args])
        return result.exit_code, result.output


def _path() -> str:
    import os

    return os.environ.get("PATH", "")


@pytest.fixture
def ws(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Workspace:
    return Workspace(tmp_path, monkeypatch)


def lines(out: str) -> list[str]:
    return [line.rstrip() for line in out.splitlines()]


def test_the_fixture_serves_its_listing_and_logs_the_call(ws: Workspace) -> None:
    """Every case below reads what the fake logged, so a fake that logs nothing
    would make "workmux was never asked to remove" pass for any code."""
    ws.add("41-done", merged=True)

    out = subprocess.run(["workmux", "list", "--json"], capture_output=True, text=True).stdout

    assert [e["handle"] for e in json.loads(out)] == ["main", "41-done"]
    assert ws.calls() == [["list", "--json"]]


# --- User Story 1: the list -------------------------------------------------


def test_the_list_marks_only_the_merged_worktree_and_changes_nothing(ws: Workspace) -> None:
    """C1 (O1, O11, O14, O28). The list is what the user confirms, so a worktree
    marked "remove" by mistake is the one way the cleanup loses work. Listing
    must also leave everything as it was: no measurement, no store, no removal."""
    ws.add("41-done", merged=True)
    ws.add("42-open")
    merge = git(ws.main, "rev-parse", "--short=7", "41-done")
    specs_head = git(ws.specs, "rev-parse", "HEAD")

    code, out = ws.run()

    assert code == 0, out
    assert lines(out) == [
        f"remove  41-done  merged into main at {merge}",
        "keep    42-open  not merged into main",
        "1 to remove, 1 kept. Run `wfctl cleanup --remove 41-done` to remove them.",
    ]
    assert ws.calls() == [["list", "--json"]]
    assert ws.measured == []
    assert git(ws.specs, "rev-parse", "HEAD") == specs_head
    assert str(ws.tmp / "wt" / "41-done") in ws.listed()


def test_branches_that_merged_nothing_and_checkouts_that_cannot_go_are_kept(
    ws: Workspace,
) -> None:
    """C2 (O2, O15). A branch with no commits is reachable from the trunk, and a
    branch that merged `main` into itself shares a merge base with it, so a
    reachability test alone would mark both done. The orphan `specs-trunk`
    branch shares no history at all. The checkout the command runs in can't be
    removed from under it, and the main checkout gets no line."""
    ws.add("43-empty", commits=0)
    back = ws.add("44-back")
    ws.commit(ws.main, "trunk-moves")
    git(ws.main, "push", "-q", "origin", "main")
    git(back, "merge", "-q", "--no-edit", "main")
    here = ws.add("45-here", merged=True)
    tree = git(ws.main, "mktree")
    orphan = subprocess.run(
        ["git", "-C", str(ws.main), "commit-tree", tree, "-m", "specs"],
        check=True, capture_output=True, text=True, input="",
    ).stdout.strip()
    git(ws.main, "branch", "specs-trunk", orphan)
    git(ws.main, "worktree", "add", "-q", str(ws.tmp / "specs-wt"), "specs-trunk")
    ws.entries.append({
        "handle": "specs", "branch": "specs-trunk", "path": str(ws.tmp / "specs-wt"),
        "is_main": False, "has_uncommitted_changes": False, "agent_statuses": [],
    })
    ws.write()
    ws.monkeypatch.chdir(here)

    code, out = ws.run()

    assert code == 0, out
    assert lines(out) == [
        "keep    43-empty  not merged into main (no commits of its own yet)",
        "keep    44-back  not merged into main",
        "keep    45-here  the cleanup runs from this checkout",
        "keep    specs  not merged into main",
        "Nothing to remove — 4 worktrees kept.",
    ]


@pytest.mark.parametrize("later, reason", [(1, "1 commit after the merge"),
                                           (2, "2 commits after the merge")])
def test_commits_after_the_merge_keep_the_worktree_and_are_counted(
    ws: Workspace, later: int, reason: str,
) -> None:
    """C3 (O3). A merged PR says nothing about commits made after it, which is
    why the record reads the merge from git. The 1-commit case is the boundary
    of the count, and the singular has to read right."""
    ws.add("46-more", merged=True, later=later)

    code, out = ws.run()

    assert code == 0, out
    assert f"keep    46-more  {reason}" in lines(out)


def test_uncommitted_changes_and_a_working_agent_keep_a_merged_worktree(ws: Workspace) -> None:
    """C4 (O4, O28). Workmux reports both, and wfctl doesn't work them out again.
    A worktree with either one is still in use, whatever git says about the
    branch, and each kept line carries one reason."""
    ws.add("47-dirty", merged=True)
    ws.add("48-busy", merged=True)
    ws.set("47-dirty", has_uncommitted_changes=True)
    ws.set("48-busy", agent_statuses=["done", "working"])

    code, out = ws.run()

    assert code == 0, out
    assert lines(out) == [
        "keep    47-dirty  uncommitted changes",
        "keep    48-busy  an agent is working in it",
        "Nothing to remove — 2 worktrees kept.",
    ]


def test_an_unreachable_origin_stops_the_list_before_workmux_is_asked(ws: Workspace) -> None:
    """C10 (O10). Without a fresh trunk, a branch merged since the last fetch
    reads as unmerged, and one whose merge was reverted on `origin` could read
    as merged, so the command stops instead of guessing."""
    ws.add("41-done", merged=True)
    ws.origin.rename(ws.tmp / "origin-away.git")

    code, out = ws.run()

    assert code == 1
    assert out.startswith("✗ couldn't fetch main from origin"), out
    assert "remove  " not in out
    assert ws.calls() == []


def test_no_workmux_on_path_stops_with_a_message(ws: Workspace) -> None:
    """C17 (O17). Without workmux there is no way to know whether an agent is
    working in a worktree, so nothing can be marked removable."""
    only_git = ws.tmp / "only-git"
    only_git.mkdir()
    (only_git / "git").symlink_to(shutil.which("git") or "/usr/bin/git")
    ws.add("41-done", merged=True)
    ws.monkeypatch.setenv("PATH", str(only_git))

    code, out = ws.run()

    assert code == 1
    assert "✗ couldn't run `workmux list --json`" in out
    assert "remove  " not in out


@pytest.mark.parametrize("listing", ["not json", '{"handle": "x"}', '[{"handle": "x"}]'])
def test_a_malformed_listing_stops_with_a_message(ws: Workspace, listing: str) -> None:
    """C17 (O17). A listing wfctl can't read can't say a worktree is idle, and
    reading a missing `has_uncommitted_changes` as false would mark it idle."""
    ws.add("41-done", merged=True)
    ws.listing.write_text(listing)

    code, out = ws.run()

    assert code == 1
    assert "✗ couldn't read `workmux list --json`" in out
    assert "remove  " not in out


# --- User Story 2: the removal ---------------------------------------------


def _removes(ws: Workspace) -> list[str]:
    """The handles workmux was asked to remove, in order."""
    return [call[2] for call in ws.calls() if call[:2] == ["remove", "-k"]]


def test_a_removed_worktree_is_measured_and_stored_first_and_its_branch_deleted(
    ws: Workspace,
) -> None:
    """C28, second variant (O30), and PR-029. Workmux is called with `-k`,
    since the plain form prompts and then aborts with exit 0 when the local
    `main` is behind `origin/main`. The cleanup then deletes the branch itself,
    and its upstream section with it, so a later branch of the same name
    doesn't inherit it."""
    path = ws.add("41-done", merged=True)
    git(ws.main, "config", "branch.41-done.remote", "origin")
    tip = git(ws.main, "rev-parse", "--short=7", "41-done")

    code, out = ws.run("--remove", "41-done")

    assert code == 0, out
    assert ws.calls()[-1] == ["remove", "-k", "41-done"]
    assert ws.measured == ["41-done"]
    assert "41-done/spec.md" in git(ws.spec_remote, "ls-tree", "-r", "--name-only", "specs-trunk")
    assert str(path) not in ws.listed()
    assert not ws.has_branch("41-done")
    section = subprocess.run(["git", "-C", str(ws.main), "config", "--get", "branch.41-done.remote"],
                             capture_output=True)
    assert section.returncode != 0
    assert f"✓ 41-done: deleted branch 41-done at {tip}" in out
    assert "Removed 1 of 1 worktree." in out


@pytest.mark.parametrize("start", ["main", "worktree"])
def test_neither_the_main_checkout_nor_the_invoking_one_is_removed_when_named(
    ws: Workspace, start: str,
) -> None:
    """#1287 asks for a cleanup started from the main checkout, and starting
    it from a worktree is allowed too. Either way, `--remove` naming the main
    checkout or the checkout the command runs in must leave both in place,
    while a merged worktree named beside them is still removed. The list test
    shows both are kept, and this one shows the removal never reaches
    workmux for either."""
    here = ws.add("45-here", merged=True)
    ws.add("41-done", merged=True)
    if start == "worktree":
        ws.monkeypatch.chdir(here)
    named = ["main", "41-done"] + (["45-here"] if start == "worktree" else [])

    code, out = ws.run("--remove", *named)

    assert code == 1, out
    assert _removes(ws) == ["41-done"]
    assert "✗ main: no such worktree" in out
    assert str(ws.main) in ws.listed()
    if start == "worktree":
        assert "45-here: kept — the cleanup runs from this checkout" in out
        assert str(here) in ws.listed()
    assert f"Removed 1 of {len(named)} worktrees." in out


def test_a_failed_spec_push_keeps_that_worktree_and_the_next_one_is_still_removed(
    ws: Workspace, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C7 (O7, O14). The hook lets a removal go ahead when its spec push fails,
    since the commit stays in the spec store on disk. The cleanup is stricter:
    a worktree it can't save stays, the report names the command to run, and
    one failure doesn't stop the others."""
    from wfctl import _spec_store

    first = ws.add("51-first", merged=True)
    ws.add("52-second", merged=True)
    real = _spec_store.store

    def unreachable_for_first(spec_dir: object, branch: str, repo_root: object) -> object:
        if branch != "51-first":
            return real(spec_dir, branch, repo_root)  # type: ignore[arg-type]
        away = ws.spec_remote.with_name("away.git")
        ws.spec_remote.rename(away)
        try:
            return real(spec_dir, branch, repo_root)  # type: ignore[arg-type]
        finally:
            away.rename(ws.spec_remote)

    monkeypatch.setattr(_spec_store, "store", unreachable_for_first)

    code, out = ws.run("--remove", "51-first", "52-second")

    assert code == 1
    assert _removes(ws) == ["52-second"]
    assert "✗ 51-first: kept — `wfctl store specs` didn't store the spec folder" in out
    assert "is unreachable" in out
    # A push that failed is in a store already, so the no-remote advice is wrong.
    assert "no remote holds it" not in out
    assert str(first) in ws.listed() and ws.has_branch("51-first")
    assert not ws.has_branch("52-second")


@pytest.mark.parametrize("label", ["label", "no-label"])
def test_the_cleanup_saves_the_measurement_on_this_machine_and_sends_it_nowhere(
    ws: Workspace, tmp_path: Path, label: str,
) -> None:
    """C4 (O3, O8). The spec store can be public, so the measurement the
    cleanup takes must not go out with the spec folder, whatever the label."""
    path = ws.add("41-done", merged=True)
    _tracker(path, *(_LABEL if label == "label" else _NO_LABEL))
    ws.monkeypatch.setenv("HOME", str(tmp_path / "home"))
    ws.monkeypatch.delenv("CLAUDE_CONFIG_DIR", raising=False)
    ws.collects_with(ws.real_collect)

    code, out = ws.run("--remove", "41-done")

    assert code == 0, out
    assert _is_saved(ws.private("41-done")), out
    for remote in (ws.spec_remote, ws.state_remote, ws.origin):
        assert _on_remote(remote, "--all") == []
    # A commit here would go out with the user's next push.
    assert _on_remote(ws.main, "--all") == []
    assert "✓ 41-done: measured 41-done, saved on this machine" in out


@pytest.mark.parametrize("gap", GAPS)
def test_the_cleanup_publishes_no_measurement_the_spec_store_holds(ws: Workspace, gap: str) -> None:
    """O2 and O5, for #1384's first criterion. The cleanup stores each spec
    folder too. When the store refuses, the worktree stays, since its spec
    folder isn't on a remote yet."""
    ws.add("41-done", merged=True)
    held = _open_gap(ws.monkeypatch, ws.specs, gap)

    code, out = ws.run("--remove", "41-done")

    for remote in (ws.spec_remote, ws.state_remote, ws.origin):
        assert _on_remote(remote, "--all") == []
    assert held and git(ws.specs, "merge-base", "--is-ancestor", held[0], "HEAD") == ""
    assert _is_saved(ws.private("41-done"))
    refused = gap == "a replaced commit"
    assert code == (1 if refused else 0), out
    assert (f"commit {held[0]} holds a measurement" in out) is refused
    assert _removes(ws) == ([] if refused else ["41-done"])


@pytest.mark.parametrize("how", ["raises", "empty"])
def test_a_measurement_that_is_not_saved_keeps_that_worktree_and_says_how_to_go_on(
    ws: Workspace, how: str,
) -> None:
    """C12 (O10). The worktree stays, even with a valid measurement from an
    earlier run, and the next one is still removed. The cleanup stops before
    the hook would have saved the ignored `scratch/` folder, so the command
    that saves it comes ahead of the one that deletes the worktree."""
    path = ws.add("51-first", merged=True)
    ws.add("52-second", merged=True)
    (path / "wfctl.json").write_text('{"save_on_remove": ["scratch/"]}')
    (path / "scratch").mkdir()
    (path / "scratch" / "notes.md").write_text("n\n")
    write_measurement(ws.private("51-first"), "51-first")

    def fails_for_first(repo_root: Path, branch: str, *a: object, **k: object) -> object:
        write_measurement(ws.private(branch), branch)
        if branch == "51-first":
            if how == "raises":
                raise OSError("no logs folder")
            (ws.private(branch) / "measurement.json").write_text("")
        return types.SimpleNamespace(folder=ws.private(branch), warnings=[], summary={})

    ws.collects_with(fails_for_first)

    code, out = ws.run("--remove", "51-first", "52-second")

    assert code == 1
    assert _removes(ws) == ["52-second"]
    assert str(path) in ws.listed() and ws.has_branch("51-first")
    reason = "no logs folder" if how == "raises" else "measurement.json"
    line = next((ln for ln in lines(out) if "couldn't save the measurement" in ln), "")
    assert line.startswith("✗ 51-first: kept — couldn't save the measurement for 51-first (")
    assert reason in line
    archive = f"wfctl archive unsaved {path}"
    assert (out.index("wfctl measure 51-first") < out.index("Save the other files first:")
            < out.index(archive) < out.index("Remove anyway:")
            < out.index(f"git worktree remove --force {path}")), out
    assert runner.invoke(app, archive.split()[1:]).exit_code == 0
    assert list(ws.state.rglob("unsaved/scratch/notes.md"))


@pytest.mark.parametrize("pushes", [True, False], ids=["sent", "push-fails"])
def test_the_cleanup_sends_the_measurement_and_a_failed_push_does_not_keep_the_worktree(
    ws: Workspace, tmp_path: Path, pushes: bool,
) -> None:
    """C13, C18, and C19 (O11, O15, O17), through the cleanup. It keeps a
    worktree whose spec folder can't be pushed, but the measurement is already
    saved outside the worktree, so a failed push only waits for the next sync."""
    private, remote = with_remote(tmp_path, "notes")
    set_private_repo(ws.main, private)
    if not pushes:
        remote.rename(tmp_path / "away.git")
    ws.add("41-done", merged=True)
    # Only this checkout's own measurements are sent, so the stub's needs its mark.
    record_checkout(ws.main, ws.marked("41-done"), has_reports=False)

    code, out = ws.run("--remove", "41-done")

    assert code == 0, out
    assert _removes(ws) == ["41-done"]
    assert _is_saved(ws.private("41-done"))
    if pushes:
        assert "✓ 41-done: measured 41-done, saved and sent to the private repository" in out
        assert "measurements/main/41-done/measurement.json" in sent_to(remote)
    else:
        assert "⚠ 41-done: measured 41-done, saved on this machine but not sent (" in out
        assert "unreachable" in out
        assert "    run `wfctl store measurements` to send it" in out


@pytest.mark.parametrize("specs", ["store", "inside-the-worktree"])
def test_a_branch_with_no_spec_folder_is_measured_and_removed(
    ws: Workspace, specs: str,
) -> None:
    """C30 (O27). Measuring no longer creates a spec folder, so a branch that
    skipped the spec pipeline has none, and nothing there needs saving. With no
    spec store, that folder would have been inside the worktree."""
    if specs == "inside-the-worktree":
        ws.monkeypatch.delenv("WFCTL_SPEC_DIR")
    ws.add("41-done", merged=True, spec=False)

    code, out = ws.run("--remove", "41-done")

    assert code == 0, out
    assert _removes(ws) == ["41-done"]
    assert _is_saved(ws.private("41-done"))
    assert "ℹ 41-done: no spec folder to store" in out


@pytest.mark.parametrize("outcome, code", [("busy", 1), ("pushed", 0)])
def test_the_state_push_runs_once_after_the_last_removal(
    ws: Workspace, monkeypatch: pytest.MonkeyPatch, outcome: str, code: int,
) -> None:
    """C8 (O8, O26). The hook pushes the state during each removal, and another
    process holding the state repository makes that push give up. So the
    cleanup pushes once more at the end, without waiting (#993), and a push it
    couldn't make is a failure the exit code reports, as `wfctl store state`
    does."""
    from wfctl.session import StateStoreResult, report_line

    ws.add("41-done", merged=True)
    ws.add("42-done", merged=True)
    result = StateStoreResult(outcome, path=str(ws.state), top=str(ws.state),  # type: ignore[arg-type]
                              upstream="origin/main", files=1, pushed=1, sha="a1b2c3d",
                              lock_file=str(ws.state / ".git" / "index.lock"))
    pushes: list[object] = []
    monkeypatch.setattr("wfctl.session.store_state",
                        lambda *a: (pushes.append(a), result)[1])

    got, out = ws.run("--remove", "41-done", "42-done")

    assert got == code, out
    assert len(pushes) == 1
    assert report_line(result)[0] in out
    assert out.index(report_line(result)[0]) > out.index("42-done: deleted branch")


def test_a_stale_install_stops_the_removal_before_anything_changes(ws: Workspace) -> None:
    """C9's command half (O9). The hook `workmux remove` runs is the installed
    wfctl, so a stale one would remove with an older hook. The command prints
    the reinstall and never runs it."""
    ws.add("41-done", merged=True)
    ws.current(False, "the installed wfctl's files don't match origin/main",
               "uv tool install --force /somewhere")

    code, out = ws.run("--remove", "41-done")

    assert code == 1
    assert lines(out) == [
        "✗ the installed wfctl's files don't match origin/main",
        "    uv tool install --force /somewhere",
        "nothing removed",
    ]
    assert ws.calls() == []
    assert ws.measured == []


def test_a_handle_that_changed_since_the_list_is_kept_and_no_other_is_removed(
    ws: Workspace,
) -> None:
    """C18 (O18). The worktree's own agent writes both in-use flags, and it can
    start work between the list and the removal, so each handle is judged again.
    A removable worktree the user wasn't shown, or didn't confirm, stays."""
    ws.add("41-done", merged=True)
    edited = ws.add("42-edited", merged=True)
    unasked = ws.add("43-unasked", merged=True)
    ws.set("42-edited", has_uncommitted_changes=True)

    code, out = ws.run("--remove", "41-done", "42-edited")

    assert code == 1
    assert _removes(ws) == ["41-done"]
    assert "✗ 42-edited: kept — uncommitted changes" in out
    assert str(edited) in ws.listed() and str(unasked) in ws.listed()
    assert ws.has_branch("43-unasked")


@pytest.mark.parametrize("layout", ["plain", "main-checkout"])
def test_a_spec_folder_with_no_remote_keeps_its_worktree(
    ws: Workspace, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, layout: str,
) -> None:
    """C19 (O19). The cleanup asks for the spec folder on a remote before the
    worktree goes, and neither a plain folder nor one inside the main checkout
    has a push that would put it there. Surviving the removal on this disk
    isn't a backup. Every named worktree is still processed and told why."""
    folder = tmp_path / "plain-specs" if layout == "plain" else ws.main / "specs"
    folder.mkdir()
    ws.specs = folder
    monkeypatch.setenv("WFCTL_SPEC_DIR", str(folder))
    ws.add("41-done", merged=True)
    ws.add("42-done", merged=True)

    code, out = ws.run("--remove", "41-done", "42-done")

    assert code == 1, out
    assert _removes(ws) == []
    assert ws.has_branch("41-done") and ws.has_branch("42-done")
    for handle in ("41-done", "42-done"):
        assert f"✗ {handle}: kept — `wfctl store specs` didn't store the spec folder" in out
    assert "no remote holds it" in out
    why = "is not backed up anywhere" if layout == "plain" else "is inside the code repository"
    assert why in out


def test_a_spec_folder_inside_the_worktree_keeps_it_and_nothing_is_saved(
    ws: Workspace, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C21 (O22). Nothing on a remote holds a spec folder that's inside the
    worktree. So the cleanup keeps such a worktree and says what to do."""
    monkeypatch.delenv("WFCTL_SPEC_DIR")
    path = ws.add("41-done", merged=True, spec=False)
    (path / "specs" / "41-done").mkdir(parents=True)
    (path / "specs" / "41-done" / "spec.md").write_text("s\n")

    code, out = ws.run("--remove", "41-done")

    assert code == 1
    assert "✗ 41-done: kept — spec folder is inside the worktree" in out
    assert ws.measured == []
    assert _removes(ws) == []


def test_no_command_the_cleanup_runs_removes_a_worktree_with_git_or_force(
    ws: Workspace, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C23 (O14). The fake workmux logs only its own calls, so a cleanup that
    removed a worktree with git, or retried with `--force`, would pass every
    other case. This one reads every command the process starts."""
    seen: list[list[str]] = []
    real = subprocess.Popen

    class Recording(real):  # type: ignore[misc, valid-type]
        def __init__(self, args: object, *rest: object, **kwargs: object) -> None:
            seen.append([str(a) for a in args] if isinstance(args, (list, tuple)) else [str(args)])
            super().__init__(args, *rest, **kwargs)  # type: ignore[arg-type]

    ws.add("41-done", merged=True)
    ws.add("42-fails", merged=True)
    ws.on_remove("42-fails", do="fail")
    monkeypatch.setattr(subprocess, "Popen", Recording)

    ws.run("--remove", "41-done", "42-fails")

    assert any(argv[:4] == ["workmux", "remove", "-k", "41-done"] for argv in seen), seen
    assert not [a for a in seen if a[:1] == ["git"] and "worktree" in a and "remove" in a]
    assert not [a for a in seen if "--force" in a]


def test_a_failed_or_slow_workmux_keeps_the_worktree_and_the_next_is_removed(
    ws: Workspace, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C26 (O24, O26). Workmux's exit code is the first sign a removal didn't
    happen. A removal still running at the time limit isn't killed, since the
    hook it runs may be partway through a push, and its branch stays, since the
    cleanup deletes a branch only after its worktree is gone."""
    from wfctl.session import _cleanup

    monkeypatch.setattr(_cleanup, "REMOVE_TIMEOUT", 1)
    ws.add("61-fails", merged=True)
    slow = ws.add("62-slow", merged=True)
    ws.add("63-ok", merged=True)
    marker = ws.tmp / "slow-finished"
    ws.on_remove("61-fails", do="fail")
    ws.on_remove("62-slow", do="sleep", seconds=3, marker=str(marker))

    code, out = ws.run("--remove", "61-fails", "62-slow", "63-ok")

    assert code == 1
    assert "✗ 61-fails: not removed — `workmux remove -k 61-fails` exited 1" in out
    assert "workmux: something went wrong" in out
    assert ("✗ 62-slow: not removed — `workmux remove -k 62-slow` still running after 1 s,"
            " check `workmux list`") in out
    assert ws.has_branch("61-fails") and ws.has_branch("62-slow")
    assert not ws.has_branch("63-ok")
    import time
    for _ in range(100):
        if marker.exists():
            break
        time.sleep(0.1)
    assert marker.exists(), "the timed-out removal was killed"
    assert str(slow) not in ws.listed()


def test_an_unknown_handle_runs_nothing_and_pushes_no_state(
    ws: Workspace, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C27 (O25, O26, O27). A mistyped handle must not reach workmux, and with
    nothing removed the hook never wrote state, so there is nothing to push."""
    ws.add("41-done", merged=True)
    pushes: list[object] = []
    monkeypatch.setattr("wfctl.session.store_state", lambda *a: pushes.append(a))

    code, out = ws.run("--remove", "99-nope")

    assert code == 1
    assert "✗ 99-nope: no such worktree" in out
    assert ws.calls() == [["list", "--json"]]
    assert ws.measured == []
    assert pushes == []


def test_a_workmux_that_exits_zero_but_leaves_the_worktree_is_not_a_removal(
    ws: Workspace,
) -> None:
    """C28, first variant (O30). Workmux exits 0 when it aborts at its own
    prompt, so the exit code can't say the worktree is gone. The branch is
    deleted only once git no longer lists the worktree."""
    path = ws.add("41-done", merged=True)
    ws.on_remove("41-done", do="stay")

    code, out = ws.run("--remove", "41-done")

    assert code == 1
    assert ("✗ 41-done: not removed — `workmux remove -k 41-done` exited 0 but the worktree"
            " is still listed") in out
    assert str(path) in ws.listed()
    assert ws.has_branch("41-done")


def test_a_branch_that_moved_since_the_check_is_kept_after_its_worktree_goes(
    ws: Workspace,
) -> None:
    """C28, third variant (O30, PR-028). A commit made after the merge check is
    work the check never saw, so the branch is deleted only at the commit the
    check passed. The worktree is already gone by then, and the exit is 1 so
    the skill reports the branch left behind."""
    path = ws.add("41-done", merged=True)
    checked = git(ws.main, "rev-parse", "--short=7", "41-done")
    ws.commit(ws.main, "elsewhere")
    moved_to = git(ws.main, "rev-parse", "HEAD")
    ws.on_remove("41-done", do="move", to=moved_to)

    code, out = ws.run("--remove", "41-done")

    assert code == 1
    assert str(path) not in ws.listed()
    assert ws.has_branch("41-done")
    assert (f"⚠ 41-done: kept branch 41-done — it moved since the check"
            f" ({checked} → {moved_to[:7]})") in out


def test_a_warning_the_hook_prints_during_a_removal_that_goes_ahead_is_shown(
    ws: Workspace,
) -> None:
    """Code review run 001, c1 finding 2. The hook lets a removal go ahead past
    a state push another Git process blocked, and past a failed measurement,
    and says so only in its own output. The cleanup read that output on a
    failure alone, so the skill reported every `⚠` line but these. Only the
    hook's `⚠`, `✗` and `ℹ` lines and their indented follow-ups are shown,
    since its `✓` lines repeat what the cleanup already printed."""
    ws.add("41-done", merged=True)
    ws.on_remove("41-done", say=[
        "Running pre-remove commands...",
        "✓ measured 41-done",
        "⚠ another Git process is using the state dir, so nothing was stored.",
        "  If no Git process is running, delete /x/.git/index.lock",
        "✓ Removed worktree '41-done' (branch '41-done' kept)",
    ])

    code, out = ws.run("--remove", "41-done")

    assert code == 0, out
    got = lines(out)
    removed = got.index("✓ 41-done: removed with `workmux remove -k 41-done`")
    assert got[removed + 1:removed + 3] == [
        "    ⚠ another Git process is using the state dir, so nothing was stored.",
        "      If no Git process is running, delete /x/.git/index.lock",
    ]
    assert "✓ measured 41-done" not in out
    assert "Running pre-remove commands..." not in out


@pytest.mark.parametrize("question, reason", [
    (("rev-list", "--count"), "couldn't count the commits after the merge"),
    (("rev-list", "--first-parent"), "couldn't read main's first-parent line"),
], ids=["count", "first-parent"])
def test_a_merge_question_git_cannot_answer_keeps_the_worktree(
    ws: Workspace, monkeypatch: pytest.MonkeyPatch, question: tuple[str, str], reason: str,
) -> None:
    """Code review run 001, c1 finding 3. An empty answer from `git rev-list
    --count` read as no commits after the merge, which marks the worktree
    removable. Every other git question the check can't answer keeps the
    worktree, so this one does too. Code review run 002 found the same gap in
    the first-parent walk, where an empty line read as merged."""
    from wfctl.session import _cleanup

    ws.add("41-done", merged=True)
    real = _cleanup._git

    def unanswered(repo_root: Path, *args: str) -> subprocess.CompletedProcess[str]:
        if args[:2] == question:
            return subprocess.CompletedProcess(list(args), 128, "", "fatal: bad revision")
        return real(repo_root, *args)

    monkeypatch.setattr(_cleanup, "_git", unanswered)

    code, out = ws.run()

    assert code == 0, out
    assert f"keep    41-done  {reason}" in lines(out)


# --- Gap analysis (T031): decisions the cases above left on one side ---------


@pytest.mark.parametrize("entry", [
    42,
    {"handle": "x", "path": "/x", "branch": 5, "has_uncommitted_changes": False,
     "agent_statuses": []},
    {"handle": "x", "path": "/x", "branch": "x", "agent_statuses": []},
    {"handle": "x", "path": "/x", "branch": "x", "has_uncommitted_changes": False,
     "agent_statuses": "done"},
], ids=["not-an-object", "branch-not-a-name", "no-uncommitted-flag", "statuses-not-a-list"])
def test_a_listing_entry_with_a_missing_or_wrong_field_stops_with_a_message(
    ws: Workspace, entry: object,
) -> None:
    """C29 (O17). C17's listings stop at the JSON or the handle check, so none
    of them reached the rule the listing parser exists for: a missing
    `has_uncommitted_changes` read as false would mark a dirty worktree idle."""
    ws.add("41-done", merged=True)
    ws.listing.write_text(json.dumps([entry]))

    code, out = ws.run()

    assert code == 1
    assert "✗ couldn't read `workmux list --json`" in out
    assert "remove  " not in out


def test_a_workmux_listing_that_exits_non_zero_stops_with_its_last_line(ws: Workspace) -> None:
    """C30 (O17). A workmux that fails prints why on its last line, and the
    cleanup has no listing to judge anything by."""
    ws.add("41-done", merged=True)
    ws.listing.unlink()

    code, out = ws.run()

    assert code == 1
    assert "✗ couldn't read `workmux list --json` (FileNotFoundError" in out
    assert "remove  " not in out


def test_a_workmux_listing_that_hangs_reads_as_never_run(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C31 (O17). A hung workmux gave no answer at all, so the message says it
    couldn't be run rather than that its output couldn't be read."""
    from wfctl.session import ListingError, _cleanup

    def hangs(argv: object, **kwargs: object) -> object:
        raise subprocess.TimeoutExpired(cmd="workmux", timeout=_cleanup.LIST_TIMEOUT)

    monkeypatch.setattr(_cleanup, "_run", hangs)

    with pytest.raises(ListingError) as raised:
        _cleanup.read_listing(tmp_path)

    assert raised.value.ran is False
    assert f"no answer after {_cleanup.LIST_TIMEOUT} s" in str(raised.value)


def test_a_worktree_with_no_branch_checked_out_is_kept(ws: Workspace) -> None:
    """C32 (O15). A detached worktree has no branch for the merge rule to read,
    so it gets the first reason `data-model.md` lists, and never "remove"."""
    path = ws.tmp / "wt" / "detached"
    git(ws.main, "worktree", "add", "-q", "--detach", str(path), "main")
    ws.entries.append({
        "handle": "detached", "branch": None, "path": str(path), "is_main": False,
        "has_uncommitted_changes": False, "agent_statuses": [],
    })
    ws.write()

    code, out = ws.run()

    assert code == 0, out
    assert lines(out) == [
        "keep    detached  no branch checked out",
        "Nothing to remove — 1 worktree kept.",
    ]


def test_a_listing_that_fails_on_the_recheck_keeps_every_later_handle(
    ws: Workspace, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C33 (O18). Each handle after the first is judged again from a new
    listing. If that listing fails, a worktree it can't judge stays, and the
    handle already removed stays removed."""
    from wfctl import session

    ws.add("51-first", merged=True)
    second = ws.add("52-second", merged=True)
    real = session.read_listing
    reads: list[int] = []

    def fails_on_the_second_read(repo_root: Path) -> object:
        reads.append(1)
        if len(reads) >= 3:  # the list, then the first handle's last check
            raise session.ListingError("workmux went away")
        return real(repo_root)

    monkeypatch.setattr("wfctl.session.read_listing", fails_on_the_second_read)

    code, out = ws.run("--remove", "51-first", "52-second")

    assert code == 1
    assert _removes(ws) == ["51-first"]
    assert ("✗ 52-second: kept — couldn't read `workmux list` again (workmux went away)"
            in out)
    assert str(second) in ws.listed() and ws.has_branch("52-second")


def test_a_spec_folder_that_cannot_be_found_keeps_the_worktree(
    ws: Workspace, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C34 (O7). Without the spec folder's location the cleanup can't tell
    whether it is inside the worktree or store it, so the worktree stays and
    nothing is measured."""
    path = ws.add("41-done", merged=True)

    def unreadable(branch: str, repo_root: Path) -> Path:
        raise ValueError("bad manifest")

    monkeypatch.setattr("wfctl.cli.resolve_spec_dir", unreadable)

    code, out = ws.run("--remove", "41-done")

    assert code == 1
    assert "✗ 41-done: kept — couldn't find the spec folder (bad manifest)" in out
    assert _removes(ws) == [] and ws.measured == []
    assert str(path) in ws.listed()


def test_a_spec_store_that_raises_keeps_the_worktree(
    ws: Workspace, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C35 (O7). C7 covers a store that reports a failure. One that raises must
    keep the worktree the same way rather than end the run."""
    path = ws.add("41-done", merged=True)

    def raises(*args: object) -> object:
        raise OSError("disk full")

    monkeypatch.setattr("wfctl._spec_store.store", raises)

    code, out = ws.run("--remove", "41-done")

    assert code == 1
    assert "✗ 41-done: kept — `wfctl store specs` didn't store the spec folder" in out
    assert "✗ store failed: disk full" in out
    assert _removes(ws) == []
    assert str(path) in ws.listed()


def test_a_state_push_that_raises_is_reported_and_exits_1(
    ws: Workspace, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """C36 (O8, O26). The worktree is already gone when the state push runs, so
    a push that raises is reported, and the exit says the run didn't finish."""
    ws.add("41-done", merged=True)

    def raises(*args: object) -> object:
        raise OSError("state repo locked")

    monkeypatch.setattr("wfctl.session.store_state", raises)

    code, out = ws.run("--remove", "41-done")

    assert code == 1
    assert _removes(ws) == ["41-done"]
    assert "⚠ couldn't store the state dir (state repo locked)" in out


# --- Gaps found in review of PR #1317 ---------------------------------------


def test_a_spec_store_with_no_upstream_keeps_the_worktree(ws: Workspace) -> None:
    """A commit that stays on this machine isn't a backup of the spec folder."""
    git(ws.specs, "branch", "--unset-upstream")
    ws.add("41-done", merged=True)

    code, out = ws.run("--remove", "41-done")

    assert code == 1, out
    assert _removes(ws) == []
    assert "✗ 41-done: kept — `wfctl store specs` didn't store the spec folder" in out
    assert "no remote holds it" in out


def test_the_removal_hook_is_told_the_branch_is_already_measured(ws: Workspace) -> None:
    """The cleanup has just saved one, so a second in the hook repeats it."""
    ws.add("41-done", merged=True)

    ws.run("--remove", "41-done")

    assert (ws.log.parent / "workmux.log.env").read_text() == "41-done\n"


@pytest.mark.parametrize("change", [{"has_uncommitted_changes": True},
                                    {"agent_statuses": ["working"]}])
def test_work_that_starts_while_the_worktree_is_saved_keeps_it(
    ws: Workspace, monkeypatch: pytest.MonkeyPatch, change: dict,
) -> None:
    """Saving takes seconds, and the agent in the worktree can start in them."""
    ws.add("41-done", merged=True)
    from wfctl.evidence._measure import _collect

    stub = _collect.collect

    def busy_meanwhile(repo_root: Path, branch: str, *a: object, **k: object) -> object:
        ws.set("41-done", **change)
        return stub(repo_root, branch)

    ws.collects_with(busy_meanwhile)

    code, out = ws.run("--remove", "41-done")

    assert code == 1, out
    assert _removes(ws) == []


def test_a_worktree_path_with_a_newline_that_stays_keeps_its_branch(ws: Workspace) -> None:
    """Line-based git output cuts such a path in two, so it reads as gone."""
    path = ws.add("41-done", merged=True)
    odd = ws.tmp / "wt" / "odd\nname"
    git(ws.main, "worktree", "move", str(path), str(odd))
    ws.set("41-done", path=str(odd))
    ws.on_remove("41-done", do="stay")

    code, out = ws.run("--remove", "41-done")

    assert code == 1, out
    assert ws.has_branch("41-done")
    assert "exited 0 but the worktree is still listed" in out


def test_a_branch_still_checked_out_elsewhere_is_not_deleted(ws: Workspace) -> None:
    """A listing that gives the wrong path must not lead to deleting a branch a
    worktree still holds, which `git update-ref -d` would allow."""
    ws.add("41-done", merged=True)
    ws.set("41-done", path=str(ws.tmp / "wt" / "somewhere-else"))
    ws.on_remove("41-done", do="stay")

    code, out = ws.run("--remove", "41-done")

    assert code == 1, out
    assert ws.has_branch("41-done")


def test_a_workmux_that_cannot_be_launched_keeps_the_worktree_and_leaves_no_log(
    ws: Workspace, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A launch error escaping would skip the state push for earlier removals."""
    from wfctl.session import _cleanup

    ws.add("41-done", merged=True)
    ws.add("42-done", merged=True)
    logs = ws.tmp / "tmp-logs"
    logs.mkdir()
    monkeypatch.setattr("tempfile.tempdir", str(logs))
    real = _cleanup._spawn

    def denied(argv, **kwargs):  # type: ignore[no-untyped-def]
        if argv[-1] == "42-done":
            raise PermissionError("denied")
        return real(argv, **kwargs)

    monkeypatch.setattr(_cleanup, "_spawn", denied)

    code, out = ws.run("--remove", "41-done", "42-done")

    assert code == 1, out
    assert "✗ 42-done: not removed" in out
    assert "state" in out
    assert "Removed 1 of 2 worktrees." in out
    assert list(logs.glob("wfctl-cleanup-*")) == []


def test_a_workmux_listing_that_cannot_be_launched_is_reported(
    ws: Workspace, monkeypatch: pytest.MonkeyPatch,
) -> None:
    from wfctl.session import _cleanup

    real = _cleanup._run

    def denied(argv, **kwargs):  # type: ignore[no-untyped-def]
        if argv[0] == "workmux":
            raise PermissionError("denied")
        return real(argv, **kwargs)

    monkeypatch.setattr(_cleanup, "_run", denied)

    code, out = ws.run()

    assert code == 1, out
    assert "✗ couldn't run `workmux list --json`" in out


def test_a_removed_worktree_whose_branch_stays_is_counted_apart(ws: Workspace) -> None:
    """It is gone, so "not removed" would be wrong, and the run didn't finish."""
    ws.add("41-done", merged=True)
    other = ws.commit(ws.main, "later-on-main")
    ws.on_remove("41-done", do="move", to=other)

    code, out = ws.run("--remove", "41-done")

    assert code == 1, out
    assert "Removed 1 of 1 worktree, and kept 1 branch." in out


def test_each_state_repository_a_removal_used_is_pushed_once(
    ws: Workspace, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The hook pushes the branch's own state repository when it has one, so a
    retry of the shared one alone misses a push the hook skipped."""
    from wfctl.core import resolve_agent_dir

    monkeypatch.delenv("WFCTL_STATE_DIR")
    monkeypatch.setenv("XDG_STATE_HOME", str(ws.tmp / "xdg"))
    for handle in ("41-own", "42-shared", "43-shared"):
        ws.add(handle, merged=True)
    own = resolve_agent_dir(ws.main, "41-own", create=True)
    shared = ws.tmp / "xdg" / "wfctl"
    remotes = {}
    for folder in (shared, own):
        remote = ws.tmp / f"state-{len(remotes)}.git"
        git(ws.tmp, "init", "-q", "--bare", "-b", "main", str(remote))
        git(ws.tmp, "init", "-q", "-b", "main", str(folder))
        for key, val in (("user.email", "test@test.com"), ("user.name", "Test")):
            git(folder, "config", key, val)
        if folder == shared:
            (folder / ".gitignore").write_text(f"/{own.relative_to(shared)}/\n")
        (folder / "seed").write_text("x\n")
        git(folder, "add", "-A")
        git(folder, "commit", "-q", "-m", "init")
        git(folder, "remote", "add", "origin", str(remote))
        git(folder, "push", "-q", "-u", "origin", "main")
        (folder / "late").write_text("left by a busy push\n")
        remotes[folder] = remote

    code, out = ws.run("--remove", "41-own", "42-shared", "43-shared")

    assert code == 0, out
    for remote in remotes.values():
        assert "late" in git(remote, "ls-tree", "-r", "--name-only", "main")
    assert out.count("in the state dir and pushed") == 2, out


def test_a_timed_out_removal_says_to_push_the_state_once_it_ends(
    ws: Workspace, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Its hook can skip the state push after the cleanup has gone."""
    from wfctl.session import _cleanup

    monkeypatch.setattr(_cleanup, "REMOVE_TIMEOUT", 1)
    ws.add("62-slow", merged=True)
    marker = ws.tmp / "slow-finished"
    ws.on_remove("62-slow", do="sleep", seconds=3, marker=str(marker))

    code, out = ws.run("--remove", "62-slow")

    assert code == 1, out
    assert "wfctl store state" in out
    import time
    for _ in range(100):
        if marker.exists():
            break
        time.sleep(0.1)


def test_the_in_tree_refusal_says_how_to_remove_the_worktree(
    ws: Workspace, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Running the cleanup again refuses again, so the line can't suggest it."""
    monkeypatch.delenv("WFCTL_SPEC_DIR")
    path = ws.add("41-done", merged=True, spec=False)
    (path / "specs" / "41-done").mkdir(parents=True)

    code, out = ws.run("--remove", "41-done")

    assert code == 1, out
    assert ws.measured == []
    assert "wfctl store specs --overwrite" in out
    assert "wfctl measure" not in out  # the hook measures by itself
    assert "workmux remove -k 41-done" in out
    assert "run the cleanup again" not in out


def test_a_squash_merged_branch_is_kept(ws: Workspace) -> None:
    """Git can't see that its work is on the trunk, so keeping is the safe answer."""
    ws.add("41-squashed")
    git(ws.main, "merge", "-q", "--squash", "41-squashed")
    git(ws.main, "commit", "-q", "-m", "squashed")
    git(ws.main, "push", "-q", "origin", "main")

    code, out = ws.run()

    assert "keep    41-squashed  not merged into main" in out


# --- Changes during a removal ------------------------------------------------


@pytest.mark.parametrize("change", ["branch", "path", "commit"])
def test_a_worktree_that_changes_identity_while_it_is_saved_is_kept(
    ws: Workspace, monkeypatch: pytest.MonkeyPatch, change: str,
) -> None:
    """The recheck once compared only the verdict and the commit, so a worktree
    that switched to another branch at the same commit was removed unmeasured."""
    path = ws.add("41-done", merged=True)
    from wfctl import _spec_store

    store = _spec_store.store

    def changes_meanwhile(*args: object, **kwargs: object) -> object:
        # After the store, so the recheck is what sees the change. A worktree
        # moved any earlier is kept by the store step, which can't read it.
        result = store(*args, **kwargs)
        if change == "branch":
            git(path, "switch", "-q", "-c", "41-other")
            ws.set("41-done", branch="41-other")
        elif change == "path":
            moved = ws.tmp / "wt" / "moved"
            git(ws.main, "worktree", "move", str(path), str(moved))
            ws.set("41-done", path=str(moved))
        else:
            ws.commit(path, "late")
            ws.merge("41-done")
        return result

    monkeypatch.setattr("wfctl._spec_store.store", changes_meanwhile)

    code, out = ws.run("--remove", "41-done")

    assert code == 1, out
    assert _removes(ws) == []
    assert f"✗ 41-done: kept — its {change} changed while it was saved" in out


def test_a_branch_checked_out_just_before_its_deletion_is_put_back(
    ws: Workspace, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """`git update-ref -d` deletes a checked-out branch, and a checkout can land
    after the last listing, leaving that worktree on a branch that is gone."""
    from wfctl.session import _cleanup

    ws.add("41-done", merged=True)
    tip = git(ws.main, "rev-parse", "41-done")
    other = ws.tmp / "wt" / "other"
    real = _cleanup._git

    def checks_out_first(repo_root: Path, *args: str) -> subprocess.CompletedProcess[str]:
        if args[:2] == ("update-ref", "-d"):
            git(ws.main, "worktree", "add", "-q", str(other), "41-done")
        return real(repo_root, *args)

    monkeypatch.setattr(_cleanup, "_git", checks_out_first)

    code, out = ws.run("--remove", "41-done")

    assert code == 1, out
    assert git(other, "rev-parse", "HEAD") == tip
    assert git(ws.main, "rev-parse", "41-done") == tip
    assert "kept branch 41-done — another worktree has it checked out" in out
