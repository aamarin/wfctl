"""The `faults` key in `wfctl.json`, which tells `wfctl fault` how to run the
tests and which paths are tests.

`check config` and `fault run` read the key through one parser, so a key that
`check config` passes can't crash `fault run` (C22).
"""
from __future__ import annotations

import json
import types
from pathlib import Path

import pytest
from typer.testing import CliRunner

from wfctl import _review
from wfctl.cli import app
from wfctl.evidence._faults import DEFAULT_TIMEOUT, FaultsConfig, faults_config_problems, parse_faults

from tests.fault_fixture import build, faults_key

runner = CliRunner()

GOOD = {"command": ["pytest", "--junitxml={report}"], "tests": ["tests/*"]}


def test_a_well_formed_key_parses_with_the_default_timeout() -> None:
    assert parse_faults(GOOD) == (
        FaultsConfig(("pytest", "--junitxml={report}"), ("tests/*",), DEFAULT_TIMEOUT), [],
    )
    assert DEFAULT_TIMEOUT == 600


MALFORMED = [
    ("not-object", ["pytest"], "faults isn't an object"),
    ("no-command", {"tests": ["tests/*"]}, "faults.command is missing"),
    ("command-string", {**GOOD, "command": "pytest --junitxml={report}"},
     "faults.command isn't a list of non-empty strings"),
    ("command-empty-token", {**GOOD, "command": ["pytest", "", "--junitxml={report}"]},
     "faults.command isn't a list of non-empty strings"),
    ("no-report", {**GOOD, "command": ["pytest"]},
     "faults.command has no token carrying {report}, where the report goes"),
    ("two-reports", {**GOOD, "command": ["pytest", "--junitxml={report}", "--x={report}"]},
     "faults.command has 2 tokens carrying {report}; it needs exactly one"),
    ("no-tests", {"command": GOOD["command"]}, "faults.tests is missing or empty"),
    ("empty-tests", {**GOOD, "tests": []}, "faults.tests is missing or empty"),
    ("pattern-not-string", {**GOOD, "tests": ["tests/*", 3]},
     "faults.tests holds a pattern that isn't a non-empty string"),
    ("timeout-zero", {**GOOD, "timeout": 0}, "faults.timeout isn't a positive whole number of seconds"),
    ("timeout-float", {**GOOD, "timeout": 1.5}, "faults.timeout isn't a positive whole number of seconds"),
    ("timeout-bool", {**GOOD, "timeout": True}, "faults.timeout isn't a positive whole number of seconds"),
    # A value `Popen.wait` can't take passed `check config` and then crashed
    # `fault run` with an OverflowError.
    ("timeout-huge", {**GOOD, "timeout": 10**400}, "faults.timeout is more than 86400 seconds (one day)"),
    # Git never prints `./` or a leading `/`, so such a pattern matched
    # nothing, and a fault that edited a test ran as if it hadn't.
    ("pattern-dot-slash", {**GOOD, "tests": ["./tests/*"]},
     "faults.tests pattern ./tests/* starts with ./ or /, which matches nothing"),
    ("pattern-absolute", {**GOOD, "tests": ["/tests/*"]},
     "faults.tests pattern /tests/* starts with ./ or /, which matches nothing"),
    # Git prints file paths, never a folder with a trailing `/`, so `tests/`
    # matched nothing for the same reason.
    ("pattern-trailing-slash", {**GOOD, "tests": ["tests/"]},
     "faults.tests pattern tests/ ends with /, which matches nothing"),
    # `fnmatchcase` reads `**/` as two stars and a slash, so it needs at least
    # one folder there. `tests/**/*.py` missed `tests/test_x.py`, and a fault
    # editing that file ran as if it left the tests alone.
    ("pattern-double-star", {**GOOD, "tests": ["tests/**/*.py"]},
     "faults.tests pattern tests/**/*.py uses **/, which misses a file with no folder there. "
     "A single * already matches /"),
    ("pattern-leading-double-star", {**GOOD, "tests": ["**/conftest.py"]},
     "faults.tests pattern **/conftest.py uses **/, which misses a file with no folder there. "
     "A single * already matches /"),
    ("unknown-field", {**GOOD, "retries": 2}, "faults has an unknown field: retries"),
]


@pytest.mark.parametrize(("value", "problem"), [(v, p) for _, v, p in MALFORMED],
                         ids=[i for i, _, _ in MALFORMED])
def test_each_malformed_shape_is_one_problem_and_no_config(value: object, problem: str) -> None:
    """C22: every shape `data-model.md` lists is a finding, never a crash later
    in `fault run`."""
    assert parse_faults(value) == (None, [problem])


@pytest.mark.parametrize(("value", "problem"), [(v, p) for _, v, p in MALFORMED],
                         ids=[i for i, _, _ in MALFORMED])
def test_check_config_prints_the_same_problem(
    storyctl_dir: types.SimpleNamespace, value: object, problem: str,
) -> None:
    (storyctl_dir.repo_root / "wfctl.json").write_text(json.dumps({"faults": value}))
    result = runner.invoke(app, ["check", "config"])
    assert result.exit_code == 1, result.output
    assert f"  - {problem}" in result.output
    assert faults_config_problems(storyctl_dir.repo_root) == [problem]


def test_a_file_without_the_key_has_no_problem(tmp_path: Path) -> None:
    """Most repositories never run faults, so the key's absence is silent."""
    assert faults_config_problems(tmp_path) == []
    (tmp_path / "wfctl.json").write_text("{}")
    assert faults_config_problems(tmp_path) == []


def test_trunk_config_returns_what_the_private_reader_returns(tmp_path: Path) -> None:
    """The fault module reads the trunk through the public wrapper, so the
    private name isn't imported from another module (research R7)."""
    repo = build(tmp_path)
    assert _review.trunk_config(repo) == _review._trunk_config(repo, None, None)
    ref, data, reason = _review.trunk_config(repo)
    assert (ref, reason) == ("origin/main", None)
    assert data == {"faults": faults_key()}


def test_a_nul_character_in_the_command_is_a_finding() -> None:
    """`Popen` raises ValueError on one, which nothing catches, so `check
    config` has to refuse it first."""
    config, problems = parse_faults(
        {"command": ["pytest", "a\0b", "--junitxml={report}"], "tests": ["tests/*"]}
    )
    assert config is None
    assert "NUL" in problems[0]
