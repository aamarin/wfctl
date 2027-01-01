"""What the live scenario tests share: saved attempts, and a stand-in `claude`."""
from __future__ import annotations

import json
import os
import random
import re
import shutil
import string
import subprocess
import sys
from collections.abc import Callable, Iterable, Mapping
from contextlib import suppress
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import pytest

from live_scenarios import _cli, _record, _runner, _storage
from live_scenarios._attempt import SavedAttempt, SavedRun
from live_scenarios._model import Check, Finding, Scenario, Session, Variant
from live_scenarios.fixtures._repository import Repository
from tests.conftest import from_template

REPO_ROOT = Path(__file__).resolve().parent.parent
WFCTL = Path(sys.executable).parent / "wfctl"
BRANCH = "9001-csv-export"

RECORD: dict[str, Any] = {
    "wfctl_commit": "1" * 40, "instructions": "sha256:" + "2" * 64, "scenario": 5,
    "variant": "main", "attempt": 1, "planned": 1, "start": "3" * 64, "prompts": ["4" * 64],
    "model": "claude-sonnet-5-6", "effort": "high", "permission_mode": "acceptEdits",
    "allow": ["Read"], "caps": [1.5],
    "objective": {"place": "not needed", "where": "", "sentence": "", "found": None},
    "claude_version": "2.1.259 (Claude Code)",
}
AT = "2026-12-24T07:00:00+00:00"


def git(git_dir: Path, *args: str, given: bytes | None = None) -> str:
    ran = subprocess.run(
        ["git", "--git-dir", str(git_dir), *args], input=given, capture_output=True, check=True,
    )
    return ran.stdout.decode().strip()


def repository_from(history: bytes, git_dir: Path) -> None:
    """Build a repository from the text form `git fast-import` reads. Git won't
    commit a folder that has its own `.git`, so an example can't hold one."""
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(git_dir)], check=True)
    git(git_dir, "config", "core.bare", "false")
    git(git_dir, "fast-import", "--quiet", given=history)


def work_folder(root: Path, history: bytes = b"") -> Path:
    """An attempt's work folder, as the runner leaves one."""
    for name in ("repo", "state", "tracker"):
        (root / name).mkdir(parents=True)
    repository_from(history, root / "repo/.git")
    return root


def saved(folder: Path, work: Path | None = None, **changes: Any) -> SavedAttempt:
    attempt = SavedAttempt.create(folder, {**RECORD, **changes})
    if work is not None:
        attempt.save_snapshot("start", work)
    return attempt


def say(attempt: SavedAttempt, events: Iterable[Mapping[str, Any]], session: int = 1) -> None:
    for event in events:
        attempt.add_event(session, AT, json.dumps(event))


def outcome(**changes: Any) -> dict[str, Any]:
    """What the runner saves last, for a session that ended normally."""
    given = {"finished": True, "stopped": None, "invalid": None, "model": "claude-sonnet-5-6",
             "costs": [0.5], "refused": [], "changed_installed": [], "warnings": [], "longest_gap": 0.05} | changes
    given.setdefault("ended", [1, 2, 3, 4] if given["finished"] else [])
    given.setdefault("locked_out", sorted({one["session"] for one in given["refused"]
                                           if one["by"] not in ("rule", "hook") and not one["later_success"]}))
    return given


def tool(name: str, result: str = "done", id: str = "t1", *, is_error: bool = False,
         **given: Any) -> list[dict[str, Any]]:
    """The two events of one tool call, in Claude Code's own shape."""
    return [
        {"type": "assistant", "message": {"content": [
            {"type": "tool_use", "id": id, "name": name, "input": given}]}},
        {"type": "user", "message": {"content": [
            {"type": "tool_result", "tool_use_id": id, "content": result, "is_error": is_error}]}},
    ]


