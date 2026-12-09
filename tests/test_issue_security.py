"""`wfctl issue create|comment|edit --security` files only where the trunk allows it (#1057).

The cases follow the threat model in
`docs/architecture/security-findings-filing-opt-in.md`. Each refusal is checked
by confirming the fake backend never ran, since a non-zero exit also comes back
from a backend that ran and failed.
"""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest
from typer.testing import CliRunner

from tests.test_review import commit, git, push_to_main, review_repo
from wfctl import _review
from wfctl.cli import app

_SETTING_LINE = (
    "  Security findings are filed only where the trunk's wfctl.json sets "
    '"file_security_findings": true.'
)
_DONE = {"create": "not filed", "comment": "not commented", "edit": "not edited"}
_ARGS = {
    "create": ["create", "--title", "t", "--body", "b"],
    "comment": ["comment", "12", "--body", "b"],
    "edit": ["edit", "12", "--title", "t", "--body", "b"],
}


@pytest.fixture
def repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A clone on a feature branch whose `origin/HEAD` names `main`, with a
    backend that appends its arguments to `ran.log` on every call."""
    repo = review_repo(tmp_path, monkeypatch)
    monkeypatch.setenv("NO_COLOR", "1")
    monkeypatch.setenv("WFCTL_STATE_DIR", str(tmp_path / "state"))
    monkeypatch.chdir(repo)
    (repo / ".wf-skills-manifest.json").write_text(json.dumps({"tracker": "fake"}))
    trackers = repo / ".agents" / "trackers"
    trackers.mkdir(parents=True)
    argv = ["sh", "-c", f'echo "$*" >> {tmp_path / "ran.log"}', "fake"]
    (trackers / "fake.json").write_text(json.dumps({"verbs": {
        "create": [*argv, "{title}", "{body}"],
        "comment": [*argv, "{id}", "{body}"],
        "edit": [*argv, "{id}", "{field}", "{value}"],
        "label": [*argv, "{id}"],
        "close": [*argv, "{id}"],
        "view": argv, "list": argv, "start": argv, "stop": argv,
    }}))
    return repo


def _calls(tmp_path: Path) -> list[str]:
    log = tmp_path / "ran.log"
    return log.read_text().splitlines() if log.exists() else []


def _issue(*args: str) -> tuple[int, list[str]]:
    result = CliRunner().invoke(app, ["issue", *args])
    return result.exit_code, result.output.splitlines()


def _no_origin_head(tmp_path: Path, repo: Path) -> None:
    git(repo, "symbolic-ref", "--delete", "refs/remotes/origin/HEAD")


def _branch_turns_it_on(tmp_path: Path, repo: Path) -> None:
    push_to_main(tmp_path, repo, "wfctl.json", '{"file_security_findings": false}')
    commit(repo, "wfctl.json", '{"file_security_findings": true}')


def _default_branch_is_the_branch(tmp_path: Path, repo: Path) -> None:
    """The branch turns the setting on, is pushed, and `origin/HEAD` is moved to
    it. `origin` still fetches every branch, so only the branch check refuses."""
    push_to_main(tmp_path, repo, "wfctl.json", '{"file_security_findings": false}')
    commit(repo, "wfctl.json", '{"file_security_findings": true}')
    git(repo, "push", "-q", "origin", "637-x")
    git(repo, "remote", "set-head", "origin", "637-x")


def _default_branch_names_another_trunk(tmp_path: Path, repo: Path) -> None:
    """E4, with the branch's `wfctl.json` declaring a local branch `x` as the
    trunk, and `x` turning the setting on. The trunk is then `x`, not the
    branch checked out, so a check that compares only the trunk lets it
    through, although the agent wrote every file the setting came from."""
    push_to_main(tmp_path, repo, "wfctl.json", '{"file_security_findings": false}')
    commit(repo, "wfctl.json", '{"file_security_findings": true}')
    git(repo, "branch", "x")
    commit(repo, "wfctl.json", '{"trunk": "x"}')
    git(repo, "push", "-q", "origin", "637-x")
    git(repo, "remote", "set-head", "origin", "637-x")


def _detached_on_the_branch(tmp_path: Path, repo: Path) -> None:
    """E4 with HEAD detached, so `git branch --show-current` prints nothing and
    there is no branch name to compare the trunk with."""
    _default_branch_is_the_branch(tmp_path, repo)
    git(repo, "checkout", "-q", "--detach")


def _trunk_checkout(tmp_path: Path, repo: Path) -> None:
    """The trunk turns the setting on, and the clone has `main` checked out.
    That has the same shape as E4, so it's refused too."""
    push_to_main(tmp_path, repo, "wfctl.json", '{"file_security_findings": true}')
    git(repo, "checkout", "-q", "main")
    git(repo, "merge", "-q", "--ff-only", "origin/main")


