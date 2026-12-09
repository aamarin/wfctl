"""The two GitHub scripts behind the session report's `Parent` and `PR` lines.

Each runs against a fake `gh` on PATH, so the tests reach no network. The fake
answers with a canned exit code, stdout, and stderr, and applies `--jq` with
the real `jq`, which is what `gh` does with its built-in copy. A script that
calls `gh` twice gets `FAKE_STDOUT_2` and `FAKE_EXIT_2` on its second call
when they are set, and the first call's answer otherwise.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest

from wfctl.tracker import _tracker

_SCRIPTS = _tracker.builtin_backend_dir()

_FAKE_GH = r"""#!/usr/bin/env bash
calls=$(( $(cat "$FAKE_CALLS" 2>/dev/null || echo 0) + 1 ))
echo "$calls" > "$FAKE_CALLS"
out_var="FAKE_STDOUT_$calls" exit_var="FAKE_EXIT_$calls"
FAKE_STDOUT="${!out_var-$FAKE_STDOUT}" FAKE_EXIT="${!exit_var-$FAKE_EXIT}"
expr=""
while [[ $# -gt 0 ]]; do
  if [[ "$1" == "--jq" ]]; then expr="$2"; shift; fi
  shift
done
[[ -n "${FAKE_STDERR:-}" ]] && printf '%s\n' "$FAKE_STDERR" >&2
if [[ "${FAKE_EXIT:-0}" != 0 ]]; then
  [[ -n "${FAKE_STDOUT:-}" ]] && printf '%s\n' "$FAKE_STDOUT"
  exit "$FAKE_EXIT"
fi
printf '%s' "$FAKE_STDOUT" | jq -r "$expr"
"""

pytestmark = pytest.mark.skipif(shutil.which("jq") is None, reason="needs jq to stand in for gh's --jq")


def _run(tmp_path: Path, script: str, arg: str, *, exit: int = 0, stdout: str = "", stderr: str = "",
         second: dict[str, str] | None = None) -> subprocess.CompletedProcess:
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir(exist_ok=True)
    gh = bin_dir / "gh"
    gh.write_text(_FAKE_GH)
    gh.chmod(0o755)
    env = {
        **os.environ,
        "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}",
        "FAKE_EXIT": str(exit), "FAKE_STDOUT": stdout, "FAKE_STDERR": stderr,
        "FAKE_CALLS": str(tmp_path / "calls"),
        **{f"FAKE_{k.upper()}_2": v for k, v in (second or {}).items()},
    }
    return subprocess.run(
        ["bash", str(_SCRIPTS / script), arg], capture_output=True, text=True, env=env,
    )


# --- github-issue-parent.sh ---


def test_parent_prints_the_number_and_title(tmp_path: Path) -> None:
    result = _run(tmp_path, "github-issue-parent.sh", "432",
                  stdout=json.dumps({"number": 619, "title": "Epic: Faster session start"}))
    assert result.returncode == 0
    assert result.stdout == "#619 Epic: Faster session start\n"


def test_a_404_saying_no_parent_prints_nothing(tmp_path: Path) -> None:
    result = _run(tmp_path, "github-issue-parent.sh", "432", exit=1,
                  stdout='{"message":"No parent issue found","status":"404"}',
                  stderr="gh: No parent issue found (HTTP 404)")
    assert result.returncode == 0
    assert result.stdout == ""


def test_the_no_parent_message_counts_when_only_stdout_carries_it(tmp_path: Path) -> None:
    """`gh api` prints the JSON error body to stdout and may print only the
    status to stderr, so the message is searched for in both."""
    result = _run(tmp_path, "github-issue-parent.sh", "432", exit=1,
                  stdout='{"message":"No parent issue found","status":"404"}',
                  stderr="gh: HTTP 404")
    assert result.returncode == 0
    assert result.stdout == ""


def test_any_other_404_fails_instead_of_reporting_no_parent(tmp_path: Path) -> None:
    """GitHub also answers 404 for a repository the token can't read. Reading
    that as no parent would print `Parent: none` for a lookup that never
    reached the issue."""
    result = _run(tmp_path, "github-issue-parent.sh", "432", exit=1,
                  stdout='{"message":"Not Found","status":"404"}',
                  stderr="gh: Not Found (HTTP 404)")
    assert result.returncode == 1
    assert result.stdout == ""


# --- github-change-branch.sh ---


def _threads(resolved: tuple, *, more: bool = False) -> dict:
    return {"pageInfo": {"hasNextPage": more, "endCursor": "c" if more else None},
            "nodes": [{"isResolved": r} for r in resolved]}


def _pr(number: int, *, fork: bool = False, state: str | None = "SUCCESS", threads: tuple = (),
        more: bool = False) -> dict:
    rollup = {"state": state} if state else None
    return {
        "number": number, "title": f"PR {number}", "isCrossRepository": fork,
        "commits": {"nodes": [{"commit": {"statusCheckRollup": rollup}}]},
        "reviewThreads": _threads(threads, more=more),
    }


def _thread_pages(*pages: dict) -> str:
    """`gh api --paginate` prints one JSON document per page, one after another."""
    return "".join(json.dumps({"data": {"repository": {"pullRequest": {"reviewThreads": p}}}})
                   for p in pages)


def _graphql(*prs: dict) -> str:
    return json.dumps({"data": {"repository": {"pullRequests": {"nodes": list(prs)}}}})


def test_branch_prints_the_pr_with_checks_and_unresolved_threads(tmp_path: Path) -> None:
    result = _run(tmp_path, "github-change-branch.sh", "432-x",
                  stdout=_graphql(_pr(712, state="FAILURE", threads=(False, True, False))))
    assert result.returncode == 0
    assert result.stdout == "#712 PR 712 · checks: failing · 2 unresolved review threads\n"


@pytest.mark.parametrize(("state", "word"), [
    ("SUCCESS", "passing"), ("ERROR", "failing"), ("PENDING", "pending"),
    ("EXPECTED", "pending"), (None, "none"), ("SOMETHING_NEW", "something_new"),
])
def test_every_check_state_maps_to_a_word(tmp_path: Path, state: str | None, word: str) -> None:
    result = _run(tmp_path, "github-change-branch.sh", "432-x", stdout=_graphql(_pr(1, state=state)))
    assert f"· checks: {word} ·" in result.stdout


def test_one_unresolved_thread_is_singular(tmp_path: Path) -> None:
    result = _run(tmp_path, "github-change-branch.sh", "432-x", stdout=_graphql(_pr(1, threads=(False,))))
    assert result.stdout.endswith("· 1 unresolved review thread\n")


def test_a_forks_pr_from_a_branch_of_the_same_name_is_dropped(tmp_path: Path) -> None:
    """GitHub matches a head branch by name alone, so a fork's PR would
    otherwise be reported as this branch's."""
    result = _run(tmp_path, "github-change-branch.sh", "432-x",
                  stdout=_graphql(_pr(9, fork=True), _pr(712)))
    assert result.stdout.startswith("#712 ")


def test_no_open_pr_prints_nothing(tmp_path: Path) -> None:
    for answer in (_graphql(), _graphql(_pr(9, fork=True))):
        result = _run(tmp_path, "github-change-branch.sh", "432-x", stdout=answer)
        assert result.returncode == 0
        assert result.stdout == ""


def test_a_failed_call_exits_non_zero(tmp_path: Path) -> None:
    result = _run(tmp_path, "github-change-branch.sh", "432-x", exit=1, stderr="gh: HTTP 502")
    assert result.returncode != 0


def test_threads_past_the_first_page_are_counted(tmp_path: Path) -> None:
    """The first query reads 100 threads. A PR whose first 100 are resolved
    and whose 101st is not printed `0 unresolved review threads` before the
    script paged through the rest."""
    first_100 = (True,) * 100
    result = _run(tmp_path, "github-change-branch.sh", "432-x",
                  stdout=_graphql(_pr(712, threads=first_100, more=True)),
                  second={"stdout": _thread_pages(_threads(first_100, more=True), _threads((False,)))})
    assert result.returncode == 0
    assert result.stdout == "#712 PR 712 · checks: passing · 1 unresolved review thread\n"


def test_a_pr_with_one_page_of_threads_makes_one_call(tmp_path: Path) -> None:
    _run(tmp_path, "github-change-branch.sh", "432-x", stdout=_graphql(_pr(712, threads=(False,))))
    assert (tmp_path / "calls").read_text().strip() == "1"


def test_a_failed_thread_page_exits_non_zero(tmp_path: Path) -> None:
    """A count from a partial read is the wrong answer this fix removes, so a
    failure on a later page fails the line rather than printing it."""
    result = _run(tmp_path, "github-change-branch.sh", "432-x",
                  stdout=_graphql(_pr(712, threads=(True,) * 100, more=True)),
                  second={"exit": "1", "stdout": ""})
    assert result.returncode != 0
    assert result.stdout == ""


# --- github-board.sh: a board with no column of the requested name (#266) ---


def _board_response(*, state: str = "OPEN", current: str | None = "Backlog",
                    options: tuple[str, ...] = ("Backlog", "Todo"),
                    on_board: bool = True) -> str:
    """The GraphQL answer the board query gets, before `--jq` reduces it."""
    nodes = [{
        "id": "PVTI_item",
        "fieldValueByName": {"name": current} if current else None,
        "project": {
            "id": "PVT_proj", "title": "wfctl",
            "field": {"id": "PVTSSF_field",
                      "options": [{"id": f"opt-{o}", "name": o} for o in options]},
        },
    }] if on_board else []
    return json.dumps({"data": {"repository": {"issue": {
        "state": state, "projectItems": {"nodes": nodes},
    }}}})


def _run_board(tmp_path: Path, response: str, *args: str) -> subprocess.CompletedProcess:
    """The board script against the fake `gh`: the first call answers the
    repository lookup, the second the board query. A third call would be the
    write, and every case here expects none, so it fails."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir(exist_ok=True)
    fake = bin_dir / "gh"
    fake.write_text(_FAKE_GH)
    fake.chmod(0o755)
    env = {
        **os.environ,
        "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}",
        "FAKE_EXIT": "0", "FAKE_STDERR": "",
        "FAKE_STDOUT": json.dumps({"owner": {"login": "aamarin"}, "name": "wfctl"}),
        "FAKE_STDOUT_2": response,
        "FAKE_STDOUT_3": "", "FAKE_EXIT_3": "97",
        "FAKE_CALLS": str(tmp_path / "calls"),
    }
    return subprocess.run(
        ["bash", str(_SCRIPTS / "github-board.sh"), *args],
        capture_output=True, text=True, env=env,
    )


def test_a_board_without_the_column_warns_on_stdout_and_exits_0(tmp_path: Path) -> None:
    """Board column names are fixed, so a board that names its columns
    differently would otherwise see a card that never moves and an ℹ line that
    reads like a normal skip. Stdout, because `wfctl issue` shows a verb's
    stderr only when it fails, and exit 0, because the worktree hooks treat a
    failure as a broken setup."""
    result = _run_board(tmp_path, _board_response(), "266", "In Progress")

    assert result.returncode == 0, result.stderr
    assert result.stdout == (
        "⚠ github board: no column \"In Progress\" on project 'wfctl' — #266 left in Backlog.\n"
    )


def test_an_item_with_no_column_set_says_so_in_the_warning(tmp_path: Path) -> None:
    result = _run_board(tmp_path, _board_response(current=None), "266", "In Progress")

    assert result.returncode == 0, result.stderr
    assert result.stdout.endswith("— #266 left in no column.\n")


def test_an_issue_on_no_board_keeps_its_info_line(tmp_path: Path) -> None:
    """Being on no board is the normal case for most issues, so it stays a
    quiet ℹ line and never becomes the warning."""
    result = _run_board(tmp_path, _board_response(on_board=False), "266", "In Progress")

    assert result.returncode == 0, result.stderr
    assert result.stdout == "ℹ #266 is on no board carrying a 'In Progress' status — nothing set\n"


@pytest.mark.parametrize("state,current,expected", [
    ("CLOSED", "Done", "ℹ #266 is closed — leaving its column alone\n"),
    ("OPEN", "Code Review", ""),
])
def test_stop_checks_closed_and_its_guard_before_it_warns(
    tmp_path: Path, state: str, current: str, expected: str,
) -> None:
    """`stop` runs on every worktree removal. A closed issue, or one moved past
    the column `start` set, is one `stop` leaves alone, so a missing column
    there is nothing the user has to fix and gets no warning."""
    response = _board_response(state=state, current=current, options=("Backlog", "Done"))

    result = _run_board(tmp_path, response, "266", "Todo", "--only-from", "In Progress")

    assert result.returncode == 0, result.stderr
    assert result.stdout == expected