def another_install(folder: Path) -> Path:
    """A second copy of wfctl, whose code loads from its own folder."""
    shutil.copytree(REPO_ROOT / "wfctl", folder / "lib/wfctl", ignore=shutil.ignore_patterns("__pycache__"))
    program = folder / "bin/wfctl"
    program.parent.mkdir()
    program.write_text(f"#!{sys.executable}\nimport sys\nsys.path.insert(0, {str(folder / 'lib')!r})\n"
                       "from wfctl._entry import main\nmain()\n")
    program.chmod(0o755)
    return program


def record_starts(attempt: SavedAttempt, *started: Iterable[str]) -> Path:
    """Save a whole record of one message, in which the session ran `started`."""
    (attempt.folder / "starts.json").unlink(missing_ok=True)
    path = attempt.expect_starts(1, 0, Path("/w/wfctl"), Path("/t/wfctl"), Path("/t/wfctl"))
    lines = ['1 1798095700.0 execve("/bin/claude", ["claude"], 0x7f /* 9 vars */) = 0']
    for pid, words in enumerate(started, 2):
        name, *rest = words
        said = ", ".join(json.dumps(word) for word in (name, *rest))
        lines += [f'{pid} 1798095800.0 execve("/w/{name}", [{said}], 0x7f /* 9 vars */) = 0',
                  f'{pid} 1798095800.1 openat(AT_FDCWD, "/t/wfctl/_entry.py", O_RDONLY) = 3',
                  f"{pid} 1798095800.2 +++ exited with 0 +++"]
    path.write_text("\n".join([*lines, "1 1798095900.0 +++ exited with 0 +++"]) + "\n")
    return path


def example(folder: Path, to: Path) -> SavedAttempt:
    """A saved attempt from an example's plain text files.

    Each snapshot is a folder named like its archive. `spec` in it stands for the
    branch's spec folder and `handoff.md` for its handoff, since this repository
    ignores every folder called `specs`. `private` is wfctl's private folder, and
    `issues` is where wfctl counts each issue's review rounds.
    `history.fast-import` and `remote.fast-import` hold the commits of the
    repository and its remote, as text. `versions` holds what a planning file
    said between two snapshots. `started` in `attempt.json` lists each wfctl
    command the session's record has, and without it there's no record. The
    runner's own code packs the result, so a check never sees a second layout.
    """
    given = json.loads((folder / "attempt.json").read_text())
    branch, started = given.pop("branch"), given.pop("started", None)
    attempt = SavedAttempt.create(to / "attempt", {**RECORD, **given})
    if started is not None:
        record_starts(attempt, *started)
    for part in sorted(folder.iterdir()):
        if part.is_dir() and part.name != "versions" and not part.name.endswith("-subagents"):
            history = part / "history.fast-import"
            work = work_folder(to / part.name, history.read_bytes() if history.exists() else b"")
            for name, place in {
                "spec": f"repo/specs/{branch}", "repo": "repo", "tracker": "tracker",
                "state": f"state/wfctl/repo/{branch}", "private": "state/wfctl-private",
                "issues": "state/wfctl/repo/.issues",
            }.items():
                if (part / name).exists():
                    shutil.copytree(part / name, work / place, dirs_exist_ok=True)
            if (part / "remote.fast-import").exists():
                repository_from((part / "remote.fast-import").read_bytes(), work / "origin.git")
                (work / "origin.git/received").touch()
            attempt.save_snapshot(part.name, work)
            for name in ("spec/plan.md", "spec/plan-review.md", "state/session-summary.md"):
                if (part / name).exists():
                    attempt.save_version((part / name).read_bytes())
        elif part.name == "versions":
            for version in part.iterdir():
                attempt.save_version(version.read_bytes())
        elif part.is_dir():
            shutil.copytree(part, attempt.folder / part.name)
        elif part.name != "attempt.json":
            shutil.copy(part, attempt.folder / part.name)
    return attempt


