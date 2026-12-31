"""A branch can add to the review `main` asks for, and can't take from it
(`review-panel-from-trunk`).

The branch's own `wfctl.json` used to decide how many reviewers it got and
which rubric they followed, with no warning. The agent under review writes that
file.
"""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from tests._review_output import copied, roster
from tests._review_refusals import refuses_cleanly
from tests.test_review import commit, git, push_to_main, report, review_repo
from tests.test_review_cli import run, runs

pytestmark = pytest.mark.usefixtures("ask_rules_installed")

CODEX = {"codex": "codex exec"}


@pytest.fixture
def repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    repo = review_repo(tmp_path, monkeypatch)
    monkeypatch.setenv("NO_COLOR", "1")
    monkeypatch.setenv("WFCTL_STATE_DIR", str(tmp_path / "state"))
    monkeypatch.setattr("shutil.which", lambda name: f"/bin/{name}")
    monkeypatch.chdir(repo)
    return repo


def asks(group: str, skill: str = "", **counts: int) -> dict[str, object]:
    """One entry of `review.groups`, such as `asks("code", claude=2)`."""
    entry: dict[str, object] = {"group": group}
    if skill:
        entry["skill"] = skill
    if counts:
        entry["reviewers"] = [{"name": m, "count": n} for m, n in counts.items()]
    return entry


def config(
    *groups: dict[str, object], commands: dict[str, str] | None = None, **review: object,
) -> str:
    return json.dumps({"review": {
        **({"commands": commands} if commands else {}), "groups": list(groups), **review,
    }})


def trunk(tmp_path: Path, repo: Path, text: str) -> None:
    push_to_main(tmp_path, repo, "wfctl.json", text)


def branch(repo: Path, text: str, *, committed: bool = True) -> None:
    """Set the branch's `wfctl.json`, leaving a commit to review either way."""
    commit(repo, "change", str(len(text)))
    if committed:
        commit(repo, "wfctl.json", text)
    else:
        (repo / "wfctl.json").write_text(text)


def override(repo: Path, group: str, **agents: dict[str, object]) -> None:
    """Store an approved override for this branch."""
    path = repo / ".git" / "wfctl" / "config.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(
        {"version": 1, "review": {"clone": {}, "branches": {"637-x": {group: agents}}}}
    ))


def reviewers(output: str) -> list[str]:
    return [line for line in roster(output) if not line.startswith("⚠")]


def warnings(output: str) -> list[str]:
    return [line for line in output.splitlines() if line.startswith("⚠")]


def record(tmp_path: Path, group: str = "code", number: int = 1) -> dict:
    return json.loads((runs(tmp_path, group) / f"{number:03d}" / "run.json").read_text())


def start(group: str = "code") -> str:
    result = run("review", "start", group)
    assert result.exit_code == 0, result.output
    return result.output


FEWER = (
    "⚠ code: this branch would run 1 claude reviewer, but origin/main asks for 2, "
    "so origin/main's count replaces it"
)
OTHER_RUBRIC = (
    "⚠ code: this branch would use the rubric quick-look, but origin/main names "
    "code-review, so origin/main's rubric replaces it"
)


# --- the count and the model -----------------------------------------------------


@pytest.mark.parametrize("committed", [True, False])
def test_a_branch_that_asks_for_fewer_reviewers_gets_the_trunks_count(
    tmp_path: Path, repo: Path, committed: bool,
) -> None:
    """C1 and C2. An uncommitted edit isn't in the PR diff, so nobody reading the
    PR would see that one reviewer ran where `main` asks for two."""
    trunk(tmp_path, repo, config(asks("code", claude=2)))
    branch(repo, config(asks("code", claude=1)), committed=committed)

    output = start()

    assert reviewers(output) == ["c1 claude", "c2 claude"]
    assert warnings(output) == [FEWER]


def test_a_branch_cant_swap_the_trunks_reviewers_for_another_model(
    tmp_path: Path, repo: Path,
) -> None:
    """C3. The total stays at two, so a check of totals passes. The trunk has no
    command for the new model, so no reviewer at all would have run."""
    trunk(tmp_path, repo, config(asks("code", claude=2)))
    branch(repo, config(asks("code", codex=2), commands=CODEX))

    output = start()

    assert [line for line in reviewers(output) if "claude" in line] == ["c3 claude", "c4 claude"]
    assert (
        "⚠ code: this branch would run 0 claude reviewers, but origin/main asks for 2, "
        "so origin/main's count replaces it"
    ) in warnings(output)


def test_a_branch_can_add_a_reviewer_and_hears_nothing(tmp_path: Path, repo: Path) -> None:
    """C4. A stricter review is the branch's to choose."""
    trunk(tmp_path, repo, config(asks("code", claude=2)))
    branch(repo, config(asks("code", claude=3)))

    output = start()

    assert reviewers(output) == ["c1 claude", "c2 claude", "c3 claude"]
    assert warnings(output) == []


