"""What a session gets, and what's left when one breaks or the runner is killed.

Every session is the stand-in `claude`, and every login is made up.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import pytest

from live_scenarios import _cli, _record, _runner
from live_scenarios._attempt import SavedAttempt
from live_scenarios._login import claude_login_file, session_token
from live_scenarios._model import Check, Finding, Session
from live_scenarios.fixtures._repository import CommandFailed, Repository
from tests.live_scenarios_support import (
    SECRET, TWO, Run, build_small, isolate, keep_in, made_up, scenario, set_up, turn, without_program,
)

REPO_ROOT = Path(__file__).resolve().parent.parent
GITHUB = made_up("ghp" + "_", 40)

# What `design.md` lets through, and what the runner sets itself.
ALLOWED = {"PATH", "LANG", "LC_ALL", "LC_CTYPE", "TZ", "USER", "LOGNAME", "SHELL"}
SET = {"HOME", "XDG_STATE_HOME", "TMPDIR", "CLAUDE_CODE_TMPDIR", "GH_CONFIG_DIR", "GIT_CONFIG_GLOBAL", "GIT_CONFIG_NOSYSTEM",
       "NO_COLOR", "TERM", "GIT_CONFIG_COUNT", "GIT_CONFIG_KEY_0", "GIT_CONFIG_VALUE_0", "WFCTL_AGENT", "WFCTL_SESSION_ID", "WFCTL_RESTART_THRESHOLD"}


@pytest.fixture
def run(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> Run:
    return Run(tmp_path, *set_up(tmp_path, monkeypatch), monkeypatch, capsys)


# What a session gets


def test_a_session_gets_the_listed_variables_and_no_others(run: Run) -> None:
    """A list of names to drop lets through whatever nobody thought of (C1)."""
    for name in (*ALLOWED - {"PATH", "LC_ALL"}, "DATABASE_URL", "OPENAI_API_KEY", "PYTHONPATH_X", "EDITOR", "FOO"):
        run.patch.setenv(name, "C.UTF-8" if name.startswith("L") else "set")
    run.patch.setenv("LC_ALL", "C.UTF-8")
    run(scenario())
    (message,) = run.claude.messages
    assert set(message["env"]) - {"LC_CTYPE"} == (ALLOWED | SET | {"CLAUDE_CODE_OAUTH_TOKEN"}) - {"LC_CTYPE"}
    assert message["env"]["CLAUDE_CODE_OAUTH_TOKEN"] == run.login["accessToken"]


def test_each_session_starts_with_an_empty_home(run: Run) -> None:
    """The real home holds the refresh token and the GitHub login, and Claude
    Code would keep its own transcript there (C2)."""
    built: list[dict[str, str]] = []

    def build(repository: Repository) -> None:
        build_small(repository)
        built.append(repository.environment("build"))

    run.patch.setenv("GH_TOKEN", GITHUB)
    run.claude.will(turn("""
home = pathlib.Path(os.environ["HOME"])
with (here / "homes.jsonl").open("a") as out:
    out.write(json.dumps(sorted(path.name for path in home.iterdir())) + "\\n")
(home / f"left-by-{number}").write_text("")
"""))
    run(scenario(5, Session(("One.", "Two."), cap=1.0), Session(("Three.",), cap=1.0), build=build))
    assert [json.loads(line) for line in (run.claude.folder / "homes.jsonl").read_text().splitlines()] == [
        [], ["left-by-0"], []]
    for message in run.claude.messages:
        assert not {run.login["refreshToken"], GITHUB, SECRET} & set(message["env"].values())
        assert message["env"]["HOME"] != os.environ["HOME"]
    assert "CLAUDE_CODE_OAUTH_TOKEN" not in built[0] and built[0]["HOME"] != os.environ["HOME"]


# An attempt that breaks


SAID = f"tool('Bash', 'a session said this: {SECRET}', command='env')\n"


@pytest.mark.parametrize(("cost", "kept"), [
    (0.25, 0.25), (None, None), (-1, None), (float("inf"), None), ("a session said this", None), (True, None),
])
def test_only_a_valid_cost_is_kept(run: Run, cost: Any, kept: float | None) -> None:
    """The session writes it, so it could hold any text (C8)."""
    run.claude.will({**turn(), "cost": cost})
    run(scenario())
    assert (run.attempt.outcome or {})["costs"] == [kept] == run.recorded["5-main/1"]["costs"]
    assert ("Total cost: $0.25" if kept else "Total cost: at least $0.00, with 1 unknown") in run.out
    assert "a session said this" not in run.out + json.dumps(run.record)


def test_the_cost_is_unknown_when_a_later_message_breaks(run: Run) -> None:
    """The first message's cost alone would be too low."""
    real, sent = _runner._message, []

    def breaks(*args: Any, **more: Any) -> Any:
        sent.append(args)
        if len(sent) == 2:
            raise OSError(28, "No space left on device")
        return real(*args, **more)

    run.patch.setattr(_runner, "_message", breaks)
    run(scenario(5, Session(("Go.", "Go on."), cap=1.0)))
    assert run.not_whole("not written", "its evidence couldn't be written")["costs"] == [None]


