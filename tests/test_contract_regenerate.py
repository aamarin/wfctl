"""`wfctl contract regenerate` (T031, T032), run against a copy of the two files
this repository ships: `wfctl/contracts/status-payload.json` and
`wfctl/_pipeline.py`.

The command rewrites files beside its own module. These tests used to corrupt the
shipped files and restore them in a `finally`, so another test reading one at that
moment failed, and a run killed partway left the file deleted (#942).
"""
from __future__ import annotations

import json
import shutil
import tempfile
import types
from collections.abc import Iterator
from pathlib import Path

import pytest
from typer.testing import CliRunner

import wfctl.cli as cli_module
from wfctl.cli import app

runner = CliRunner()

PACKAGE = Path(__file__).resolve().parent.parent / "wfctl"
SHIPPED = (PACKAGE / "contracts" / "status-payload.json", PACKAGE / "_pipeline.py")


@pytest.fixture(autouse=True)
def _shipped_files_are_left_alone() -> Iterator[None]:
    """Fail any test here that writes to a shipped file, even one that puts the
    same text back, since a test on another worker can read it in between."""
    def identities() -> list[tuple[int, int, bytes]]:
        return [(p.stat().st_ino, p.stat().st_mtime_ns, p.read_bytes()) for p in SHIPPED]

    before = identities()
    yield
    assert identities() == before, "this test rewrote a file wfctl ships"


@pytest.fixture
def shipped(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> types.SimpleNamespace:
    """Copies of the two files, which the command edits instead of the real ones.

    The command finds both beside `cli.py`, so pointing the module's `__file__`
    at the copied folder is enough."""
    package = tmp_path / "package" / "wfctl"
    (package / "contracts").mkdir(parents=True)
    contract, pipeline = package / "contracts" / "status-payload.json", package / "_pipeline.py"
    for source, copy in zip(SHIPPED, (contract, pipeline)):
        shutil.copyfile(source, copy)
    monkeypatch.setattr(cli_module, "__file__", str(package / "cli.py"))
    return types.SimpleNamespace(contract=contract, pipeline=pipeline)


def _drift(contract: Path) -> dict:
    """Give the contract one wrong type for the command to correct."""
    corrupted = json.loads(contract.read_text())
    corrupted["paths"]["spec_dir"] = "string"
    contract.write_text(json.dumps(corrupted, indent=2))
    return corrupted


def test_regenerate_cleans_up_its_throwaway_repos(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, shipped: types.SimpleNamespace,
) -> None:
    """`_init_throwaway_repo` never removes the directory it creates — seven
    fixture repos plus the live probe, eight per run, with no cleanup short of
    OS temp reaping. This is the one caller invoked repeatedly by a developer
    rather than once per test process, so it removes what it built.

    Measured in a directory of its own: the system temp directory is written
    by every process on the machine, and a `contract-*` directory another
    worktree's test run created between two listings read as a leak here
    (#539). `mkdtemp` runs in this process and `gettempdir()` reads
    `tempfile.tempdir`, so pointing that at `tmp_path` is what the command
    sees too.

    The directories `mkdtemp` hands out are recorded and counted. Without
    that, a command that stopped honouring the patch, say by passing `dir=`,
    would leak into the system temp directory while `tmp_path` stayed empty,
    and this test would pass forever."""
    monkeypatch.setattr(tempfile, "tempdir", str(tmp_path))
    real_mkdtemp = tempfile.mkdtemp
    made: list[Path] = []

    def recording_mkdtemp(*args: object, **kwargs: object) -> str:
        path = real_mkdtemp(*args, **kwargs)  # type: ignore[call-overload]
        made.append(Path(path))
        return str(path)

    monkeypatch.setattr(tempfile, "mkdtemp", recording_mkdtemp)

    result = runner.invoke(app, ["contract", "regenerate"])

    assert result.exit_code == 0
    assert len(made) == 8
    assert all(p.parent == tmp_path for p in made)
    assert not any(p.exists() for p in made)


def test_a_clean_tree_reports_no_change_and_writes_nothing(shipped: types.SimpleNamespace) -> None:
    before = shipped.contract.read_bytes()

    result = runner.invoke(app, ["contract", "regenerate"])

    assert result.exit_code == 0
    assert "no change" in result.output
    assert shipped.contract.read_bytes() == before


def test_hold_version_moves_the_paths_and_leaves_the_version(shipped: types.SimpleNamespace) -> None:
    corrupted = _drift(shipped.contract)

    result = runner.invoke(app, ["contract", "regenerate", "--hold-version"])

    assert result.exit_code == 0
    assert "version held" in result.output
    assert "commit body" in result.output
    after = json.loads(shipped.contract.read_text())
    assert after["paths"]["spec_dir"] == "string | null"
    assert after["version"] == corrupted["version"]


def test_a_missing_file_is_created_without_a_spurious_bump(shipped: types.SimpleNamespace) -> None:
    """`bump({}, observed)` reads every observed path as newly added and
    always returns "minor" — a bump this case does not owe, since nothing
    changed shape; there was simply no prior file to diff against."""
    from wfctl._pipeline import STATUS_PAYLOAD_VERSION

    original_pipeline = shipped.pipeline.read_text()
    shipped.contract.unlink()

    result = runner.invoke(app, ["contract", "regenerate"])

    assert result.exit_code == 0
    assert "no prior baseline" in result.output
    assert json.loads(shipped.contract.read_text())["version"] == STATUS_PAYLOAD_VERSION
    assert shipped.pipeline.read_text() == original_pipeline


def test_a_version_move_that_cannot_find_the_declaration_fails_and_writes_nothing(
    shipped: types.SimpleNamespace, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """`_rewrite_status_payload_version` returns `False` when it cannot find
    exactly one `STATUS_PAYLOAD_VERSION = "..."` line — an innocuous reformat
    upstream, say. Before this test, the command wrote the bumped contract
    file first and only printed a red line about it, exiting 0: a script
    driving this command reads success, and the tree is left with the shipped
    file and the constant disagreeing — exactly what the version-agreement
    test in test_status_contract.py exists to catch, but only once committed."""
    original_pipeline = shipped.pipeline.read_text()
    corrupted = _drift(shipped.contract)
    monkeypatch.setattr(cli_module, "_rewrite_status_payload_version", lambda new_version: False)

    result = runner.invoke(app, ["contract", "regenerate"])

    assert result.exit_code != 0
    assert "could not be moved" in result.output
    assert shipped.contract.read_text() == json.dumps(corrupted, indent=2)
    assert shipped.pipeline.read_text() == original_pipeline


def test_a_bump_moves_both_the_file_and_the_pipeline_constant(shipped: types.SimpleNamespace) -> None:
    corrupted = _drift(shipped.contract)

    result = runner.invoke(app, ["contract", "regenerate"])

    assert result.exit_code == 0
    assert "major" in result.output
    after = json.loads(shipped.contract.read_text())
    assert after["version"] != corrupted["version"]
    assert f'STATUS_PAYLOAD_VERSION = "{after["version"]}"' in shipped.pipeline.read_text()
