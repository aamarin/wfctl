"""The rules that turn a run into an outcome, and the rule that says which
paths are tests.

Both are pure, so the whole outcome table is tested here without a subprocess.
`tests/test_fault_run.py` runs a few of the same cases through the command, to
show the command reaches these rules.
"""
from __future__ import annotations

import pytest

from wfctl.evidence._fault_outcome import (
    RunResult,
    classify_fault,
    classify_probe,
    parse_name_status,
    test_paths as find_test_paths,
)
from wfctl.evidence._junit import CaseResult

BASELINE = frozenset({"t::a", "t::b", "t::c"})


def run(*cases: tuple[str, str], exit: int | None = 1, timed_out: bool = False) -> RunResult:
    return RunResult(exit=exit, timed_out=timed_out, cases=[CaseResult(i, s) for i, s in cases])


def test_a_failure_of_a_baseline_passing_test_is_killed_and_names_it() -> None:
    outcome = classify_fault(BASELINE, run(("t::a", "failed"), ("t::b", "passed"), ("t::c", "passed")))
    assert outcome.outcome == "killed"
    assert outcome.failed == ("t::a",)
    assert outcome.reason == "1 of 3 selected tests failed with the fault"


def test_a_failure_beside_an_error_is_still_killed() -> None:
    """C26, clarification 1: one test caught the fault, and an error in another
    doesn't take that away."""
    outcome = classify_fault(BASELINE, run(("t::a", "failed"), ("t::b", "errored"), ("t::c", "passed")))
    assert outcome.outcome == "killed"
    assert outcome.errored == ("t::b",)


def test_every_baseline_passing_test_passing_is_survived() -> None:
    outcome = classify_fault(
        BASELINE, run(("t::a", "passed"), ("t::b", "passed"), ("t::c", "passed"), exit=0),
    )
    assert outcome.outcome == "survived"
    assert outcome.reason == "all 3 selected tests passed with the fault"


def test_errors_and_no_failure_are_invalid_not_killed() -> None:
    """C4: a collection or setup error is a broken build, and #880's acceptance
    says a failed setup isn't counted as a killed mutant."""
    outcome = classify_fault(BASELINE, run(("t::a", "errored"), ("t::b", "passed"), ("t::c", "passed")))
    assert outcome.outcome == "invalid"


def test_no_report_with_a_nonzero_exit_is_invalid() -> None:
    """C3: pytest exits 4 and writes nothing when the fault breaks an import."""
    outcome = classify_fault(BASELINE, RunResult(exit=4, timed_out=False, cases=None))
    assert outcome.outcome == "invalid"
    assert outcome.reason == "the run reported no test result (exit 4, no JUnit report)"


def test_no_report_with_exit_zero_is_inconclusive() -> None:
    """C38: a command that succeeds and reports nothing was probably declared
    without its report flag, which says nothing about the fault."""
    outcome = classify_fault(BASELINE, RunResult(exit=0, timed_out=False, cases=None))
    assert outcome.outcome == "inconclusive"


def test_an_unreadable_report_is_inconclusive() -> None:
    outcome = classify_fault(
        BASELINE, RunResult(exit=1, timed_out=False, cases=None, unreadable="no testcase element"),
    )
    assert outcome.outcome == "inconclusive"
    assert "no testcase element" in outcome.reason


def test_a_timeout_is_inconclusive_whatever_the_report_says() -> None:
    """A run stopped partway may have written a report with failures caused by
    the stop, not by the fault."""
    outcome = classify_fault(BASELINE, run(("t::a", "failed"), exit=None, timed_out=True))
    assert outcome.outcome == "inconclusive"


@pytest.mark.parametrize(
    "cases",
    [
        (("t::a", "passed"), ("t::b", "passed")),
        (("t::a", "passed"), ("t::b", "passed"), ("t::c", "skipped")),
        (),
    ],
    ids=["one-missing", "one-skipped", "none-ran"],
)
def test_a_baseline_passing_test_that_didnt_run_is_inconclusive(cases: tuple) -> None:
    """Failure pattern P2: a fault that makes tests disappear must not read as
    a fault the tests let through."""
    outcome = classify_fault(BASELINE, run(*cases, exit=0))
    assert outcome.outcome == "inconclusive"


@pytest.mark.parametrize(
    ("cases", "exit", "timed_out", "expected"),
    [
        ((("p::a", "passed"), ("p::b", "passed")), 0, False, "passed"),
        ((("p::a", "failed"), ("p::b", "passed")), 1, False, "failed"),
        ((("p::a", "failed"), ("p::b", "errored")), 1, False, "failed"),
        ((("p::a", "errored"), ("p::b", "passed")), 1, False, "invalid"),
        ((("p::a", "skipped"),), 0, False, "inconclusive"),
        ((), 0, False, "inconclusive"),
        ((("p::a", "failed"),), None, True, "inconclusive"),
    ],
    ids=["passed", "failed", "failed-beside-error", "error", "all-skipped", "none-ran", "timeout"],
)
def test_the_probe_rules(cases: tuple, exit: int | None, timed_out: bool, expected: str) -> None:
    """C43: a probe has no baseline, so a probe that ran no test must never
    read as `passed` (research R12)."""
    assert classify_probe(run(*cases, exit=exit, timed_out=timed_out)).outcome == expected