def _narrow_fetch(tmp_path: Path, repo: Path) -> None:
    """`origin/HEAD` is set, but `origin` fetches only `main`, so its default
    branch isn't trusted, and `set-head --auto` wouldn't change that."""
    push_to_main(tmp_path, repo, "wfctl.json", '{"file_security_findings": true}')
    git(repo, "config", "remote.origin.fetch", "+refs/heads/main:refs/remotes/origin/main")


def _trunk_sets(value: object):  # type: ignore[no-untyped-def]
    def arrange(tmp_path: Path, repo: Path) -> None:
        push_to_main(tmp_path, repo, "wfctl.json", json.dumps({"file_security_findings": value}))
    return arrange


_REFUSED = [
    # I1: off or missing on the trunk.
    pytest.param(_trunk_sets(False), "file_security_findings isn't true on origin/main",
                 id="I1-off"),
    pytest.param(lambda t, r: push_to_main(t, r, "wfctl.json", '{"verify": []}'),
                 "file_security_findings isn't true on origin/main", id="I1-missing-key"),
    pytest.param(lambda t, r: None,
                 "file_security_findings isn't true on origin/main", id="I1-no-file"),
    # I2: anything other than `true`.
    pytest.param(_trunk_sets("yes"),
                 "file_security_findings on origin/main must be true or false", id="I2-string"),
    pytest.param(_trunk_sets(1),
                 "file_security_findings on origin/main must be true or false", id="I2-number"),
    pytest.param(_trunk_sets([True]),
                 "file_security_findings on origin/main must be true or false", id="I2-list"),
    # I3: the trunk's file can't be read, or there's no trunk to read it from.
    pytest.param(lambda t, r: push_to_main(t, r, "wfctl.json", "{not json"),
                 "can't read wfctl.json on origin/main (", id="I3-unparseable"),
    pytest.param(_no_origin_head,
                 "no default branch on origin to read the setting from; "
                 "run git remote set-head origin --auto", id="I3-no-origin-head"),
    pytest.param(_narrow_fetch,
                 "origin doesn't fetch every branch, so its default branch can't be trusted; "
                 "run git config remote.origin.fetch '+refs/heads/*:refs/remotes/origin/*' "
                 "and git fetch", id="I3-narrow-fetch"),
    # E1: the branch turns it on, and the trunk doesn't.
    pytest.param(_branch_turns_it_on,
                 "file_security_findings isn't true on origin/main", id="E1-branch-on"),
    # E4: the default branch is moved to the branch checked out, which turns it on.
    pytest.param(_default_branch_is_the_branch,
                 "the trunk, 637-x, is the branch checked out; "
                 "file security findings from another branch", id="E4-set-head-to-branch"),
    pytest.param(_default_branch_names_another_trunk,
                 "origin's default branch, 637-x, is the branch checked out; "
                 "file security findings from another branch", id="E4-set-head-declares-trunk"),
    pytest.param(_detached_on_the_branch,
                 "HEAD is detached; check out a branch to file a security finding",
                 id="E4-detached"),
    pytest.param(_trunk_checkout,
                 "the trunk, main, is the branch checked out; "
                 "file security findings from another branch", id="E4-trunk-checkout"),
]


