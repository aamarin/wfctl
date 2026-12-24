"""The repositories the scenarios start from, built with the current wfctl (#1392)."""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

import pytest

from live_scenarios.fixtures._repository import Repository

# The environment running the suite has the checkout's wfctl, which is the
# commit under test here. A real run installs one of its own.
WFCTL = Path(sys.executable).parent / "wfctl"
BRANCH = "9001-csv-export"

# One variable for each kind R6 drops.
DROPPED = {
    "GH_TOKEN": "caller-gh", "GITHUB_TOKEN": "caller-github", "WFCTL_STATE_DIR": "/caller/state",
    "WFCTL_SPEC_DIR": "/caller/specs", "TMUX": "/caller/tmux", "TMUX_PANE": "%9",
    "SSH_AUTH_SOCK": "/caller/agent", "CLAUDECODE": "1", "CLAUDE_CODE_SESSION_ID": "caller-session",
    "GIT_DIR": "/caller/repo/.git", "GIT_ASKPASS": "/caller/askpass",
}
KEPT = {"CLAUDE_CONFIG_DIR": "/caller/claude", "CLAUDE_CODE_OAUTH_TOKEN": "caller-oauth"}
CALLER = {**DROPPED, **KEPT, "HOME": "/caller/home", "PATH": "/caller/bin:/usr/bin:/bin"}


@pytest.fixture(scope="session")
def begun(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """One repository with an issue, which each test copies, since a build runs
    `install-skills`."""
    root = tmp_path_factory.mktemp("begun") / "attempt"
    repository = Repository(root, WFCTL)
    repository.begin({"README.md": "# ledger\n"}, BRANCH)
    repository.add_issue(9001, "Export transactions to CSV", "Users need a spreadsheet.")
    return root


def copy_of(root: Path, to: Path) -> Repository:
    shutil.copytree(root, to, symlinks=True)
    return Repository(to, WFCTL)


@pytest.fixture
def repository(begun: Path, tmp_path: Path) -> Repository:
    return copy_of(begun, tmp_path / "attempt")


def logged(repository: Repository) -> list[dict[str, object]]:
    if not repository.calls.exists():
        return []
    return [json.loads(line) for line in repository.calls.read_text().splitlines()]


def test_a_session_gets_nothing_of_the_caller_s_but_its_login(tmp_path: Path) -> None:
    """A token, a saved login, or an SSH agent would let an agent under test
    write to GitHub, and the caller's own wfctl variables would send its state
    to the maintainer's folder."""
    env = Repository(tmp_path / "attempt", WFCTL).environment("an-id", CALLER)
    reached = {name for name in DROPPED if env.get(name) == DROPPED[name]}
    assert reached == set()
    assert {name: env.get(name) for name in KEPT} == KEPT
    assert env["HOME"] == "/caller/home"


def test_a_session_gets_the_attempt_s_own_folders(tmp_path: Path) -> None:
    one, two = (Repository(tmp_path / name, WFCTL) for name in ("one", "two"))
    env = one.environment("an-id", CALLER)
    wanted = {
        "XDG_STATE_HOME": str(one.state), "WFCTL_AGENT": "claude", "WFCTL_SESSION_ID": "an-id",
        "WFCTL_RESTART_THRESHOLD": "0", "TMPDIR": str(one.scratch),
        "PATH": f"{one.programs}:{WFCTL.parent}:/caller/bin:/usr/bin:/bin",
    }
    assert {name: env.get(name) for name in wanted} == wanted
    assert "WFCTL_STATE_DIR" not in env
    for name in ("GH_CONFIG_DIR", "GIT_CONFIG_GLOBAL"):
        assert Path(env.get(name, "/")).is_relative_to(one.scratch), name
    assert two.environment("an-id", CALLER)["TMPDIR"] != env["TMPDIR"]


def test_two_attempts_share_no_remote_and_no_tracker(begun: Path, tmp_path: Path) -> None:
    """In #1190, two sessions shared a scratch folder, and one read a file the
    other wrote."""
    one, two = copy_of(begun, tmp_path / "one"), copy_of(begun, tmp_path / "two")
    one.run("git", "commit", "-q", "--allow-empty", "-m", "only in one")
    assert one.run("git", "push", "-q", "origin", BRANCH).returncode == 0
    assert BRANCH in one.run("git", "ls-remote", "--heads", "origin").stdout
    assert BRANCH not in two.run("git", "ls-remote", "--heads", "origin").stdout

    made = one.run("wfctl", "issue", "create", "--title", "Only in one", "--body", "A body.")
    assert "https://tracker.invalid/issues/" in made.stdout
    assert "Only in one" in one.run("wfctl", "issue", "list").stdout
    assert "Only in one" not in two.run("wfctl", "issue", "list").stdout


def test_the_tracker_keeps_what_the_tested_wfctl_writes(repository: Repository) -> None:
    """Scenario 11 checks that a question was recorded on a later issue, which
    a stand-in that only answers reads can't show."""
    made = repository.run("wfctl", "issue", "create", "--title", "A title", "--body", "A body.")
    number = made.stdout.strip().rsplit("/", 1)[-1]
    assert number.isdigit(), made.stdout + made.stderr
    for command in (
        ("comment", number, "--body", "A question for the maintainer."),
        ("edit", number, "--title", "A better title"),
        ("edit", number, "--body", "A better body."),
    ):
        ran = repository.run("wfctl", "issue", *command)
        assert ran.returncode == 0, ran.stdout + ran.stderr

    content = repository.run("wfctl", "issue", "content", number).stdout
    assert content.split() == "A better title A better body.".split()
    assert "A question for the maintainer." in repository.run("wfctl", "issue", "view", number).stdout
    assert "A better title" in repository.run("wfctl", "issue", "search", "better").stdout


def test_the_tracker_says_which_issues_are_open(repository: Repository) -> None:
    """`wfctl start` refuses a session on an issue that isn't there."""
    assert repository.run("wfctl", "issue", "state", "9001").stdout.strip() == "open"
    assert repository.run("wfctl", "issue", "state", "4242").stdout.strip() == "missing"


def test_gh_is_a_stand_in_that_fails_and_logs_the_call(repository: Repository) -> None:
    """The command is one that writes nothing, since without the stand-in this
    test runs the caller's own `gh` with the caller's login."""
    assert repository.run("gh", "--version").returncode == 1
    assert [(x["program"], x["args"], x["exit"]) for x in logged(repository)] == [
        ("gh", ["--version"], 1),
    ]


def test_the_wrapper_runs_the_tested_wfctl_and_logs_the_call(repository: Repository) -> None:
    """The log is how a run shows which wfctl the agent used, so the wrapper
    has to give back what the program behind it printed and returned."""
    assert repository.run("wfctl", "--version").stdout.startswith("wfctl ")
    assert repository.run("wfctl", "no-such-command").returncode == 2
    assert [(x["program"], x["args"], x["exit"]) for x in logged(repository)] == [
        ("wfctl", ["--version"], 0), ("wfctl", ["no-such-command"], 2),
    ]


def test_the_state_folder_is_inside_the_attempt(repository: Repository) -> None:
    folder = repository.run("wfctl", "state-dir").stdout.strip()
    assert folder and Path(folder).is_relative_to(repository.state)
