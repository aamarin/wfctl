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
    added_lines,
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


PROBE_ADDS = ["def a():", "def b():"]


def NONE(_name: str) -> bool:
    """No name the probe adds was in the commit before the patch."""
    return False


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
    assert classify_probe(run(*cases, exit=exit, timed_out=timed_out), PROBE_ADDS, NONE).outcome == expected


def test_a_probe_with_no_report_follows_the_exit_code() -> None:
    assert classify_probe(RunResult(exit=2, timed_out=False, cases=None), PROBE_ADDS, NONE).outcome == "invalid"
    assert classify_probe(RunResult(exit=0, timed_out=False, cases=None), PROBE_ADDS, NONE).outcome == "inconclusive"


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
    assert bool(added_lines(patch)) is expected


class TestCodeRun008:
    """Findings from the code group's run 008 on #880, pinned before the fix."""

    def test_an_error_in_a_test_the_probe_didnt_add_isnt_the_probes(self) -> None:
        """c1, c3: one test erroring elsewhere, such as a fixture whose service
        is down, made every probe `invalid` and blamed the probe."""
        outcome = classify_probe(
            run(("t::old", "errored"), ("t::test_new", "passed")), ["def test_new():"], NONE,
        )
        assert outcome.outcome == "inconclusive"
        assert outcome.reason == "only tests the probe didn't add failed or reported errors (1 test)"

    def test_an_error_in_the_probes_own_test_is_still_invalid(self) -> None:
        outcome = classify_probe(
            run(("t::old", "passed"), ("t::test_new", "errored")), ["def test_new():"], NONE,
        )
        assert outcome.outcome == "invalid"

    def test_a_name_shared_with_a_test_in_another_file_isnt_the_probes(self) -> None:
        """c1, c2, c3: a probe owned every test with a name it adds, so an
        existing `test_parse` that already failed in another file read as the
        probe's finding."""
        outcome = classify_probe(
            run(("tests.test_io::test_parse", "failed"), ("tests.test_new::test_parse", "passed")),
            ["def test_parse():"], NONE,
        )
        assert outcome.outcome == "inconclusive"
        assert outcome.reason == (
            "test_parse names tests in more than one class or file, so wfctl can't tell which one the probe adds; "
            "give the probe's test a name of its own"
        )

    def test_a_parametrized_test_in_one_file_is_still_the_probes(self) -> None:
        outcome = classify_probe(
            run(("tests.test_new::test_parse[1]", "passed"), ("tests.test_new::test_parse[2]", "passed"), exit=0),
            ["def test_parse(n):"], NONE,
        )
        assert outcome.outcome == "passed"

    def test_a_test_whose_def_line_the_patch_edits_isnt_the_probes(self) -> None:
        """c3: an edit to an existing test's `def` line, such as adding a
        fixture parameter, made that test the probe's own."""
        outcome = classify_probe(
            run(("t::test_old", "failed")), ["def test_old(tmp_path):"], lambda name: name == "test_old",
        )
        assert outcome.outcome == "inconclusive"
        assert outcome.reason == (
            "test_old is already in the commit before the patch, so wfctl can't count it as a test "
            "the probe adds. If the probe adds it, give it a name of its own"
        )

    def test_a_test_an_added_line_only_mentions_isnt_the_probes(self) -> None:
        """Code run 009, c3: a docstring naming an existing test that already
        failed made the probe `failed`, with that test as its candidate."""
        outcome = classify_probe(
            run(("t::test_parse", "failed"), ("t::test_parse_empty", "passed")),
            ["def test_parse_empty():", '    """Like test_parse, with no input."""'],
            lambda name: name == "test_parse",
        )
        assert outcome.outcome == "inconclusive"
        assert outcome.candidates == ()

    def test_a_parameter_holding_a_double_colon_keeps_the_test_its_name(self) -> None:
        """Code run 009, c2: the name was split at the last `::` before the
        parameter suffix came off, so `test_x[a::b]` read as `b]`."""
        outcome = classify_probe(
            run(("tests.test_m::test_x[a::b]", "passed"), exit=0),
            ["def test_x(ref):"], NONE,
        )
        assert outcome.outcome == "passed"

    @pytest.mark.parametrize("status", ["failed", "passed"])
    def test_a_new_test_named_like_one_in_the_commit_says_to_rename_it(self, status: str) -> None:
        """Code run 010, c1 c2 c3: the probe's own test was dropped because
        its name was already in the commit, and the reason then said only
        other tests failed, or that the probe tested nothing."""
        outcome = classify_probe(
            run(("tests.test_new::test_parse", status), exit=0 if status == "passed" else 1),
            ["def test_parse():"], lambda name: name == "test_parse",
        )
        assert outcome.outcome == "inconclusive"
        assert outcome.reason == (
            "test_parse is already in the commit before the patch, so wfctl can't count it as a test "
            "the probe adds. If the probe adds it, give it a name of its own"
        )

    def test_a_name_in_the_commit_isnt_blamed_when_another_test_failed(self) -> None:
        """Code run 011, c3: the rename reason came before the rule for other
        tests failing, so a probe whose added line only mentions `test_old`
        was told to rename it when a test it didn't add had failed."""
        outcome = classify_probe(
            run(("t::test_old", "passed"), ("t::test_other", "failed"), exit=1),
            ["    # see test_old"], lambda name: name == "test_old",
        )
        assert outcome.reason == "only tests the probe didn't add failed (1 test)"

    def test_the_rename_reason_reads_right_for_two_names(self) -> None:
        """Code run 011, c3: with two names, the reason said "are already in
        the commit ... can't count it"."""
        outcome = classify_probe(
            run(("t::test_a", "passed"), ("t::test_b", "passed"), exit=0),
            ["def test_a():", "def test_b():"], lambda _name: True,
        )
        assert outcome.reason == (
            "test_a, test_b are already in the commit before the patch, so wfctl can't count them as "
            "tests the probe adds. If the probe adds them, give them names of their own"
        )

    def test_a_failed_probe_names_only_its_own_tests_as_candidates(self) -> None:
        """c1: `fault probe` printed a failure in a test it didn't add as a
        candidate finding."""
        outcome = classify_probe(
            run(("t::old", "failed"), ("t::test_new", "failed")), ["def test_new():"], NONE,
        )
        assert outcome.candidates == ("t::test_new",)


