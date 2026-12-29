"""Tests for `tests/__init__.py`, which keeps the suite out of the real state folders."""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

_OUTSIDE = '''
from tests.test_worktree_remove import _remove, _worktree, no_logs, state_dir


def test_a_measured_removal(tmp_path, state_dir, no_logs, monkeypatch):
    monkeypatch.setenv("HOME", {home!r})
    code, out = _remove(_worktree(tmp_path))
    assert code == 0 and "saved on this machine" in out, out
'''


def test_a_test_file_outside_the_suite_cannot_write_to_the_real_private_folder(tmp_path: Path) -> None:
    """A script in another folder imported these tests to reproduce a finding.
    `conftest.py` never loaded, so each measured removal saved its fake
    measurement in the developer's private folder (#1384). `HOME` here is a
    stand-in for theirs, so a failure of this test writes to neither."""
    home = tmp_path / "home"
    home.mkdir()
    probe = tmp_path / "elsewhere" / "test_probe.py"
    probe.parent.mkdir()
    probe.write_text(_OUTSIDE.format(home=str(home)))
    ours = ("XDG_STATE_HOME", "WFCTL_TESTS_CHOSE_STATE_HOME", "PYTEST_ADDOPTS")
    env = {k: v for k, v in os.environ.items() if k not in ours}

    ran = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", f"--basetemp={tmp_path / 'base'}",
         str(probe)],
        cwd=probe.parent, capture_output=True, text=True,
        env={**env, "HOME": str(home), "PYTHONPATH": str(REPO)},
    )

    assert ran.returncode == 0, ran.stdout + ran.stderr
    assert "1 passed" in ran.stdout
    assert not (home / ".local").exists()
