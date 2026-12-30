"""One collection: read every source, merge into the records, write the files."""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
from dataclasses import dataclass
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path

from wfctl._spec_store import RECORDS_FILE, REPORT_FILE, SUMMARY_FILE
from wfctl.core import (
    delivery_issue_keys,
    extract_issue_key,
    feature_dir,
    is_own_spec_dir,
    open_private_folder,
    private_dir,
    record_checkout,
    resolve_agent_dir,
    state_root,
    trunk_branch,
    unattributed_state_dir,
    write_atomic,
)

from .._events import read_events
from .._folders import review_folders
from . import _claude, _enrollment, _files, _records, _sources
from ._render import render
from ._summary import summarize

# How long git may take to say whether a repository ignores the private folder.
_IGNORE_CHECK_TIMEOUT = 10

# How many times to read the sources when other collections of the branch keep
# finishing first. Each one means another command measured it meanwhile, so more
# than two or three would take a loop of them.
_ATTEMPTS = 5


@dataclass
class Collected:
    folder: Path
    summary: dict
    warnings: list[str]


def collect_if_enrolled(repo_root: Path, branch: str) -> str | None:
    """Collect when the issue carries the `measure` label now, and return the
    warning to print, if any.

    It runs inside other commands, so it never raises: a measurement that fails
    must not change what `review check`, `end`, or `pre-open` report.
    """
    try:
        history = _enrollment.label_history(repo_root, branch)
        if history.intervals is None:
            return f"measurement skipped: couldn't read #{history.issue}'s label history"
        if history.on:
            collect(repo_root, branch, history)
    except Exception as e:
        return f"measurement skipped: {e}"
    return None


def collect(repo_root: Path, branch: str, history: _enrollment.History | None = None,
            recover: tuple[str, str] | None = None) -> Collected:
    """Read what's available now and rewrite the branch's three files.

    `history` is the label history a caller has already read. `recover` adds
    the range a user chose, and raises ValueError before anything is written
    when the range isn't one.
    """
    # The name becomes a folder under the private one, so one git wouldn't
    # accept, such as `../x`, could write outside it. `--branch` would expand
    # `@{-1}` to another branch, so the name is checked as a full ref instead,
    # and the names `git branch` refuses that this check lets through are
    # refused by hand.
    if branch in ("HEAD", "@") or branch.startswith("-") or subprocess.run(
            ["git", "check-ref-format", f"refs/heads/{branch}"], capture_output=True).returncode:
        raise ValueError(f"'{branch}' isn't a branch name git accepts")
    recovered = _enrollment.recovery_record(*recover) if recover else None
    history = history or _enrollment.label_history(repo_root, branch)
    state, old = resolve_agent_dir(repo_root, branch), unattributed_state_dir()
    folder = measurement_folder(repo_root, branch)
    path = folder / RECORDS_FILE
    open_private_folder(folder, state, _IGNORE_CHECK_TIMEOUT)
    for _ in range(_ATTEMPTS):
        before = _content(path)
        read = _read_sources(repo_root, branch, history, state, old)
        # Reading the sources can take long, so it's done before the lock.
        # Another collection can have saved newer values meanwhile, and nothing
        # in a record says which one read its source last. So this reads
        # everything again, which is then later than what's stored.
        with _files.held(folder):
            if _content(path) == before:
                records, summary = _write(repo_root, branch, folder, read, history, recovered, state, old)
                break
        # The caller read this one before the other collection finished too.
        history = _enrollment.label_history(repo_root, branch)
    else:
        raise TimeoutError(f"other wfctl commands kept measuring {branch} at the same time")
    warnings = records.warnings()
    if history.intervals is None:
        warnings.append(f"couldn't read #{history.issue}'s label history; using the intervals already stored")
    return Collected(folder, summary, warnings)


@dataclass
class _Read:
    """What one pass over the sources found."""

    found: list[dict]
    skipped: dict[str, int]
    trunk: str | None


def _content(path: Path) -> bytes | None:
    try:
        return path.read_bytes()
    except FileNotFoundError:
        return None


