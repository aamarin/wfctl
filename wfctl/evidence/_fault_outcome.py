"""Stub: replaced by the rules in the next commit."""
from __future__ import annotations

from collections.abc import Iterable
from typing import NamedTuple

from ._junit import CaseResult


class RunResult(NamedTuple):
    exit: int | None
    timed_out: bool
    cases: list[CaseResult] | None
    unreadable: str | None = None


class Outcome(NamedTuple):
    outcome: str
    reason: str
    failed: tuple[str, ...] = ()
    errored: tuple[str, ...] = ()


def classify_fault(baseline: frozenset[str], run: RunResult) -> Outcome:
    return Outcome("survived", "")


def classify_probe(run: RunResult) -> Outcome:
    return Outcome("passed", "")


def parse_name_status(data: bytes) -> list[tuple[str, str]]:
    return []


def test_paths(paths: Iterable[str], patterns: Iterable[str]) -> list[str]:
    return []