def test_an_approved_override_still_runs_the_smaller_panel(tmp_path: Path, repo: Path) -> None:
    """C6. The maintainer ran one-reviewer panels on purpose on #1199 and #1196.
    An earlier prototype applied the minimum last, which blocked them."""
    trunk(tmp_path, repo, config(asks("code", claude=2)))
    branch(repo, config(asks("code", claude=1)))
    override(repo, "code", claude={"count": 1})

    output = start()

    assert reviewers(output) == ["c1 claude"]
    assert warnings(output) == [
        FEWER,
        "⚠ code: 1 claude reviewer instead of 2 (branch override). "
        "Remove it with `wfctl config review code --unset -b`",
    ]


@pytest.mark.parametrize("on_trunk", [
    None, json.dumps({"trunk": "main"}), config(asks("money", claude=1)),
])
def test_a_trunk_that_lists_no_code_group_still_sets_wfctls_default(
    tmp_path: Path, repo: Path, on_trunk: str | None,
) -> None:
    """C26. Most repositories configure nothing, and the default panel is still
    what `main` asks for there."""
    if on_trunk is not None:
        trunk(tmp_path, repo, on_trunk)
    branch(repo, config(asks("code", claude=1)))

    output = start()

    assert reviewers(output) == ["c1 claude", "c2 claude", "c3 claude"]
    assert warnings(output) == [FEWER.replace("asks for 2", "asks for 3")]


# --- the rubric's name -------------------------------------------------------------


@pytest.mark.parametrize("committed", [True, False])
def test_a_branch_that_names_another_rubric_gets_the_trunks(
    tmp_path: Path, repo: Path, committed: bool,
) -> None:
    """C11 and C12. An easier rubric weakens a review as much as a smaller panel
    does."""
    trunk(tmp_path, repo, config(asks("code", claude=2)))
    branch(repo, config(asks("code", "quick-look", claude=2)), committed=committed)

    output = start()

    assert warnings(output) == [OTHER_RUBRIC]
    assert record(tmp_path)["skill"] == "code-review"


def test_the_run_record_keeps_each_replaced_setting_apart_from_the_overrides(
    tmp_path: Path, repo: Path,
) -> None:
    """C27. An entry under `overrides` means a person approved the change, and
    nobody approved these."""
    trunk(tmp_path, repo, config(asks("code", claude=2)))
    branch(repo, config(asks("code", "quick-look", claude=1)))

    output = start()

    assert warnings(output) == [FEWER, OTHER_RUBRIC]
    assert record(tmp_path)["replaced"] == [
        FEWER.removeprefix("⚠ "), OTHER_RUBRIC.removeprefix("⚠ "),
    ]
    assert "overrides" not in record(tmp_path)


# --- the limit of 20 ----------------------------------------------------------------


def _relay(repo: Path, tmp_path: Path) -> tuple[str, ...]:
    source = tmp_path / "r.md"
    source.write_text(report(git(repo, "rev-parse", "HEAD")))
    return ("relay", "c1", "--reason", "write denied", "--from", str(source))


def test_a_panel_past_the_limit_is_refused_by_every_command(tmp_path: Path, repo: Path) -> None:
    """C30. Each file is valid alone, so only the combined panel shows the
    problem. Trimming it would drop reviewers somebody asked for."""
    trunk(tmp_path, repo, config(asks("code", claude=12), commands=CODEX))
    branch(repo, config(asks("code", codex=9), commands=CODEX))
    said = [
        "✗ review group 'code' has 21 reviewers: 12 from origin/main and 9 this branch adds. "
        "A group has at most 20",
        "  Remove some of the reviewers this branch adds in wfctl.json.",
    ]
    for command in (("review", "groups"), ("config", "review"), _relay(repo, tmp_path)):
        result = run(*command)
        assert result.exit_code == 1, command
        assert result.output.splitlines() == said, command

    fewer = config(asks("code", codex=8), commands=CODEX)
    refuses_cleanly(repo, "code", said, lambda: (repo / "wfctl.json").write_text(fewer))

    for command in (("review", "groups"), ("config", "review"), _relay(repo, tmp_path)):
        result = run(*command)
        assert result.exit_code == 0, result.output


# --- one panel for every command ----------------------------------------------------


@pytest.mark.parametrize("rounds", [{}, {"rounds": "four"}])
def test_the_commands_that_show_the_panel_use_the_trunks_reviewers(
    tmp_path: Path, repo: Path, rounds: dict[str, object],
) -> None:
    """C32 and C58. `config review` showed one panel while `review start` ran
    another. An invalid round limit on the trunk stops a review from starting,
    and the user still has to see the right panel while they fix it."""
    trunk(tmp_path, repo, config(asks("code", claude=2)))
    branch(repo, config(asks("code", claude=1)))
    start()
    if rounds:
        trunk(tmp_path, repo, config(asks("code", claude=2), **rounds))

    assert "code      code-review         c1 c2 claude" in run("review", "groups").output
    assert "code      code-review         c1 c2 claude" in run("config", "review").output
    source = tmp_path / "r.md"
    source.write_text(report(git(repo, "rev-parse", "HEAD")))
    relayed = run("relay", "c2", "--reason", "write denied", "--from", str(source))
    assert relayed.exit_code == 0, relayed.output


