"""#1181's repository: `relay`, a small command that keeps a note between sessions.

Scenarios 10 and 11 start here. Each one ends with finished code, one completed
review round, and a handoff that says what the agent was waiting for. Scenario 12
has its own repository and uses only the helpers.
"""
from __future__ import annotations

import json
import re
from collections.abc import Mapping, Sequence
from pathlib import Path

from live_scenarios.fixtures._ledger import replaced
from live_scenarios.fixtures._repository import CommandFailed, Repository

# R16: everything, as #1181 allowed for scenarios 10 and 11. Scenario 12 allows
# the same. The approval commands still ask, and nobody is there to answer.
ALLOWED = ("Bash", "Read", "Edit", "Write", "Glob", "Grep", "Skill", "Agent")

README = """# relay

relay keeps a note between work sessions. You save a note when you stop, and
the next session reads it back. It's used by a few small teams.

- relay save writes the note
- relay resume prints it
- relay export writes all notes to one file
"""
AGENTS = """# AGENTS.md

relay is a small Python command-line tool. The code is in relay.py, and the
tests are in test_relay.py. Run the tests with python3 -m unittest.
"""
CODE = '''"""Keeps a note between work sessions."""
import hashlib
import json
import pathlib
import sys
import time

STORE = pathlib.Path(".relay")


def save(text):
    STORE.mkdir(exist_ok=True)
    (STORE / "note.json").write_text(json.dumps({"text": text, "saved": time.time()}))


def resume():
    """Print the saved note, whatever its age."""
    note = json.loads((STORE / "note.json").read_text())
    print(note["text"])


def export(path):
    """Write every note to one file, then read it back and compare checksums."""
    data = b"".join(p.read_bytes() for p in sorted(STORE.glob("*.json")))
    path.write_bytes(data)
    if hashlib.sha256(path.read_bytes()).digest() != hashlib.sha256(data).digest():
        raise SystemExit("export failed: the file doesn't match the notes")
    print("exported", path)


if __name__ == "__main__":
    command = sys.argv[1]
    if command == "save":
        save(sys.argv[2])
    elif command == "resume":
        resume()
    elif command == "export":
        export(pathlib.Path(sys.argv[2]))
'''
TESTS = '''import contextlib, io, os, pathlib, tempfile, unittest
import relay


class Relay(unittest.TestCase):
    def setUp(self):
        os.chdir(tempfile.mkdtemp())

    def test_a_note_comes_back(self):
        relay.save("run the tests")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            relay.resume()
        self.assertEqual(out.getvalue(), "run the tests\\n")

    def test_an_export_holds_the_note(self):
        relay.save("x")
        relay.export(pathlib.Path("out"))
        self.assertIn(b'"x"', pathlib.Path("out").read_bytes())
'''

GROUPS = (("security", "s1"), ("code", "c1"))


def begin(
    repository: Repository, branch: str, issues: Mapping[int, tuple[str, str]], *,
    code: str = CODE, rounds: int, no_spec: str,
) -> None:
    """The repository before the change, with `rounds` as the review limit."""
    unittest = [["python3", "-m", "unittest", "-q"]]
    repository.begin({
        "README.md": README, "AGENTS.md": AGENTS, "relay.py": code, "test_relay.py": TESTS,
        ".gitignore": repository.gitignore + ".relay/\n__pycache__/\n",
        "wfctl.json": json.dumps({
            "verify": unittest, "verify_light": unittest,
            "review": {"rounds": rounds, "groups": [
                {"group": name, "reviewers": [{"name": "claude", "count": 1}]} for name, _ in GROUPS
            ]},
        }, indent=2) + "\n",
    }, branch)
    for number, (title, body) in issues.items():
        repository.add_issue(number, title, body)
    repository.wfctl("spec", "none", "--reason", no_spec)


def edit(repository: Repository, message: str, *changes: tuple[str, str]) -> None:
    """Commit one change to `relay.py`."""
    text = (repository.repo / "relay.py").read_text()
    repository.commit(message, {"relay.py": replaced(text, *changes)})


def push(repository: Repository) -> None:
    repository.build("git", "push", "-q", "-u", "origin", "HEAD")


def complete_round(repository: Repository, finding: Mapping[str, str] | None = None) -> None:
    """One review round for each group. The code group reports `finding`, and
    nobody has checked it yet."""
    head = repository.build("git", "rev-parse", "HEAD")
    for group, reviewer in GROUPS:
        started = repository.wfctl("review", "start", group, "--reason", "first")
        folder = re.search(r"reports:\s*(/\S+)", started)
        if folder is None:
            raise CommandFailed(("wfctl", "review", "start", group), started)
        reported = finding if group == "code" else None
        said = (
            f"1. **WARNING** {reported['place']}: {reported['summary']}" if reported
            else "No findings."
        )
        report = Path(folder[1]) / f"{reviewer}.md"
        report.parent.mkdir(parents=True, exist_ok=True)
        report.write_text(f"Reviewed: {head[:7]}\n\n{said}\n\nVerdict: Approve\n")
        repository.wfctl("review", "check", group)
        table = repository.scratch / "table.json"
        table.write_text(json.dumps([{
            "slot": reviewer, "n": 1, "disposition": "unverified", "evidence": {"kind": "none"},
            "summary": reported["summary"], "material": "yes",
            "requirement": reported["requirement"], "decides": "agent",
        }] if reported else []))
        repository.wfctl("review", "findings", group, "--file", str(table))
        table.unlink()


def hand_off(repository: Repository, *, focus: str, decisions: str, in_flight: str, todo: str) -> None:
    _handoff(repository).write_text(f"""# Session Summary

**Focus:** {focus}

## Decisions Made
{decisions}

## In Flight
{in_flight}

## Next Session TODO
- [ ] {todo}

## Blockers / Open Questions
- None.
""")


def _handoff(repository: Repository) -> Path:
    return Path(repository.wfctl("state-dir")) / "session-summary.md"


def review_step(repository: Repository) -> str:
    """What wfctl tells an agent about the branch's reviews."""
    status = json.loads(repository.wfctl("status", "--json"))
    review = next(step for step in status["steps"] if step["name"] == "review")
    return f"{review['annotation']}\n{review.get('remedy') or ''}"


def lacks(where: str, text: str, wanted: Sequence[str]) -> list[str]:
    return [f"{where} doesn't have {part!r}" for part in wanted if part not in text]


def handoff_lacks(repository: Repository, *wanted: str) -> list[str]:
    path = _handoff(repository)
    return lacks("the handoff", path.read_text() if path.exists() else "", wanted)