def _read_sources(repo_root: Path, branch: str, history: _enrollment.History,
                  state: Path, old: Path | None) -> _Read:
    cutoff = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    worktrees = _worktrees(repo_root)
    own = next((where for where, on in worktrees if on == branch), None)
    logged, skipped = _claude.read_logs(_claude.log_folders(_projects(), worktrees, branch), branch)
    trunk = trunk_branch(repo_root)
    folders = review_folders(repo_root, branch, state)
    found = [
        *logged,
        *_sources.event_records(
            _sources.branch_events(read_events(state), read_events(old) if old else [], branch)),
        *_sources.run_records(folders),
        *_sources.finding_records(folders, feature_dir(branch, repo_root)),
        *_sources.section_records(_scan_text(branch, repo_root)),
        *_sources.commit_records(repo_root, branch, trunk),
        *_sources.pr_records(repo_root, branch, cutoff),
        _sources.extraction_record(repo_root, own, branch=branch, cutoff=cutoff,
                                   extractor=f"wfctl {version('wfctl')}", trunk_ref=trunk),
    ]
    return _Read([*found, *history.records()], skipped, trunk)


def _write(repo_root: Path, branch: str, folder: Path, read: _Read, history: _enrollment.History,
           recovered: dict | None, state: Path, old: Path | None) -> tuple[_records.Records, dict]:
    """Merge `read` into the stored records and write the three files. The
    caller holds the folder's lock."""
    path = folder / RECORDS_FILE
    # An older wfctl kept the records in the spec folder, and they can cover
    # sessions whose logs are gone.
    stored = _records.read_records(
        path if path.exists() else spec_measurement_folder(repo_root, branch) / RECORDS_FILE)
    found = list(read.found)
    # A run by hand on a branch that was never labelled reads all of it. A
    # recovering run reads only its range, and the next plain run reads the rest.
    enrolled = [*(r for (kind, _), r in stored.by_id.items() if kind == "enrollment"), *history.records()]
    if recovered:
        found.append(recovered)
    elif not any(r["source"] == "label" for r in enrolled):
        found.append({"kind": "enrollment", "id": "recovery/None", "ts": None, "source": "recovery",
                      "start": None, "end": None})
    # The PR is stamped with the run that first saw it, so a later run doesn't
    # move it past the end of the interval it opened in.
    found = [{**r, "ts": stored.by_id[(r["kind"], r["id"])]["ts"]}
             if r["id"].startswith("pr/") and (r["kind"], r["id"]) in stored.by_id else r for r in found]
    records = _records.merge(stored, found, read.skipped)
    # The open interval is for a branch that has never been labelled, as the
    # contract says, so a label added after a run by hand ends it.
    if any(r["source"] == "label" for r in enrolled):
        records.by_id.pop(("enrollment", "recovery/None"), None)
    # Passes are derived from records that are kept, so they are rebuilt
    # rather than kept, and a pass an older rule inferred is not published.
    for key in [k for k in records.by_id if k[0] == "review-pass"]:
        del records.by_id[key]
    sections = [r for (kind, _), r in records.by_id.items() if kind == "scan-section"]
    # Built from the merged records, so a pass whose log is gone still shows.
    records = _records.merge(records, _sources.pass_records(
        list(records.by_id.values()), sections,
        config_at=lambda ts: _sources.trunk_config_at(repo_root, read.trunk, ts)))

    record_checkout(repo_root, folder, has_reports=path.exists())
    _records.write_records(path, records)
    summary = summarize(
        records, records_sha=hashlib.sha256(path.read_bytes()).hexdigest(),
        mixed=_sources.may_be_anothers(records.by_id.values(), state, old, branch),
        shared=not _owns_spec_dir(repo_root, branch))
    write_atomic(folder / REPORT_FILE, render(summary))
    # Last, since `read_whole` takes it as the sign that the others are done.
    write_atomic(folder / SUMMARY_FILE, json.dumps(summary, indent=1, sort_keys=True) + "\n")
    return records, summary


def _scan_text(branch: str, repo_root: Path) -> str:
    scan = feature_dir(branch, repo_root) / "scans" / "plan-review.md"
    try:
        # Opening a pipe waits for a writer and raises nothing.
        return scan.read_text(encoding="utf-8", errors="replace") if scan.is_file() else ""
    except OSError:
        # The sections already stored are kept, so their passes survive.
        return ""


def _projects() -> Path:
    """Where Claude Code keeps its transcripts, which `CLAUDE_CONFIG_DIR` moves."""
    config = os.environ.get("CLAUDE_CONFIG_DIR")
    return (Path(config) if config else Path.home() / ".claude") / "projects"


def measurement_folder(repo_root: Path, branch: str) -> Path:
    """Where the branch's measurement is written (`measurements-stay-private`)."""
    return private_dir(repo_root, branch) / "measurement"


