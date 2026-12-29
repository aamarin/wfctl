"""When the status contract's sample repositories are built, and for whom.

`conftest.py` built them as it was imported, so every pytest process started 801
others before its first test, and only one test file used the result (#1410).

Each test here watches a separate Python process. This one may have imported
`conftest.py` or built the repositories already, and then there would be nothing
left to see.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent

# More than `subprocess`, so a build that started git another way would still be
# seen. `multiprocessing` can start a process that Python doesn't report here.
_IMPORT_CONFTEST = """
import json, sys
started = []
ways = {"subprocess.Popen", "os.posix_spawn", "os.fork", "os.forkpty", "os.system", "os.exec"}
sys.addaudithook(lambda event, args: event in ways and started.append(f"{event} {args}"[:200]))
import tests.conftest
print(json.dumps(started))
"""

# Counts the builds that finish, since one contract test makes a build fail
# partway on purpose. Loaded with `-p`, which comes before `conftest.py`.
_COUNT_BUILDS = """
import os, pathlib
from wfctl import _contract

build, finished = _contract.fixture_states, []

def counted():
    states = build()
    finished.append(sorted(states))
    return states

_contract.fixture_states = counted

def pytest_sessionfinish():
    pathlib.Path(os.environ["BUILDS_FINISHED"]).write_text(str(len(finished)))
"""

# Two tests that change the variable, the folder, and the payloads they get, and
# a third that reads what the build saw. The stand-ins cover each step that reads
# the environment: building the repositories, and computing the payloads.
_TESTS_THAT_CHANGE_THINGS = """
import os
from types import SimpleNamespace

import pytest

from tests import conftest
from wfctl import _contract, _pipeline

saw = []

def where():
    return os.environ.get("WFCTL_BRANCH"), os.getcwd()

before = where()

def stand_in(step, result):
    def call(*args):
        saw.append((step, *where()))
        return result
    return call

gone = os.path.join(os.path.dirname(__file__), "no-such-repository")
sample = SimpleNamespace(repo_root=gone, spec_dir=gone, agent_dir=gone, branch="sample")
_contract.fixture_states = stand_in("build", {"sample": sample})
_pipeline.build_report = stand_in("report", None)
conftest.payload_of = stand_in("payload", {"steps": []})

@pytest.fixture(autouse=True)
def changed(monkeypatch, tmp_path):
    monkeypatch.setenv("WFCTL_BRANCH", "changed-by-a-test")
    monkeypatch.chdir(tmp_path)

@pytest.mark.parametrize("turn", [1, 2])
def test_each_turn_starts_from_the_built_payloads(contract_payloads, turn):
    assert where() != before
    assert contract_payloads == {"sample": {"steps": []}}
    contract_payloads["sample"]["steps"].append("changed")

def test_the_build_ran_once_and_saw_neither_change():
    assert saw == [(step, *before) for step in ("build", "report", "payload")]
"""


def _run(args: list[str], **env: str) -> subprocess.CompletedProcess[str]:
    # Options a developer exports for their own runs, such as `-n 2`, would change
    # what an inner pytest runs and where.
    kept = {name: value for name, value in os.environ.items() if name != "PYTEST_ADDOPTS"}
    return subprocess.run(
        [sys.executable, *args], cwd=REPO, env={**kept, **env}, capture_output=True, text=True,
    )


def test_importing_conftest_starts_no_process() -> None:
    result = _run(["-c", _IMPORT_CONFTEST])

    assert result.returncode == 0, result.stderr
    started = json.loads(result.stdout)
    assert not started, f"importing conftest started {len(started)} processes, first {started[0]}"


def test_a_process_that_runs_every_contract_test_builds_the_repositories_once(tmp_path: Path) -> None:
    """Runs both files in full, so a test that builds a set of its own counts too.
    `test_status_payload_bytes.py` did, and used one of the seven."""
    (tmp_path / "count_builds.py").write_text(_COUNT_BUILDS)
    count = tmp_path / "count"

    result = _run(
        ["-m", "pytest", "-q", "-p", "count_builds", "-p", "no:cacheprovider",
         "--basetemp", str(tmp_path / "inner"),
         "tests/test_status_contract.py", "tests/test_status_payload_bytes.py"],
        PYTHONPATH=str(tmp_path), BUILDS_FINISHED=str(count),
    )

    assert result.returncode == 0, result.stdout + result.stderr
    assert count.read_text() == "1"


def test_a_test_changes_neither_the_build_nor_the_next_tests_payloads(tmp_path: Path) -> None:
    """The build used to run before any test could change anything. Now it runs
    when the first test asks for it, and that test's own fixtures may have
    changed the environment or the folder, which `build_report` and `payload_of`
    both read."""
    inner = tmp_path / "test_changes.py"
    inner.write_text(_TESTS_THAT_CHANGE_THINGS)

    # Without the two folder options, pytest lists every folder above the file,
    # which took minutes with thousands of others in the temp folder.
    result = _run([
        "-m", "pytest", "-q", "-c", str(REPO / "pyproject.toml"), "-p", "tests.conftest",
        "--rootdir", str(tmp_path), "--confcutdir", str(tmp_path),
        "-p", "no:cacheprovider", "--basetemp", str(tmp_path / "inner"), str(inner),
    ])

    assert result.returncode == 0, result.stdout + result.stderr
    assert "3 passed" in result.stdout


def test_a_replaced_step_table_reaches_no_later_test(tmp_path: Path) -> None:
    """`_declared` copies the step table as it's imported. The build used to
    import it before any test ran. Without that, a test that replaces the table
    can be the first to import it, and every later test in the process reads the
    replacement. The full suite can't show this, since another test file imports
    `_declared` before the first test runs."""
    result = _run([
        "-m", "pytest", "-q", "-p", "no:cacheprovider", "--basetemp", str(tmp_path / "inner"),
        "tests/test_evidence.py::test_infer_steps_hands_every_reader_the_approval_mode",
        "tests/test_step_none.py::test_context_applies_only_to_the_software_design_pass",
    ])

    assert result.returncode == 0, result.stdout + result.stderr


def test_settings_in_the_developers_shell_reach_no_inner_run(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """With `PYTEST_ADDOPTS="-n 2"` exported, the test that counts builds failed,
    since the workers did the building. With `WFCTL_REPO_ROOT` exported,
    `test_status_payload_bytes.py` asked wfctl about another repository."""
    monkeypatch.setenv("PYTEST_ADDOPTS", "-k no_test_has_this_name")
    monkeypatch.setenv("WFCTL_REPO_ROOT", str(tmp_path))

    result = _run([
        "-m", "pytest", "-q", "-p", "no:cacheprovider", "--basetemp", str(tmp_path / "inner"),
        "tests/test_status_payload_bytes.py::test_raw_stdout_keeps_non_ascii_bytes_as_utf8",
    ])

    assert result.returncode == 0, result.stdout + result.stderr
