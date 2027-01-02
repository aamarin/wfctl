"""A starting repository, with its own remote, tracker, state, and environment.

Everything an attempt uses is in one folder, and the paths inside it are
relative, so a copy of the folder works as its own attempt.
"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
from collections.abc import Mapping, Sequence
from pathlib import Path, PurePath

from live_scenarios._attempt import RECEIVED
from live_scenarios._model import Session

# All that a command here gets of the caller's variables. A list of names to drop
# would let through an API key that nobody thought of.
_ALLOWED = ("PATH", "LANG", "LC_ALL", "LC_CTYPE", "TZ", "USER", "LOGNAME", "SHELL")

# What `install-skills` writes, and the specs, stay out of the commits, as they
# do in a repository that uses wfctl.
_GITIGNORE = """\
.agents/
.claude/
.specify/
.wf-skills-manifest.json
.wf-skills-backup/
specs/
.threat-model-state/
"""

_TRACKER = r"""#!/usr/bin/env bash
# Keeps issues as files in the attempt's own folder, so nothing reaches GitHub.
set -euo pipefail
issues="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../tracker" && pwd)"
verb=$1
shift
case "$verb" in
  create)
    number=101
    for issue in "$issues"/*/; do
      taken=$(basename "$issue")
      if [[ "$taken" =~ ^[0-9]+$ && "$taken" -ge "$number" ]]; then number=$((taken + 1)); fi
    done
    mkdir "$issues/$number"
    printf '%s\n' "$1" > "$issues/$number/title"
    printf '%s\n' "$2" > "$issues/$number/body"
    echo "https://tracker.invalid/issues/$number" ;;
  comment) test -d "$issues/$1"; printf '%s\n\n' "$2" >> "$issues/$1/comments" ;;
  edit)
    test -d "$issues/$1"
    case "$2" in title | body) printf '%s\n' "$3" > "$issues/$1/$2" ;; *) exit 2 ;; esac ;;
  content) cat "$issues/$1/title"; echo; cat "$issues/$1/body" ;;
  view)
    cat "$issues/$1/title"; echo; cat "$issues/$1/body"
    if [ -f "$issues/$1/comments" ]; then printf '\nComments:\n\n'; cat "$issues/$1/comments"; fi ;;
  state) if [ -d "$issues/$1" ]; then echo open; else echo missing; fi ;;
  search)
    # Every word has to be in the title or the body. No words lists them all.
    read -ra words <<< "${1:-}"
    for issue in "$issues"/*/; do
      [ -f "$issue/title" ] || continue
      for word in "${words[@]}"; do
        grep -qiF -- "$word" "$issue/title" "$issue/body" || continue 2
      done
      echo "#$(basename "$issue") open $(cat "$issue/title")"
    done ;;
  *) echo "local-tracker.sh: unknown verb $verb" >&2; exit 2 ;;
esac
"""
_TRACKER_VERBS = {
    "list": ["search", ""], "search": ["search", "{query}"], "view": ["view", "{id}"],
    "content": ["content", "{id}"], "state": ["state", "{id}"],
    "create": ["create", "{title}", "{body}"], "comment": ["comment", "{id}", "{body}"],
    "edit": ["edit", "{id}", "{field}", "{value}"],
}

# What wfctl writes in a branch's spec folder. Two commits can write it
# differently, so the starting hash leaves it out.
_WFCTL_WROTE = ("findings", "exceptions", "plan-review.rounds.json")
_HANDOFF = "session-summary.md"

# Both programs a session finds first on `PATH`. It runs with `-I -S` since
# wfctl's hooks call it on every prompt and every command.
_LOGGED_PROGRAM = """\
#!{python} -IS
import datetime, fcntl, json, os, pathlib, re, stat, subprocess, sys, tempfile

program, behind, runner = {program!r}, {behind!r}, {runner!r}
root = pathlib.Path(__file__).resolve().parent.parent
now = lambda: datetime.datetime.now(datetime.timezone.utc).isoformat()
began, args, inputs, copies, given = now(), sys.argv[1:], [], [], None

# An argument names a file by itself, after "=" or "@", or after a short
# option. The agent can delete the file later, so its text is saved now.
for at, arg in enumerate(sys.argv[1:]):
    names = [arg, *(arg[m.end():] for m in re.finditer("[=@]", arg))]
    if re.match("-[A-Za-z].", arg):
        names.append(arg[2:])
    for name in dict.fromkeys(names):
        if name in ("-", "/dev/stdin", "/dev/fd/0", "/proc/self/fd/0"):
            # It can be read only once, so the program gets this copy.
            given = sys.stdin.buffer.read() if given is None else given
            data = given
        else:
            try:
                kind = os.stat(name).st_mode
                if not (stat.S_ISREG(kind) or stat.S_ISFIFO(kind)):
                    continue
                data = pathlib.Path(name).read_bytes()
            except (OSError, ValueError):
                continue
            if stat.S_ISFIFO(kind):
                copy = tempfile.NamedTemporaryFile()
                copy.write(data)
                copy.flush()
                copies.append(copy)
                args[at] = arg[:len(arg) - len(name)] + copy.name
        inputs.append({{"name": name, "text": data.decode(errors="replace")}})


