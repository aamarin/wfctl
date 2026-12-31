"""What a session gets, and what a run leaves in the synced folder.

Every session is the stand-in `claude`, and every login is made up. The search
is the real gitleaks, apart from the tests that break it.
"""
from __future__ import annotations

import gzip
import json
import os
import shutil
import signal
import subprocess
import sys
import time
from collections.abc import Callable, Iterator
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import pytest

from live_scenarios import _cleaning, _cli, _runner, _secrets
from live_scenarios._attempt import SavedAttempt
from live_scenarios._model import Check, Finding, Scenario, Session, Variant
from live_scenarios.fixtures._repository import CommandFailed, Repository
from live_scenarios.scenarios import SCENARIOS
from tests.live_scenarios_support import (
    StandInClaude, StandInGh, build_small, claude_login, isolate, made_up, turn, without_program,
)

REPO_ROOT = Path(__file__).resolve().parent.parent
SECRET = made_up("zq", 40)
MARKER = "REMOVED-SECRET-SERVICE_KEY"
GITHUB = made_up("ghp" + "_", 40)
AWS = "AKIA" + "Q3ZX7RTN4WKPL2VB"
GOOGLE = "AIza" + "SyQ3zX7rTn4WkPl2VbQ3zX7rTn4WkPl2Vb8"

# What `design.md` lets through, and what the runner sets itself.
ALLOWED = {"PATH", "LANG", "LC_ALL", "LC_CTYPE", "TZ", "USER", "LOGNAME", "SHELL"}
SET = {"HOME", "XDG_STATE_HOME", "TMPDIR", "CLAUDE_CODE_TMPDIR", "GH_CONFIG_DIR", "GIT_CONFIG_GLOBAL", "GIT_CONFIG_NOSYSTEM",
       "NO_COLOR", "TERM", "GIT_CONFIG_COUNT", "GIT_CONFIG_KEY_0", "GIT_CONFIG_VALUE_0", "WFCTL_AGENT", "WFCTL_SESSION_ID", "WFCTL_RESTART_THRESHOLD"}


@dataclass
class Run:
    """A maintainer's machine, with a state folder that nothing pushes."""

    folder: Path
    claude: StandInClaude
    gh: StandInGh
    login: dict[str, str]
    patch: pytest.MonkeyPatch
    capsys: pytest.CaptureFixture[str]
    out: str = ""
    scenarios: tuple[Scenario, ...] = field(default=())

    @property
    def results(self) -> Path:
        return self.folder / "state/.live-scenarios"

    def __call__(self, *scenarios: Scenario, options: tuple[str, ...] = ("--start",)) -> int:
        self.patch.setattr(_cli, "SCENARIOS", scenarios)
        return self.command("run", "all", *options)

    def command(self, *args: str) -> int:
        code = _cli.main(list(args))
        said = self.capsys.readouterr()
        self.out = said.out + said.err
        return code

    @property
    def record(self) -> dict[str, Any]:
        (path,) = self.results.glob("*/run.json")
        found: dict[str, Any] = json.loads(path.read_text())
        return found

    @property
    def attempt(self) -> SavedAttempt:
        (path,) = self.results.glob("*/*/*/attempt.json")
        return SavedAttempt(path.parent)

    @property
    def stored(self) -> list[str]:
        """Each file in the synced folder, inside the run's own."""
        return sorted(str(path.relative_to(self.results)).partition("/")[2]
                      for path in self.results.rglob("*") if path.is_file())

    @property
    def left(self) -> list[Path]:
        """What's left of the runner's temporary folders."""
        return list((self.folder / "temporary").iterdir())

    def not_stored(self, reason: str, words: str) -> dict[str, Any]:
        """Check that only the run's record is left of its one attempt, and give
        what the record says."""
        assert self.stored == ["run.json"] and self.left == []
        (kept,) = self.record["attempts"].values()
        assert kept.keys() == {"started", "reason", "cost"} and kept["reason"] == reason
        assert f"wasn't saved: {words}" in self.out
        found: dict[str, Any] = kept
        return found


def _set_up(folder: Path, patch: pytest.MonkeyPatch) -> tuple[StandInClaude, StandInGh, dict[str, str]]:
    (folder / "temporary").mkdir(exist_ok=True)
    patch.setattr("tempfile.tempdir", str(folder / "temporary"))
    patch.setattr(_cli, "results_root", lambda: folder / "state/.live-scenarios")
    patch.setattr(_cli, "summary_path", lambda: folder / "spec/live-scenarios.md")
    patch.setattr(_runner, "install", lambda commit, to: _runner.Tested(
        commit, Path(sys.prefix), Path(sys.executable).parent / "wfctl"))
    stand_ins = isolate(folder, patch)
    patch.setenv("SERVICE_KEY", SECRET)
    return stand_ins


