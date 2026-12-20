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
import os
import subprocess
import tempfile
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import IO, Literal

# `workmux list --json` reads every worktree's panes, which is quick, but a
# workmux that hangs must not hang the cleanup with it.
LIST_TIMEOUT = 30

# The hook `workmux remove` runs measures, pushes the spec store and pushes the
# state store, each with a network timeout of its own, so the limit is long.
# Read at call time, so a test can shorten it.
REMOVE_TIMEOUT = 600

# Set on the `workmux remove` the cleanup starts, to the branch it has already
# measured, so the removal hook doesn't measure it a second time.
MEASURED_ENV = "WFCTL_MEASURED"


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
    except OSError as exc:
        raise ListingError(str(exc), ran=False) from None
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


def _worktree_fields(repo_root: Path) -> list[str] | None:
    """`git worktree list` as its fields, or None when git fails. NUL ends each
    one, so a path holding a newline stays whole."""
    done = _git(repo_root, "worktree", "list", "--porcelain", "-z")
    if done.returncode != 0:
        return None
    return done.stdout.split("\0")


def _worktree_paths(repo_root: Path) -> list[Path] | None:
    """Every worktree git lists, main checkout first, or None when git fails."""
    fields = _worktree_fields(repo_root)
    return None if fields is None else _paths_in(fields)


def _paths_in(fields: Sequence[str]) -> list[Path]:
    return [Path(field.removeprefix("worktree ")).resolve()
            for field in fields if field.startswith("worktree ")]


def _checked_out(fields: Sequence[str], branch: str) -> bool:
    return f"branch refs/heads/{branch}" in fields


def _main_checkout(repo_root: Path) -> Path | None:
    """The first worktree git lists, which is the main checkout."""
    paths = _worktree_paths(repo_root)
    return paths[0] if paths else None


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
    walked = _git(repo_root, "rev-list", "--first-parent", upstream)
    if walked.returncode != 0:
        return False, f"couldn't read {trunk}'s first-parent line"
    line = set(walked.stdout.split())
    if base in line:
        own = " (no commits of its own yet)" if base == tip else ""
        return False, f"not merged into {trunk}{own}"
    counted = _git(repo_root, "rev-list", "--count", f"{base}..{tip}")
    if counted.returncode != 0 or not counted.stdout.strip().isdigit():
        return False, "couldn't count the commits after the merge"
    after = int(counted.stdout.strip())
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


@dataclass(frozen=True)
class RemoveRun:
    """How one `workmux remove -k` ended.

    `code` is None when it was still running at the time limit. `output` is
    every non-blank line it printed, and `log` names the file a still-running one
    goes on writing to.
    """

    code: int | None
    output: tuple[str, ...] = ()
    log: str | None = None


def run_workmux_remove(repo_root: Path, handle: str, measured: str) -> RemoveRun:
    """Run `workmux remove -k <handle>` with stdin closed, and wait for it up to
    `REMOVE_TIMEOUT` seconds.

    `-k` keeps the branch, because the plain form compares the branch with the
    local trunk, which is usually behind `origin`, and then prompts. With no
    terminal it aborts and still exits 0. The cleanup deletes the branch
    itself once the worktree is gone.

    `measured` names the branch the cleanup has just measured and backed up.
    The removal hook skips measuring it again, since a newer measurement whose
    push failed wouldn't stop the removal
    (`removal-hook-measures-branch.md`).

    Its output goes to a file, not a pipe, and it runs in a session of its own.
    A removal still running at the time limit is left running, since the hook
    it runs may be partway through a push, and a full pipe or a closed terminal
    would otherwise stop it (plan.md PR-004).
    """
    log = tempfile.NamedTemporaryFile(
        "w+", prefix="wfctl-cleanup-", suffix=".log", delete=False, encoding="utf-8",
    )
    try:
        process = _spawn(["workmux", "remove", "-k", handle], cwd=repo_root, stdout=log,
                         env={**os.environ, MEASURED_ENV: measured})
    except OSError as exc:
        log.close()
        os.unlink(log.name)
        return RemoveRun(127, (f"couldn't run workmux ({exc})",))
    try:
        code = process.wait(REMOVE_TIMEOUT)
    except subprocess.TimeoutExpired:
        log.close()
        return RemoveRun(None, (), log.name)
    log.seek(0)
    said = [line.rstrip() for line in log.read().splitlines() if line.strip()]
    log.close()
    os.unlink(log.name)
    return RemoveRun(code, tuple(said))


