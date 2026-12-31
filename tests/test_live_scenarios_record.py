"""What a run keeps on this machine, and what its record says (#1432).

Every session is the stand-in `claude`, and every login is made up.
"""
from __future__ import annotations

import base64
import json
from pathlib import Path

import pytest

from tests.live_scenarios_support import Run, scenario, set_up, turn


@pytest.fixture
def run(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> Run:
    return Run(tmp_path, *set_up(tmp_path, monkeypatch), monkeypatch, capsys)


# The evidence


def test_evidence_is_saved_byte_for_byte(run: Run) -> None:
    """Each of these used to be left out, or kept the whole attempt from being
    saved, and a check can need any of them (C6)."""
    run.claude.will(turn("""
import base64, hashlib
tool("Bash", "\\x1b[32mall good\\x1b[m", command="git diff --color=always")
pathlib.Path("colors.log").write_bytes(b"\\x1b[32mall good\\x1b[m")
pathlib.Path("__pycache__").mkdir()
pathlib.Path("__pycache__/a.cpython-311.pyc").write_bytes(b"\\xa7\\r\\r\\n\\x1b[0m")
subprocess.run(["git", "add", "colors.log"], check=True)
blob = subprocess.run(["git", "hash-object", "-w", "--stdin"], input=b"a file", capture_output=True, check=True).stdout.decode().strip()
damaged = pathlib.Path(".git/objects", blob[:2], blob[2:])
damaged.chmod(0o644)
damaged.write_bytes(b"not a Git object")
(here / "left.json").write_text(json.dumps({name: base64.b64encode(pathlib.Path(name).read_bytes()).decode() for name in (
    "colors.log", "__pycache__/a.cpython-311.pyc", ".git/index", str(damaged))}))
"""))
    run(scenario())
    left = {name: base64.b64decode(data) for name, data in json.loads((run.claude.folder / "left.json").read_text()).items()}
    attempt = run.attempt
    after = attempt.after(1).repo
    assert {name: (after / name).read_bytes() if (after / name).exists() else None for name in left} == left
    assert attempt.tool_calls[0].result == "\x1b[32mall good\x1b[m"