@pytest.mark.parametrize("verb", ["create", "comment", "edit"])
@pytest.mark.parametrize(("arrange", "reason"), _REFUSED)
def test_a_security_finding_is_refused_unless_the_trunk_allows_it(
    tmp_path: Path, repo: Path, arrange: object, reason: str, verb: str,
) -> None:
    """I1, I2, I3, I5, E1, and E4. The `comment` and `edit` cases are I5, since a
    finding posted on the issue a search found reaches the tracker the same way
    a new issue does. The refusal names its own verb, and a refused `edit`
    writes neither field."""
    arrange(tmp_path, repo)  # type: ignore[operator]

    code, lines = _issue(*_ARGS[verb], "--security")

    assert code == 1, lines
    assert _calls(tmp_path) == []
    refusal = f"✗ {_DONE[verb]}: {reason}"
    assert any(line.startswith(refusal) for line in lines), lines
    assert lines[-1] == _SETTING_LINE


def test_an_ordinary_issue_is_filed_whatever_the_setting(
    tmp_path: Path, repo: Path,
) -> None:
    """L1. Without `--security`, nothing reads the trunk, so a repository that
    never turned the setting on files ordinary issues as it did before."""
    push_to_main(tmp_path, repo, "wfctl.json", '{"file_security_findings": false}')

    code, lines = _issue(*_ARGS["create"])

    assert code == 0, lines
    assert _calls(tmp_path) == ["t b"]


@pytest.mark.parametrize("verb", ["create", "comment", "edit"])
def test_a_security_finding_is_filed_where_the_trunk_turns_it_on(
    tmp_path: Path, repo: Path, verb: str,
) -> None:
    """L2. One check covers both of `edit`'s fields, so both are written."""
    push_to_main(tmp_path, repo, "wfctl.json", '{"file_security_findings": true}')

    code, lines = _issue(*_ARGS[verb], "--security")

    assert code == 0, lines
    assert _calls(tmp_path) == {
        "create": ["t b"], "comment": ["12 b"], "edit": ["12 title t", "12 body b"],
    }[verb]


@pytest.mark.parametrize("args", [
    ["label", "1", "--action", "add", "--label", "x"],
    ["close", "1", "--comment", "x"],
])
def test_security_on_a_verb_that_files_no_finding_is_a_usage_error(
    tmp_path: Path, repo: Path, args: list[str],
) -> None:
    """C37. The skill never labels or closes an issue with a finding, so
    `--security` there is a mistake. Accepting it would make it look as if a
    check ran."""
    push_to_main(tmp_path, repo, "wfctl.json", '{"file_security_findings": true}')

    code, lines = _issue(*args, "--security")

    assert code == 2, lines
    assert _calls(tmp_path) == []


@pytest.mark.parametrize("error", [
    pytest.param(lambda: _review.ReviewError("git ls-tree failed: fatal: bad object"), id="git-fails"),
    pytest.param(lambda: subprocess.TimeoutExpired(["git"], 15), id="git-times-out"),
])
def test_a_trunk_git_cannot_read_refuses_the_finding(
    tmp_path: Path, repo: Path, monkeypatch: pytest.MonkeyPatch, error: object,
) -> None:
    """The contract's last row. A gate that can't read the setting has no
    answer, and filing anyway would let the finding through on an error."""
    push_to_main(tmp_path, repo, "wfctl.json", '{"file_security_findings": true}')

    def fail(*args: object, **kwargs: object) -> object:
        raise error()  # type: ignore[operator]

    monkeypatch.setattr(_review, "review_trunk", fail)

    code, lines = _issue(*_ARGS["create"], "--security")

    assert code == 1, lines
    assert _calls(tmp_path) == []
    assert lines[0].startswith("✗ not filed: "), lines
    assert lines[-1] == _SETTING_LINE