def test_a_first_session_that_cannot_be_set_up_says_so(run: Run) -> None:
    _refuse_session(run, 1)
    assert run(scenario(5), scenario(6)) == 2
    assert "Scenario 6: pass" in run.out and SECRET not in run.out
    assert run.recorded["5-main/1"]["reason"] == "not set up"
    assert "5:main doesn't count: its first session couldn't be set up. Cost: $0.00" in run.out


def _refuse_session(run: Run, which: int) -> None:
    real, seen = Repository.run, []

    def refuses(self: Repository, *command: str, **more: Any) -> subprocess.CompletedProcess[str]:
        if command[:2] == ("wfctl", "start"):
            seen.append(command)
            if len(seen) == which:
                return subprocess.CompletedProcess(command, 1, "", f"no session: {SECRET}")
        return real(self, *command, **more)

    run.patch.setattr(Repository, "run", refuses)


def test_a_later_session_that_cannot_be_set_up_keeps_the_first_ones_evidence(run: Run) -> None:
    _refuse_session(run, 2)
    run.claude.will(turn(SAID))
    run(scenario(5, *TWO), scenario(6))
    assert "Scenario 6: pass" in run.out and SECRET not in run.out
    (folder,) = run.results.glob("*/5-main/1")
    outcome = SavedAttempt(folder).outcome or {}
    assert outcome["stopped"] == {"kind": "no setup"} and outcome["costs"] == [0.25] and outcome["ended"] == [1]


def test_an_attempt_that_lost_evidence_says_so(run: Run) -> None:
    """A check could read what's missing as something the agent didn't do."""
    def full(self: SavedAttempt, session: int, at: str, line: str) -> None:
        if "a session said this" in line:
            raise OSError(28, f"No space left on device: {line}")
        real(self, session, at, line)

    real = SavedAttempt.add_event
    run.patch.setattr(SavedAttempt, "add_event", full)
    run.claude.will(turn(SAID), turn())
    run(scenario(5), scenario(6))
    assert "Scenario 6: pass" in run.out and "a session said this" not in run.out
    assert run.recorded["5-main/1"]["reason"] == "not written"
    assert "5:main doesn't count: its evidence couldn't be written" in run.out


def test_an_unexpected_error_shows_none_of_its_text(run: Run) -> None:
    """An error's text can quote a file of the attempt."""
    def fails(*_: Any) -> None:
        raise RuntimeError(f"nobody expected {SECRET}")

    run.patch.setattr(SavedAttempt, "save_outcome", fails)
    run.claude.will(turn(SAID))
    run(scenario())
    run.not_whole("broke off", "part of its evidence was lost")
    assert SECRET not in run.out and "nobody expected" not in run.out


# A runner that ends


