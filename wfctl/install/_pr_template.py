"""Which wfctl release shipped a repository's unedited PR template (#1109)."""
from __future__ import annotations

from pathlib import Path

SHIPPED: dict[str, str] = {}
CURRENT = ""


def stock_release(repo_root: Path) -> str | None:
    return None
