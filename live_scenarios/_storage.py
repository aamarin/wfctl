"""Where runs are kept on this machine.

This is the only module here that imports wfctl. Where evidence goes isn't what a
run tests, and a second copy of wfctl's checks on its private folder could
disagree with them.
"""
from __future__ import annotations

import fcntl
from collections.abc import Iterator, Mapping
from contextlib import contextmanager
from pathlib import Path
from typing import Any

from live_scenarios import _record
from live_scenarios._attempt import SavedRun
from wfctl.core import (
    PrivateFolderRefused, open_private_folder, private_root, project_name, project_state_dir, record_checkout,
)

CHECKOUT = Path(__file__).resolve().parent.parent
# How long Git gets to say whether a repository could commit the folder.
_GIT_LIMIT = 10.0


class NotKept(Exception):
    """This machine has no safe place for a run, or another program is using it."""


def results_root() -> Path:
    """The folder this project's runs go in. It's beside the projects' own
    folders, since the measurement sync searches those for folders to send."""
    return private_root() / ".live-scenarios" / project_name(CHECKOUT)


def open_root() -> Path:
    """Make the folder, once wfctl has checked that nothing there can sync."""
    return _open(results_root())


def create(name: str, plan: Mapping[str, Any], record: Mapping[str, Any]) -> SavedRun:
    """Start a run's folder. A run that exists is never replaced."""
    folder = open_root() / name
    try:
        run = SavedRun.create(folder, plan)
        # A link inside the project's folder could lead out of it.
        _open(folder)
        record_checkout(CHECKOUT, folder, has_reports=False)
        _record.save(run, record)
    except FileExistsError as error:
        raise NotKept(f"{folder} exists, and a run never replaces another one") from error
    except OSError as error:
        raise NotKept(f"the run's folder, {folder}, can't be made: {error}") from error
    return run


def _open(folder: Path) -> Path:
    try:
        open_private_folder(folder, project_state_dir(CHECKOUT), _GIT_LIMIT)
    except PrivateFolderRefused as refused:
        raise NotKept(f"{refused}\n{refused.hint}") from refused
    except OSError as error:
        raise NotKept(f"the folder for runs, {folder}, can't be made: {error}") from error
    return folder


@contextmanager
def held(folder: Path) -> Iterator[None]:
    """Hold a run's lock, so only one program writes its record. The system drops
    the lock when that program ends, so a killed run can be checked again."""
    with (folder / ".lock").open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise NotKept(f"{folder.name} is still going. Check it again once it ends") from None
        yield


def send() -> list[str]:
    """Send each run's record to the private repository. It sends nothing yet."""
    return []
