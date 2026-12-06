"""Stub: replaced by the key parser in a later commit."""
from __future__ import annotations

from pathlib import Path
from typing import NamedTuple

DEFAULT_TIMEOUT = 0


class FaultsConfig(NamedTuple):
    command: tuple[str, ...]
    tests: tuple[str, ...]
    timeout: int


def parse_faults(value: object) -> tuple[FaultsConfig | None, list[str]]:
    return None, []


def faults_config_problems(repo_root: Path) -> list[str]:
    return []
