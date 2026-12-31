"""A reviewer `main` asks for that can't run stops the review, and one the branch
added is left out (`review-panel-from-trunk`).

A missing reviewer used to be left out whoever asked for it. A machine without
`codex` then ran half of the panel, and the run still counted as complete.
"""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from tests._review_output import roster
from tests._review_refusals import refuses_cleanly
from tests.test_review import commit, git, report
from tests.test_review_cli import run, start_rounds
from tests.test_review_minimum import (
    CODEX, asks, branch, config, override, record, repo, start, trunk, warnings,
)

__all__ = ["repo"]
pytestmark = pytest.mark.usefixtures("ask_rules_installed")

MIXED = config(asks("security", claude=2, codex=2), commands=CODEX)
ONLY_CODEX = config(asks("security", codex=2), commands=CODEX)
SIGN_OFF = "    wfctl review sign-off"


@pytest.fixture
def path(monkeypatch: pytest.MonkeyPatch) -> set[str]:
    """The programs on `PATH`, which starts empty. Add to it to install one."""
    installed: set[str] = set()
    monkeypatch.setattr(
        "shutil.which", lambda name: f"/bin/{name}" if name in installed else None,
    )
    monkeypatch.setattr("wfctl.cli._at_terminal", lambda: True)
    return installed


def drop(group: str, agent: str = "codex") -> str:
    return f"wfctl config review {group} -a {agent} -c 0 -b"


def missing(group: str, who: str, count: int, *commands: str, last: str = SIGN_OFF) -> list[str]:
    plural = "reviewer" if count == 1 else "reviewers"
    return [
        f"✗ codex: `codex` not found on PATH, and {who} asks for {count} codex {plural} in {group}",
        "  Install it, or ask the user to approve an override that drops or replaces codex, "
        "or to sign off:",
        *(f"    {command}" for command in commands),
        last,
    ]


def finish(repo: Path, group: str, reports: Path, *ids: str) -> str:
    for rid in ids:
        (reports / f"{rid}.md").write_text(report(git(repo, "rev-parse", "HEAD")))
    checked = run("review", "check", group)
    assert checked.exit_code == 0, checked.output
    return checked.output


def reports_of(output: str) -> Path:
    line = next(line for line in output.splitlines() if line.startswith("reports: "))
    return Path(line.removeprefix("reports: "))


# --- a reviewer main asks for ------------------------------------------------------


@pytest.mark.parametrize(("panel", "commands"), [
    (MIXED, [drop("security")]),
    (ONLY_CODEX, ["wfctl config review security -a claude -c 2 -b", drop("security")]),
])
def test_a_missing_reviewer_main_asks_for_stops_the_review_until_an_override_drops_it(
    tmp_path: Path, repo: Path, path: set[str], panel: str, commands: list[str],
) -> None:
    """C7. wfctl refuses an override that leaves a group with no reviewers, so
    where Codex is the only model, the drop alone would leave the user stuck."""
    trunk(tmp_path, repo, panel)
    commit(repo, "a")

    def fix() -> None:
        for command in commands:
            result = run(*command.split()[1:])
            assert result.exit_code == 0, result.output

    started = refuses_cleanly(
        repo, "security", missing("security", "origin/main", 2, *commands), fix,
    )

    assert [r for r in roster("\n".join(started)) if "claude" in r][:2] == ["s1 claude", "s2 claude"]


def test_the_printed_override_fits_the_limit_of_a_group(
    tmp_path: Path, repo: Path, path: set[str],
) -> None:
    """C94. The two commands run one at a time, and after the first one both
    models are in the group. Matching 11 Codex reviewers with 11 of Claude's
    made 22, which wfctl refuses."""
    trunk(tmp_path, repo, config(asks("security", codex=11), commands=CODEX))
    commit(repo, "a")
    commands = ["wfctl config review security -a claude -c 9 -b", drop("security")]

    def fix() -> None:
        for command in commands:
            result = run(*command.split()[1:])
            assert result.exit_code == 0, result.output

    refuses_cleanly(repo, "security", missing("security", "origin/main", 11, *commands), fix)


def test_a_full_group_with_nobody_left_offers_no_override(
    tmp_path: Path, repo: Path, path: set[str],
) -> None:
    """C94. With 20 missing reviewers there's no room to add one, and wfctl
    refuses to leave a group empty, so neither command would run."""
    trunk(tmp_path, repo, config(asks("security", codex=20), commands=CODEX))
    commit(repo, "a")

    refuses_cleanly(repo, "security", [
        "✗ codex: `codex` not found on PATH, and origin/main asks for 20 codex reviewers in "
        "security",
        "  Install it, or ask the user to sign off:",
        SIGN_OFF,
    ], lambda: path.add("codex"))


def test_a_full_group_with_two_missing_models_can_drop_one(
    tmp_path: Path, repo: Path, path: set[str],
) -> None:
    """C105. Dropping one model leaves the other in the group, so wfctl accepts
    the override. The message offered only a sign-off."""
    trunk(tmp_path, repo, config(
        asks("security", codex=10, gemini=10), commands={**CODEX, "gemini": "gemini -p"}))
    commit(repo, "a")

    refused = run("review", "start", "security")
    assert refused.exit_code == 1
    offered = [line.strip() for line in refused.output.splitlines() if "wfctl config review" in line]
    assert offered == [drop("security")]
    assert run(*offered[0].split()[1:]).exit_code == 0


def test_a_missing_reviewer_costs_no_round_and_runs_once_installed(
    tmp_path: Path, repo: Path, path: set[str],
) -> None:
    """C8. A round lost to a missing program would leave fewer rounds for the
    review itself."""
    trunk(tmp_path, repo, MIXED)
    commit(repo, "a")

    refuses_cleanly(
        repo, "security", missing("security", "origin/main", 2, drop("security")),
        lambda: path.add("codex"),
    )


