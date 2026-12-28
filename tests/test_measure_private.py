"""A measurement goes to wfctl's private folder and nowhere else (#1384).

The spec store and the state repository can both be public, so a measurement
written where either one could commit it would be published on the next store.
"""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest

from tests.fixtures.measure import builders as b
from tests.test_measure_cli import FILES, T, Measured, measured_repo
from tests.test_review_cap_facts import entry
from wfctl import _review
from wfctl.evidence import collect


@pytest.fixture
def measured(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Measured:
    return measured_repo(tmp_path, monkeypatch)


def _measurements(folder: Path) -> list[Path]:
    return sorted(p for p in folder.rglob("*") if p.name in FILES)


def test_measuring_writes_only_to_the_private_folder(measured: Measured) -> None:
    """C1, for O1. `wfctl store specs` pushes the spec folder, so a file there
    would be public in a repository whose specs are."""
    out = measured.run()

    assert _measurements(measured.specs) == []
    assert _measurements(measured.folder) == sorted(measured.folder / name for name in FILES)
    assert str(measured.folder) in out


def test_a_private_folder_a_repository_could_commit_is_refused(
        measured: Measured, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """C2, for O1 and O33. If `WFCTL_STATE_DIR` holds the private folder, the
    next `wfctl store state` would push the measurement."""
    state = tmp_path / "state-repo"
    monkeypatch.setenv("WFCTL_STATE_DIR", str(state))
    monkeypatch.setenv("XDG_STATE_HOME", str(state / "xdg"))

    out = measured.run(code=1)

    assert out.startswith("✗ nothing written: wfctl's private folder is inside the state repository"), out
    assert "Unset WFCTL_STATE_DIR" in out
    assert _measurements(tmp_path) == []


def test_each_sub_issue_of_an_epic_keeps_its_own_measurement(measured: Measured) -> None:
    """C28, for O25. Both sub-issues share the epic's spec folder, and one must
    not overwrite the other's measurement."""
    other = "8-second"
    measured.spec.rmdir()
    epic = measured.specs / "1-epic"
    epic.mkdir()
    (epic / "delivery.md").write_text(
        "## Issue Grouping Map\n\n| Issue | Tasks |\n| --- | --- |\n| #7 | T001 |\n| #8 | T002 |\n")
    subprocess.run(["git", "-C", str(measured.repo), "branch", other], check=True)
    measured.session(b.call(T.format(2), "m2", branch=other, tokens=(0, 0, 0, 7)), name="s2")

    measured.run(b.BRANCH)
    measured.run(other)

    assert _measurements(measured.specs) == []
    output = {branch: measured.summary(measured.private(branch))["values"]["tokens.output"]["value"]
              for branch in (b.BRANCH, other)}
    assert output == {b.BRANCH: 40, other: 7}


def _records(folder: Path) -> set[str]:
    lines = (folder / "measurement-records.jsonl").read_text().splitlines()[1:]
    return {json.loads(line)["id"] for line in lines}


@pytest.mark.parametrize("epic", [False, True], ids=["own-folder", "epics-folder"])
def test_the_first_private_measurement_keeps_the_spec_folders_records(
        epic: bool, measured: Measured) -> None:
    """C24, for O21. Claude Code deletes its logs after a while, so the older
    file can be the only record of a branch's first weeks."""
    made = collect(measured.repo, b.BRANCH).folder
    kept = {name: (made / name).read_bytes() for name in FILES}
    for name in FILES:
        (made / name).unlink()
    old = measured.spec
    if epic:
        measured.spec.rmdir()
        folder = measured.specs / "1-epic"
        folder.mkdir()
        (folder / "delivery.md").write_text(
            "## Issue Grouping Map\n\n| Issue | Tasks |\n| --- | --- |\n| #7 | T001 |\n| #8 | T002 |\n")
        old = folder / "measurements" / b.BRANCH
        old.mkdir(parents=True)
    for name, content in kept.items():
        (old / name).write_bytes(content)
    for log in measured.logs.rglob("*.jsonl"):
        log.unlink()

    measured.run()

    assert (measured.folder / "measurement-records.jsonl").is_file()
    assert "m1" in _records(measured.folder)
    assert measured.summary()["values"]["tokens.output"]["value"] == 40
    assert {name: (old / name).read_bytes() for name in FILES} == kept


def test_the_spec_folders_records_are_read_only_the_first_time(measured: Measured) -> None:
    """O21. The private records already hold them, and a sibling can change the
    folder an epic's children share."""
    measured.run()
    (measured.spec / "measurement-records.jsonl").write_text("not a records file\n")

    measured.run()


def test_the_cost_of_a_round_comes_from_the_private_measurement_first(measured: Measured) -> None:
    """C22, for O20. An older wfctl left a measurement in the spec folder, and
    its figures stop at the upgrade."""
    for folder, tokens in ((measured.spec, 111), (measured.folder, 222)):
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "measurement.json").write_text(json.dumps(
            {"schema": 2, "reviews": [entry("code", 1, tokens, seconds=60)]}))

    assert "code: 222 output tokens" in _review._cost_at_cap(measured.repo, b.BRANCH, ["code"])
