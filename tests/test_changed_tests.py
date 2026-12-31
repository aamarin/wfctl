"""`.github/scripts/changed_tests.py`, the test picker in this repository's
light list (#935, `design/935-light-list-matches-test-names`).

Each test builds a scratch repository with a `main` branch, changes some files
on a feature branch, and runs the script with `--dry-run`, which prints the
selection instead of running pytest on it. A rule that selects too little is
the failure that matters here, since the light run then passes over a test the
change broke, and the first to fail is the full run before the PR.
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parent.parent / ".github" / "scripts" / "changed_tests.py"

_TESTS = (
    "tests/conftest.py",
    "tests/test_verify.py",
    "tests/test_verify_light_records.py",
    "tests/test_timings.py",
    "tests/test_cli.py",
    "tests/test_cli_status.py",
    "tests/test_testing_strategy_skill.py",
    "tests/test_testing_strategy_skill_records.py",
    "tests/test_other.py",
    "tests/test_changed_tests.py",
    "tests/test_skill_cross_references.py",
    "tests/test_live_scenarios_checks.py",
    "tests/test_live_scenarios_runner.py",
    "tests/live_scenarios_support.py",
)


def _git(root: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True)


@pytest.fixture
def scratch(tmp_path: Path) -> Path:
    """A repository on a feature branch cut from `main`, holding every file the
    rules map from and to."""
    _git(tmp_path, "init", "-b", "main")
    _git(tmp_path, "config", "user.email", "t@t")
    _git(tmp_path, "config", "user.name", "t")
    for rel in (
        *_TESTS, "wfctl/_verify.py", "wfctl/cli.py", "wfctl/evidence/_timings.py",
        "wfctl/evidence/__init__.py",
        "wfctl/agents/skills/testing-strategy/SKILL.md", "README.md", "pyproject.toml",
        "uv.lock",
    ):
        path = tmp_path / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        # A comment is valid Python and valid TOML, so the real pytest can start here.
        path.write_text("# x\n")
    _git(tmp_path, "add", "-A")
    _git(tmp_path, "commit", "-m", "base")
    _git(tmp_path, "checkout", "-b", "feature")
    return tmp_path


def _change(root: Path, *paths: str) -> None:
    for rel in paths:
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(path.read_text() + "y\n" if path.exists() else "y\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-m", "change")


def _selected(root: Path) -> list[str]:
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--dry-run", "--base", "main"],
        cwd=root, capture_output=True, text=True,
    )
    assert result.returncode == 0, result.stderr
    return result.stdout.splitlines()


def test_a_skill_change_selects_that_skill_s_test_files(scratch: Path) -> None:
    """Most review fixes here change skill text, which coverage tracing can't see."""
    _change(scratch, "wfctl/agents/skills/testing-strategy/SKILL.md")
    assert _selected(scratch) == [
        "tests/test_skill_cross_references.py",
        "tests/test_testing_strategy_skill.py",
        "tests/test_testing_strategy_skill_records.py",
    ]


@pytest.mark.parametrize(
    "path",
    ["wfctl/agents/skills/code-review/SKILL.md", "wfctl/agents/commands/full-verify.md"],
    ids=["skill-with-no-tests-of-its-own", "command"],
)
def test_any_bundled_skill_or_command_change_runs_the_cross_reference_tests(
    scratch: Path, path: str,
) -> None:
    """PR #940 review. Most skills have no test file named for them, and a
    command matched nothing, so a skill-text review fix ran no tests at all and
    a broken cross-reference waited for the full run, or for CI once the PR was
    open."""
    _change(scratch, path)
    assert _selected(scratch) == ["tests/test_skill_cross_references.py"]


@pytest.mark.parametrize(
    ("module", "expected"),
    [
        ("wfctl/_verify.py", ["tests/test_verify.py", "tests/test_verify_light_records.py"]),
        ("wfctl/cli.py", ["tests/test_cli.py", "tests/test_cli_status.py"]),
        ("wfctl/evidence/_timings.py", ["tests/test_timings.py"]),
    ],
    ids=["top-level-private", "top-level-public", "in-a-package"],
)
def test_a_module_change_selects_the_tests_named_for_it(
    scratch: Path, module: str, expected: list[str],
) -> None:
    """`test_<name>.py` and `test_<name>_*.py`. A module inside a package counts
    too, since #768 moves more of them there."""
    _change(scratch, module)
    assert _selected(scratch) == expected


def test_a_test_file_change_selects_that_file(scratch: Path) -> None:
    _change(scratch, "tests/test_other.py")
    assert _selected(scratch) == ["tests/test_other.py"]


@pytest.mark.parametrize("path", ["tests/conftest.py", "pyproject.toml", "uv.lock"])
def test_a_change_that_can_reach_any_test_selects_the_whole_suite(
    scratch: Path, path: str,
) -> None:
    _change(scratch, path)
    assert _selected(scratch) == ["whole suite"]


@pytest.fixture
def scratch_with_test_init(scratch: Path) -> Path:
    """`scratch` with `tests/__init__.py` already on `main`, so a test can modify
    or delete it. `_change` would otherwise add it."""
    _change(scratch, "tests/__init__.py")
    _git(scratch, "branch", "-f", "main")
    return scratch


@pytest.mark.parametrize(
    "also_changed",
    [[], ["wfctl/_verify.py"], ["README.md"]],
    ids=["alone", "with-a-file-that-has-tests", "with-a-file-that-has-none"],
)
def test_a_modified_test_init_selects_the_whole_suite(
    scratch_with_test_init: Path, also_changed: list[str],
) -> None:
    """#1486. Importing any test module runs `tests/__init__.py` first, so a
    mistake there can break them all. A change to it alone passed the light run
    with no tests run, and one beside a module ran only the tests named for that
    module."""
    _change(scratch_with_test_init, "tests/__init__.py", *also_changed)
    assert _selected(scratch_with_test_init) == ["whole suite"]