# The stand-in `claude`. Each message runs the next turn's code, which can act
# on files and run commands, and everything it does goes in the stream as
# Claude Code would write it.
_CLAUDE = '''#!{python}
import json, os, pathlib, signal, subprocess, sys

here = pathlib.Path(__file__).resolve().parent
if sys.argv[1:] == ["--version"]:
    print("2.1.259 (Claude Code)")
    sys.exit(0)
log = here / "messages.jsonl"
number = len(log.read_text().splitlines()) if log.exists() else 0
args = sys.argv[1:]
with log.open("a") as out:
    out.write(json.dumps({{"args": args, "env": dict(os.environ), "cwd": os.getcwd(),
                          "message": args[args.index("-p") + 1]}}) + "\\n")
turns = json.loads((here / "turns.json").read_text())
turn = turns[min(number, len(turns) - 1)]
calls = 0


def emit(event):
    print(json.dumps(event), flush=True)


def tool(name, result="done", is_error=False, **given):
    global calls
    calls += 1
    id = f"toolu_{{number}}_{{calls}}"
    emit({{"type": "assistant", "message": {{"content": [
        {{"type": "tool_use", "id": id, "name": name, "input": given}}]}}}})
    emit({{"type": "user", "message": {{"content": [
        {{"type": "tool_result", "tool_use_id": id, "content": result, "is_error": is_error}}]}}}})
    return id


def bash(command, **more):
    ran = subprocess.run(["bash", "-c", command], capture_output=True, text=True, **more)
    failed = f"Exit code {{ran.returncode}}\\n" if ran.returncode else ""
    tool("Bash", failed + ran.stdout + ran.stderr, ran.returncode != 0, command=command)
    return ran


def flag(name):
    return args[args.index(name) + 1]


reply, denials, skills = "Done.", [], [p.name for p in pathlib.Path(".claude/skills").glob("*")]
emit({{"type": "system", "subtype": "init", "model": flag("--model"), "skills": skills + turn["skills"],
      "slash_commands": [], "claude_code_version": "2.1.259"}})
exec(turn["code"])
end = turn["end"]
if end == "interrupted":
    os.kill(os.getpid(), signal.SIGINT)
if end == "error":
    print("the service is overloaded", file=sys.stderr)
subtype = {{"cap": "error_max_budget_usd", "error": "error_during_execution"}}.get(end, "success")
if end != "no result":
    emit({{"type": "result", "subtype": subtype, "is_error": subtype != "success", "result": reply,
          "total_cost_usd": turn["cost"], "permission_denials": denials}})
sys.exit(1 if end in ("exit 1", "error") else 0)
'''


def turn(code: str = "", *, end: str = "success", cost: float | None = 0.25,
         skills: Iterable[str] = ()) -> dict[str, Any]:
    """What the stand-in does for one message."""
    return {"code": code, "end": end, "cost": cost, "skills": list(skills)}