def test_an_approved_override_of_zero_lets_a_review_run_without_the_missing_reviewer(
    tmp_path: Path, repo: Path, path: set[str],
) -> None:
    """C9. Availability is checked on the panel after the approved overrides
    apply. Checked before them, it would refuse a review for a reviewer the
    maintainer had already agreed to drop."""
    trunk(tmp_path, repo, MIXED)
    commit(repo, "a")
    override(repo, "security", codex={"count": 0})

    output = start("security")

    assert roster(output) == ["s1 claude", "s2 claude"]
    assert "not found on PATH" not in output
    assert "complete: security reviewed through" in finish(
        repo, "security", reports_of(output), "s1", "s2",
    )


# --- a reviewer an override asks for --------------------------------------------------


def test_a_missing_reviewer_an_override_asks_for_stops_the_review_and_names_the_override(
    tmp_path: Path, repo: Path, path: set[str],
) -> None:
    """C31. The maintainer asked for that reviewer, so leaving it out would run
    a panel nobody approved. Naming `main` would send them to the wrong file."""
    trunk(tmp_path, repo, config(asks("security", claude=2), commands=CODEX))
    commit(repo, "a")
    override(repo, "security", codex={"count": 1})

    refuses_cleanly(
        repo, "security", missing("security", "an override", 1, drop("security")),
        lambda: path.add("codex"),
    )


def test_an_override_whose_command_main_dropped_stops_the_review(
    tmp_path: Path, repo: Path, path: set[str],
) -> None:
    """C69. Installing the program wouldn't help, since `main` no longer says
    how to run it."""
    trunk(tmp_path, repo, config(asks("security", claude=2), commands=CODEX))
    commit(repo, "a")
    override(repo, "security", codex={"count": 2})
    trunk(tmp_path, repo, config(asks("security", claude=2)))
    path.add("codex")

    refuses_cleanly(repo, "security", [
        "✗ codex: review.commands on origin/main has no command for it, and an override "
        "asks for 2 codex reviewers in security",
        "  Add the command on origin/main, or ask the user to approve an override that "
        "drops codex, or to sign off:",
        f"    {drop('security')}",
        SIGN_OFF,
    ], lambda: trunk(tmp_path, repo, config(asks("security", claude=2), commands=CODEX)))


def test_a_missing_program_in_the_first_group_names_the_sign_off_of_that_group_alone(
    tmp_path: Path, repo: Path, path: set[str],
) -> None:
    """C35. An ordinary sign-off would also skip security and code."""
    trunk(tmp_path, repo, config(
        {**asks("rabbit", codex=1), "when": "first"}, commands=CODEX,
    ))
    commit(repo, "a")

    refuses_cleanly(repo, "rabbit", missing(
        "rabbit", "origin/main", 1,
        "wfctl config review rabbit -a claude -c 1 -b", drop("rabbit"),
        last="  If rabbit can't run, ask the user to sign off on rabbit alone: "
             "wfctl review sign-off --group rabbit --head <sha>",
    ), lambda: path.add("codex"))


# --- a reviewer only the branch asks for ----------------------------------------------


def test_a_missing_reviewer_only_the_branch_asks_for_is_left_out(
    tmp_path: Path, repo: Path, path: set[str],
) -> None:
    """C10. `main`'s panel still runs in full without it."""
    trunk(tmp_path, repo, config(asks("security", claude=2), commands=CODEX))
    branch(repo, config(asks("security", claude=2, codex=1), commands=CODEX))

    output = start("security")

    assert roster(output) == [
        "s1 claude", "s2 claude", "s3 codex  ✗ unavailable",
        "⚠ codex: `codex` not found on PATH; s3 left out of this run",
    ]
    assert "complete: security reviewed through" in finish(
        repo, "security", reports_of(output), "s1", "s2",
    )


@pytest.mark.parametrize("overridden", [False, True])
def test_a_group_only_the_branch_lists_starts_with_every_reviewer_missing(
    tmp_path: Path, repo: Path, path: set[str], overridden: bool,
) -> None:
    """C65 and C70. `main` doesn't ask for this group, so refusing would block a
    review that nothing requires, even when an override sets its count."""
    trunk(tmp_path, repo, config(commands=CODEX))
    branch(repo, config(asks("audit", codex=1), commands=CODEX))
    if overridden:
        override(repo, "audit", codex={"count": 2})
    left = "a1 and a2" if overridden else "a1"

    output = start("audit")

    assert f"⚠ codex: `codex` not found on PATH; {left} left out of this run" in warnings(output)
    assert warnings(output)[-1] == (
        "⚠ no reviewer in audit can run; the run can't complete until one can, "
        "or a person signs off"
    )
    assert {r["state"] for r in record(tmp_path, "audit")["reviewers"]} == {"unavailable"}


# --- the messages that come first -----------------------------------------------------


def test_a_missing_reviewer_doesnt_change_the_up_to_date_or_the_round_limit_message(
    tmp_path: Path, repo: Path, path: set[str],
) -> None:
    """C45. No review would run in either case, so telling the user to install
    `codex` would send them after a problem that isn't stopping them."""
    trunk(tmp_path, repo, json.dumps(json.loads(MIXED) | {"review": {
        **json.loads(MIXED)["review"], "rounds": 1,
    }}))
    git(repo, "merge", "-q", "--no-edit", "origin/main")

    assert "security is up to date at" in run("review", "start", "security").output

    commit(repo, "b")
    path.add("codex")
    start_rounds(1)
    path.clear()
    refused = run("review", "start", "security")

    assert refused.exit_code == 1
    assert "not found on PATH" not in refused.output
    assert "1 round" in refused.output
