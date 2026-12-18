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