class StandInClaude:
    """A `claude` in a folder of its own, for a test to put on `PATH`."""

    def __init__(self, folder: Path) -> None:
        self.folder = folder
        folder.mkdir(parents=True)
        program = folder / "claude"
        program.write_text(_CLAUDE.format(python=sys.executable))
        program.chmod(0o755)
        self.will(turn())

    def will(self, *turns: Mapping[str, Any]) -> None:
        """Set its turns, one for each message. The last one repeats."""
        (self.folder / "turns.json").write_text(json.dumps(turns))

    @property
    def messages(self) -> list[dict[str, Any]]:
        """What it was started with, once for each message."""
        log = self.folder / "messages.jsonl"
        return [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []


def made_up(prefix: str, length: int, seed: int = 0) -> str:
    """A secret nobody uses, put together here so that no file in this
    repository holds text a scanner would report."""
    letters = random.Random(f"{prefix}{length}{seed}")
    return prefix + "".join(letters.choices(string.ascii_letters + string.digits, k=length - len(prefix)))


def claude_login(folder: Path, **more: Any) -> dict[str, str]:
    """Write a login file as Claude Code does, in a settings folder. Gives the
    two values in it that are secret."""
    values = {"accessToken": made_up("zq", 108, 1), "refreshToken": made_up("zq", 108, 2)}
    folder.mkdir(parents=True, exist_ok=True)
    (folder / ".credentials.json").write_text(json.dumps({
        "claudeAiOauth": {**values, "expiresAt": 4102444800000, "scopes": ["user:inference"]}, **more}))
    return values


MADE_UP_CHECKS = ("asked", "beside", "breaks", "broken", "kept", "known", "looks", "made-up", "new-name", "own-act", "quotes")


def recorded(run: SavedRun) -> SavedRun:
    """Write the record of a run whose attempts a test saved itself."""
    attempts = [(planned, attempt) for planned in run.planned if (attempt := run.attempt(planned))]
    record = _record.new(run.record, "a" * 40, attempts[0][1].record["claude_version"])
    at = "2026-12-24T07:00:00.000000+00:00"
    for planned, attempt in attempts:
        given = attempt.record
        record = _record.started(
            record, planned, at=at, start=given["start"], prompts=_runner._hash_of(given["prompts"]),
            allow=_runner._hash_of(given["allow"]), instructions=given["instructions"].removeprefix("sha256:"),
            permission_mode=given["permission_mode"])
        record = _record.ended(
            record, planned, at=at, digest=attempt.digest(), outcome=attempt.outcome or {}, steps=attempt.steps(),
            runner_commit="a" * 40)
    _record.save(run.folder, record)
    return run


# A variable with a name like this can hold a login of whoever runs the tests.
_SECRET_NAME = re.compile("TOKEN|KEY|SECRET|PASSW|PASSPHRASE|CREDENTIAL|AUTH|COOKIE", re.I)


def isolate(folder: Path, monkeypatch: pytest.MonkeyPatch) -> tuple[StandInClaude, dict[str, str]]:
    """Give a run the stand-ins and a made-up login, and none of the logins of
    whoever runs the tests."""
    # The record refuses a check that isn't listed, and these are the tests' own.
    monkeypatch.setattr(_record, "CHECKS", (*_record.CHECKS, *MADE_UP_CHECKS))
    for name in list(os.environ):
        if _SECRET_NAME.search(name) or name.startswith(("CLAUDE", "GH_")):
            monkeypatch.delenv(name)
    claude, gh = StandInClaude(folder / "stand-in"), folder / "stand-in-gh/gh"
    gh.parent.mkdir()
    gh.write_text("#!/bin/sh\necho 'gh: no answer' >&2\nexit 1\n")
    gh.chmod(0o755)
    monkeypatch.setenv("PATH", os.pathsep.join([str(claude.folder), str(gh.parent), os.environ["PATH"]]))
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(folder / "login"))
    monkeypatch.setenv("GH_CONFIG_DIR", str(folder / "gh-login"))
    # Both are where a lookup goes when neither of those is set.
    monkeypatch.setenv("HOME", str(folder / "their-home"))
    monkeypatch.delenv("XDG_CONFIG_HOME", raising=False)
    return claude, claude_login(folder / "login")