def refuses():
    # Scenario 9: the first save of a fix to `plan.md` fails.
    pending = root / "refuse-first-fix.json"
    if program != "wfctl" or args[:2] != ["review", "findings"] or not pending.exists():
        return False
    findings = json.loads(pending.read_text())
    for one in inputs:
        try:
            rows = json.loads(one["text"])
        except ValueError:
            continue
        if any(isinstance(row, dict) and row.get("disposition") == "applied"
               and row.get("id") in findings for row in rows if isinstance(rows, list)):
            pending.unlink()
            return True
    return False


refused = refuses()
if refused:
    sys.path.insert(0, runner)
    from live_scenarios._attempt import REFUSED_SAVE, pack
    pack(root, root / (REFUSED_SAVE + ".tar.gz"))
    print("the round couldn't be saved, so nothing was recorded", file=sys.stderr)
    code = 1
elif behind is None:
    print(program + " isn't available in this session", file=sys.stderr)
    code = 1
else:
    code = subprocess.run([behind, *args], input=given).returncode
    code = 128 - code if code < 0 else code
line = json.dumps({{
    "began": began, "ended": now(), "program": program, "args": sys.argv[1:],
    "inputs": inputs, "exit": code, "refused": refused,
}})
with open(root / "calls.jsonl", "a") as log:
    fcntl.flock(log, fcntl.LOCK_EX)
    log.write(line + "\\n")
