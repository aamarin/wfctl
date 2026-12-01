"""Tests for the pre-open step (`wfctl/evidence/_pre_open.py`).

The step runs the checks that need the final branch, records what they found
in `pre-open.json`, and reads that file back to decide whether the step is done
(`docs/architecture/pre-open-is-pipeline-step.md`).
"""
from __future__ import annotations

import json
import shlex
from pathlib import Path

import pytest
from typer.testing import CliRunner

from tests import test_review_gate
from tests.test_record_gate import governed_record, own_context_exception, record
from tests.test_review_gate import Guard, Repos, git
from wfctl.cli import app
from wfctl.core import resolve_agent_dir
from wfctl.evidence import Problem, assess, grant_auto_approve, load_result, write_result


PROBLEM = Problem("record-unaccepted", "person", "owns-a-thing", ("owns-a-thing (proposed)",))
RESULT = {
    "sha": "a" * 40,
    "dirty": False,
    "at": "2026-11-30T14:02:11Z",
    "checks": ["record-contradiction", "record-unaccepted"],
    "problems": [{**PROBLEM._asdict(), "lines": list(PROBLEM.lines)}],
}


# --- the result file ---------------------------------------------------------


def test_a_problem_carries_its_check_kind_subject_and_lines() -> None:
    """`check-body` looks for the subject in the PR body and the command prints
    the lines, so both have to travel with the problem rather than be rebuilt
    from the check's name."""
    assert Problem._fields == ("check", "kind", "subject", "lines")


@pytest.mark.parametrize("result", [
    RESULT,
    {**RESULT, "checks": [], "problems": [], "error": "git diff failed: bad revision"},
], ids=["problems", "error"])
def test_a_written_result_reads_back_unchanged(tmp_path: Path, result: dict) -> None:
    """A failed run writes its error into the same file, so a stale "done" from
    an earlier run at the same HEAD can't stand beside it."""
    write_result(tmp_path, result)

    assert load_result(tmp_path) == result


@pytest.mark.parametrize("text", [
    None,
    "{not json",
    "[]",
    *(json.dumps({k: v for k, v in RESULT.items() if k != missing})
      for missing in ("sha", "dirty", "at", "checks", "problems")),
], ids=["missing", "invalid", "not-a-dict", "no-sha", "no-dirty", "no-at", "no-checks", "no-problems"])
def test_a_result_that_cannot_be_read_reads_as_none(tmp_path: Path, text: str | None) -> None:
    """A result whose provenance can't be read is treated as no result, so the
    step asks for a run rather than trusting half a record."""
    if text is not None:
        (tmp_path / "pre-open.json").write_text(text)

    assert load_result(tmp_path) is None


def test_a_result_that_is_not_utf8_reads_as_none(tmp_path: Path) -> None:
    """Decoding raised `UnicodeDecodeError`, which the loader didn't catch, so
    a corrupt file took `wfctl status` and `check-body` down with a traceback
    instead of asking for a run (CodeRabbit on #908)."""
    (tmp_path / "pre-open.json").write_bytes(b'{"sha": "\xff\xfe"}')

    assert load_result(tmp_path) is None


@pytest.mark.parametrize("field, value", [
    ("sha", 7),
    ("dirty", "no"),
    ("checks", "record-unaccepted"),
    ("problems", "oops"),
    ("problems", ["oops"]),
    ("problems", [{"check": "x", "kind": "fix", "subject": "y"}]),
    ("problems", [{"check": "x", "kind": "maybe", "subject": "y", "lines": []}]),
    ("error", 3),
])
def test_a_result_with_a_field_of_the_wrong_type_reads_as_none(
    tmp_path: Path, field: str, value: object,
) -> None:
    """The agent can write the state dir by hand, and a hand-edited result
    crashed `assess()`, taking `wfctl status` and `check-body` down with it
    instead of asking for a run (security review, s2)."""
    (tmp_path / "pre-open.json").write_text(json.dumps({**RESULT, field: value}))

    assert load_result(tmp_path) is None


# --- assess(): the step's state from the result ------------------------------

SHA = "e4f5a6b" + "0" * 33
SHIPPED = ("record-contradiction", "record-unaccepted")


