"""`review start` refuses when this clone can't say which settings are `main`'s
(`review-panel-from-trunk`).

The minimum is only as good as the place it's read from. In each clone here,
wfctl used to read the trunk's settings from a local branch, or from the branch
under review, and the agent can edit both.
"""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from tests._review_refusals import refuses_cleanly
from tests.test_review import commit, git, report
from tests.test_review_cli import run
from tests.test_review_minimum import asks, branch, config, repo, start, trunk

__all__ = ["repo"]
pytestmark = pytest.mark.usefixtures("ask_rules_installed")

WEAK = config(asks("code", claude=1))
LOOSE = json.dumps({"trunk": "loose", **json.loads(WEAK)})


def loose_trunk(repo: Path) -> None:
    """A local branch that asks for one reviewer, which the branch under review
    names as its trunk."""
    git(repo, "checkout", "-q", "-b", "loose", "main")
    commit(repo, "wfctl.json", WEAK)
    git(repo, "checkout", "-q", "637-x")
    branch(repo, LOOSE)


def no_origin_head(repo: Path) -> None:
    git(repo, "symbolic-ref", "--delete", "refs/remotes/origin/HEAD")


def set_head(repo: Path) -> None:
    git(repo, "remote", "set-head", "origin", "--auto")


@pytest.mark.parametrize("merged", [False, True])
@pytest.mark.parametrize("rounds", ["four", -1])
def test_an_invalid_round_limit_on_main_stops_the_review(
    tmp_path: Path, repo: Path, rounds: object, merged: bool,
) -> None:
    """C23. wfctl used to fall back to four rounds with a warning, so a
    repository that meant to allow fewer got more. A branch that merged the bad
    limit was told to fix its own commit, and never heard about `main`."""
    trunk(tmp_path, repo, json.dumps({"review": {"rounds": rounds}}))
    if merged:
        git(repo, "merge", "-q", "--no-edit", "origin/main")
    commit(repo, "a")

    def fix() -> None:
        trunk(tmp_path, repo, json.dumps({"review": {"rounds": 4}}))
        if merged:
            git(repo, "merge", "-q", "--no-edit", "origin/main")

    refuses_cleanly(repo, "code", [
        "✗ review.rounds on origin/main isn't a whole number of 0 or more",
        "  Fix it in wfctl.json on origin/main.",
    ], fix)


def test_a_clone_with_no_default_branch_stops_the_review(repo: Path) -> None:
    """C24. wfctl then takes the trunk's name from the branch's own
    `wfctl.json`, which can name a local branch that asks for one reviewer."""
    loose_trunk(repo)
    no_origin_head(repo)

    refuses_cleanly(repo, "code", [
        "✗ no default branch on origin to read the setting from; "
        "run git remote set-head origin --auto",
    ], lambda: set_head(repo))


def test_a_clone_that_fetches_only_some_branches_stops_the_review(repo: Path) -> None:
    """C25. A clone made with `--single-branch` has an `origin/HEAD` that names
    whichever branch it cloned."""
    loose_trunk(repo)
    git(repo, "config", "remote.origin.fetch", "+refs/heads/main:refs/remotes/origin/main")

    def fix() -> None:
        git(repo, "config", "remote.origin.fetch", "+refs/heads/*:refs/remotes/origin/*")
        git(repo, "fetch", "-q")

    refuses_cleanly(repo, "code", [
        "✗ origin doesn't fetch every branch, so its default branch can't be trusted; "
        "run git config remote.origin.fetch '+refs/heads/*:refs/remotes/origin/*' and git fetch",
    ], fix)


def test_a_trunk_only_this_clone_has_stops_the_review(tmp_path: Path, repo: Path) -> None:
    """C56. `main` names `develop`, and only a local branch has that name. An
    agent can commit a weaker `wfctl.json` there without pushing anything."""
    trunk(tmp_path, repo, json.dumps({"trunk": "develop"}))
    git(repo, "branch", "develop", "main")
    commit(repo, "a")

    def fix() -> None:
        git(tmp_path / "origin.git", "branch", "develop", "main")
        git(repo, "fetch", "-q", "origin")

    refuses_cleanly(repo, "code", [
        "✗ wfctl.json on origin/main sets trunk to develop, but this clone has no origin/develop",
        "  Run git fetch origin. If origin has no develop branch, fix trunk in wfctl.json on "
        "origin/main.",
    ], fix)