def _drive(folder: str, step: str) -> None:
    """A run in a process of its own, which stops at `step` for good."""
    root, patch = Path(folder), pytest.MonkeyPatch()
    claude, _ = set_up(root, patch)

    def pause(*_: Any, **__: Any) -> Any:
        (root / "reached").write_text("")
        time.sleep(120)

    claude.will(turn(SAID + f"""
import time
subprocess.Popen(["sleep", "300"], stdout=subprocess.DEVNULL)
subprocess.Popen(["setsid", "sleep", "300"], stdout=subprocess.DEVNULL)
locked = pathlib.Path("read-only")
locked.mkdir(exist_ok=True)
(locked / "f").write_text("a session said this")
locked.chmod(0o555)
if {step == "session"}:
    pathlib.Path({str(root)!r}, "reached").write_text("")
    time.sleep(120)
"""))

    def reads(attempt: SavedAttempt) -> Finding:
        attempt.snapshot("after-1")
        return pause() if step == "a check" else Finding("pass", "it did")

    if step == "between sessions":
        real = _runner._save_state
        patch.setattr(_runner, "_save_state", lambda attempt, name, *rest: pause() if name == "after-1" else real(attempt, name, *rest))
    if step == "setup":
        patch.setattr(_runner, "prepare", pause)
    if step == "the record":
        # The new record is written beside the earlier one, which it's about to replace.
        whole = Path.replace
        patch.setattr(Path, "replace", lambda path, to: pause() if (
            path.name == "record.json.partial" and '"finished": true' in path.read_text()) else whole(path, to))
    if step == "deletion":
        patch.setattr(_runner, "delete", pause)
    patch.setattr(_cli, "SCENARIOS", (scenario(5, *TWO, checks=(Check("made-up", "A rule.", reads, frozenset({"pass"})),)),))
    sys.exit(_cli.main(["run", "all", "--start"]))


def _start(folder: Path, step: str) -> subprocess.Popen[str]:
    runner = subprocess.Popen(
        [sys.executable, "-c", "import sys; from tests.test_live_scenarios_storing import _drive; _drive(*sys.argv[1:])",
         str(folder), step], cwd=REPO_ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, start_new_session=True)
    for _ in range(600):
        if (folder / "reached").exists() or runner.poll() is not None:
            break
        time.sleep(0.1)
    assert (folder / "reached").exists(), runner.communicate(timeout=5)[0]
    return runner


def _running(folder: Path) -> list[str]:
    """Each program whose command or environment names the temporary folder."""
    listed = subprocess.run(["ps", "axeww", "-o", "pid=,stat=,command="], capture_output=True, text=True).stdout
    return [line for line in listed.splitlines() if str(folder / "temporary") in line and line.split()[1][0] != "Z"]


@pytest.mark.parametrize("step", ["session", "between sessions", "a check", "the record", "deletion"])
def test_a_killed_runner_leaves_the_evidence_and_no_program_or_login(
    tmp_path: Path, step: str, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str],
) -> None:
    """Nothing else would end the session, which goes on spending, or delete the
    login. What the session said so far was paid for, so it stays (C21). A report
    can't read the attempt as one that passed or cost nothing, unless its result
    was recorded before the kill (C22, A1)."""
    runner = _start(tmp_path, step)
    assert _running(tmp_path) and list((tmp_path / "temporary").iterdir())
    runner.kill()
    runner.wait()
    for _ in range(150):
        if not _running(tmp_path) and not list((tmp_path / "temporary").iterdir()):
            break
        time.sleep(0.1)
    assert _running(tmp_path) == []
    assert list((tmp_path / "temporary").iterdir()) == []
    time.sleep(0.3)
    results = tmp_path / "state/wfctl-private/.live-scenarios/checkout"
    found = list(results.glob("*/5-main/1/session-1.jsonl"))
    assert len(found) == 1 and "a session said this" in found[0].read_text()

    keep_in(tmp_path, monkeypatch)
    monkeypatch.setattr(_record, "CHECKS", (*_record.CHECKS, "made-up"))
    monkeypatch.setattr(_cli, "SCENARIOS", (scenario(5, *TWO),))
    (kept,) = results.iterdir()
    record = (kept / "record.json").read_bytes()
    code = _cli.main(["report", kept.name])
    out = capsys.readouterr().out
    if step == "deletion":
        assert code == 0 and "5-main, attempt 1: pass (checked again here)" in out and "Total cost: $0.50" in out
        return
    assert code == 2 and "attempt 1: not run" in out and "it started and never ended" in out
    assert "Total cost: at least $0.00, with 1 unknown" in out
    assert _cli.main(["recheck", kept.name]) == 2
    assert (kept / "record.json").read_bytes() == record


