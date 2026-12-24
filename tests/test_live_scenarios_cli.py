"""The `live_scenarios` command, and what keeps it out of the shipped wheel (#1392).

Nothing here starts an agent session. The tests that reach a session use the
stand-in `claude` from `live_scenarios_support`.
"""
from __future__ import annotations

import subprocess
import sys
import zipfile
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent


def _shipped_scenario_files(names: list[str]) -> list[str]:
    """The members of a wheel that belong to the scenario runner."""
    return [name for name in names if "live_scenarios" in name]


@pytest.mark.builds_wheel
def test_the_built_wheel_has_no_live_scenarios_file(tmp_path: Path) -> None:
    """Every wfctl user would otherwise install a tool that tests wfctl's own
    instructions. The folder sits at the repository root, so one widened
    `include` pattern in `pyproject.toml` would ship it."""
    subprocess.run(
        [sys.executable, "-m", "build", "--wheel", "--outdir", str(tmp_path)],
        cwd=REPO_ROOT, check=True, capture_output=True,
    )
    [wheel_path] = tmp_path.glob("*.whl")
    with zipfile.ZipFile(wheel_path) as wheel:
        names = wheel.namelist()
    assert "wfctl/cli.py" in names
    assert _shipped_scenario_files(names) == []


def test_the_wheel_check_finds_a_scenario_file_that_was_shipped() -> None:
    """The wheel has none before this change either, so the test above can't
    show that its check works."""
    names = ["wfctl/cli.py", "live_scenarios/_runner.py"]
    assert _shipped_scenario_files(names) == ["live_scenarios/_runner.py"]