def test_an_added_test_init_selects_the_whole_suite(scratch: Path) -> None:
    _change(scratch, "tests/__init__.py")
    assert _selected(scratch) == ["whole suite"]


def test_a_deleted_test_init_selects_the_whole_suite(scratch_with_test_init: Path) -> None:
    """A deleted test file selects nothing, but the tests that loaded this one
    are still there and now run without its setup."""
    (scratch_with_test_init / "tests" / "__init__.py").unlink()
    _git(scratch_with_test_init, "add", "-A")
    _git(scratch_with_test_init, "commit", "-m", "remove the test init")
    assert _selected(scratch_with_test_init) == ["whole suite"]


def test_a_docs_only_change_selects_nothing_and_passes(scratch: Path) -> None:
    _change(scratch, "README.md", "docs/guide.md")
    assert _selected(scratch) == ["no tests match the change"]


def test_a_deleted_test_file_is_left_out(scratch: Path) -> None:
    """pytest fails on a path that doesn't exist, which would fail the light
    run for a change that only removed a test."""
    (scratch / "tests" / "test_other.py").unlink()
    _git(scratch, "add", "-A")
    _git(scratch, "commit", "-m", "remove a test")
    assert _selected(scratch) == ["no tests match the change"]


def test_a_package_init_selects_nothing_by_name(scratch: Path) -> None:
    """`__init__.py` names no module, so it maps to no test file."""
    _change(scratch, "wfctl/evidence/__init__.py")
    assert _selected(scratch) == ["no tests match the change"]


def test_a_ci_script_change_selects_the_test_named_for_it(scratch: Path) -> None:
    """A script under `.github/scripts/` has its tests named the same way as a
    module, and it selected nothing, so a change to the picker skipped its own
    tests until the full run."""
    _change(scratch, ".github/scripts/changed_tests.py")
    assert _selected(scratch) == ["tests/test_changed_tests.py"]


def test_a_base_that_doesn_t_exist_is_an_error_line_not_a_traceback(scratch: Path) -> None:
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--dry-run", "--base", "no-such-branch"],
        cwd=scratch, capture_output=True, text=True,
    )
    assert result.returncode == 2
    assert "Traceback" not in result.stderr
    assert "no-such-branch" in result.stderr


@pytest.mark.parametrize(
    "path",
    [
        "live_scenarios/_runner.py",
        "live_scenarios/scenarios/s05.py",
        "live_scenarios/README.md",
        "tests/live_scenarios_examples/5/round-line-matches/printed-line/case.json",
        "tests/live_scenarios_support.py",
    ],
    ids=["module", "scenario", "readme", "example", "test-support"],
)
def test_a_live_scenario_or_example_change_selects_the_scenario_tests(
    scratch: Path, path: str,
) -> None:
    """#1392. The scenario checks are tested on saved examples, and neither a
    scenario file nor an example has a test named for it. A light run after a
    change to either one would pass with the check broken."""
    _change(scratch, path)
    assert _selected(scratch) == [
        "tests/test_live_scenarios_checks.py",
        "tests/test_live_scenarios_runner.py",
    ]


_ECHO_PYTEST = "import sys\nprint('pytest', *sys.argv[1:])\n"


def _command(root: Path) -> str:
    """The pytest command the script runs, read from a stand-in `pytest` module.
    `python -m` looks in the current folder first, so the stand-in is what runs."""
    (root / "pytest.py").write_text(_ECHO_PYTEST)
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--base", "main"], cwd=root, capture_output=True, text=True,
    )
    assert result.returncode == 0, result.stderr
    return result.stdout.strip()


def test_the_whole_suite_runs_on_four_workers(scratch: Path) -> None:
    """A change to `conftest.py` makes every light run a full one, which is the
    slow case the four workers are for (#942)."""
    _change(scratch, "tests/conftest.py")
    assert _command(scratch) == "pytest -q -n 4"


def test_one_test_file_runs_without_workers(scratch: Path) -> None:
    """Each worker imports the whole test setup before it runs anything, and a
    quick file finishes sooner than that pays back (#1402)."""
    _change(scratch, "tests/test_other.py")
    assert _command(scratch) == "pytest -q tests/test_other.py"


def test_two_test_files_run_on_four_workers(scratch: Path) -> None:
    """#1402. A module with a slow test file and one more beside it ran both on
    one worker after every review fix, which took about twice as long."""
    _change(scratch, "wfctl/_verify.py")
    assert _command(scratch) == (
        "pytest -q -n 4 tests/test_verify.py tests/test_verify_light_records.py"
    )


def test_a_failure_on_a_worker_fails_the_script(scratch: Path) -> None:
    """The light run reads only the exit code, so a failure lost between a
    worker and the script would record a broken change as passing."""
    (scratch / "tests" / "test_other.py").write_text("def test_passes():\n    pass\n")
    (scratch / "tests" / "test_verify.py").write_text(
        "import os\n\n\ndef test_breaks():\n"
        "    raise AssertionError(f\"ran on {os.environ.get('PYTEST_XDIST_WORKER')}\")\n"
    )
    _git(scratch, "add", "-A")
    _git(scratch, "commit", "-m", "break a test")
    # The full suite runs this test on a worker, whose name the script's pytest
    # would inherit and print even when it started no workers.
    env = {k: v for k, v in os.environ.items() if not k.startswith("PYTEST_XDIST")}
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--base", "main"],
        cwd=scratch, capture_output=True, text=True, env=env,
    )
    assert result.returncode == 1, result.stdout + result.stderr
    assert "test_verify.py::test_breaks" in result.stdout
    assert "ran on gw" in result.stdout
