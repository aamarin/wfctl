"""The rules that turn one run of the test command into an outcome, and the
rule that says which paths are tests.

All of it is pure, so every rule is tested without a subprocess. wfctl applies
the first rule that matches, in the order research R3 (faults) and R12
(probes) give them. The order matters because a run can match more than one,
such as a run with a failure and an error, which is `killed`.
"""
from __future__ import annotations

import re
from collections import Counter
from collections.abc import Iterable
from fnmatch import fnmatchcase
from typing import NamedTuple

from ._junit import CaseResult


class RunResult(NamedTuple):
    """What one run of the command left behind. `cases` is None when the run
    wrote no report, and `unreadable` says why when it wrote one wfctl can't
    use. `limit` is the time limit in seconds, for the timeout's reason."""

    exit: int | None
    timed_out: bool
    cases: list[CaseResult] | None
    unreadable: str | None = None
    limit: int | None = None


class Outcome(NamedTuple):
    outcome: str
    reason: str
    failed: tuple[str, ...] = ()
    errored: tuple[str, ...] = ()


def _tests(n: int) -> str:
    return f"{n} test" if n == 1 else f"{n} tests"


def _no_result(run: RunResult) -> Outcome | None:
    """The outcome of a run that left no result to read, shared by both rule
    sets. A missing report with exit 0 is inconclusive, since a command that
    succeeds without a report was probably declared without its report flag.
    A missing report with any other exit means the run broke."""
    if run.timed_out:
        limit = f"its {run.limit}s limit" if run.limit else "its time limit"
        return Outcome("inconclusive", f"the run passed {limit} and was stopped")
    if run.unreadable is not None:
        return Outcome("inconclusive", f"the JUnit report couldn't be read ({run.unreadable})")
    if run.cases is None and run.exit == 0:
        return Outcome(
            "inconclusive",
            "the run exited 0 and wrote no JUnit report, so the command may be missing its report flag",
        )
    if run.cases is None:
        return Outcome("invalid", f"the run reported no test result (exit {run.exit}, no JUnit report)")
    return None


def classify_fault(baseline: Iterable[str], run: RunResult) -> Outcome:
    """The outcome of a fault, judged against the IDs of the tests that passed
    without it.

    The IDs are counted, since two suites can report the same one.
    """
    before = Counter(baseline)
    total = sum(before.values())
    early = _no_result(run)
    if early is not None:
        return early
    cases = run.cases or []
    failed = tuple(c.id for c in cases if c.status == "failed")
    errored = tuple(c.id for c in cases if c.status == "errored")
    passed = Counter(c.id for c in cases if c.status == "passed")
    # Two suites can report one ID. A failure counts as a catch only when
    # fewer tests with that ID passed than in the baseline, so a test that
    # skipped in the baseline and fails now can't stand in for one that
    # still passes.
    caught = [i for i in dict.fromkeys(failed) if passed[i] < before[i]]
    if caught:
        # The first ID is printed as the evidence, so the caught ones lead.
        failed = (*caught, *(i for i in failed if i not in caught))
        return Outcome(
            "killed",
            f"{len(caught)} of {total} selected tests failed with the fault",
            failed, errored,
        )
    if errored:
        return Outcome(
            "invalid",
            f"{_tests(len(errored))} reported errors and none failed, "
            "so the fault broke the build or a fixture",
            failed, errored,
        )
    if before and before <= passed:
        return Outcome(
            "survived", f"all {total} selected tests passed with the fault", failed, errored,
        )
    # A fault that makes a test disappear, or skip, must not read as one the
    # tests let through.
    missing = sum((before - passed).values())
    return Outcome(
        "inconclusive",
        f"{missing} of the {total} tests that passed without the fault didn't run with it",
        failed, errored,
    )


def classify_probe(run: RunResult) -> Outcome:
    """The outcome of a probe. A probe has no baseline, so a probe that ran no
    test is `inconclusive` and never reads as `passed`."""
    early = _no_result(run)
    if early is not None:
        return early
    cases = run.cases or []
    failed = tuple(c.id for c in cases if c.status == "failed")
    errored = tuple(c.id for c in cases if c.status == "errored")
    if failed:
        n = len(failed)
        return Outcome("failed", f"{n} probe test{'' if n == 1 else 's'} failed", failed, errored)
    if errored:
        return Outcome(
            "invalid",
            f"{_tests(len(errored))} reported errors and none failed, "
            "so the probe's tests couldn't run as written",
            failed, errored,
        )
    passed = sum(1 for c in cases if c.status == "passed")
    if not passed:
        return Outcome("inconclusive", "no probe test passed or failed, so the probe tested nothing")
    return Outcome("passed", f"the probe's {_tests(passed)} passed, so it found nothing")


_HUNK = re.compile(rb"@@ -\d+(?:,(\d+))? \+\d+(?:,(\d+))? @@")


def adds_lines(patch: bytes) -> bool:
    """Whether a unified diff adds at least one line. A probe that only
    deletes has nothing of its own to run.

    A line is read as part of a hunk only while the hunk header's counts say
    lines remain, since an added line whose text starts with `++ ` looks the
    same as a `+++ ` file header.
    """
    old = new = 0
    # Split on LF only. `splitlines` also splits on a bare CR, which a line's
    # text can hold, and that miscounts the hunk.
    for line in patch.split(b"\n"):
        if old or new:
            if line.startswith(b"+"):
                return True
            if line.startswith(b"-"):
                old -= 1
            elif not line.startswith(b"\\"):
                old, new = old - 1, new - 1
            continue
        hunk = _HUNK.match(line)
        if hunk:
            old = int(hunk[1] or b"1")
            new = int(hunk[2] or b"1")
    return False


def parse_name_status(data: bytes) -> list[tuple[str, str]]:
    """`(status, path)` pairs from `git diff --name-status -z --no-renames`.

    `--no-renames` reports a rename as a deletion and an addition, so a test
    moved out of the test directory shows its old path too.
    """
    fields = data.decode("utf-8", errors="surrogateescape").split("\0")
    return [(fields[i], fields[i + 1]) for i in range(0, len(fields) - 1, 2)]


def test_paths(paths: Iterable[str], patterns: Iterable[str]) -> list[str]:
    """The paths, in order, that match any pattern after a leading `./` is
    removed. `fnmatchcase`'s `*` matches `/` too, so `tests/*` covers every
    depth."""
    globs = list(patterns)
    return [p for p in paths if any(fnmatchcase(p.removeprefix("./"), g) for g in globs)]