def _result(*problems: Problem, **fields: object) -> dict:
    return {
        "sha": SHA, "dirty": False, "at": "2026-11-30T14:02:11Z", "checks": list(SHIPPED),
        "problems": [{**p._asdict(), "lines": list(p.lines)} for p in problems],
        **fields,
    }


FIX = Problem("record-contradiction", "fix", "owns-a-thing", ("…", "rm /x"))


def test_no_result_asks_for_a_run() -> None:
    assert assess(None, SHA, False, SHIPPED, False) == ("in_progress", None, "not run on e4f5a6b")


def test_a_clean_result_at_head_is_done() -> None:
    assert assess(_result(), SHA, False, SHIPPED, False) == ("done", None, None)


def test_a_problem_for_a_person_under_auto_approve_leaves_the_step_done() -> None:
    """An unattended run lists the problem in the PR body, where the user
    reviews it anyway, rather than stopping on a check that can't loop."""
    assert assess(_result(PROBLEM), SHA, False, SHIPPED, True) == (
        "done", None, "1 for the PR body",
    )


def test_a_run_that_could_not_finish_blocks_with_its_error() -> None:
    """A reason blocks the step, since re-running the checks won't fix a git
    failure, and an earlier clean result at the same HEAD can't stand."""
    result = _result(checks=[], error="git diff failed: bad revision")

    assert assess(result, SHA, False, SHIPPED, True) == (
        "in_progress", "the pre-open checks couldn't finish: git diff failed: bad revision", None,
    )


def test_a_problem_to_fix_keeps_the_step_automatic() -> None:
    """No reason, so an unattended run goes back to `/pre-open` and fixes it."""
    assert assess(_result(FIX), SHA, False, SHIPPED, True) == (
        "in_progress", None, "1 to fix: owns-a-thing",
    )


# --- `wfctl pre-open` on a real branch ---------------------------------------
#
# The repository `test_review_gate.py` builds: a bare `origin`, a `main`
# checkout, and a worktree on `604-x` one commit past `main`.

repos = test_review_gate.repos
guard = test_review_gate.guard
runner = CliRunner()


@pytest.fixture
def branch(repos: Repos, monkeypatch: pytest.MonkeyPatch) -> Repos:
    """The `604-x` worktree as the current directory, with one spec root every
    checkout reads, and colour off since the tests assert on output."""
    root = repos.tmp / "specs"
    root.mkdir()
    monkeypatch.setenv("WFCTL_SPEC_DIR", str(root))
    monkeypatch.setenv("NO_COLOR", "1")
    monkeypatch.chdir(repos.feature)
    return repos


def _state(repos: Repos) -> Path:
    return resolve_agent_dir(repos.feature, "604-x")


def _head(repos: Repos) -> str:
    return git(repos.feature, "rev-parse", "HEAD")


def _pre_open() -> tuple[int, str]:
    result = runner.invoke(app, ["pre-open"])
    return result.exit_code, result.output


def test_a_proposed_record_under_auto_approve_goes_in_the_pr_body(branch: Repos) -> None:
    """User Story 1. An unattended run can't settle a record nobody accepted,
    so the step lists it for the PR body and finishes instead of stopping."""
    record(branch.feature, "owns-a-thing", "proposed")
    grant_auto_approve(_state(branch), True)

    code, out = _pre_open()

    assert code == 0, out
    assert out == (
        "⚠ needs a person\n"
        "  owns-a-thing (proposed)\n"
        "  auto-approve is on, so this goes in the PR body\n"
        f"1 problem at {_head(branch)[:7]}, recorded\n"
    )
    result = load_result(_state(branch))
    assert result is not None
    assert result["checks"] == ["record-contradiction", "record-unaccepted"]
    assert result["sha"] == _head(branch)
    assert [p["subject"] for p in result["problems"]] == ["owns-a-thing"]


def test_a_clean_branch_records_that_nothing_was_found(branch: Repos) -> None:
    code, out = _pre_open()

    assert (code, out) == (0, f"✓ pre-open: nothing found at {_head(branch)[:7]}, recorded\n")


