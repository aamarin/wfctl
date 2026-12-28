"""Measure a branch before its worktree goes, and confirm the copy is usable
(`removal-preserves-measurement`)."""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

from wfctl._spec_store import RECORDS_FILE

from . import _collect, _files, _records


class NotSaved(Exception):
    """The branch's measurement isn't in the private folder. The message is the reason."""


def save_measurement(repo_root: Path, branch: str) -> Path:
    """Measure `branch`, and return the folder that holds the result, or raise
    `NotSaved`.

    A removal deletes the worktree on this answer, so the files are read back
    instead of trusting that the write worked. Every failure is `NotSaved`, a
    bug in measuring included, so a caller has one thing to handle.
    """
    started = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    try:
        folder = _collect.collect(repo_root, branch).folder
        _confirm(folder, started)
    except NotSaved:
        raise
    except (Exception, SystemExit) as exc:
        raise NotSaved(str(exc) or type(exc).__name__) from exc
    return folder


def _confirm(folder: Path, started: str) -> None:
    """Raise unless `folder` holds a summary made from the records beside it, by
    a collection that began at `started` or later. An earlier measurement is
    valid too, and it lacks whatever the branch did since."""
    with _files.held(folder):
        _files.read_whole(folder)
        stored = _records.read_records(folder / RECORDS_FILE)
    runs = [key for kind, key in stored.by_id if kind == "extraction"]
    if max(runs, default="") < started:
        raise NotSaved(f"{RECORDS_FILE} is from an earlier run")