@pytest.mark.parametrize("named", [None, "637-other"])
def test_a_clone_that_calls_the_branch_under_review_the_default_stops_the_review(
    repo: Path, monkeypatch: pytest.MonkeyPatch, named: str | None,
) -> None:
    """C57. The branch then supplies `main`'s settings. `WFCTL_BRANCH` renames
    the branch wfctl records, so the check looks at the one checked out."""
    loose_trunk(repo)
    git(repo, "push", "-q", "origin", "637-x")
    git(repo, "symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/637-x")
    if named:
        monkeypatch.setenv("WFCTL_BRANCH", named)

    refuses_cleanly(repo, "code", [
        "✗ this clone says origin's default branch is 637-x, the branch under review",
        "  Run git remote set-head origin --auto. If origin's default branch really is this "
        "one, review from another branch.",
    ], lambda: set_head(repo))


def test_a_repository_with_no_origin_stops_the_review(tmp_path: Path, repo: Path) -> None:
    """C62. The advice for a narrow fetch would fail here, since there's no
    remote to configure."""
    commit(repo, "a")
    git(repo, "remote", "remove", "origin")

    def fix() -> None:
        git(repo, "remote", "add", "origin", str(tmp_path / "origin.git"))
        git(repo, "fetch", "-q", "origin")
        set_head(repo)

    refuses_cleanly(repo, "code", [
        "✗ this clone has no remote named origin, so wfctl can't tell which branch is the trunk",
        "  Add it with git remote add origin <url>, then run git fetch origin and "
        "git remote set-head origin --auto.",
    ], fix)


@pytest.mark.parametrize("broken", ["no origin/HEAD", "no origin"])
def test_the_other_commands_still_work_in_a_clone_wfctl_cant_trust(
    tmp_path: Path, repo: Path, broken: str,
) -> None:
    """C71. They start nothing, and a user fixing the clone still needs to see
    the panel and save a report from a run that already started."""
    commit(repo, "a")
    start()
    if broken == "no origin":
        git(repo, "remote", "remove", "origin")
    else:
        no_origin_head(repo)

    for command in (("review", "groups"), ("config", "review")):
        shown = run(*command)
        assert shown.exit_code == 0, shown.output
        assert "code      code-review         c1 c2 c3 claude" in shown.output
    source = tmp_path / "r.md"
    source.write_text(report(git(repo, "rev-parse", "HEAD")))
    relayed = run("relay", "c1", "--reason", "write denied", "--from", str(source))
    assert relayed.exit_code == 0, relayed.output


@pytest.mark.parametrize(("broken", "signs_off"), [
    ({"rounds": "four"}, True),
    ([], False),
])
def test_the_recovery_from_mains_broken_settings_is_the_documented_one(
    tmp_path: Path, repo: Path, monkeypatch: pytest.MonkeyPatch, broken: object, signs_off: bool,
) -> None:
    """The steps under "Releasing" in `AGENTS.md`. With an invalid round limit, a
    sign-off lets the fixing PR through. With a broken `review` key, the sign-off
    refuses too and the check fails even on the PR that fixes it, so the
    maintainer takes the check off the ruleset for that merge."""
    monkeypatch.setattr("wfctl.cli._at_terminal", lambda: True)
    trunk(tmp_path, repo, json.dumps({"review": broken}))
    git(repo, "merge", "-q", "--no-edit", "origin/main")
    head = commit(repo, "wfctl.json", json.dumps({"review": {"rounds": 4}}))
    assert run("review", "start", "code").exit_code == 1

    signed = run("review", "sign-off", input=f"{head[:7]}\n")
    checked = run("check", "reviews", "--base", "main")

    assert (signed.exit_code == 0) is signs_off, signed.output
    assert (checked.exit_code == 0) is signs_off, checked.output