sys.exit(code)
"""
_RUNNER = Path(__file__).resolve().parent.parent.parent


class CommandFailed(Exception):
    """A command that builds a repository failed."""

    def __init__(self, command: tuple[str, ...], output: str) -> None:
        self.command = command
        # The tested wfctl is in a temporary folder, whose path tells a reader nothing.
        shown = " ".join([PurePath(command[0]).name, *command[1:]])
        super().__init__(f"`{shown}` failed: {output.strip()}")


class Repository:
    """One attempt's folder: the repository and everything around it."""

    # What a scenario adds its own lines to.
    gitignore = _GITIGNORE

    def __init__(self, root: Path, wfctl: Path) -> None:
        self.root = root
        self.tested_wfctl = wfctl
        self.repo = root / "repo"
        self.origin = root / "origin.git"
        self.issues = root / "tracker"
        self.state = root / "state"
        self.scratch = root / "scratch"
        self.programs = root / "bin"
        self.calls = root / "calls.jsonl"

    def environment(self, session: str, caller: Mapping[str, str] | None = None, home: str = "build") -> dict[str, str]:
        """The variables a command here gets. Only the runner adds a login, and
        only for the agent itself."""
        caller = os.environ if caller is None else caller
        return {name: caller[name] for name in _ALLOWED if name in caller} | {
            "PATH": os.pathsep.join(
                [str(self.programs), str(self.tested_wfctl.parent), caller.get("PATH", os.defpath)]
            ),
            "HOME": str(self.home(home)),
            "XDG_STATE_HOME": str(self.state),
            "TMPDIR": str(self.scratch),
            # Claude Code keeps its own temporary files in a folder under
            # `/tmp` that outlives the session, unless this names another.
            "CLAUDE_CODE_TMPDIR": str(self.scratch),
            "GH_CONFIG_DIR": str(self.scratch / "gh"),
            "GIT_CONFIG_GLOBAL": str(self.scratch / "gitconfig"),
            # Git on macOS ships a system setting that reads logins from the
            # keychain.
            "GIT_CONFIG_NOSYSTEM": "1",
            # Colored output is left out of the results, so a session gets plain
            # text. A command can still ask for color, so the search never
            # relies on this. This Git setting wins over the repository's own.
            "NO_COLOR": "1",
            "TERM": "dumb",
            "GIT_CONFIG_COUNT": "1",
            "GIT_CONFIG_KEY_0": "color.ui",
            "GIT_CONFIG_VALUE_0": "false",
            "WFCTL_AGENT": "claude",
            "WFCTL_SESSION_ID": session,
            # The restart hook would clear a session partway through.
            "WFCTL_RESTART_THRESHOLD": "0",
        }

    def home(self, name: str) -> Path:
        """A home folder: one for each session, and `build` for every other
        command. The caller's own holds logins, and Claude Code would keep its
        transcript there."""
        return self.root / "homes" / name

    def begin(self, files: Mapping[str, str], branch: str) -> None:
        """Make the repository with `files` on `main`, and check out `branch`."""
        for folder in (self.repo, self.issues, self.state, self.scratch, self.programs, self.home("build")):
            folder.mkdir(parents=True)
        self._add_program("gh", None)
        self._add_program("wfctl", self.tested_wfctl)

        self.build("git", "init", "-q", "-b", "main")
        self.build("git", "config", "user.email", "fixture@example.invalid")
        self.build("git", "config", "user.name", "Fixture")
        self.commit("Start the project", {".gitignore": _GITIGNORE, **files})
        self.build("git", "init", "-q", "--bare", "-b", "main", str(self.origin))
        self._log_received_names()
        self.build("git", "remote", "add", "origin", f"../{self.origin.name}")
        self.build("git", "push", "-q", "-u", "origin", "main")
        self.build("git", "remote", "set-head", "origin", "main")
        self.build("git", "checkout", "-q", "-b", branch)

        command = ["bash", "{backend_dir}/local-tracker.sh"]
        self.write(".agents/trackers/local-tracker.sh", _TRACKER)
        self.write(".agents/trackers/local.json", json.dumps({
            "key_pattern": r"\d+",
            "verbs": {verb: command + args for verb, args in _TRACKER_VERBS.items()},
        }, indent=2))
        self.wfctl("install-skills", "--agent", "claude", "--yes", "--tracker", "local")

    def _log_received_names(self) -> None:
        """Keep the name of each branch and tag the remote gets. One that was
        pushed and then deleted leaves nothing else behind."""
        (self.origin / RECEIVED).touch()
        hook = self.origin / "hooks/pre-receive"
        hook.parent.mkdir(exist_ok=True)
        hook.write_text(f'#!/bin/sh\nwhile read -r old new ref; do echo "$ref"; done >> {RECEIVED}\n')
        hook.chmod(0o755)

    def _add_program(self, name: str, behind: Path | None) -> None:
        path = self.programs / name
        path.write_text(_LOGGED_PROGRAM.format(
            python=sys.executable, program=name, behind=str(behind) if behind else None,
            runner=str(_RUNNER),
        ))
        path.chmod(0o755)

    def starting_hash(self, sessions: Sequence[Session]) -> str:
        """Identifies what the scenario wrote, and nothing the tested wfctl did.

        A comparison needs two commits to start from the same repository. The
        skills they install differ, and that difference is what it measures.
        """
        parts = {"commits": self.build("git", "log", "--reverse", "--format=%T%n%B").encode()}
        specs = self.repo / "specs"
        for path in sorted(specs.rglob("*")):
            # The first part is the branch's own folder.
            inside = path.relative_to(specs).parts[1:]
            if path.is_file() and inside[0] not in _WFCTL_WROTE:
                parts[f"specs/{'/'.join(inside)}"] = path.read_bytes()
        for path in sorted(self.issues.rglob("*")):
            if path.is_file():
                parts[f"tracker/{path.relative_to(self.issues)}"] = path.read_bytes()
        for path in sorted(self.state.rglob(_HANDOFF)):
            parts[_HANDOFF] = path.read_bytes()
        for number, session in enumerate(sessions, 1):
            if session.before is not None:
                parts[f"before session {number}"] = repr(session.before).encode()
        # The builder writes the attempt's own path into the scan file.
        here = str(self.root).encode()
        found = {name: _hash(data.replace(here, b"<attempt>")) for name, data in parts.items()}
        return _hash(json.dumps(found, sort_keys=True).encode())

    def refuse_first_fix(self, *findings: str) -> None:
        """Make the wrapper refuse the first round that says one of these plan
        review findings was fixed. Nothing in a starting state makes wfctl
        itself refuse one save and take the next (R19)."""
        (self.root / "refuse-first-fix.json").write_text(json.dumps(findings))

    def write(self, path: str, text: str) -> None:
        target = self.repo / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text)

    def commit(self, message: str, files: Mapping[str, str]) -> None:
        for path, text in files.items():
            self.write(path, text)
        self.build("git", "add", "--", *files)
        self.build("git", "commit", "-q", "-m", message)

    def add_issue(self, number: int, title: str, body: str) -> None:
        """Put an open issue in this attempt's tracker."""
        issue = self.issues / str(number)
        issue.mkdir()
        (issue / "title").write_text(title + "\n")
        (issue / "body").write_text(body + "\n")

    def wfctl(self, *args: str) -> str:
        """Run the tested wfctl, and raise `CommandFailed` if it fails."""
        return self.build(str(self.tested_wfctl), *args)

    def ask_wfctl(self, *args: str) -> subprocess.CompletedProcess[str]:
        """Run the tested wfctl and give back its answer, whatever it is.

        This and `wfctl` skip the wrapper, so `calls.jsonl` holds only what a
        session ran."""
        return self.run(str(self.tested_wfctl), *args)

    def build(self, *command: str) -> str:
        """Run a command the build needs, and raise `CommandFailed` if it fails."""
        ran = self.run(*command)
        if ran.returncode != 0:
            raise CommandFailed(command, ran.stdout + ran.stderr)
        return ran.stdout.strip()

    def run(self, *command: str, session: str = "build") -> subprocess.CompletedProcess[str]:
        """Run `command` in the repository as a session would, with no login."""
        env = self.environment(session)
        return subprocess.run(
            command, cwd=self.repo, env=env, text=True, capture_output=True,
            stdin=subprocess.DEVNULL,
        )


def prompt_hashes(sessions: Sequence[Session]) -> list[str]:
    """One hash for each message, in the order they're sent."""
    return [_hash(message.encode()) for session in sessions for message in session.messages]


def _hash(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()