class TestIndependentReview:
    """Findings from the independent source review of #880, pinned before the
    fix. Each one let a run read as a result about the tests when something
    else decided it."""

    def test_a_fault_whose_tests_pass_but_whose_run_exits_nonzero_isnt_survived(self) -> None:
        """Finding 1: a coverage threshold or a session teardown can fail after
        every test passed. The fault may have caused that failure, so reading it
        as survived sends a reviewer after a gap that isn't there."""
        outcome = classify_fault(
            BASELINE, run(("t::a", "passed"), ("t::b", "passed"), ("t::c", "passed"), exit=3),
        )
        assert outcome.outcome == "inconclusive"
        assert outcome.reason == (
            "every selected test passed, but the run exited 3, so something outside the tests failed"
        )

    def test_a_probe_whose_tests_pass_but_whose_run_exits_nonzero_isnt_passed(self) -> None:
        """Finding 1: a passed probe says it found nothing, which a nonzero
        exit contradicts."""
        outcome = classify_probe(run(("p::a", "passed"), exit=3), PROBE_ADDS, NONE)
        assert outcome.outcome == "inconclusive"
        assert outcome.reason == (
            "every probe test passed, but the run exited 3, so something outside the tests failed"
        )

    def test_a_probe_where_only_tests_it_didnt_add_passed_isnt_passed(self) -> None:
        """Finding 2: a probe that edits an existing test, or whose selection
        names an existing one, passed on tests that never exercised it."""
        outcome = classify_probe(run(("t::old", "passed"), exit=0), ["    assert x == 2"], NONE)
        assert outcome.outcome == "inconclusive"
        assert outcome.reason == "no test the probe adds passed or failed, so the probe tested nothing"

    def test_a_probe_counts_only_its_own_tests(self) -> None:
        outcome = classify_probe(
            run(("t::old", "passed"), ("t::test_new", "passed"), exit=0), ["def test_new():"], NONE,
        )
        assert outcome.outcome == "passed"
        assert outcome.reason == "the probe's 1 test passed, so it found nothing"

    def test_a_failure_in_a_test_the_probe_didnt_add_isnt_the_probes_finding(self) -> None:
        """Finding 2: with no baseline, a test that already failed read as a
        candidate finding the probe never made."""
        outcome = classify_probe(
            run(("t::old", "failed"), ("t::test_new", "passed")), ["def test_new():"], NONE,
        )
        assert outcome.outcome == "inconclusive"
        assert outcome.reason == "only tests the probe didn't add failed (1 test)"
        assert outcome.failed == ("t::old",)

    def test_a_probe_failure_lists_its_own_tests_first(self) -> None:
        outcome = classify_probe(
            run(("t::old", "failed"), ("t::test_new", "failed")), ["def test_new():"], NONE,
        )
        assert outcome.outcome == "failed"
        assert outcome.failed == ("t::test_new", "t::old")
        assert outcome.reason == "1 probe test failed"

    @pytest.mark.parametrize(("test_id", "line", "expected"), [
        ("t::test_new[1-2]", "def test_new(a, b):", True),
        ("t::a", "    data = 1", False),
        ("t::test_new", "def test_newer():", False),
        ("TestThing", 'func TestThing(t *testing.T) {', True),
    ], ids=["parametrized", "substring-of-a-word", "prefix", "no-classname"])
    def test_a_probe_test_is_one_whose_name_the_patch_adds(
        self, test_id: str, line: str, expected: bool,
    ) -> None:
        """A name counts only as a whole word in an added line, so `a` isn't
        found in `data`, and pytest's parameter suffix is dropped first."""
        outcome = classify_probe(run((test_id, "passed"), exit=0), [line], NONE)
        assert (outcome.outcome == "passed") is expected

    def test_added_lines_are_the_lines_a_hunk_adds(self) -> None:
        patch = b"--- a/t.py\n+++ b/t.py\n@@ -1 +1,2 @@\n x = 1\n+def test_b(): pass\n"
        assert added_lines(patch) == ["def test_b(): pass"]