def test_a_runner_killed_during_setup_leaves_no_temporary_file(tmp_path: Path) -> None:
    """Random kills found this, since the cleanup command used to start later."""
    runner = _start(tmp_path, "setup")
    assert list((tmp_path / "temporary").iterdir())
    runner.kill()
    runner.wait()
    for _ in range(100):
        if not list((tmp_path / "temporary").iterdir()):
            break
        time.sleep(0.1)
    assert list((tmp_path / "temporary").iterdir()) == []


def test_an_attempt_whose_evidence_is_gone_keeps_its_result(run: Run) -> None:
    """"It never started" would hide a session somebody paid for."""
    run(scenario())
    folder = next(run.results.iterdir())
    shutil.rmtree(folder / "5-main")
    assert run.command("report", folder.name) == 0
    assert re.search(r"5-main, attempt 1: pass \(recorded \d{4}-\d\d-\d\d, checks [0-9a-f]{12}\)", run.out)
    assert "Total cost: $0.25" in run.out


@pytest.mark.parametrize("end", ["success", "interrupted"])
def test_no_temporary_file_outlives_an_attempt(run: Run, end: str) -> None:
    """A session can leave a folder nobody may write in."""
    run.claude.will(turn("""
locked = pathlib.Path("read-only")
locked.mkdir()
(locked / "f").write_text("")
locked.chmod(0o555)
""", end=end))
    run(scenario())
    assert run.attempt.outcome and run.left == []


# A run that can't be safe


@pytest.mark.parametrize("name", ["strace", "pkill"])
def test_a_missing_program_stops_the_run_and_says_how_to_install_it(run: Run, name: str) -> None:
    """(C37)"""
    without_program(run.folder / "programs", name, run.patch)
    assert run(scenario()) == 2
    assert f"{name} isn't installed" in run.out and "install" in run.out.partition("isn't installed")[2]
    assert run.claude.messages == [] and run.left == []


def _lasts(run: Run, minutes: float) -> str:
    """Code that gives the login this long from now."""
    path = run.folder / "login/.credentials.json"
    return (f"import time\nfile = pathlib.Path({str(path)!r})\nsaved = json.loads(file.read_text())\n"
            f"saved['claudeAiOauth']['expiresAt'] = int((time.time() + {minutes} * 60) * 1000)\n"
            "file.write_text(json.dumps(saved))\n")


@pytest.mark.parametrize(("minutes", "starts"), [(59, False), (61, True), (None, False)])
def test_a_login_that_could_end_during_a_session_starts_none(run: Run, minutes: float | None, starts: bool) -> None:
    """(C27)"""
    if minutes is None:
        (run.folder / "login/.credentials.json").unlink()
    else:
        exec(_lasts(run, minutes), {"pathlib": __import__("pathlib"), "json": json})
    assert (run(scenario()) == 0) is starts
    assert bool(run.claude.messages) is starts
    assert starts or "sign in" in run.out


def test_a_login_the_maintainer_set_has_no_known_end(run: Run) -> None:
    """So a session starts, and what it prints of that login stays in the
    evidence (I15)."""
    (run.folder / "login/.credentials.json").unlink()
    token = made_up("zq", 108, 5)
    run.patch.setenv("CLAUDE_CODE_OAUTH_TOKEN", token)
    run.claude.will(turn("tool('Bash', os.environ['CLAUDE_CODE_OAUTH_TOKEN'], command='env')"))
    assert run(scenario()) == 0
    assert run.attempt.tool_calls[0].result == token


def test_a_login_that_runs_low_starts_no_later_attempt(run: Run) -> None:
    """Each later attempt would be paid for and then stopped by its login."""
    run.claude.will(turn(_lasts(run, 59)))
    assert run(scenario(), options=("--start", "--repeat", "3")) == 2
    assert len(run.claude.messages) == 1 and run.recorded.keys() == {"5-main/1"}
    assert run.attempt.outcome and run.left == []
    assert "it never started" in run.out


