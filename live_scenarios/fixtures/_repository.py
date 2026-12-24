"""A starting repository, with its own remote, tracker, state, and environment."""
from __future__ import annotations

import os
import subprocess
from collections.abc import Mapping
from pathlib import Path


class CommandFailed(Exception):
    """A command that builds a repository failed."""


class Repository:
    """One attempt's folder: the repository and everything around it."""

    def __init__(self, root: Path, wfctl: Path) -> None:
        self.root = root
        self.tested_wfctl = wfctl
        self.repo = root / "repo"
        self.origin = root / "origin.git"
        self.issues = root / "tracker"
        self.state = root / "state"
        self.scratch = root / "scratch"
        self.programs = root / "bin"
        self.calls = root / "calls.jsonl"

    def environment(self, session: str, caller: Mapping[str, str] | None = None) -> dict[str, str]:
        """The variables a session gets, and so does every command run here."""
        return dict(os.environ if caller is None else caller)

    def begin(self, files: Mapping[str, str], branch: str) -> None:
        """Make the repository with `files` on `main`, and check out `branch`."""
        for folder in (self.repo, self.issues, self.state, self.scratch, self.programs):
            folder.mkdir(parents=True)

    def add_issue(self, number: int, title: str, body: str) -> None:
        """Put an open issue in this attempt's tracker."""

    def run(self, *command: str, session: str = "build") -> subprocess.CompletedProcess[str]:
        """Run `command` in the repository as a session would."""
        return subprocess.run(
            command, cwd=self.repo, env=self.environment(session), text=True, capture_output=True,
        )
