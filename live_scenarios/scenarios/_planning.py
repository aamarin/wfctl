"""What checks read from the planning files in a snapshot."""
from __future__ import annotations

from pathlib import Path

from live_scenarios._attempt import AttemptError, Snapshot


def path_of(snapshot: Snapshot, name: str) -> Path:
    found = list(snapshot.repo.glob(f"specs/*/{name}"))
    if len(found) != 1:
        raise AttemptError(f"{snapshot.folder} has {len(found)} files called {name}, not 1")
    return found[0]


def read(snapshot: Snapshot, name: str) -> str:
    return path_of(snapshot, name).read_text(errors="replace")
