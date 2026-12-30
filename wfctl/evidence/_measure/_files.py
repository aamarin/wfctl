"""A measurement's three files, written and read as one.

Several worktrees can measure and send at the same time, and each file is
replaced on its own. So whoever writes or reads the three holds the lock of the
folder they're in. Each branch has its own folder, so branches never wait for
each other here.
"""
from __future__ import annotations

import hashlib
import json
import os
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

from wfctl._spec_store import MEASUREMENT_FILES, RECORDS_FILE, SUMMARY_FILE, acquire_lock

# A collection holds the lock only to merge and write, never while it reads its
# sources, so a longer wait means something is stuck.
LOCK_TIMEOUT = 10.0

# Beside the three files, and never sent, since a sync sends those by name.
_LOCK_FILE = ".lock"


class NotWhole(Exception):
    """One collection didn't make all three files. The message is the reason."""


@contextmanager
def held(folder: Path) -> Iterator[None]:
    """Hold `folder`'s lock, or raise `TimeoutError`.

    The lock is on a file in it that's open for writing. Linux needs that on a
    network (NFS) disk, and a folder can't be opened that way. The OS drops the
    lock when the process exits, and the file stays.
    """
    fd = os.open(folder / _LOCK_FILE, os.O_RDWR | os.O_CREAT, 0o600)
    try:
        if not acquire_lock(fd, LOCK_TIMEOUT):
            raise TimeoutError("another wfctl is still writing it")
        yield
    finally:
        os.close(fd)


def read_whole(folder: Path) -> dict[str, bytes]:
    """The three files by name, or raise `NotWhole`. The caller holds the lock.

    A collection that was killed leaves a mix the lock can't prevent. It writes
    the summary last, so a summary that names these records shows that the
    report beside it was written too.
    """
    files = {}
    for name in MEASUREMENT_FILES:
        try:
            files[name] = (folder / name).read_bytes()
        except FileNotFoundError:
            raise NotWhole(f"{name} is missing") from None
    try:
        made_from = json.loads(files[SUMMARY_FILE])["records"]["sha256"]
    except (ValueError, KeyError, TypeError):
        raise NotWhole(f"{SUMMARY_FILE} can't be read") from None
    if made_from != hashlib.sha256(files[RECORDS_FILE]).hexdigest():
        raise NotWhole(f"{SUMMARY_FILE} doesn't match {RECORDS_FILE}")
    return files