def _spawn(argv: Sequence[str], *, cwd: Path, stdout: IO[str],
           env: dict[str, str]) -> subprocess.Popen[str]:
    return subprocess.Popen(
        list(argv), cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=stdout,
        stderr=subprocess.STDOUT, text=True, start_new_session=True,
    )


@dataclass(frozen=True)
class StepResult:
    """One injected step's answer: whether it worked, and the lines to print."""

    ok: bool
    lines: tuple[str, ...] = ()


@dataclass
class RemovalOutcome:
    """What the cleanup did with one handle the user confirmed.

    `removed` is true once git no longer lists the worktree, and
    `branch_deleted` once its branch is gone too. `failed_command` names the
    first step that failed: `wfctl measure`, `wfctl store specs`,
    `workmux remove`, or `git update-ref`. `kept_reason` is set when the
    recheck no longer marks the worktree "remove", or the handle is unknown.
    """

    handle: str
    branch: str | None = None
    attempted: bool = False  # workmux was asked, so the hook may have run
    removed: bool = False
    branch_deleted: bool = False
    branch_moved: bool = False
    failed_command: str | None = None
    kept_reason: str | None = None

    @property
    def done(self) -> bool:
        return self.removed and self.branch_deleted


@dataclass
class CleanupReport:
    outcomes: list[RemovalOutcome]
    state: StepResult | None = None

    @property
    def exit_code(self) -> int:
        """0 when every handle was removed with its branch and the state push
        didn't fail, and 1 otherwise."""
        if not self.outcomes or not all(o.done for o in self.outcomes):
            return 1
        return 1 if self.state is not None and not self.state.ok else 0


def _in_tree(handle: str, branch: str) -> str:
    """Why a spec folder inside the worktree keeps it, and the way past that.
    Running the cleanup again would refuse again."""
    return (f"spec folder is inside the worktree. To remove it by hand, run `wfctl measure"
            f" {branch}` and `wfctl store specs --overwrite` in that worktree, then"
            f" `workmux remove -k {handle}` from the main checkout, which keeps the branch")


def _listed(repo_root: Path, path: Path, branch: str) -> bool:
    """Whether git still lists a worktree at `path` or one holding `branch`, and
    true when git fails, so an unconfirmed removal never loses the branch.
    `git update-ref -d` deletes a checked-out branch, so the path alone isn't
    enough. Both are read from one listing, since a checkout between two
    listings would show in neither."""
    fields = _worktree_fields(repo_root)
    if fields is None:
        return True
    return path.resolve() in _paths_in(fields) or _checked_out(fields, branch)


def _delete_branch(repo_root: Path, branch: str, tip: str) -> tuple[str, str]:
    """Delete `branch` only while it still points at `tip`, the commit the merge
    check passed, and say how it went: `deleted`, `moved`, `in_use`, or
    `failed`.

    `git update-ref -d` with the old value refuses when the ref moved, so a
    commit made after the check survives. Unlike `git branch -d` it leaves the
    branch's config section, which is removed next, so a later branch of the
    same name doesn't inherit its upstream (plan-review PR-032).

    It also deletes a branch another worktree has checked out, and git offers no
    delete that checks both that and the old commit. So the worktrees are listed
    again afterwards, and the ref is put back when one of them holds it. A
    checkout that starts after the delete fails, since the branch is gone.
    """
    ref = f"refs/heads/{branch}"
    done = _git(repo_root, "update-ref", "-d", ref, tip)
    if done.returncode == 0:
        fields = _worktree_fields(repo_root)
        if fields is None or _checked_out(fields, branch):
            # The empty old value creates the ref only if nothing else has.
            back = _git(repo_root, "update-ref", ref, tip, "")
            if back.returncode != 0:
                return "failed", f"deleted it, so run `git branch {branch} {tip[:7]}` to restore it"
            return "in_use", "another worktree has it checked out" if fields else (
                "couldn't list the worktrees to see whether one has it checked out")
        _git(repo_root, "config", "--remove-section", f"branch.{branch}")
        return "deleted", tip[:7]
    now = _git(repo_root, "rev-parse", "--verify", "-q", ref).stdout.strip()
    if not now:
        _git(repo_root, "config", "--remove-section", f"branch.{branch}")
        return "deleted", tip[:7]
    if now != tip:
        return "moved", f"{tip[:7]} → {now[:7]}"
    said = (done.stderr or done.stdout).strip().splitlines()
    return "failed", said[-1] if said else f"exited {done.returncode}"


