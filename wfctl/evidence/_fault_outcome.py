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
from collections.abc import Callable, Iterable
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
    # The failures a reviewer reads as findings. A probe's `failed` also
    # lists tests it didn't add, which the record keeps and the output
    # doesn't offer as findings.
    candidates: tuple[str, ...] = ()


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


def classify_probe(run: RunResult, added: Iterable[str], existed: Callable[[str], bool]) -> Outcome:
    """The outcome of a probe, judged by the tests it adds.

    A probe has no baseline, so a test that ran beside the probe's own tests
    says nothing about the probe: it may have failed before the patch, or it
    may be an existing test the patch edited. A probe's test is one whose name
    appears as a whole word in a line the patch adds (`added_lines`) and that
    `existed` says wasn't in the commit before the patch. An added line can
    name an existing test without adding it, such as an edited `def` line or
    a docstring that mentions it. A probe with none of its own tests in the
    report is `inconclusive`, never `passed`. When a name the probe adds was
    already in the commit, wfctl can't tell its test from the existing one,
    so the probe says to rename it.

    A name only goes so far: `test_parse` can name a test in each of several
    files. wfctl doesn't rebuild a file path from a report's class name, since
    each runner lays those out differently (`_junit._case`). So a name the
    report gives under more than one prefix belongs to no test, and the probe
    says to rename its test rather than guess.
    """
    early = _no_result(run)
    if early is not None:
        return early
    cases = run.cases or []
    text = "\n".join(added)
    new = {name: not existed(name) for name in {_name(c.id) for c in cases if _named_in(c.id, text)}}
    named = [c.id for c in cases if new.get(_name(c.id), False)]
    taken = sorted(name for name, fresh in new.items() if not fresh)
    prefixes: dict[str, set[str]] = {}
    for test_id in named:
        prefixes.setdefault(_name(test_id), set()).add(_prefix(test_id))
    shared = sorted(name for name, seen in prefixes.items() if len(seen) > 1)
    own = {i for i in named if _name(i) not in shared}

    def split(status: str) -> tuple[tuple[str, ...], tuple[str, ...]]:
        ids = dict.fromkeys(c.id for c in cases if c.status == status)
        return tuple(i for i in ids if i in own), tuple(i for i in ids if i not in own)

    failed_own, failed_other = split("failed")
    errored_own, errored_other = split("errored")
    failed = (*failed_own, *failed_other)
    errored = (*errored_own, *errored_other)
    if failed_own:
        n = len(failed_own)
        return Outcome(
            "failed", f"{n} probe test{'' if n == 1 else 's'} failed", failed, errored, failed_own,
        )
    if errored_own:
        return Outcome(
            "invalid",
            f"{_tests(len(errored_own))} the probe adds reported errors and none failed, "
            "so the probe's tests couldn't run as written",
            failed, errored,
        )
    passed = len({c.id for c in cases if c.status == "passed" and c.id in own})
    if not passed and shared:
        return Outcome(
            "inconclusive",
            f"{', '.join(shared)} names tests in more than one class or file, so wfctl can't tell which one "
            "the probe adds; give the probe's test a name of its own",
            failed, errored,
        )
    # A failed test whose name is already in the commit may be the probe's
    # own, so only a failure under another name blames the other tests.
    if any(_name(c) not in taken for c in [*failed_other, *errored_other]):
        what = "failed or reported errors" if errored_other else "failed"
        return Outcome(
            "inconclusive",
            f"only tests the probe didn't add {what} ({_tests(len(failed_other) + len(errored_other))})",
            failed, errored,
        )
    if not passed and taken and not own:
        one = len(taken) == 1
        return Outcome(
            "inconclusive",
            f"{', '.join(taken)} {'is' if one else 'are'} already in the commit before the patch, "
            f"so wfctl can't count {'it as a test' if one else 'them as tests'} the probe adds. "
            f"If the probe adds {'it, give it a name' if one else 'them, give them names'} of "
            f"{'its' if one else 'their'} own",
            failed, errored,
        )
    if not passed:
        return Outcome(
            "inconclusive", "no test the probe adds passed or failed, so the probe tested nothing",
        )
    if run.exit != 0:
        return Outcome("inconclusive", _outside(run.exit, "every probe test"), failed, errored)
    return Outcome("passed", f"the probe's {_tests(passed)} passed, so it found nothing")


_PARAMS = re.compile(r"\[.*\]$")


def _name(test_id: str) -> str:
    """The ID after its last `::`, without pytest's parameter suffix such as
    `[1-2]`, since the patch adds `def test_x` and the report says
    `test_x[1-2]`. The suffix comes off first, since a parameter can hold
    `::` itself."""
    return _PARAMS.sub("", test_id).rsplit("::", 1)[-1]


def _prefix(test_id: str) -> str:
    bare = _PARAMS.sub("", test_id)
    return bare.rsplit("::", 1)[0] if "::" in bare else ""


def _named_in(test_id: str, text: str) -> bool:
    """Whether the test's name (`_name`) is a whole word in `text`."""
    name = _name(test_id)
    if not name:
        return False
    return re.search(rf"(?<![\w]){re.escape(name)}(?![\w])", text) is not None


_HUNK = re.compile(rb"@@ -\d+(?:,(\d+))? \+\d+(?:,(\d+))? @@")


def added_lines(patch: bytes) -> list[str]:
    """The text of each line a unified diff adds, without its `+`. A probe
    that adds none has no test of its own to run.

    A line is read as part of a hunk only while the hunk header's counts say
    lines remain, since an added line whose text starts with `++ ` looks the
    same as a `+++ ` file header.
    """
    added: list[str] = []
    old = new = 0
    # Split on LF only. `splitlines` also splits on a bare CR, which a line's
    # text can hold, and that miscounts the hunk.
    for line in patch.split(b"\n"):
        if old or new:
            if line.startswith(b"+"):
                added.append(line[1:].decode("utf-8", errors="replace"))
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
    return added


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