def test_a_probe_with_no_report_follows_the_exit_code() -> None:
    assert classify_probe(RunResult(exit=2, timed_out=False, cases=None)).outcome == "invalid"
    assert classify_probe(RunResult(exit=0, timed_out=False, cases=None)).outcome == "inconclusive"


def test_name_status_output_reads_every_path_with_its_status() -> None:
    """`git diff --cached --name-status -z --no-renames` reports a rename as a
    deletion and an addition, so both sides of it are checked."""
    data = b"D\x00src/b.py\x00A\x00tests/b.py\x00M\x00src/a.py\x00A\x00src/odd name.py\x00"
    assert parse_name_status(data) == [
        ("D", "src/b.py"), ("A", "tests/b.py"), ("M", "src/a.py"), ("A", "src/odd name.py"),
    ]


@pytest.mark.parametrize(
    ("paths", "expected"),
    [
        (["src/a.py"], []),
        (["tests/test_a.py"], ["tests/test_a.py"]),
        (["tests/unit/deep/test_a.py"], ["tests/unit/deep/test_a.py"]),
        (["./tests/test_a.py"], ["./tests/test_a.py"]),
        (["src/b.py", "tests/b.py"], ["tests/b.py"]),
        (["conftest.py"], ["conftest.py"]),
        (["pyproject.toml"], ["pyproject.toml"]),
        (["testsuite/a.py", "src/tests.py"], []),
    ],
    ids=["source", "test", "nested", "dot-slash", "rename-into-tests", "conftest", "config", "near-miss"],
)
def test_the_test_path_rule(paths: list[str], expected: list[str]) -> None:
    """C5, C6, C41: a fault must leave the tests and their configuration alone,
    so every form of a path under the declared patterns counts, and a name that
    only looks like one doesn't."""
    patterns = ["tests/*", "tests/**/*", "conftest.py", "pyproject.toml"]
    assert find_test_paths(paths, patterns) == expected


def test_a_killed_outcome_names_a_baseline_passing_test_first() -> None:
    """`fault run` prints the first failed ID as the evidence, and a test that
    was skipped in the baseline is no evidence."""
    outcome = classify_fault(frozenset({"a"}), run(("b", "failed"), ("a", "failed")))
    assert outcome.outcome == "killed"
    assert outcome.failed == ("a", "b")


def test_one_of_two_tests_sharing_an_id_going_missing_isnt_survived() -> None:
    """Two suites can report the same ID. A set of IDs reads the one that still
    passes as both, so a fault that removed a test read as survived."""
    outcome = classify_fault(["a", "a"], run(("a", "passed"), exit=0))
    assert outcome.outcome == "inconclusive"


def test_a_failure_of_a_repeated_id_that_skipped_in_the_baseline_isnt_killed() -> None:
    """Two suites can report one ID. When the one that passed in the baseline
    still passes and the one that skipped now fails, no baseline-passing test
    failed, so CodeRabbit's second round found the fault read as killed by a
    test that never caught it."""
    outcome = classify_fault(["a"], run(("a", "passed"), ("a", "failed")))
    assert outcome.outcome == "survived"


def test_a_repeated_id_that_lost_a_pass_to_a_failure_is_still_killed() -> None:
    outcome = classify_fault(["a", "a"], run(("a", "passed"), ("a", "failed")))
    assert outcome.outcome == "killed"


@pytest.mark.parametrize(("patch", "expected"), [
    (b"--- a/tests/t.py\n+++ b/tests/t.py\n@@ -1,2 +1,1 @@\n-def test_a(): pass\n x = 1\n", False),
    (b"--- a/tests/t.py\n+++ /dev/null\n@@ -1 +0,0 @@\n-x = 1\n", False),
    (b"--- a/tests/t.py\n+++ b/tests/t.py\n@@ -1 +1,2 @@\n x = 1\n+def test_b(): pass\n", True),
    # An added line whose text starts with `++ ` shows as `+++ ` in the diff,
    # and was skipped as a file header, so the probe was invalid.
    (b"--- a/t.c\n+++ b/t.c\n@@ -1 +1,2 @@\n x = 1;\n+++ i;\n", True),
    # `splitlines` also splits on a bare CR, so a context line holding one
    # counted twice, the hunk ended early, and the added line was missed.
    (b"--- a/t\n+++ b/t\n@@ -2,2 +2,2 @@\n x\ry\n-z\n+w\n", True),
])
def test_a_probe_must_add_a_line(patch: bytes, expected: bool) -> None:
    """A probe that only deletes tests passed whenever the caller selected an
    unchanged test that passes, though it added nothing to try."""
    from wfctl.evidence._fault_outcome import adds_lines

    assert adds_lines(patch) is expected