def remove(
    repo_root: Path,
    handles: Sequence[str],
    *,
    verdicts: Callable[[], Sequence[WorktreeVerdict]],
    spec_home_of: Callable[[Path, str], Path],
    spec_dir_of: Callable[[Path, str], Path | None],
    measure: Callable[[Path, str], StepResult],
    store_specs: Callable[[Path, str, Path], StepResult],
    workmux_remove: Callable[[str, str], RemoveRun],
    store_state: Callable[[Sequence[str]], StepResult],
    state_command: Callable[[str], str],
    say: Callable[[str], None],
) -> CleanupReport:
    """Save and remove each handle in the order given, and push the state once.

    Each step that belongs to another context is passed in, so this module
    imports none of them (`contexts-are-packages`). For each handle:

    1. Judge it again with `verdicts`, since the worktree's own agent can start
       work between the list and the removal (FR-015).
    2. Keep it when its spec folder is inside it, since measuring there writes
       a file the hook finds differing from the main checkout's copy.
    3. Measure the branch, then store its spec folder. A failure keeps the
       worktree and names the command (FR-006).
    4. Judge it once more, since saving takes long enough for work to start,
       and keep it when its branch, path, or commit is no longer the one saved.
    5. Run `workmux remove -k`, then check git no longer lists the worktree,
       since workmux exits 0 when it aborts.
    6. Delete the branch at the commit the merge check passed.

    Each state repository a removal's hook may have used is pushed once at the
    end, since the hook skips a push when another process holds it. A removal
    still running then is handed to the user, with the command to run.
    """
    outcomes: list[RemovalOutcome] = []
    for handle in dict.fromkeys(handles):
        outcome = RemovalOutcome(handle)
        outcomes.append(outcome)
        _remove_one(repo_root, outcome, verdicts, spec_home_of, spec_dir_of, measure,
                    store_specs, workmux_remove, state_command, say)
    report = CleanupReport(outcomes)
    used = [o.branch for o in outcomes if o.attempted and o.branch]
    if used:
        report.state = store_state(used)
        for line in report.state.lines:
            say(line)
    removed = sum(o.removed for o in outcomes)
    kept = sum(o.removed and not o.branch_deleted for o in outcomes)
    also = f", and kept {kept} {'branch' if kept == 1 else 'branches'}" if kept else ""
    say(f"Removed {removed} of {len(outcomes)}"
        f" {'worktree' if len(outcomes) == 1 else 'worktrees'}{also}.")
    return report