def test_a_run_on_a_dirty_tree_says_it_reads_stale_and_exits_1(branch: Repos) -> None:
    """A green line on a dirty tree sent an agent that reported it straight
    back to `/pre-open`, since the step reads that result as stale (code
    review, c1 and c2)."""
    (branch.feature / "scratch.txt").write_text("not committed\n")

    code, out = _pre_open()

    assert code == 1
    assert out == (
        f"⚠ pre-open: nothing found at {_head(branch)[:7]}, but the tree has uncommitted "
        "changes, so the step reads this result as stale; commit and run it again\n"
    )


def test_a_dirty_tree_with_a_problem_for_a_person_exits_1_under_auto_approve(
    branch: Repos,
) -> None:
    """A problem for a person exits 0 under auto-approve, so without the dirty
    check the run reported success on a result the step reads as stale. No test
    failed when that check was removed (code review round 2, c2)."""
    record(branch.feature, "owns-a-thing", "proposed")
    grant_auto_approve(_state(branch), True)
    (branch.feature / "scratch.txt").write_text("not committed\n")

    code, out = _pre_open()

    assert code == 1
    assert out == (
        "⚠ needs a person\n"
        "  owns-a-thing (proposed)\n"
        "  auto-approve is on, so this goes in the PR body\n"
        f"1 problem at {_head(branch)[:7]}, recorded\n"
        "⚠ the tree has uncommitted changes, so the step reads this result as stale; "
        "commit and run it again\n"
    )


