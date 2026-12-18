"""Which worktrees a cleanup can remove, and the removal that saves each one first.

Git decides whether a branch's work is on the trunk, and workmux reports
whether a worktree is still in use (`merged-worktree-read-from-git.md`). This
module combines the two into one verdict per worktree. It imports nothing
outside this package and `wfctl.core`, so the steps that belong to other
contexts, such as measuring a branch or storing its spec folder, are passed in
by the wiring (`contexts-are-packages`).

Every command this module starts goes through `_run` or `_spawn`, so a test
can read every argument list it passed. It never runs `git worktree remove`,
and never passes `--force` (FR-007).
"""
from __future__ import annotations

import json
import subprocess
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

# `workmux list --json` reads every worktree's panes, which is quick, but a
# workmux that hangs must not hang the cleanup with it.
LIST_TIMEOUT = 30

REMOVE_TIMEOUT = 600


class ListingError(Exception):
    """Workmux couldn't be run, or printed something that isn't its listing.

    `ran` is false when workmux never started, which the message says apart
    from a listing it couldn't read.
    """

    def __init__(self, message: str, *, ran: bool = True) -> None:
        super().__init__(message)
        self.ran = ran


@dataclass(frozen=True)
class Entry:
    """One worktree as `workmux list --json` reports it."""

    handle: str
    branch: str | None
    path: Path
    is_main: bool
    dirty: bool
    working: bool


@dataclass(frozen=True)
class WorktreeVerdict:
    """Whether one worktree can go, and the one reason for it.

    `tip` is the commit the merge check read for the branch. The removal
    deletes the branch only while it still points there, so a commit made
    after the check survives the cleanup (FR-007).
    """

    handle: str
    branch: str | None
    path: Path
    action: Literal["remove", "keep"]
    reason: str
    tip: str | None = None


def _run(argv: Sequence[str], *, cwd: Path | None = None,
         timeout: float | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        list(argv), cwd=cwd, capture_output=True, text=True, timeout=timeout,
        stdin=subprocess.DEVNULL,
    )


