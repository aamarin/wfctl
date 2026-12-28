"""The shape file ships with the package (FR-012b).

Marked `builds_wheel`: this shells out to a real `python -m build`, which
costs seconds rather than milliseconds — the same reasoning `runs_mypy`
carries for the tests that shell out to mypy.
"""
from __future__ import annotations

import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent


@pytest.mark.builds_wheel
def test_the_shipped_shape_file_is_a_member_of_the_built_wheel(tmp_path: Path) -> None:
    """A missing `graft`/package-data entry ships a wheel whose contract file
    is absent — the command still works and the version it emits is still
    correct (FR-011), but the document `SC-005` promises a reader is gone.
    This is the failure that must be caught before release, not by a
    consumer at runtime (FR-012b).

    Built from a copy, since a build writes `build/` and `wfctl.egg-info/` into
    the folder it runs in, and `test_live_scenarios_cli.py` builds in the
    repository. Two builds at once on two workers would share both (#942). Only
    tracked files are copied, so neither folder comes along."""
    source = tmp_path / "source"
    tracked = subprocess.run(
        ["git", "ls-files", "-z", "wfctl", "pyproject.toml", "MANIFEST.in", "LICENSE"],
        cwd=REPO_ROOT, check=True, capture_output=True, text=True,
    ).stdout.split("\0")
    for name in filter(None, tracked):
        (source / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(REPO_ROOT / name, source / name)
    assert not (source / "build").exists() and not list(source.glob("*.egg-info"))

    subprocess.run(
        [sys.executable, "-m", "build", "--wheel", "--outdir", str(tmp_path)],
        cwd=source, check=True, capture_output=True,
    )
    assert (source / "build").is_dir(), "the build ran somewhere else"
    wheels = list(tmp_path.glob("*.whl"))
    assert len(wheels) == 1, wheels

    with zipfile.ZipFile(wheels[0]) as wheel:
        names = wheel.namelist()
    assert "wfctl/contracts/status-payload.json" in names
