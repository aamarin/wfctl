"""Where runs are kept on this machine.

This is the only module here that imports wfctl. Where evidence goes isn't what a
run tests, and a second copy of wfctl's checks on its private folder could
disagree with them.
"""
from __future__ import annotations

import fcntl
import os
import tempfile
import time
from collections.abc import Iterator, Mapping, Sequence
from contextlib import contextmanager
from pathlib import Path
from typing import Any

from live_scenarios import _record
from live_scenarios._attempt import AttemptError, SavedRun
from wfctl.core import (
    PrivateFolderRefused, checkout_id, open_private_folder, private_root, project_name, project_state_dir, record_checkout,
    recorded_checkouts, resolve_branch,
)
from wfctl.evidence import MeasurementRepoRefused, private_repo, send_private_files
from wfctl.session import state_repos

CHECKOUT = Path(__file__).resolve().parent.parent
# How long Git gets to say whether a repository could commit the folder.
_GIT_LIMIT = 10.0
# How long a program waits for a run's lock. A send holds it only to read a record.
_LOCK_LIMIT = 1.0
# The folder in the private repository, beside `measurements`.
_SENT_TO = "live-scenarios"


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
        _record.save(run.folder, record)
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
    until = time.monotonic() + _LOCK_LIMIT
    with (folder / ".lock").open("a") as lock:
        while True:
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() > until:
                    raise NotKept(f"{folder.name} is still going. Check it again once it ends") from None
                time.sleep(0.02)
        yield


def is_going(folder: Path) -> bool:
    """Whether a program holds the run's lock now."""
    try:
        with (folder / ".lock").open() as lock:
            fcntl.flock(lock, fcntl.LOCK_SH | fcntl.LOCK_NB)
    except BlockingIOError:
        return True
    except OSError:
        return False
    return False


@contextmanager
def scratch() -> Iterator[None]:
    """Unpack evidence inside the private folder while saved runs are read, since
    it can hold a login. Nothing is left afterwards."""
    before = tempfile.tempdir
    with tempfile.TemporaryDirectory(prefix=".reading-", dir=open_root()) as folder:
        tempfile.tempdir = folder
        try:
            yield
        finally:
            tempfile.tempdir = before


# The private repository


def _repository() -> Path | None:
    return private_repo(CHECKOUT, state_repos(CHECKOUT, resolve_branch(CHECKOUT)))


def synced(name: str) -> Path | None:
    """The folder of a run's record in the private repository's clone, which can
    come from another machine. It reads what the clone has and never fetches."""
    try:
        repository = _repository()
    except (MeasurementRepoRefused, OSError, SystemExit):
        return None
    folder = repository / _SENT_TO / project_name(CHECKOUT) / name if repository else None
    return folder if folder and (folder / "record.json").exists() else None


def destinations() -> list[str]:
    """Where a run would keep its evidence and its results, for its plan. It
    makes no folder and sends nothing."""
    lines = [f"Evidence stays on this machine, in {results_root()}"]
    stay = "Results and costs stay on this machine"
    try:
        repository = _repository()
    except (MeasurementRepoRefused, OSError, SystemExit) as refused:
        lines.append(f"{stay}: {refused}")
    else:
        lines.append(
            f"Results and costs go to the private repository at {repository}, {_SENT_TO}/{project_name(CHECKOUT)}/"
            if repository else f"{stay}. To keep a copy, name a private repository with `wfctl measurement-repo`")
    if os.environ.get("CLAUDE_CODE_OAUTH_TOKEN"):
        lines.append("warning: CLAUDE_CODE_OAUTH_TOKEN has no known end, and it can stay in the evidence")
    return lines


def send() -> list[str]:
    """Send each run's record that the private repository doesn't have, and give
    the lines that say what happened. No failure here raises, since every record
    is already safe on this machine."""
    left_out: dict[str, str] = {}
    stays: dict[str, None] = {}

    def offer() -> dict[str, dict[str, bytes]]:
        left_out.clear()
        stays.clear()
        offered = {}
        project, here = project_name(CHECKOUT), checkout_id(CHECKOUT)
        for path in sorted(results_root().glob("*/record.json")):
            folder = path.parent
            # Another checkout of a project with this name can have its own private repository.
            if here is None or [mark for mark, _ in recorded_checkouts(folder)] != [here]:
                continue
            try:
                with held(folder):
                    record = _record.load(folder)
            except NotKept:
                continue
            except AttemptError as refused:
                left_out[folder.name] = str(refused).removeprefix(f"{path} can't be read: ")
                continue
            if record is not None:
                offered[f"{_SENT_TO}/{project}/{folder.name}"] = {"record.json": _record.text(record).encode()}
        return offered

    def may_replace(there: str, ours: Path, theirs: Path | None) -> bool:
        try:
            mine, held_there = _record.load(ours), _record.load(theirs) if theirs else None
        except AttemptError:
            mine = held_there = None
        if mine and held_there and _record.adds_to(mine, held_there):
            return True
        stays[there.rpartition("/")[2]] = None
        return False

    try:
        result = send_private_files(
            CHECKOUT, state_repos(CHECKOUT, resolve_branch(CHECKOUT)), offer, may_replace, _subject)
        state, reason, sent = result.state, result.reason, result.sent
    except (Exception, SystemExit) as problem:
        state, reason, sent = "failed", str(problem) or type(problem).__name__, 0
    if state == "unset":
        return []
    if reason:
        return [f"The record stays on this machine: {reason}. The next run or recheck sends it"]
    beside = [
        *(f"The private repository's copy of {name} has results this machine doesn't, so it stays" for name in stays),
        *(f"The record of {name} wasn't sent, since {why}" for name, why in left_out.items()),
    ]
    if sent:
        return [f"Sent {sent} record{'' if sent == 1 else 's'} to the private repository", *beside]
    return beside or ["The private repository is up to date"]


def _subject(folders: Sequence[str]) -> str:
    more = len(folders) - 1
    rest = f" and {more} {'other' if more == 1 else 'others'}" if more else ""
    return f"live scenarios: store {folders[0].removeprefix(f'{_SENT_TO}/')}{rest}"
