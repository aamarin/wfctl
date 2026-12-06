"""Stub: replaced by the parser in the next commit."""
from __future__ import annotations

from pathlib import Path
from typing import Literal, NamedTuple

MAX_REPORT_BYTES = 50 * 1024 * 1024

Status = Literal["passed", "failed", "errored", "skipped"]


class CaseResult(NamedTuple):
    id: str
    status: Status


class UnreadableReport(Exception):
    pass


def parse_report(path: Path) -> list[CaseResult]:
    return []


def parse_report_text(text: str) -> list[CaseResult]:
    return []
