"""Measure a branch before its worktree goes, and confirm the copy is usable
(`removal-preserves-measurement`)."""
from __future__ import annotations

import hashlib
from datetime import datetime, timezone
from pathlib import Path

from wfctl._spec_store import RECORDS_FILE, SUMMARY_FILE

from . import _collect, _records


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
    path = folder / RECORDS_FILE
    written = _records.read_summary(folder / SUMMARY_FILE).get("records", {}).get("sha256")
    if written != hashlib.sha256(path.read_bytes()).hexdigest():
        raise NotSaved(f"{SUMMARY_FILE} doesn't match {RECORDS_FILE}")
    runs = [key for kind, key in _records.read_records(path).by_id if kind == "extraction"]
    if max(runs, default="") < started:
        raise NotSaved(f"{RECORDS_FILE} is from an earlier run")