def _remove_one(
    repo_root: Path,
    outcome: RemovalOutcome,
    verdicts: Callable[[], Sequence[WorktreeVerdict]],
    spec_home_of: Callable[[Path, str], Path],
    spec_dir_of: Callable[[Path, str], Path | None],
    measure: Callable[[Path, str], StepResult],
    store_specs: Callable[[Path, str, Path], StepResult],
    workmux_remove: Callable[[str, str], RemoveRun],
    state_command: Callable[[str], str],
    say: Callable[[str], None],
) -> None:
    handle = outcome.handle
    verdict = next((v for v in verdicts() if v.handle == handle), None)
    if verdict is None:
        outcome.kept_reason = "no such worktree"
        say(f"✗ {handle}: no such worktree")
        return
    outcome.branch = verdict.branch
    if verdict.action != "remove" or verdict.branch is None or verdict.tip is None:
        _keep(outcome, verdict.reason, say)
        return
    branch, path, tip = verdict.branch, verdict.path, verdict.tip

    try:
        home = spec_home_of(path, branch)
    except (OSError, ValueError) as exc:
        _keep(outcome, f"couldn't find the spec folder ({exc})", say)
        return
    if _inside(home, path):
        _keep(outcome, _in_tree(handle, branch), say)
        return

    measured = measure(path, branch)
    if not measured.ok:
        outcome.failed_command = "wfctl measure"
        say(f"✗ {handle}: kept — `wfctl measure {branch}` failed"
            + (f" ({measured.lines[0]})" if measured.lines else ""))
        return
    say(f"✓ {handle}: measured with `wfctl measure {branch}`")

    # The measurement was just written to a spec folder, so not finding one now
    # is a failure and never "nothing to store".
    try:
        spec_dir = spec_dir_of(path, branch)
        why = "none found after measuring"
    except (OSError, ValueError) as exc:
        spec_dir, why = None, str(exc)
    if spec_dir is None:
        _keep(outcome, f"couldn't find the spec folder ({why})", say)
        return
    stored = store_specs(spec_dir, branch, path)
    if not stored.ok:
        outcome.failed_command = "wfctl store specs"
        say(f"✗ {handle}: kept — `wfctl store specs` didn't store the spec folder")
        for line in stored.lines:
            say(f"    {line}")
        return
    say(f"✓ {handle}: stored the spec folder")
    for line in stored.lines:
        say(f"    {line}")

    again = next((v for v in verdicts() if v.handle == handle), None)
    if again is None or again.action != "remove":
        _keep(outcome, again.reason if again else "no such worktree", say)
        return
    changed = [name for name, was, now in (
        ("branch", branch, again.branch), ("path", path, again.path), ("commit", tip, again.tip),
    ) if was != now]
    if changed:
        _keep(outcome, f"its {' and '.join(changed)} changed while it was saved", say)
        return

    command = f"`workmux remove -k {handle}`"
    outcome.attempted = True
    ran = workmux_remove(handle, branch)
    if ran.code is None:
        outcome.failed_command = "workmux remove"
        say(f"✗ {handle}: not removed — {command} still running after {REMOVE_TIMEOUT} s,"
            " check `workmux list`")
        say(f"    branch {branch} stays, since the cleanup deletes it only after the worktree"
            f" is gone; its output goes to {ran.log}")
        say(f"    its hook may still be writing state, so once it ends run"
            f" `{state_command(branch)}`")
        return
    if ran.code != 0:
        outcome.failed_command = "workmux remove"
        say(f"✗ {handle}: not removed — {command} exited {ran.code}")
        for line in ran.output[-20:]:
            say(f"    {line}")
        return
    if _listed(repo_root, path, branch):
        outcome.failed_command = "workmux remove"
        say(f"✗ {handle}: not removed — {command} exited 0 but the worktree is still listed")
        for line in ran.output[-20:]:
            say(f"    {line}")
        return
    outcome.removed = True
    say(f"✓ {handle}: removed with {command}")
    for line in _hook_notices(ran.output):
        say(f"    {line}")

    how, detail = _delete_branch(repo_root, branch, tip)
    if how == "deleted":
        outcome.branch_deleted = True
        say(f"✓ {handle}: deleted branch {branch} at {detail}")
    elif how == "moved":
        outcome.branch_moved = True
        say(f"⚠ {handle}: kept branch {branch} — it moved since the check ({detail})")
    elif how == "in_use":
        say(f"⚠ {handle}: kept branch {branch} — {detail}")
    else:
        outcome.failed_command = "git update-ref"
        say(f"✗ {handle}: kept branch {branch} — `git update-ref` failed ({detail})")


def _hook_notices(output: Sequence[str]) -> list[str]:
    """The hook's `⚠`, `✗` and `ℹ` lines, each with the indented lines after it.

    The hook lets a removal go ahead past a state push it couldn't make or a
    measurement that failed, and it says so only in its own output. Its `✓`
    lines repeat what the cleanup has already printed, so they're left out.
    """
    shown: list[str] = []
    keeping = False
    for line in output:
        if line[:1] in ("⚠", "✗", "ℹ"):
            keeping = True
        elif not line[:1].isspace():
            keeping = False
        if keeping:
            shown.append(line)
    return shown


def _keep(outcome: RemovalOutcome, reason: str, say: Callable[[str], None]) -> None:
    """Record why the worktree stays, and print that same reason."""
    outcome.kept_reason = reason
    say(f"✗ {outcome.handle}: kept — {reason}")


def _inside(path: Path, folder: Path) -> bool:
    try:
        return path.resolve().is_relative_to(folder.resolve())
    except OSError:
        return True