def test_a_check_that_cannot_finish_records_its_error(
    branch: Repos, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The error goes in the result too, so an earlier clean result at the same
    HEAD can't leave the step done (PR-004)."""
    from wfctl.evidence import _pre_open as module

    def broken(*_: object) -> list[Problem]:
        raise RuntimeError("git diff failed: bad revision")

    monkeypatch.setattr(module, "CHECKS", (("record-contradiction", broken),), raising=False)

    code, out = _pre_open()

    assert (code, out) == (1, "✗ the pre-open checks couldn't finish: git diff failed: bad revision\n")
    result = load_result(_state(branch))
    assert result is not None
    assert result["error"] == "git diff failed: bad revision"
    assert result["checks"] == [] and result["problems"] == []


# --- `wfctl check-body` reads the pre-open result ----------------------------


def _check_body(tmp_path: Path, body: str) -> list[str]:
    path = tmp_path / "body.md"
    path.write_text(body)
    result = runner.invoke(app, ["check-body", str(path)])
    return [line for line in result.output.splitlines() if "pre-open" in line]


def test_check_body_asks_for_a_record_that_needs_a_person(branch: Repos) -> None:
    """FR-012. Under auto-approve the PR body is where the user meets the
    record, so a body that leaves it out loses the only place it's shown."""
    record(branch.feature, "owns-a-thing", "proposed")
    grant_auto_approve(_state(branch), True)
    _pre_open()

    assert _check_body(branch.tmp, "## Summary\n\nA change.\n") == [
        "⚠ pre-open: the body doesn't mention owns-a-thing, which needs a person",
    ]
    assert _check_body(branch.tmp, "## Summary\n\nowns-a-thing waits on you.\n") == []


def test_check_body_asks_for_a_run_when_there_is_no_result(branch: Repos) -> None:
    assert _check_body(branch.tmp, "## Summary\n") == [
        f"⚠ pre-open: not run on {_head(branch)[:7]} — run `wfctl pre-open`",
    ]


def test_check_body_reads_a_result_at_an_older_commit_as_stale(branch: Repos) -> None:
    """FR-013. A commit after the run is code the checks never read."""
    checked = _head(branch)
    _pre_open()
    test_review_gate.commit(branch.feature, "later.txt")

    assert _check_body(branch.tmp, "## Summary\n") == [
        f"⚠ pre-open: stale — checked at {checked[:7]}, HEAD is {_head(branch)[:7]} "
        "— run `wfctl pre-open`",
    ]


def test_check_body_asks_for_a_fix_before_a_run_when_a_problem_is_to_fix(branch: Repos) -> None:
    """A run with nothing fixed finds the same problem again, so `check-body`
    said "run `wfctl pre-open`" to an author whose next run would change
    nothing (code review, c2)."""
    own_context_exception(branch.tmp / "specs", "604-x", "session-continuity")
    governed_record(branch.feature, "owns-a-thing", "session-continuity")
    _pre_open()

    assert _check_body(branch.tmp, "## Summary\n") == [
        "⚠ pre-open: 1 to fix: owns-a-thing — do what `wfctl pre-open` printed for each, "
        "then run it again",
    ]


def test_check_body_reports_a_check_that_could_not_finish_without_asking_for_a_run(
    branch: Repos, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """An error at HEAD is the one result the step blocks on with a reason,
    since running again rarely clears it, so `check-body` passes the reason on
    rather than send the author back to the same failure (code review, c1)."""
    from wfctl.evidence import _pre_open as module

    def broken(*_: object) -> list[Problem]:
        raise RuntimeError("git diff failed: bad revision")

    shipped = module.CHECKS
    monkeypatch.setattr(module, "CHECKS", (("record-contradiction", broken),), raising=False)
    _pre_open()
    monkeypatch.setattr(module, "CHECKS", shipped)

    assert _check_body(branch.tmp, "## Summary\n") == [
        "⚠ pre-open: the pre-open checks couldn't finish: git diff failed: bad revision",
    ]


# --- User Story 2: every problem is listed together --------------------------


def test_one_run_lists_a_contradiction_and_an_unaccepted_record(branch: Repos) -> None:
    """User Story 2. The guard stopped at the first problem, so an agent that
    fixed the contradiction met the proposed record on its next try. One run
    names both, the one the agent fixes first."""
    exception = own_context_exception(branch.tmp / "specs", "604-x", "session-continuity")
    governed_record(branch.feature, "owns-a-thing", "session-continuity")
    governed_record(branch.feature, "owns-another", "attention", status="proposed")

    code, out = _pre_open()

    assert code == 1
    assert out == (
        "✗ to fix\n"
        "  604-x touches docs/architecture/owns-a-thing.md, which governs "
        "session-continuity, but its spec folder says session-continuity needs no new "
        "boundary.\n"
        "  The record answers that context, so delete the exception:\n"
        f"  rm {shlex.quote(str(exception))}\n"
        "⚠ needs a person\n"
        "  owns-another (proposed)\n"
        "  ask the user to accept or reject each one\n"
        "  ask the user before opening the PR\n"
        f"2 problems at {_head(branch)[:7]}, recorded\n"
    )

    exception.unlink()
    code, out = _pre_open()

    assert code == 1
    assert "✗ to fix" not in out
    assert "  owns-another (proposed)\n" in out


# --- User Story 3: an attended run stops for the user ------------------------

NO_SPEC = "No behavior change: copy only. No significant design decision. No ownership change."


def _reviewed(repos: Repos) -> None:
    """A no-spec branch whose review groups all reviewed HEAD, so `status`
    reaches the pre-open row with no spec artifacts to stage."""
    assert runner.invoke(app, ["spec", "none", "--reason", NO_SPEC]).exit_code == 0
    repos.complete(repos.feature, "604-x")


def _row() -> dict:
    result = runner.invoke(app, ["status", "--json"])
    assert result.exit_code == 0, result.output
    return next(s for s in json.loads(result.output)["steps"] if s["name"] == "pre-open")


def test_attended_a_problem_for_a_person_blocks_with_a_reason() -> None:
    """A reason blocks the step, so an attended run stops for the user instead
    of opening a PR around a record nobody ruled on."""
    assert assess(_result(PROBLEM), SHA, False, SHIPPED, False) == (
        "in_progress", "waiting on you: owns-a-thing", None,
    )


def test_attended_the_command_exits_1_and_asks_the_user(branch: Repos) -> None:
    record(branch.feature, "owns-a-thing", "proposed")

    code, out = _pre_open()

    assert code == 1
    assert out.splitlines()[-2] == "  ask the user before opening the PR"


def test_attended_the_mode_is_read_when_the_step_is_read(branch: Repos) -> None:
    """The result doesn't store the mode's answer, so turning auto-approve off
    after the run makes the step stop again with nothing to re-run."""
    record(branch.feature, "owns-a-thing", "proposed")
    _reviewed(branch)
    _pre_open()
    state = _state(branch)

    grant_auto_approve(state, False)
    blocked = _row()
    grant_auto_approve(state, True)
    done = _row()
    grant_auto_approve(state, False)
    again = _row()

    assert (blocked["state"], blocked["reason"]) == ("in_progress", "waiting on you: owns-a-thing")
    assert (done["state"], done["reason"]) == ("done", None)
    assert again == blocked


# --- User Story 4: a later commit makes the step stale -----------------------


def test_stale_a_result_at_another_commit() -> None:
    other = "a1b2c3d" + "0" * 33

    assert assess(_result(sha=other), SHA, False, SHIPPED, True) == (
        "in_progress", None, "stale — checked at a1b2c3d, HEAD is e4f5a6b",
    )


@pytest.mark.parametrize("recorded", [True, False], ids=["result-too", "tree-only"])
def test_stale_a_dirty_tree(recorded: bool) -> None:
    """A dirty tree holds code the checks may not have read, and the remedy is
    to commit first, since a run on a dirty tree reads stale too (PR-008)."""
    assert assess(_result(dirty=recorded), SHA, True, SHIPPED, True) == (
        "in_progress", None, "stale — checked at e4f5a6b, tree has uncommitted changes; commit first",
    )


def test_stale_a_result_from_a_dirty_tree_since_cleaned_asks_for_a_run() -> None:
    """Once the tree is clean, "commit first" names a change that no longer
    exists, and a re-run is the whole remedy (code review, c1)."""
    assert assess(_result(dirty=True), SHA, False, SHIPPED, True) == (
        "in_progress", None, "stale — checked at e4f5a6b on a tree with uncommitted changes",
    )


def test_stale_a_check_that_shipped_after_the_run() -> None:
    """A result written before a check shipped never ran it, so it can't
    stand for the branch the new check would read."""
    result = _result(checks=["record-contradiction"])

    assert assess(result, SHA, False, SHIPPED, True) == (
        "in_progress", None, "stale — record-unaccepted didn't run",
    )


def test_stale_an_error_at_an_older_commit_reads_stale_not_the_error() -> None:
    """The error belongs to a commit the branch has moved off, so a re-run is
    the fix, and the step stays automatic."""
    result = _result(sha="a1b2c3d" + "0" * 33, checks=[], error="git diff failed")

    assert assess(result, SHA, False, SHIPPED, True) == (
        "in_progress", None, "stale — checked at a1b2c3d, HEAD is e4f5a6b",
    )


def test_stale_a_commit_after_the_run_reads_stale_in_status(branch: Repos) -> None:
    """A fix after the run moves HEAD, and the order after it is the review
    groups and then the step, so the row reads stale once the review is done."""
    _reviewed(branch)
    checked = _head(branch)
    _pre_open()
    test_review_gate.commit(branch.feature, "later.txt")
    git(branch.feature, "push", "-q", "origin", "604-x")
    branch.complete(branch.feature, "604-x")

    row = _row()

    assert row["state"] == "in_progress"
    assert row["annotation"] == f"stale — checked at {checked[:7]}, HEAD is {_head(branch)[:7]}"


# --- User Story 5: a later issue adds a check in one place -------------------


def test_stub_a_check_added_to_the_tuple_runs_and_is_recorded(
    branch: Repos, guard: Guard, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """User Story 5. A new check is one function and one tuple entry. The
    guard calls the record checks itself, so its refusal doesn't change."""
    from wfctl.evidence import _pre_open as module

    record(branch.feature, "owns-a-thing", "proposed")
    branch.complete(branch.feature, "604-x")
    before = guard("gh pr create --fill", branch.feature)

    def stub(*_: object) -> list[Problem]:
        return [Problem("stub", "fix", "the-stub", ("the stub found this",))]

    monkeypatch.setattr(module, "CHECKS", (*module.CHECKS, ("stub", stub)))

    code, out = _pre_open()

    assert code == 1
    assert out.startswith("✗ to fix\n  the stub found this\n")
    result = load_result(_state(branch))
    assert result is not None
    assert result["checks"][-1] == "stub"
    assert assess(_result(), SHA, False, (*SHIPPED, "stub"), True) == (
        "in_progress", None, "stale — stub didn't run",
    )
    assert guard("gh pr create --fill", branch.feature) == before
