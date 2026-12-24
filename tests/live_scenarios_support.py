"""What the live scenario tests share: saved attempts, and how to build one."""
from __future__ import annotations

import json
import shutil
import subprocess
from collections.abc import Iterable, Mapping
from pathlib import Path
from typing import Any

from live_scenarios._attempt import SavedAttempt

RECORD: dict[str, Any] = {
    "wfctl_commit": "1" * 40, "instructions": "sha256:" + "2" * 64, "scenario": 5,
    "variant": "main", "attempt": 1, "planned": 1, "start": "3" * 64, "prompts": ["4" * 64],
    "model": "claude-sonnet-5-6", "effort": "high", "permission_mode": "acceptEdits",
    "allow": ["Read"], "caps": [1.5],
    "objective": {"place": "not needed", "where": "", "sentence": "", "found": None},
    "claude_version": "2.1.259 (Claude Code)",
}
AT = "2026-12-24T07:00:00+00:00"


def git(git_dir: Path, *args: str, given: bytes | None = None) -> str:
    ran = subprocess.run(
        ["git", "--git-dir", str(git_dir), *args], input=given, capture_output=True, check=True,
    )
    return ran.stdout.decode().strip()


def repository_from(history: bytes, git_dir: Path) -> None:
    """Build a repository from the text form `git fast-import` reads. Git won't
    commit a folder that has its own `.git`, so an example can't hold one."""
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(git_dir)], check=True)
    git(git_dir, "config", "core.bare", "false")
    git(git_dir, "fast-import", "--quiet", given=history)


def work_folder(root: Path, history: bytes = b"") -> Path:
    """An attempt's work folder, as the runner leaves one."""
    for name in ("repo", "state", "tracker"):
        (root / name).mkdir(parents=True)
    repository_from(history, root / "repo/.git")
    return root


def saved(folder: Path, work: Path | None = None, **changes: Any) -> SavedAttempt:
    attempt = SavedAttempt.create(folder, {**RECORD, **changes})
    if work is not None:
        attempt.save_snapshot("start", work)
    return attempt


def say(attempt: SavedAttempt, events: Iterable[Mapping[str, Any]], session: int = 1) -> None:
    for event in events:
        attempt.add_event(session, AT, json.dumps(event))


def outcome(**changes: Any) -> dict[str, Any]:
    """What the runner saves last, for a session that ended normally."""
    return {"finished": True, "stopped": None, "invalid": None, "model": "claude-sonnet-5-6",
            "costs": [0.5], "refused": [], "changed_installed": [], "warnings": []} | changes


def tool(name: str, result: str = "done", id: str = "t1", *, is_error: bool = False,
         **given: Any) -> list[dict[str, Any]]:
    """The two events of one tool call, in Claude Code's own shape."""
    return [
        {"type": "assistant", "message": {"content": [
            {"type": "tool_use", "id": id, "name": name, "input": given}]}},
        {"type": "user", "message": {"content": [
            {"type": "tool_result", "tool_use_id": id, "content": result, "is_error": is_error}]}},
    ]


def example(folder: Path, to: Path) -> SavedAttempt:
    """A saved attempt from an example's plain text files.

    Each snapshot is a folder named like its archive. `spec` in it stands for the
    branch's spec folder and `handoff.md` for its handoff, since this repository
    ignores every folder called `specs`. The runner's own code packs the result,
    so a check never sees a second layout.
    """
    given = json.loads((folder / "attempt.json").read_text())
    branch = given.pop("branch")
    attempt = SavedAttempt.create(to / "attempt", {**RECORD, **given})
    for part in sorted(folder.iterdir()):
        if part.is_dir() and not part.name.endswith("-subagents"):
            history = part / "history.fast-import"
            work = work_folder(to / part.name, history.read_bytes() if history.exists() else b"")
            for name, place in {
                "spec": f"repo/specs/{branch}", "repo": "repo", "tracker": "tracker",
                "state": f"state/wfctl/repo/{branch}",
            }.items():
                if (part / name).exists():
                    shutil.copytree(part / name, work / place, dirs_exist_ok=True)
            attempt.save_snapshot(part.name, work)
        elif part.is_dir():
            shutil.copytree(part, attempt.folder / part.name)
        elif part.name != "attempt.json":
            shutil.copy(part, attempt.folder / part.name)
    return attempt