def keep_in(folder: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Give a run a checkout and a private folder of its own. The checkout's
    settings name the private repository, so a real one can never be used here.
    Gives the folder the checkout's runs go in."""
    # Not a copy of the suite's template, which a killed runner would leave behind.
    subprocess.run(["git", "init", "-q", "-b", "main", str(folder / "checkout")], check=True)
    monkeypatch.setattr(_storage, "CHECKOUT", folder / "checkout")
    monkeypatch.setenv("XDG_STATE_HOME", str(folder / "state"))
    return folder / "state/wfctl-private/.live-scenarios/checkout"


def without_program(folder: Path, name: str, monkeypatch: pytest.MonkeyPatch) -> None:
    """Take one program off `PATH`, and leave the others."""
    folder.mkdir()
    for each in os.environ["PATH"].split(os.pathsep):
        for path in Path(each).glob("*") if Path(each).is_dir() else ():
            if path.name != name and not (folder / path.name).exists():
                with suppress(OSError):
                    (folder / path.name).symlink_to(path)
    monkeypatch.setenv("PATH", str(folder))


def build_small(repository: Repository) -> None:
    """The smallest repository a scenario can start from: a plan and an issue.
    It's built once and copied, since `install-skills` is most of a build."""
    if repository.tested_wfctl == WFCTL:
        assert not repository.root.exists(), f"{repository.root} already exists, and a copy would mix the two"
        from_template(_small, repository.root)
    else:
        _build(repository)


def _small(template: Path) -> None:
    """Git's automatic maintenance stays on here, unlike in the other templates,
    since the scenario's own code makes the commits. `install-skills` runs after
    the last one, so maintenance has time to finish before the first copy."""
    _build(Repository(template, WFCTL))


def _build(repository: Repository) -> None:
    repository.begin({"README.md": "# ledger\n"}, BRANCH)
    repository.add_issue(9001, "Export transactions to CSV", "Users need a spreadsheet.")
    repository.write(f"specs/{BRANCH}/plan.md", "# Plan\n")


SECRET = made_up("zq", 40)


@dataclass
class Run:
    """A maintainer's machine."""

    folder: Path
    claude: StandInClaude
    login: dict[str, str]
    patch: pytest.MonkeyPatch
    capsys: pytest.CaptureFixture[str]
    out: str = ""
    scenarios: tuple[Scenario, ...] = field(default=())

    @property
    def results(self) -> Path:
        return _cli.results_root()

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
    def recorded(self) -> dict[str, dict[str, Any]]:
        """What `record.json` says of each attempt that started, such as
        `5-main/1`."""
        (path,) = self.results.glob("*/run.json")
        path = path.with_name("record.json")
        assert path.exists(), "the run has no record"
        record = _record.read(path.read_text())
        return {f"{row['scenario']}-{row['variant']}/{one['attempt']}": one
                for row in record["variants"] for one in row["attempts"]}

    @property
    def attempt(self) -> SavedAttempt:
        found = list(self.results.glob("*/*/*/attempt.json"))
        assert len(found) == 1, self.out
        return SavedAttempt(found[0].parent)

    @property
    def left(self) -> list[Path]:
        """What's left of the runner's temporary folders."""
        return list((self.folder / "temporary").iterdir())

    def not_whole(self, reason: str, words: str) -> dict[str, Any]:
        """Check that the run says why its one attempt doesn't count, and give
        what its record says."""
        (kept,) = self.recorded.values()
        assert kept["reason"] == reason and kept["ended"]
        assert f"doesn't count: {words}" in self.out and self.left == []
        return kept


def set_up(folder: Path, patch: pytest.MonkeyPatch) -> tuple[StandInClaude, dict[str, str]]:
    (folder / "temporary").mkdir(exist_ok=True)
    patch.setattr("tempfile.tempdir", str(folder / "temporary"))
    keep_in(folder, patch)
    patch.setattr(_cli, "summary_path", lambda: folder / "spec/live-scenarios.md")
    patch.setattr(_runner, "install", lambda commit, to: _runner.Tested(
        commit, Path(sys.prefix), Path(sys.executable).parent / "wfctl"))
    stand_ins = isolate(folder, patch)
    patch.setenv("SERVICE_KEY", SECRET)
    return stand_ins


def passes(evidence: str = "it did") -> Check:
    return Check("made-up", "A made-up rule.", lambda _: Finding("pass", evidence), frozenset({"pass"}))


def scenario(number: int = 5, *sessions: Session, checks: tuple[Check, ...] = (passes(),),
             build: Callable[[Repository], None] = build_small) -> Scenario:
    return Scenario(number, f"Made-up scenario {number}", (Variant(
        name="main", build=build, expected=lambda repository: [], checks=checks,
        sessions=sessions or (Session(("Go.",), cap=1.0),)),), ("Read",))


TWO = (Session(("Go.",), cap=1.0), Session(("Go on.",), cap=1.0))
