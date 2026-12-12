"""Stub: see the tests in `tests/test_overrides.py`."""
from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from pathlib import Path

from wfctl._review_config import Group

REVIEWER_MODELS: dict[str, tuple[str, ...]] = {}


class OverrideError(Exception):
    pass


@dataclass(frozen=True)
class Panel:
    groups: list[Group]
    sources: dict[tuple[str, str], dict[str, str | None]] = field(default_factory=dict)
    lines: dict[str, list[str]] = field(default_factory=dict)
    problems: list[str] = field(default_factory=list)


def load_overrides(repo_root: Path) -> dict:
    return {"clone": {}, "branches": {}}


def save_overrides(repo_root: Path, data: dict) -> None:
    pass


def apply_overrides(groups: Sequence[Group], data: dict, branch: str | None) -> Panel:
    return Panel(list(groups))