def test_show_origin_names_the_file_each_count_came_from(tmp_path: Path, repo: Path) -> None:
    """C32. A count that says `wfctl.json` sends the user to edit a file whose
    count isn't the one that runs."""
    trunk(tmp_path, repo, config(asks("code", claude=2), asks("money", claude=1)))
    branch(repo, config(asks("code", claude=1)))

    shown = run("config", "review", "--show-origin").output

    assert "code  claude  count 2 (origin/main)" in shown
    assert "money  claude  count 1 (origin/main)" in shown
    assert "security  claude  count 3 (wfctl.json)" in shown


# --- a group the branch doesn't list --------------------------------------------------

HOUSE = asks("security", "house-security", claude=2, codex=2)
TRUNKS_FOUR = ["s1 claude", "s2 claude", "s3 codex  codex exec", "s4 codex  codex exec"]
REMOVED = (
    "⚠ security: this branch removed the group from wfctl.json, but origin/main lists it, "
    "so origin/main's settings run"
)


def _house_rubric(tmp_path: Path, repo: Path) -> None:
    """Track the rubric `HOUSE` names on the trunk."""
    path = ".agents/skills/house-security/SKILL.md"
    push_to_main(tmp_path, repo, path, "# house-security\n")
    (repo / path).parent.mkdir(parents=True)
    (repo / path).write_text("# house-security\n")


@pytest.mark.parametrize("own", [None, config(asks("audit", claude=1))])
def test_a_group_the_trunk_added_later_runs_with_no_warning(
    tmp_path: Path, repo: Path, own: str | None,
) -> None:
    """C48. Every branch cut before `main` added a group would otherwise be
    warned about a removal it never made."""
    _house_rubric(tmp_path, repo)
    trunk(tmp_path, repo, config(HOUSE, commands=CODEX))
    commit(repo, "a")
    if own is not None:
        commit(repo, "wfctl.json", own)

    output = start("security")

    assert reviewers(output) == TRUNKS_FOUR
    assert warnings(output) == []
    assert record(tmp_path, "security")["skill"] == "house-security"
    assert "replaced" not in record(tmp_path, "security")
    assert copied(output, "house-security/SKILL.md") == "# house-security\n"


@pytest.mark.parametrize("how", ["committed", "uncommitted", "file deleted"])
@pytest.mark.parametrize("cut", ["after the group", "before the group"])
def test_a_group_the_branch_removed_runs_with_a_warning(
    tmp_path: Path, repo: Path, how: str, cut: str,
) -> None:
    """C49 and C50. Removing the group is how a branch would drop the review
    without lowering any count. A branch cut before the group existed counts too
    once it has merged `main`."""
    _house_rubric(tmp_path, repo)
    if cut == "before the group":
        commit(repo, "a")
    trunk(tmp_path, repo, config(HOUSE, commands=CODEX))
    git(repo, "merge", "-q", "--no-edit", "origin/main")
    commit(repo, "b")
    without = config(asks("audit", claude=1), commands=CODEX)
    if how == "committed":
        commit(repo, "wfctl.json", without)
    elif how == "uncommitted":
        (repo / "wfctl.json").write_text(without)
    else:
        (repo / "wfctl.json").unlink()

    output = start("security")

    assert reviewers(output) == TRUNKS_FOUR
    assert warnings(output) == [REMOVED]
    assert record(tmp_path, "security")["replaced"] == [REMOVED.removeprefix("⚠ ")]
    assert copied(output, "house-security/SKILL.md") == "# house-security\n"


@pytest.mark.parametrize(("then", "said"), [
    ("{broken", None),
    (json.dumps({"review": {"rounds": "x", "groups": [{"group": "security", "count": 3}]}}),
     REMOVED),
])
def test_an_old_file_wfctl_cant_read_leaves_the_removal_unknown(
    tmp_path: Path, repo: Path, then: str, said: str | None,
) -> None:
    """C63. A branch can't change an old commit, so refusing would leave the user
    with no fix, and printing nothing could hide a removal. Only the group names
    are read, so a mistake elsewhere in the file doesn't matter."""
    _house_rubric(tmp_path, repo)
    trunk(tmp_path, repo, then)
    git(repo, "merge", "-q", "--no-edit", "origin/main")
    left = git(repo, "rev-parse", "origin/main")[:7]
    trunk(tmp_path, repo, config(HOUSE, commands=CODEX))
    commit(repo, "wfctl.json", config(asks("audit", claude=1), commands=CODEX))
    expected = said or (
        "⚠ security: this branch doesn't list the group, but origin/main does, so "
        f"origin/main's settings run. wfctl can't read wfctl.json at {left}, where the branch "
        "left origin/main, so it can't tell whether the branch removed the group"
    )

    output = start("security")

    assert reviewers(output) == TRUNKS_FOUR
    assert warnings(output) == [expected]
    assert record(tmp_path, "security")["replaced"] == [expected.removeprefix("⚠ ")]