def _git(repo_root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return _run(["git", "-C", str(repo_root), *args])


def fetch_trunk(repo_root: Path, trunk: str) -> str | None:
    """Fetch `trunk` into `origin/<trunk>`, and return git's error, if any.

    The refspec is spelled out because a single-branch clone's default one
    doesn't cover the trunk, and a plain `git fetch origin main` then writes
    only `FETCH_HEAD`.
    """
    done = _git(repo_root, "fetch", "--quiet", "origin",
                f"+refs/heads/{trunk}:refs/remotes/origin/{trunk}")
    if done.returncode == 0:
        return None
    said = [line for line in done.stdout.splitlines() + done.stderr.splitlines() if line.strip()]
    return said[-1] if said else f"git fetch exited {done.returncode}"


def read_listing(repo_root: Path) -> list[Entry]:
    """Every worktree workmux lists, or a `ListingError` saying why not.

    A listing that lacks a field is an error rather than a default, since a
    missing `has_uncommitted_changes` read as false would mark a worktree idle.
    """
    try:
        done = _run(["workmux", "list", "--json"], cwd=repo_root, timeout=LIST_TIMEOUT)
    except FileNotFoundError:
        raise ListingError("workmux isn't on PATH", ran=False) from None
    except subprocess.TimeoutExpired:
        raise ListingError(f"no answer after {LIST_TIMEOUT} s", ran=False) from None
    if done.returncode != 0:
        said = (done.stderr or done.stdout).strip().splitlines()
        raise ListingError(said[-1] if said else f"exited {done.returncode}")
    return parse_listing(done.stdout)


def parse_listing(text: str) -> list[Entry]:
    try:
        rows = json.loads(text)
    except ValueError as exc:
        raise ListingError(f"not JSON ({exc})") from None
    if not isinstance(rows, list):
        raise ListingError("not a list of worktrees")
    entries = []
    for row in rows:
        if not isinstance(row, dict):
            raise ListingError("a worktree entry isn't an object")
        handle, path, branch = row.get("handle"), row.get("path"), row.get("branch")
        dirty, statuses = row.get("has_uncommitted_changes"), row.get("agent_statuses")
        if not isinstance(handle, str) or not handle or not isinstance(path, str) or not path:
            raise ListingError("a worktree entry has no handle or path")
        if branch is not None and not isinstance(branch, str):
            raise ListingError(f"{handle}'s branch isn't a name")
        if not isinstance(dirty, bool) or not isinstance(statuses, list):
            raise ListingError(f"{handle} has no has_uncommitted_changes or agent_statuses")
        entries.append(Entry(
            handle, branch or None, Path(path), row.get("is_main") is True, dirty,
            "working" in statuses,
        ))
    return entries


def _main_checkout(repo_root: Path) -> Path | None:
    """The first worktree git lists, which is the main checkout."""
    done = _git(repo_root, "worktree", "list", "--porcelain")
    for line in done.stdout.splitlines():
        if line.startswith("worktree "):
            return Path(line.removeprefix("worktree ")).resolve()
    return None


def _same(a: Path, b: Path | None) -> bool:
    return b is not None and a.resolve() == b.resolve()


def _merge_reason(repo_root: Path, trunk: str, tip: str) -> tuple[bool, str]:
    """Whether the branch at `tip` can go, and the reason, from the merge base.

    The merge base `B` of the tip and `origin/<trunk>` says where the branch
    meets the trunk (plan.md PR-001):

    1. No `B`, as for the orphan `specs-trunk`: nothing of it was merged.
    2. `B` on the trunk's first-parent line: the branch was cut from there, or
       took the trunk into itself, and never merged back. When `B` is the
       tip, the branch has no commits of its own yet.
    3. Otherwise the branch reached the trunk through a merge at `B`, and the
       commits from `B` to the tip came after that merge.
    """
    upstream = f"refs/remotes/origin/{trunk}"
    base = _git(repo_root, "merge-base", tip, upstream).stdout.strip()
    if not base:
        return False, f"not merged into {trunk}"
    line = set(_git(repo_root, "rev-list", "--first-parent", upstream).stdout.split())
    if base in line:
        own = " (no commits of its own yet)" if base == tip else ""
        return False, f"not merged into {trunk}{own}"
    after = int(_git(repo_root, "rev-list", "--count", f"{base}..{tip}").stdout.strip() or 0)
    if after:
        return False, f"{after} {'commit' if after == 1 else 'commits'} after the merge"
    return True, f"merged into {trunk} at {tip[:7]}"


def classify(
    repo_root: Path, trunk: str, listing: Sequence[Entry], *, here: Path | None = None,
) -> list[WorktreeVerdict]:
    """One verdict for each worktree but the main checkout, in listing order.

    `here` is the checkout the command runs in, which is kept, since removing
    it would delete the folder the command runs from. The first reason that
    applies is the one given, in the order `data-model.md` lists them, with
    that one ahead of the rest.
    """
    main = _main_checkout(repo_root)
    verdicts = []
    for entry in listing:
        if entry.is_main or _same(entry.path, main):
            continue
        tip = None
        if entry.branch:
            found = _git(repo_root, "rev-parse", "--verify", "-q", f"refs/heads/{entry.branch}")
            tip = found.stdout.strip() or None

        def keep(reason: str, entry: Entry = entry, tip: str | None = tip) -> WorktreeVerdict:
            return WorktreeVerdict(entry.handle, entry.branch, entry.path, "keep", reason, tip)

        if here is not None and _same(entry.path, here):
            verdicts.append(keep("the cleanup runs from this checkout"))
            continue
        if tip is None:
            verdicts.append(keep("no branch checked out"))
            continue
        merged, reason = _merge_reason(repo_root, trunk, tip)
        if not merged:
            verdicts.append(keep(reason))
        elif entry.dirty:
            verdicts.append(keep("uncommitted changes"))
        elif entry.working:
            verdicts.append(keep("an agent is working in it"))
        else:
            verdicts.append(WorktreeVerdict(
                entry.handle, entry.branch, entry.path, "remove", reason, tip))
    return verdicts


def verdict_line(verdict: WorktreeVerdict) -> str:
    return f"{verdict.action:<6}  {verdict.handle}  {verdict.reason}"


def summary_line(verdicts: Sequence[WorktreeVerdict]) -> str:
    """The last line of the list. It prints the removal command with the
    handles marked "remove", so the skill runs the command as printed."""
    remove = [v.handle for v in verdicts if v.action == "remove"]
    kept = len(verdicts) - len(remove)
    if not remove:
        return f"Nothing to remove — {kept} {'worktree' if kept == 1 else 'worktrees'} kept."
    return (f"{len(remove)} to remove, {kept} kept. "
            f"Run `wfctl cleanup --remove {' '.join(remove)}` to remove them.")
