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


def _outside(code: int | None, which: str) -> str:
    return f"{which} passed, but the run exited {code}, so something outside the tests failed"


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
        # A runner can exit nonzero when the report holds no failure, such
        # as when a coverage threshold or a session teardown fails. The fault
        # may be what failed it, so the run can't say the tests let it
        # through. A failure in the report already explains the exit.
        if run.exit != 0 and not failed:
            return Outcome("inconclusive", _outside(run.exit, "every selected test"), failed, errored)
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


def classify_probe(run: RunResult, added: Iterable[str]) -> Outcome:
    """The outcome of a probe, judged by the tests it adds.

    A probe has no baseline, so a test that ran beside the probe's own tests
    says nothing about the probe: it may have failed before the patch, or it
    may be an existing test the patch edited. A probe's test is one whose name
    appears as a whole word in a line the patch adds (`added_lines`). A probe
    with none of its own tests in the report is `inconclusive`, never
    `passed`.
    """
    early = _no_result(run)
    if early is not None:
        return early
    cases = run.cases or []
    text = "\n".join(added)
    own = {c.id for c in cases if _named_in(c.id, text)}
    failed_own = tuple(c.id for c in cases if c.status == "failed" and c.id in own)
    failed_other = tuple(c.id for c in cases if c.status == "failed" and c.id not in own)
    failed = (*dict.fromkeys(failed_own), *dict.fromkeys(failed_other))
    errored = tuple(c.id for c in cases if c.status == "errored")
    if failed_own:
        n = len(set(failed_own))
        return Outcome("failed", f"{n} probe test{'' if n == 1 else 's'} failed", failed, errored)
    if errored:
        return Outcome(
            "invalid",
            f"{_tests(len(errored))} reported errors and none failed, "
            "so the probe's tests couldn't run as written",
            failed, errored,
        )
    if failed_other:
        return Outcome(
            "inconclusive",
            f"only tests the probe didn't add failed ({_tests(len(set(failed_other)))})",
            failed, errored,
        )
    passed = len({c.id for c in cases if c.status == "passed" and c.id in own})
    if not passed:
        return Outcome(
            "inconclusive", "no test the probe adds passed or failed, so the probe tested nothing",
        )
    if run.exit != 0:
        return Outcome("inconclusive", _outside(run.exit, "every probe test"), failed, errored)
    return Outcome("passed", f"the probe's {_tests(passed)} passed, so it found nothing")


_PARAMS = re.compile(r"\[.*\]$")


def _named_in(test_id: str, text: str) -> bool:
    """Whether the test's name is a whole word in `text`. The name is the ID
    after its last `::`, without pytest's parameter suffix such as `[1-2]`,
    since the patch adds `def test_x` and the report says `test_x[1-2]`."""
    name = _PARAMS.sub("", test_id.rsplit("::", 1)[-1])
    if not name:
        return False
    return re.search(rf"(?<![\w]){re.escape(name)}(?![\w])", text) is not None


_HUNK = re.compile(rb"@@ -\d+(?:,(\d+))? \+\d+(?:,(\d+))? @@")


def added_lines(patch: bytes) -> list[str]:
    """The text of each line a unified diff adds, without its `+`.

    A line is read as part of a hunk only while the hunk header's counts say
    lines remain, since an added line whose text starts with `++ ` looks the
    same as a `+++ ` file header.
    """
    out: list[str] = []
    old = new = 0
    # Split on LF only. `splitlines` also splits on a bare CR, which a line's
    # text can hold, and that miscounts the hunk.
    for line in patch.split(b"\n"):
        if old or new:
            if line.startswith(b"+"):
                out.append(line[1:].decode("utf-8", errors="replace"))
                new -= 1
            elif line.startswith(b"-"):
                old -= 1
            elif not line.startswith(b"\\"):
                old, new = old - 1, new - 1
            continue
        hunk = _HUNK.match(line)
        if hunk:
            old = int(hunk[1] or b"1")
            new = int(hunk[2] or b"1")
    return out


def adds_lines(patch: bytes) -> bool:
    """Whether a unified diff adds at least one line. A probe that only
    deletes has nothing of its own to run."""
    return bool(added_lines(patch))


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