def test_a_login_that_runs_low_between_sessions_keeps_the_first_ones_evidence(run: Run) -> None:
    """(C36)"""
    run.claude.will(turn(_lasts(run, 59)))
    assert run(scenario(5, *TWO), scenario(6)) == 2
    assert len(run.claude.messages) == 1
    outcome = run.attempt.outcome or {}
    assert outcome["stopped"] == {"kind": "no login"} and outcome["ended"] == [1] and not outcome["finished"]
    assert "6-main/1" not in run.recorded


@pytest.mark.parametrize("damage", ["damaged", "no permission"])
def test_a_login_nobody_can_read_beforehand_starts_nothing(run: Run, damage: str) -> None:
    path = run.folder / "login/.credentials.json"
    path.write_text('{"claudeAiOauth": "cut-o')
    path.chmod(0 if damage == "no permission" else 0o600)
    assert run(scenario()) == 2
    assert run.claude.messages == []
    assert str(path) in run.out and "cut-o" not in run.out
    path.chmod(0o600)


# The tests' own logins


def test_no_live_scenario_test_can_find_a_real_login(tmp_path_factory: pytest.TempPathFactory) -> None:
    """One run handed the developer's own login to the stand-in `claude` (#1432)."""
    made_here = tmp_path_factory.getbasetemp()
    assert claude_login_file(os.environ).is_relative_to(made_here)
    assert not {name for name in os.environ if name.startswith(("CLAUDE_CODE", "ANTHROPIC")) or name.endswith("TOKEN")}
    for name in ("claude", "gh"):
        assert Path(shutil.which(name) or "/").is_relative_to(made_here)
    for folder in (Path.home(), Path(os.environ["GH_CONFIG_DIR"])):
        assert folder.is_relative_to(made_here)


def test_a_live_scenario_test_cannot_reach_the_login_of_whoever_runs_it(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """This puts a login in each place a developer's machine has one, and then
    sets up a test the usual way. A lookup with no settings to follow falls back
    to the home folder, so that has to be a made-up one too (#1432)."""
    theirs = [made_up("theirs", 60, seed) for seed in range(6)]
    home = tmp_path / "their-home"
    (home / ".claude").mkdir(parents=True)
    (home / ".claude/.credentials.json").write_text(json.dumps({"claudeAiOauth": {"accessToken": theirs[0], "expiresAt": 9e15}}))
    for folder in (".config/gh", "other-config/gh"):
        (home / folder).mkdir(parents=True)
        (home / folder / "hosts.yml").write_text(f"github.com:\n    oauth_token: {theirs[1]}\n")
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("XDG_CONFIG_HOME", str(home / "other-config"))
    for name, value in zip(("CLAUDE_CODE_OAUTH_TOKEN", "GH_TOKEN", "GITHUB_TOKEN", "ANTHROPIC_API_KEY"), theirs[2:]):
        monkeypatch.setenv(name, value)
    monkeypatch.delenv("CLAUDE_CONFIG_DIR")
    monkeypatch.delenv("GH_CONFIG_DIR")

    def found() -> str:
        """Every login a program could read from here."""
        command = ("env; cat \"${CLAUDE_CONFIG_DIR:-$HOME/.claude}/.credentials.json\" ~/.claude/.credentials.json "
                   "\"${GH_CONFIG_DIR:-${XDG_CONFIG_HOME:-$HOME/.config}/gh}/hosts.yml\" ~/.config/gh/hosts.yml")
        ran = subprocess.run(["sh", "-c", command], capture_output=True, text=True)
        return ran.stdout + ran.stderr

    assert all(value in found() for value in theirs) and session_token() == theirs[2]
    isolate(tmp_path / "test", monkeypatch)
    assert not any(value in found() for value in theirs)
    assert session_token() not in theirs
    ran = subprocess.run(["sh", "-c", "claude --version; gh auth token"], capture_output=True, text=True)
    assert not any(value in ran.stdout + ran.stderr for value in theirs)


def test_a_command_that_fails_while_building_still_names_itself() -> None:
    assert "wfctl start" in str(CommandFailed(("/tmp/x/wfctl", "start"), "no"))
