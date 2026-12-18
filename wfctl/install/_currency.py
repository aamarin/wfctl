"""Whether the installed wfctl is current enough to run a cleanup's removals."""
from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from ._provenance import Origin


@dataclass(frozen=True)
class Currency:
    current: bool
    line: str = ""
    remedy: str = ""


def installed_is_current(
    repo_root: Path, trunk: str, *, latest_release: Callable[[], str | None], requirement: str,
    origin: Origin | None = None, package: Path | None = None, version: str | None = None,
) -> Currency:
    return Currency(False)