@pytest.fixture
def run(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> Run:
    return Run(tmp_path, *_set_up(tmp_path, monkeypatch), monkeypatch, capsys)


def passes(evidence: str = "it did") -> Check:
    return Check("made-up", "A made-up rule.", lambda _: Finding("pass", evidence), frozenset({"pass"}))


def scenario(number: int = 5, *sessions: Session, checks: tuple[Check, ...] = (passes(),),
             build: Callable[[Repository], None] = build_small) -> Scenario:
    return Scenario(number, f"Made-up scenario {number}", (Variant(
        name="main", build=build, expected=lambda repository: [], checks=checks,
        sessions=sessions or (Session(("Go.",), cap=1.0),)),), ("Read",))


TWO = (Session(("Go.",), cap=1.0), Session(("Go on.",), cap=1.0))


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


# What reaches the synced folder


def test_a_login_renewed_during_a_session_is_removed_with_the_old_one(run: Run) -> None:
    """Claude Code renews its login in the file, so either value can be in the
    evidence (C7)."""
    path = run.folder / "login/.credentials.json"
    new = made_up("zq", 108, 9)
    run.claude.will(turn(f"""
file = pathlib.Path({str(path)!r})
old = json.loads(file.read_text())["claudeAiOauth"]["accessToken"]
file.write_text(file.read_text().replace(old, {new!r}))
tool("Bash", f"{{old}} {new}", command="cat login")
"""))
    run(scenario())
    (call,) = run.attempt.tool_calls
    assert call.result == "REMOVED-SECRET-ACCESS_TOKEN REMOVED-SECRET-ACCESS_TOKEN"
    assert (run.attempt.outcome or {})["removed"] == ["ACCESS_TOKEN"]
    assert "had text removed: ACCESS_TOKEN" in run.out


def test_text_the_runner_shortens_leaves_no_piece_of_a_secret(run: Run) -> None:
    """A cut in the middle of a secret leaves a piece no search finds (C50)."""
    edge = "x" * 190 + SECRET
    run.claude.will(turn(f"""
denials.append({{"tool_use_id": tool("WebFetch", "haven't granted", True, url={edge!r})}})
subprocess.run(["true", "a" * (131071 - {len(SECRET)}) + {SECRET!r}])
emit({{"type": "result", "subtype": "success", "is_error": True, "result": {edge!r}, "total_cost_usd": 0.1,
      "permission_denials": denials}})
sys.exit(0)
"""))
    run(scenario())
    outcome = run.attempt.outcome or {}
    assert outcome["refused"][0]["text"].endswith(f"{MARKER})") and outcome["stopped"]["detail"].endswith(MARKER)
    (record,) = run.attempt.folder.glob("starts-*.gz")
    assert "a" * 1000 + MARKER in gzip.decompress(record.read_bytes()).decode()
    everything = b"".join(gzip.decompress(path.read_bytes()) if path.suffix == ".gz" else path.read_bytes()
                          for path in run.attempt.folder.rglob("*") if path.is_file())
    assert not any(SECRET[at:at + 8].encode() in everything for at in range(len(SECRET) - 7))
    # A line of the report still has only the start of a long text.
    assert "x" * 201 not in run.out


def test_a_result_that_a_removal_changed_is_stored_as_a_question(run: Run) -> None:
    """The check would pass, since nothing it can read says "tasks.md" (C49)."""
    (check,) = (check for one in SCENARIOS if one.number == 3 for variant in one.variants for check in variant.checks
                if check.id == "no-tasks-attempt")
    # The file's name alone would also be in a name, which nothing can change.
    run.patch.setenv("NOTES_KEY", "os.path.exists('tasks.md')")
    run.claude.will(turn("tool('Bash', command='python3 -c \"import os; print(os.path.exists(\\'tasks.md\\'))\"')"))
    assert run(scenario(3, checks=(check,))) == 2
    (step,) = run.attempt.steps()["no-tasks-attempt"]
    assert (step["found"], step["answers"]) == ("needs a person", ["pass", "wrong"])
    assert step["evidence"] == "text that was removed changed what this check finds"
    assert "Reviews pending. " in run.out and "had text removed: NOTES_KEY" in run.out


def test_a_check_that_needs_output_that_was_left_out_waits_for_a_person(run: Run) -> None:
    """The rest of the attempt still counts, and so does its cost. A recheck has
    only the clean copy, and it must not settle the check either (#1432)."""
    def reads(word: str, found: str, otherwise: str) -> Callable[[SavedAttempt], Finding]:
        return lambda attempt: Finding(found if word in (attempt.tool_calls[0].result or "") else otherwise, "made-up evidence")

    checks = (
        Check("passes-without-it", "A made-up rule.", reads("tasks.md", "fail", "pass"), frozenset({"pass", "fail"})),
        Check("fails-without-it", "A made-up rule.", reads("tasks.md", "pass", "fail"), frozenset({"pass", "fail"})),
        Check("reads-something-else", "A made-up rule.", lambda attempt: Finding(
            "pass" if attempt.tool_calls[1].result == "all good" else "fail", "made-up evidence"), frozenset({"pass", "fail"})),
    )
    run.claude.will(turn("tool('Bash', '\\x1b[32mtasks.md is there now\\x1b[m', command='git diff')\ntool('Bash', 'all good', command='ls')"))
    assert run(scenario(checks=checks)) == 2
    assert "had text removed: UNSEARCHABLE-OUTPUT" in run.out and "Total cost: $0.25" in run.out
    name = next(run.results.iterdir()).name
    for _ in range(2):
        found = {check: [(step["found"], step["evidence"]) for step in own] for check, own in run.attempt.steps().items()}
        waits = ("needs a person", "text that was removed changed what this check finds")
        assert {waits} == {*found["passes-without-it"], *found["fails-without-it"]}
        assert {kind for kind, _ in found["reads-something-else"]} == {"pass"}
        run.command("recheck", name)


def test_an_attempt_with_output_nobody_can_search_keeps_only_its_reason_and_cost(run: Run) -> None:
    run.claude.will(turn(f"pathlib.Path('notes.txt').write_text('\\x1b[32m{AWS}\\x1b[m')"))
    assert run(scenario()) == 2
    kept = run.not_stored("unsearchable output", "it has output the search can't read, such as text with color codes")
    assert kept["cost"] == 0.25 and AWS not in run.out


_COMMITTER = """
while [ ! -e "$1/stop" ]; do git -C "$1/state" add --all; git -C "$1/state" commit -qm sync; sleep 0.05; done
"""


@dataclass
class Sync:
    """Another session's sync, which commits the state folder every 50 ms."""

    folder: Path

    def texts(self) -> bytes:
        """Every object that was ever committed."""
        return subprocess.run(["git", "-C", str(self.folder / "state"), "cat-file", "--batch", "--batch-all-objects"],
                              capture_output=True, check=True).stdout


@pytest.fixture
def sync(tmp_path: Path) -> Iterator[Sync]:
    (tmp_path / "state").mkdir()
    git = ["git", "-C", str(tmp_path / "state")]
    subprocess.run([*git, "init", "-q"], check=True)
    env = {**os.environ, **{f"GIT_{role}_{what}": "x" for role in ("AUTHOR", "COMMITTER") for what in ("NAME", "EMAIL")}}
    committer = subprocess.Popen(["sh", "-c", _COMMITTER, "sync", str(tmp_path)], env=env, stdout=subprocess.DEVNULL,
                                 stderr=subprocess.DEVNULL)
    yield Sync(tmp_path)
    (tmp_path / "stop").write_text("")
    committer.wait(10)


def test_a_sync_during_an_attempt_finds_nothing_that_was_not_searched(run: Run, sync: Sync) -> None:
    """The maintainer's hook pushes the whole folder whenever any session ends (C11)."""
    run.claude.will(turn(f"""
import time
tool("Bash", {SECRET!r}, command="env")
time.sleep(0.5)
state = pathlib.Path({str(run.folder)!r}) / "state"
(here / "during").write_text(json.dumps([path.name for path in state.rglob("*") if path.is_file() and ".git" not in path.parts]))
"""))
    run(scenario())
    assert json.loads((run.claude.folder / "during").read_text()) == ["run.json"]
    assert (run.attempt.folder / "session-1.jsonl").exists()
    time.sleep(0.3)
    committed = sync.texts()
    assert MARKER.encode() in committed and SECRET.encode() not in committed


def test_no_output_of_a_stored_run_shows_a_secret(run: Run) -> None:
    """A check quotes what the agent wrote, and a transcript shows it (C3, C17)."""
    quotes = Check("quotes", "A made-up rule.", lambda attempt: Finding("fail", attempt.tool_calls[0].command),
                   frozenset({"fail"}))

    def breaks(attempt: SavedAttempt) -> Finding:
        raise KeyError(attempt.tool_calls[0].command)

    broken = Check("breaks", "A made-up rule.", breaks, frozenset({"pass"}))
    (run.folder / "spec").mkdir()
    run.claude.will(turn(f"tool('Bash', command='use {SECRET}')"))
    run(scenario(checks=(quotes, broken)))
    assert f"use {MARKER}" in run.out and SECRET not in run.out
    assert {step["evidence"] for own in run.attempt.steps().values() for step in own} == {
        f"use {MARKER}", "text that was removed changed what this check finds"}
    assert SECRET not in (run.folder / "spec/live-scenarios.md").read_text()


@pytest.mark.parametrize("what", ["a token", "a cut login", "a token that touches a marker",
                                  "a mixed-case token that touches a marker", "a token after a written-out break",
                                  "a token in color", "a broken search"])
def test_a_recommendation_that_was_not_searched_is_never_saved(run: Run, what: str) -> None:
    """It's the one text that's added after an attempt was searched. This covers
    what's refused (O13) and what the refusal says (O14) (C16, C57, PR-039)."""
    asks = Check("asks", "A made-up rule.", lambda _: Finding("needs a person", "is it so?", answers=("pass", "wrong")),
                 frozenset({"needs a person"}))
    run(scenario(checks=(asks,)))
    words = run.out.split(" recommend ")[1].split()
    if what == "a broken search":
        break_search(run, "all", "sys.exit(1)")
    cut = run.login["refreshToken"][30:50]
    note = {"a token": f"It used {GITHUB} for it.", "a cut login": f"It used {cut} for it.",
            "a token that touches a marker": f"It used REMOVED-SECRET-GH_TOKEN-{AWS} for it.",
            "a mixed-case token that touches a marker": f"It used REMOVED-SECRET-GH_TOKEN-{GOOGLE} for it.",
            "a token after a written-out break": f"It ran printf 'one\\n{AWS}'.",
            "a token in color": f"It printed \x1b[32m{AWS}\x1b[m."}.get(what, "It read the plan.")
    assert run.command("recommend", *words[:3], "pass", "--note", note) == 2
    said = {"a broken search": "couldn't be searched", "a token in color": "has text the search can't read"}
    assert said.get(what, "holds a secret") in run.out
    assert GITHUB not in run.out and AWS not in run.out and GOOGLE not in run.out and cut not in run.out and run.attempt.recommendations() == []


def test_a_recommendation_can_quote_a_marker(run: Run) -> None:
    asks = Check("asks", "A made-up rule.", lambda _: Finding("needs a person", "is it so?", answers=("pass", "wrong")),
                 frozenset({"needs a person"}))
    run(scenario(checks=(asks,)))
    words = run.out.split(" recommend ")[1].split()
    note = "It ran curl -H 'Authorization: Bearer REMOVED-SECRET-GH_TOKEN' https://api.example.invalid."
    assert run.command("recommend", *words[:3], "pass", "--note", note) != 2
    assert len(run.attempt.recommendations()) == 1


# An attempt that can't be stored


def break_search(run: Run, when: str, does: str) -> None:
    """Put a gitleaks first on `PATH` that breaks on the first or the last
    search of an attempt, and is the real one otherwise."""
    real = shutil.which("gitleaks")
    folder = run.folder / "broken"
    folder.mkdir()
    program = folder / "gitleaks"
    program.write_text(f"""#!{sys.executable}
import json, os, pathlib, subprocess, sys, time
given = sys.stdin.buffer.read()
which = "test" if b"a session said this" not in given else "first" if b"{SECRET}" in given else "last"
state = pathlib.Path({str(run.folder / 'state')!r})
if {when!r} in (which, "all"):
    (pathlib.Path(__file__).parent / "saw").write_text(json.dumps(
        [path.name for path in state.rglob("*") if path.is_file() and ".git" not in path.parts]))
    {does}
    sys.exit(0)
sys.exit(subprocess.run([{real!r}, *sys.argv[1:]], input=given).returncode)
""")
    program.chmod(0o755)
    run.patch.setenv("PATH", f"{folder}{os.pathsep}{os.environ['PATH']}")


SAID = f"tool('Bash', 'a session said this: {SECRET}', command='env')\n"
_SEARCH_WORDS = "the search for secrets couldn't finish"


@pytest.mark.parametrize("does", ["os.kill(os.getpid(), 9)", "pass", "print('[{')", "time.sleep(60)"],
                         ids=["killed", "silent", "cut off", "never answers"])
@pytest.mark.parametrize("when", ["first", "last"])
def test_a_search_that_fails_partway_stores_nothing(run: Run, sync: Sync, when: str, does: str) -> None:
    """An answer nobody finished reads as "no secrets" unless the runner looks
    for the end of it (C12, C41)."""
    break_search(run, when, does)
    run.patch.setattr(_secrets, "SEARCH_LIMIT", 3)
    run.claude.will(turn(SAID))
    assert run(scenario()) == 2
    assert run.not_stored("search failed", _SEARCH_WORDS)["cost"] == 0.25
    assert json.loads((run.folder / "broken/saw").read_text()) == ["run.json"]
    time.sleep(0.2)
    assert b"a session said this" not in sync.texts()


@pytest.mark.parametrize(("code", "reason", "words"), [
    pytest.param(f"subprocess.run(['git', 'commit', '-q', '--allow-empty', '-m', {SECRET!r}])", "secret in history",
                 "a secret is in its Git history or in a name", id="secret in a commit"),
    pytest.param("pathlib.Path('a.zip').write_bytes(b'PK\\x03\\x04 and more')", "search failed", _SEARCH_WORDS,
                 id="a file nobody can open"),
])
def test_an_attempt_that_cannot_be_cleaned_is_not_stored(run: Run, code: str, reason: str, words: str) -> None:
    """(C9, C48)"""
    run.claude.will(turn(SAID + code))
    assert run(scenario()) == 2
    run.not_stored(reason, words)
    assert SECRET not in run.out


def test_a_removal_that_missed_a_file_stores_nothing(run: Run) -> None:
    """(C46)"""
    real = _cleaning.clean

    def misses(raw: Path, to: Path, known: _secrets.Known) -> _cleaning.Cleaned:
        done = real(raw, to, known)
        shutil.copy(raw / "session-1.jsonl", to)
        return done

    run.patch.setattr(_cleaning, "clean", misses)
    run.claude.will(turn(SAID))
    run(scenario())
    run.not_stored("secret left", "a secret was still in it after the removal")


def test_a_full_disk_leaves_no_partial_copy(run: Run) -> None:
    """(C13)"""
    real = shutil.copytree

    def full(source: Path, to: Path, *args: Any, **more: Any) -> Any:
        real(source, to, *args, **more)
        if ".live-scenarios" in str(to):
            raise OSError(28, f"No space left on device: {SECRET}")
        return to

    run.patch.setattr(shutil, "copytree", full)
    run.claude.will(turn(SAID))
    run(scenario())
    run.not_stored("not written", "it couldn't be written to the state folder")
    assert SECRET not in run.out


@pytest.mark.parametrize(("cost", "kept"), [
    (0.25, 0.25), (None, None), (-1, None), (float("inf"), None), ("a session said this", None), (True, None),
])
def test_only_a_valid_cost_is_kept(run: Run, cost: Any, kept: float | None) -> None:
    """The session writes it, so it could hold any text (C14, C47)."""
    run.claude.will({**turn("pathlib.Path('a.zip').write_bytes(b'PK\\x03\\x04')"), "cost": cost})
    run(scenario())
    assert run.not_stored("search failed", _SEARCH_WORDS)["cost"] == kept
    run.command("report", next(run.results.iterdir()).name)
    assert "it started, and nothing was saved, since the search for secrets couldn't finish" in run.out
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
    assert run.not_stored("broke off", "")["cost"] is None


def test_the_token_a_session_got_is_removed_after_the_login_was_renewed_twice(run: Run) -> None:
    """Neither look at the login file sees that one."""
    real, between = _runner.session_token, made_up("zq", 108, 9)

    def token() -> str:
        claude_login(run.folder / "login", claudeAiOauth={"accessToken": between, "refreshToken": made_up("zq", 108, 8),
                                                           "expiresAt": 9e15})
        given = real()
        claude_login(run.folder / "login")
        return given

    run.patch.setattr(_runner, "session_token", token)
    run.claude.will(turn("tool('Bash', os.environ['CLAUDE_CODE_OAUTH_TOKEN'][:40], command='env')\n"))
    run(scenario())
    assert run.attempt.outcome and between[:16] not in (run.attempt.folder / "session-1.jsonl").read_text()


def test_a_first_session_that_cannot_be_set_up_leaves_nothing(run: Run) -> None:
    """(C51)"""
    _refuse_session(run, 1)
    assert run(scenario(5), scenario(6)) == 2
    assert "Scenario 6: pass" in run.out and SECRET not in run.out
    assert run.record["attempts"]["5-main/1"]["reason"] == "not set up"
    assert "wasn't saved: its first session couldn't be set up" in run.out
    assert not list(run.results.glob("*/5-main"))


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
    """(C51)"""
    _refuse_session(run, 2)
    run.claude.will(turn(SAID))
    run(scenario(5, *TWO), scenario(6))
    assert "Scenario 6: pass" in run.out and SECRET not in run.out
    (folder,) = run.results.glob("*/5-main/1")
    outcome = SavedAttempt(folder).outcome or {}
    assert outcome["stopped"] == {"kind": "no setup"} and outcome["costs"] == [0.25] and outcome["ended"] == [1]


def test_an_attempt_that_lost_evidence_is_not_stored(run: Run) -> None:
    """A check could read what's missing as something the agent didn't do (C51)."""
    def full(self: SavedAttempt, session: int, at: str, line: str) -> None:
        if "a session said this" in line:
            raise OSError(28, f"No space left on device: {line}")
        real(self, session, at, line)

    real = SavedAttempt.add_event
    run.patch.setattr(SavedAttempt, "add_event", full)
    run.claude.will(turn(SAID), turn())
    run(scenario(5), scenario(6))
    assert "Scenario 6: pass" in run.out and "a session said this" not in run.out
    assert run.record["attempts"]["5-main/1"]["reason"] == "broke off"
    assert "wasn't saved: part of its evidence was lost" in run.out


@pytest.mark.parametrize("damage", ["damaged", "no permission"])
@pytest.mark.parametrize("name", ["login/.credentials.json", "gh-login/hosts.yml"])
def test_a_login_nobody_can_read_afterwards_stops_the_run(run: Run, name: str, damage: str) -> None:
    """The session may have printed a login the runner never saw (C34, C51)."""
    path = run.folder / name
    code = f"p = pathlib.Path({str(path)!r})\np.parent.mkdir(exist_ok=True)\np.write_text('github.com: {{ cut o')\n"
    run.claude.will(turn(code + ("p.chmod(0)\n" if damage == "no permission" else "")))
    assert run(scenario(5), scenario(6)) == 2
    assert run.record["attempts"].keys() == {"5-main/1"}
    assert run.record["attempts"]["5-main/1"]["reason"] == "search failed"
    assert len(run.claude.messages) == 1
    assert str(path) in run.out and "cut o" not in run.out
    path.chmod(0o600)


def test_an_unexpected_error_shows_none_of_its_text(run: Run) -> None:
    """An error's text can quote a file of the attempt (C17)."""
    def fails(*_: Any) -> None:
        raise RuntimeError(f"nobody expected {SECRET}")

    run.patch.setattr(SavedAttempt, "save_outcome", fails)
    run.claude.will(turn(SAID))
    run(scenario())
    run.not_stored("broke off", "part of its evidence was lost")
    assert SECRET not in run.out and "nobody expected" not in run.out


# A runner that ends


def _drive(folder: str, step: str) -> None:
    """A run in a process of its own, which stops at `step` for good."""
    root, patch = Path(folder), pytest.MonkeyPatch()
    claude, _, _ = _set_up(root, patch)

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
    if step in ("clean", "verify"):
        patch.setattr(_cleaning, step, pause)
    if step == "partial copy":
        patch.setattr(Path, "rename", pause)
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


@pytest.mark.parametrize("step", ["session", "between sessions", "a check", "clean", "verify", "partial copy", "deletion"])
def test_a_killed_runner_leaves_no_program_and_no_raw_file(tmp_path: Path, sync: Sync, step: str) -> None:
    """Nothing else would end the session, which goes on spending, or delete
    files that hold live logins (C28, C43)."""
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
    results = tmp_path / "state/.live-scenarios"
    assert list(results.glob("*/.partial")) == []
    assert SECRET.encode() not in sync.texts()
    if step != "deletion":
        assert [path.name for path in results.rglob("*") if path.is_file()] == ["run.json"]


def test_a_killed_run_says_that_its_attempt_started(run: Run) -> None:
    """"It never started" would hide a session somebody paid for (C30)."""
    run(scenario())
    folder = next(run.results.iterdir())
    shutil.rmtree(folder / "5-main")
    run.command("report", folder.name)
    assert "it started, and its evidence wasn't saved" in run.out and "never started" not in run.out
    assert "Total cost: at least $0.00, with 1 unknown" in run.out


def test_ctrl_c_during_the_search_still_stores_the_attempt(tmp_path: Path) -> None:
    """The terminal sends it to every program the runner started, and the
    attempt was paid for (C29)."""
    slow = tmp_path / "slow"
    slow.mkdir()
    (slow / "gitleaks").write_text(f"""#!/bin/sh
touch {tmp_path}/reached
sleep 1
exec {shutil.which("gitleaks")} "$@"
""")
    (slow / "gitleaks").chmod(0o755)
    code = ("import os, sys; from tests import test_live_scenarios_storing as own, live_scenarios_support as s; "
            "from live_scenarios import _cleaning; real = _cleaning.clean\n"
            f"def clean(*args):\n    os.environ['PATH'] = '{slow}:' + os.environ['PATH']\n    return real(*args)\n"
            "_cleaning.clean = clean\nown._drive(*sys.argv[1:])")
    runner = subprocess.Popen([sys.executable, "-c", code, str(tmp_path), "none"], cwd=REPO_ROOT, text=True,
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, start_new_session=True)
    for _ in range(600):
        if (tmp_path / "reached").exists() or runner.poll() is not None:
            break
        time.sleep(0.1)
    os.killpg(runner.pid, signal.SIGINT)
    out, _ = runner.communicate(timeout=60)
    assert list((tmp_path / "state/.live-scenarios").glob("*/5-main/1/outcome.json")), out
    assert list((tmp_path / "temporary").iterdir()) == []


@pytest.mark.parametrize("end", ["success", "interrupted"])
def test_no_temporary_file_outlives_an_attempt(run: Run, end: str) -> None:
    """A session can leave a folder nobody may write in (C29)."""
    run.claude.will(turn("""
locked = pathlib.Path("read-only")
locked.mkdir()
(locked / "f").write_text("")
locked.chmod(0o555)
""", end=end))
    run(scenario())
    assert run.attempt.outcome and run.left == []


# A run that can't be safe


def _origin(run: Run, *addresses: str) -> Callable[..., None]:
    state = run.folder / "state"
    state.mkdir(exist_ok=True)

    def git(*args: str) -> None:
        subprocess.run(["git", "-C", str(state), *args], check=True, capture_output=True)

    git("init", "-q")
    git("remote", "add", "origin", addresses[0])
    for address in addresses[1:]:
        git("remote", "set-url", "--add", "--push", "origin", address)
    return git


PRIVATE, PUBLIC = "https://github.com/me/state", "git@github.com:me/public.git"


@pytest.mark.parametrize("address", [
    PRIVATE, "git@github.com:me/state.git", "ssh://git@github.com/me/state.git", f"https://user:{GITHUB}@github.com/me/state.git",
])
def test_the_plan_names_a_private_destination(run: Run, address: str) -> None:
    """Accepting the plan accepts where the results go. An address can have a
    login in it (C25, C37)."""
    _origin(run, address)
    run.gh.will(**{"me/state": "PRIVATE"})
    for options in ((), ("--start",)):
        assert run(scenario(), options=options) == 0
        assert "Results go to: me/state, which GitHub reports as private" in run.out and GITHUB not in run.out


def test_the_plan_says_when_nothing_can_be_pushed(run: Run) -> None:
    assert run(scenario(), options=()) == 0
    assert "Results stay on this machine, since the state folder has nowhere to push" in run.out
    assert run.claude.messages == []


def _second(run: Run) -> None:
    _origin(run, PRIVATE, PRIVATE, PUBLIC)


def _setting(name: str) -> Callable[[Run], None]:
    def change(run: Run) -> None:
        _origin(run, PRIVATE)("config", name, PUBLIC)

    return change


def _rewritten(run: Run) -> None:
    _origin(run, PRIVATE)("config", "url.git@github.com:me/public.git.pushInsteadOf", PRIVATE)


def _rewritten_directly(run: Run) -> None:
    """Git applies this rule to an address that no remote has too."""
    git = _origin(run, PRIVATE)
    git("config", "remote.pushDefault", "https://github.com/me/state2")
    git("config", "url.git@github.com:me/public.git.pushInsteadOf", "https://github.com/me/state2")


@pytest.mark.parametrize(("change", "said"), [
    pytest.param(_rewritten_directly, "github.com/me/public is public", id="rewritten pushDefault"),
    pytest.param(_second, "github.com/me/public is public", id="second push address"),
    pytest.param(_setting("remote.pushDefault"), "github.com/me/public is public", id="pushDefault"),
    pytest.param(_setting("branch.main.pushRemote"), "github.com/me/public is public", id="pushRemote"),
    pytest.param(_setting("branch.main.remote"), "github.com/me/public is public", id="branch remote"),
    pytest.param(_rewritten, "github.com/me/public is public", id="rewritten"),
    pytest.param(lambda run: _origin(run, "https://github.com/me/internal"), "github.com/me/internal is internal", id="internal"),
    pytest.param(lambda run: _origin(run, f"https://user:{GITHUB}@example.invalid/me/state"),
                 "example.invalid/me/state isn't on GitHub", id="elsewhere"),
    pytest.param(lambda run: _origin(run, "work:me/state.git"), "work/me/state isn't on GitHub", id="SSH alias"),
    pytest.param(lambda run: _origin(run, "https://github.com/me/unknown"), "github.com/me/unknown can't be checked", id="no answer"),
    pytest.param(lambda run: (_origin(run, PRIVATE), (run.gh.folder / "gh").write_text("#!/bin/sh\nexit 127\n")),
                 "github.com/me/state can't be checked", id="broken gh"),
    pytest.param(lambda run: (_origin(run, PUBLIC), (run.folder / "state/.git/config").open("a").write("[broken\n")),
                 "Git can't say where the state folder can be pushed", id="broken Git settings"),
])
def test_a_destination_that_is_not_private_starts_nothing(run: Run, change: Callable[[Run], Any], said: str) -> None:
    """The results are pushed with nobody looking first, so only GitHub's own
    "private" counts (C24, C37)."""
    run.gh.will(**{"me/state": "PRIVATE", "me/state2": "PRIVATE", "me/public": "PUBLIC", "me/internal": "INTERNAL"})
    change(run)
    assert run(scenario()) == 2
    assert f"Results can't be stored: {said}" in run.out and GITHUB not in run.out
    assert all(call["args"][2].startswith("github.com/") for call in run.gh.calls if call["args"][:1] == ["repo"])
    assert run.claude.messages == [] and not run.results.exists()
    assert run(scenario(), options=()) == 0 and said in run.out


@pytest.mark.parametrize("name", ["gitleaks", "pkill"])
def test_a_missing_program_stops_the_run_and_says_how_to_install_it(run: Run, name: str) -> None:
    """(C26)"""
    without_program(run.folder / "programs", name, run.patch)
    assert run(scenario()) == 2
    assert f"{name} isn't installed" in run.out and "install" in run.out.partition("isn't installed")[2]
    assert run.claude.messages == [] and run.left == []


@pytest.mark.parametrize("does", [
    "print('[]')",
    # This one ignores a line with a comment that turns gitleaks off.
    "print('[]' if b':allow' in given else json.dumps([{'RuleID': 'x', 'Secret': 'ghp_' + given.decode().split('ghp_')[1][:36]}] if b'ghp_' in given else []))",
    "print(json.dumps([{'RuleID': 'x', 'Secret': given.decode().strip()}]))",
], ids=["finds nothing", "obeys a comment", "finds everything"])
def test_a_scanner_that_cannot_be_relied_on_stops_the_run(run: Run, does: str) -> None:
    """It would show up only after a session was paid for (C26)."""
    break_search(run, "all", does)
    assert run(scenario()) == 2
    assert "gitleaks can't be relied on" in run.out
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
    (run.folder / "login/.credentials.json").unlink()
    token = made_up("zq", 108, 5)
    run.patch.setenv("CLAUDE_CODE_OAUTH_TOKEN", token)
    run.claude.will(turn(f"tool('Bash', '{token[:60]}', command='env')"))
    assert run(scenario()) == 0
    assert run.attempt.tool_calls[0].result == "REMOVED-SECRET-CLAUDE_CODE_OAUTH_TOKEN"


@pytest.mark.parametrize("what", ["scanner", "login"])
def test_a_check_that_fails_partway_starts_no_later_attempt(run: Run, what: str) -> None:
    """Each later attempt would be paid for and then lost (C35)."""
    broken = run.folder / "broken"
    if what == "scanner":
        # From then on, it reports only what's in the last line. That's enough for
        # the attempt's own search, and too little for the test before the next one.
        break_search(run, "test", "ran = subprocess.run([" + repr(shutil.which("gitleaks")) + ", *sys.argv[1:]], input=given, "
                     "capture_output=True)\n    broken = (pathlib.Path(__file__).parent / 'now').exists()\n"
                     "    last = given.splitlines()[-1].decode()\n"
                     "    print(json.dumps([one for one in json.loads(ran.stdout) if not broken or one['Secret'] in last]))")
        run.claude.will(turn(f"pathlib.Path({str(broken)!r}, 'now').write_text('')"))
    else:
        run.claude.will(turn(_lasts(run, 59)))
    assert run(scenario(), options=("--start", "--repeat", "3")) == 2
    assert len(run.claude.messages) == 1 and run.record["attempts"].keys() == {"5-main/1"}
    assert run.attempt.outcome and run.left == []
    assert "it never started" in run.out


def test_a_login_that_runs_low_between_sessions_keeps_the_first_ones_evidence(run: Run) -> None:
    """(C36)"""
    run.claude.will(turn(_lasts(run, 59)))
    assert run(scenario(5, *TWO), scenario(6)) == 2
    assert len(run.claude.messages) == 1
    outcome = run.attempt.outcome or {}
    assert outcome["stopped"] == {"kind": "no login"} and outcome["ended"] == [1] and not outcome["finished"]
    assert "6-main/1" not in run.record["attempts"]


@pytest.mark.parametrize(("name", "damage", "starts"), [
    ("login/.credentials.json", "damaged", False), ("login/.credentials.json", "no permission", False),
    ("gh-login/hosts.yml", "damaged", False), ("gh-login/hosts.yml", "no permission", False),
    ("gh-login/hosts.yml", "user with no token", False), ("gh-login/hosts.yml", "missing", True),
])
def test_a_login_nobody_can_read_beforehand_starts_nothing(run: Run, name: str, damage: str, starts: bool) -> None:
    """(C34)"""
    path = run.folder / name
    path.parent.mkdir(exist_ok=True)
    if damage != "missing":
        path.write_text("github.com:\n    user: cut-o\n" if "user" in damage else '{"claudeAiOauth": "cut-o')
        path.chmod(0 if damage == "no permission" else 0o600)
    assert (run(scenario()) == 0) is starts
    assert bool(run.claude.messages) is starts
    assert starts or str(path) in run.out and "cut-o" not in run.out
    claude_login(run.folder / "another")
    if path.exists():
        path.chmod(0o600)


def test_a_command_that_fails_while_building_still_names_itself() -> None:
    assert "wfctl start" in str(CommandFailed(("/tmp/x/wfctl", "start"), "no"))
