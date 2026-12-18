"""Tests for `wfctl cleanup`, which lists the worktrees that can go and removes
the ones the user confirms after saving their measurement and spec folder.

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
from collections.abc import Callable
from pathlib import Path

import pytest
from typer.testing import CliRunner

from tests.test_spec_store import _remote_and_clones
from wfctl.cli import app

runner = CliRunner()

# Serves `list --json` from `FAKE_WM_LIST` and logs each call's arguments as one
# JSON line in `FAKE_WM_LOG`. `remove -k <handle>` does what `FAKE_WM_PLAN`
# names for that handle: `remove` removes the worktree with git, as workmux
# does, `fail` exits 1, `stay` exits 0 and leaves the worktree, which is what
# workmux does when it aborts, `move` moves the branch before removing, and
# `sleep` waits before removing and then writes a marker file.
_FAKE = """#!{python}
import json, os, subprocess, sys, time
args = sys.argv[1:]
with open(os.environ["FAKE_WM_LOG"], "a") as log:
    log.write(json.dumps(args) + "\\n")
if args == ["list", "--json"]:
    sys.stdout.write(open(os.environ["FAKE_WM_LIST"]).read())
    sys.exit(0)
if len(args) == 3 and args[:2] == ["remove", "-k"]:
    plan = json.load(open(os.environ["FAKE_WM_PLAN"]))
    step = plan.get(args[2], {{}})
    do = step.get("do", "remove")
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
        cleanup has no use for, so it writes the file `wfctl measure` writes."""
        def collect(repo_root: Path, branch: str, *args: object, **kwargs: object) -> object:
            self.measured.append(branch)
            folder = self.spec_dir(branch)
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "measurement.json").write_text(json.dumps({"branch": branch}) + "\n")
            return types.SimpleNamespace(folder=folder, warnings=[], summary={})

        self.monkeypatch.setattr("wfctl.evidence.collect", collect)

    def current(self, current: bool, line: str = "", remedy: str = "") -> None:
        """Stand in for the installed-wfctl check, which `test_currency.py` tests."""
        answer = types.SimpleNamespace(current=current, line=line, remedy=remedy)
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
