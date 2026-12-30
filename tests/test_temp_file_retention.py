"""Tests for which temp files a run of this suite leaves behind (#1479)."""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

_PROBE = '''
import pytest


@pytest.fixture
def broken_setup(tmp_path):
    (tmp_path / "setup_error").touch()
    raise RuntimeError


@pytest.fixture
def broken_teardown(tmp_path):
    (tmp_path / "teardown_error").touch()
    yield
    raise RuntimeError


def test_passes(tmp_path):
    (tmp_path / "passed").touch()


def test_fails(tmp_path):
    (tmp_path / "failed").touch()
    assert False


def test_setup_error(broken_setup):
    pass


def test_teardown_error(broken_teardown):
    pass
'''


def _files_left(tmp_path: Path, *options: str) -> set[str]:
    """The files left by an inner run under this repository's own settings.

    The inner run drops `PYTEST_ADDOPTS`, since someone running the suite with
    the override `AGENTS.md` documents would otherwise change its result."""
    probe = tmp_path / "test_probe.py"
    probe.write_text(_PROBE)
    base = tmp_path / "base"

    # Without `--confcutdir`, pytest lists every folder above the probe, which
    # takes seconds once the temp folder holds thousands of others. `--color=no`
    # keeps the summary line plain when the shell sets `PY_COLORS`.
    ran = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "--color=no", "-p", "no:cacheprovider",
         "-c", str(REPO / "pyproject.toml"), f"--confcutdir={tmp_path}", f"--basetemp={base}", *options, str(probe)],
        cwd=tmp_path, capture_output=True, text=True,
        env={k: v for k, v in os.environ.items() if k != "PYTEST_ADDOPTS"},
    )

    # `test_teardown_error` counts as a pass and an error, since its body passed.
    assert "1 failed, 2 passed, 2 errors" in ran.stdout, ran.stdout + ran.stderr
    return {path.name for path in base.rglob("*") if path.is_file()}


def test_a_run_keeps_only_the_files_of_a_test_whose_body_failed(tmp_path: Path) -> None:
    """A full run left 1.4 million files, and a later run took 143 s to delete
    them (#1475). Losing the files of a setup or teardown error is the exception
    the maintainer accepted. If a newer pytest keeps those files, this fails, and
    `AGENTS.md` no longer needs to warn about them."""
    assert _files_left(tmp_path) == {"failed"}


def test_the_documented_override_keeps_every_tests_files(tmp_path: Path) -> None:
    """The override is the only way to see the files of a setup or teardown
    error, so it has to win over the setting in `pyproject.toml`."""
    left = _files_left(tmp_path, "-o", "tmp_path_retention_policy=all")

    assert left == {"passed", "failed", "setup_error", "teardown_error"}