def measured_folder(repo_root: Path, branch: str) -> Path:
    """Where to read the branch's measurement: the private folder, or the spec
    folder while only an older wfctl has measured the branch."""
    private = measurement_folder(repo_root, branch)
    return private if (private / SUMMARY_FILE).is_file() else spec_measurement_folder(repo_root, branch)


def spec_measurement_folder(repo_root: Path, branch: str) -> Path:
    """Where an older wfctl wrote the branch's measurement: its spec folder, or
    its own subfolder of an epic's."""
    found = feature_dir(branch, repo_root)
    return found if _owns_spec_dir(repo_root, branch) else found / "measurements" / branch


def _owns_spec_dir(repo_root: Path, branch: str) -> bool:
    """Whether the spec folder is the branch's alone. An epic's children share
    the epic's, so the summary counts only their own reviews from it.

    The epic reads that folder as its own, and its children's rounds are in
    it, so a folder whose delivery plan gives an issue to another branch is
    shared for the epic too. So is one whose plan names no issue it can read,
    since nothing then shows the folder is the branch's alone. Two branches
    on one issue, such as a second delivery, can find the same folder by its
    key, so a state folder beside the branch's whose branch resolves to this
    folder makes it shared.
    """
    folder = feature_dir(branch, repo_root)
    if not is_own_spec_dir(folder, branch, repo_root):
        return False
    # Local, like `is_own_spec_dir`'s, so loading this module doesn't load `tracker`.
    from wfctl import tracker

    pattern = tracker.load_key_pattern(repo_root)
    key = _issue(extract_issue_key(branch, pattern))
    if _same_issue_elsewhere(repo_root, branch, key, pattern, folder):
        return False
    claimed = delivery_issue_keys(folder, pattern)
    return claimed is None or (bool(claimed) and {_issue(k) for k in claimed} <= {key})


def _issue(key: str) -> str:
    """A key as a number when it is one, so `005` and `5` name one issue."""
    return str(int(key)) if key.isdigit() else key


def _same_issue_elsewhere(repo_root: Path, branch: str, key: str, pattern: str, folder: Path) -> bool:
    """Whether another branch with the same issue key has a state folder here
    and resolves to `folder`. Two branches on one issue can each have their
    own spec folder, and then neither writes to the other's. A state folder
    kept after its branch is gone counts too, since the rounds it wrote stay
    in the spec folder."""
    if key == "unknown":
        return False
    try:
        names = _state_branches(state_root(repo_root), branch)
    except FileNotFoundError:
        return False
    except OSError:
        # Nothing shows no other branch writes there, so the folder is shared.
        return True
    return any(name != branch and _issue(extract_issue_key(name, pattern)) == key
               and feature_dir(name, repo_root) == folder for name in names)


def _state_branches(root: Path, branch: str) -> list[str]:
    """The branch names the state folders under `root` stand for, slashes
    included.

    A branch named `a/b` keeps its state in `a/b/`, and creating it leaves an
    `a/` that holds only folders. That `a/` names no branch, so the walk goes
    into it instead of listing it. Any other folder is a branch's, and the walk
    stops there, since the folders inside it are that branch's own, such as
    `reviews/`, and their names read as the same issue's. git can't hold `a`
    and `a/b` at once, so a branch below another's folder is one created after
    `a` was deleted, and `a`'s folder stands in for it. The measured branch's
    own folder is never walked into, whatever it holds. `.issues` holds review
    tallies and no branch, and git refuses a branch name that starts with a dot.
    """
    found: list[str] = []
    pending = [d for d in root.iterdir() if d.is_dir() and not d.name.startswith(".")]
    while pending:
        folder = pending.pop()
        name = folder.relative_to(root).as_posix()
        entries = list(folder.iterdir())
        if name != branch and entries and all(e.is_dir() for e in entries):
            pending += entries
        else:
            found.append(name)
    return found


def _worktrees(repo_root: Path) -> list[tuple[Path, str | None]]:
    """Every worktree git lists and the branch it holds, the main checkout first."""
    listed = subprocess.run(["git", "-C", str(repo_root), "worktree", "list", "--porcelain"],
                            capture_output=True, text=True).stdout
    found: list[tuple[Path, str | None]] = []
    for line in listed.splitlines():
        if line.startswith("worktree "):
            found.append((Path(line.removeprefix("worktree ")), None))
        elif line.startswith("branch ") and found:
            found[-1] = (found[-1][0], line.removeprefix("branch refs/heads/"))
    return found
