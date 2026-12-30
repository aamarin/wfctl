"""The `live_scenarios` command, and what keeps it out of the shipped wheel (#1392).

Nothing here starts an agent session. The tests that reach a session use the
stand-in `claude` from `live_scenarios_support`.
"""
from __future__ import annotations

import ast
import os
import subprocess
import sys
import zipfile
from dataclasses import replace
from pathlib import Path

import pytest

from live_scenarios import _cli, _runner
from live_scenarios._attempt import Planned, SavedRun
from live_scenarios._model import Check, Finding, Objective, Scenario, Session, Variant
from live_scenarios.fixtures._repository import Repository, prompt_hashes
from live_scenarios.scenarios import SCENARIOS
from tests.live_scenarios_support import (
    RECORD, StandInClaude, build_small, outcome, saved, turn,
)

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


@pytest.fixture
def claude(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> StandInClaude:
    stand_in = StandInClaude(tmp_path / "stand-in")
    monkeypatch.setenv("PATH", f"{stand_in.folder}{os.pathsep}{os.environ['PATH']}")
    return stand_in


@pytest.fixture
def results(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Where the runs in a test are saved."""
    root = tmp_path / "state/.live-scenarios"
    monkeypatch.setattr(_cli, "results_root", lambda: root)
    monkeypatch.setattr(_cli, "summary_path", lambda: tmp_path / "spec/live-scenarios.md")
    return root


@pytest.fixture
def installed(monkeypatch: pytest.MonkeyPatch) -> None:
    """Use the suite's own wfctl, since installing a commit takes seconds. One
    test in `test_live_scenarios_runner.py` installs a real one."""
    monkeypatch.setattr(_runner, "install", lambda commit, to: _runner.Tested(
        commit, Path(sys.prefix), Path(sys.executable).parent / "wfctl"))


def made_up(number: int, *names: str, cap: float = 1.5) -> Scenario:
    """A scenario whose first variant runs by default."""
    return Scenario(number=number, title=f"Made-up scenario {number}", variants=tuple(
        Variant(name=name, build=build_small, expected=lambda repository: [], checks=(), default=at == 0,
                sessions=(Session(("/plan-review",), cap=cap),))
        for at, name in enumerate(names or ("main",))
    ))


@pytest.fixture
def scenarios(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(_cli, "SCENARIOS", (made_up(5, "main", "other"), made_up(6, cap=0.75)))


def sources() -> dict[str, str]:
    folder = REPO_ROOT / "live_scenarios"
    return {str(path.relative_to(folder)): path.read_text() for path in folder.rglob("*.py")}


def test_no_module_in_the_folder_imports_wfctl() -> None:
    """The runner tests whichever commit it's given, so the code it imports
    can't come from the checkout."""
    found = [
        name for name, text in sources().items() for node in ast.walk(ast.parse(text))
        if isinstance(node, ast.Import | ast.ImportFrom)
        and "wfctl" in {(getattr(node, "module", "") or "").split(".")[0],
                        *(alias.name.split(".")[0] for alias in node.names)}
    ]
    assert found == []


def started_programs(text: str) -> set[object]:
    """What each command line in a module starts, and each program it looks up."""
    found: set[object] = set()
    for node in ast.walk(ast.parse(text)):
        items = node.elts if isinstance(node, ast.List | ast.Tuple) else getattr(node, "args", [])
        if isinstance(items, list) and items and isinstance(items[0], ast.Constant):
            found.add(items[0].value)
    return found


def test_only_the_runner_can_start_an_agent() -> None:
    """One place starts sessions, so one place has to hold the cap."""
    starting = {name for name, text in sources().items() if "claude" in started_programs(text)}
    assert starting == {"_runner.py"}


def test_the_plan_says_what_a_run_would_cost_and_starts_nothing(
    claude: StandInClaude, results: Path, installed: None, scenarios: None, tmp_path: Path,
    capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The maintainer says yes to this text, so all of it is compared."""
    monkeypatch.setattr(_runner, "resolve", lambda rev: "1" * 40)
    monkeypatch.setattr(_runner, "uncommitted_edits", lambda: ["wfctl/cli.py"])
    assert _cli.main(["run", "5", "--repeat", "3"]) == 0
    assert capsys.readouterr().out == f"""\
The plan for this run. Nothing starts without --start.

wfctl commit: {"1" * 40}
Model: claude-sonnet-5-6, high effort

Scenario 5: Made-up scenario 5
  main: 3 attempts, 1 session each, capped at $1.50

Sessions: 3
Total cap: $4.50, approximate, since a session can finish the request that crosses its cap
Variants not selected: 5:other
Results stay on this machine, since the state folder has nowhere to push
Warning: wfctl/ has uncommitted edits, and this run won't test them: wfctl/cli.py
"""
    assert claude.messages == []
    assert not results.exists()


def test_the_plan_counts_saved_attempts_that_already_match(
    claude: StandInClaude, results: Path, installed: None, scenarios: None, tmp_path: Path,
    capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Three attempts can come from more than one day, so a run that would
    repeat a saved one says so before anybody pays for it."""
    monkeypatch.setattr(_runner, "resolve", lambda rev: "1" * 40)
    variant = made_up(5).variants[0]
    repository = Repository(tmp_path / "another", Path(sys.executable).parent / "wfctl")
    build_small(repository)
    match = {"start": repository.starting_hash(variant.sessions), "allow": [],
             "prompts": prompt_hashes(variant.sessions)}
    run = SavedRun.create(results / "a-run", {
        "commit": "1" * 40, "model": RECORD["model"], "effort": "high", "summary": None,
        "planned": [{"scenario": 5, "variant": "main", "attempt": n} for n in (1, 2, 3)],
        "not_selected": [], "cannot_run": {},
    })
    for number, (changes, ended) in enumerate([
        ({}, outcome()), ({"effort": "low"}, outcome()), ({}, outcome(finished=False)),
    ], 1):
        attempt = saved(run.folder_of(Planned(5, "main", number)), **{**match, **changes})
        attempt.save_outcome(ended)
    # One damaged attempt can't stop a plan from being printed.
    (results / "another-run/5-main/1").mkdir(parents=True)
    (results / "another-run/5-main/1/attempt.json").write_text("{")
    ended_badly = saved(results / "a-third-run/5-main/1", **match)
    (ended_badly.folder / "outcome.json").write_text("{")
    assert _cli.main(["run", "5"]) == 0
    out = capsys.readouterr().out
    assert "  main: 1 attempt, 1 session, capped at $1.50\n    1 saved attempt already matches" in out


def test_a_plan_can_name_a_variant_or_all_of_them(
    claude: StandInClaude, results: Path, installed: None, scenarios: None,
    capsys: pytest.CaptureFixture[str],
) -> None:
    for targets, lines in {
        ("all",): ["Sessions: 2", "Total cap: $2.25", "Variants not selected: 5:other"],
        ("5:other",): ["Sessions: 1", "Variants not selected: 5:main"],
        ("5:all", "5"): ["Sessions: 2", "Variants not selected: none"],
    }.items():
        assert _cli.main(["run", *targets]) == 0
        out = capsys.readouterr().out
        assert [line for line in lines if line not in out] == [], out


@pytest.mark.parametrize(
    ("prints", "named"),
    [("FEATURE_DIR='/specs/9001 export'", Path("/specs/9001 export/live-scenarios.md")), ("FEATURE_DIR=''", None)],
    ids=["named", "no-folder"],
)
def test_the_summary_goes_in_the_spec_folder_wfctl_names(
    prints: str, named: Path | None, tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    program = tmp_path / "wfctl"
    program.write_text(f'#!/bin/sh\necho "REPO_ROOT=\'/x\'"\necho "{prints}"\n')
    program.chmod(0o755)
    monkeypatch.setattr(_cli, "WFCTL", program)
    assert _cli.summary_path() == named
    monkeypatch.setattr(_cli, "WFCTL", tmp_path / "missing")
    assert _cli.summary_path() is None


@pytest.mark.parametrize("target", ["7", "5:nobody", "five", "5:"])
def test_an_unknown_scenario_prints_the_names_that_exist(
    target: str, claude: StandInClaude, results: Path, installed: None, scenarios: None,
    capsys: pytest.CaptureFixture[str],
) -> None:
    assert _cli.main(["run", target, "--start"]) == 2
    said = capsys.readouterr()
    assert target in said.err
    for name in ("5:main", "5:other", "6:main", "all"):
        assert name in said.err
    assert said.out == "" and claude.messages == []


def shows(number: int, kind: str, issue: int | None = None) -> Scenario:
    """A made-up scenario whose one check always finds the same thing."""
    scenario = made_up(number)
    check = Check("made-up", "A made-up rule.", lambda _: Finding(kind, "made-up evidence"),
                  frozenset({"pass", "fail", "not reached"}), known_failure=issue)
    return replace(scenario, variants=(replace(scenario.variants[0], checks=(check,)),))


@pytest.mark.parametrize(
    ("scenarios", "options", "code", "sessions"),
    [
        ((shows(5, "fail"),), [], 0, 0),
        ((shows(5, "pass"), shows(6, "pass")), ["--start"], 0, 2),
        ((shows(5, "pass"), shows(6, "fail", 912)), ["--start"], 0, 2),
        ((shows(5, "not reached"), shows(6, "fail")), ["--start"], 1, 2),
        ((shows(5, "not reached"), shows(6, "pass")), ["--start"], 2, 2),
        ((shows(5, "pass"),), ["--start", "--repeat", "0"], 2, 0),
        ((shows(5, "pass"),), ["--start", "--rev", "no-such-commit"], 2, 0),
    ],
    ids=["plan", "all-pass", "known-failure", "failure-beside-not-run", "only-not-run",
         "no-attempts", "unknown-commit"],
)
def test_the_exit_code_says_how_the_run_went(
    scenarios: tuple[Scenario, ...], options: list[str], code: int, sessions: int,
    claude: StandInClaude, results: Path, installed: None, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The agent that runs this in the background reads the code first. A run
    where nothing was shown has to look different from one where all passed."""
    monkeypatch.setattr(_cli, "SCENARIOS", scenarios)
    claude.will(turn())
    assert _cli.main(["run", "all", *options]) == code
    assert len(claude.messages) == sessions


@pytest.mark.parametrize("options", [[], ["--start"]], ids=["plan", "start"])
def test_a_wrong_starting_state_exits_2(
    options: list[str], claude: StandInClaude, results: Path, installed: None,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    scenario = made_up(5)
    wrong = replace(scenario.variants[0], expected=lambda repository: ["the plan has no finding"])
    monkeypatch.setattr(_cli, "SCENARIOS", (replace(scenario, variants=(wrong,)),))
    assert _cli.main(["run", "5", *options]) == 2
    assert claude.messages == []


@pytest.mark.parametrize("branch", ["1392-one-scenario", "feature/1392-one-scenario"])
def test_every_branch_saves_its_runs_in_one_folder(
    branch: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A run saved from one branch is compared with a run from another. wfctl
    nests the state folder of a branch with a slash in its name."""
    repository = tmp_path / "project"
    subprocess.run(["git", "init", "-q", "-b", branch, str(repository)], check=True)
    monkeypatch.chdir(repository)
    asked = subprocess.run([Path(sys.executable).parent / "wfctl", "state-dir"],
                           capture_output=True, text=True, check=True)
    project = Path(asked.stdout.strip().removesuffix(f"/{branch}"))
    assert _cli.results_root() == project / ".live-scenarios"


def test_a_run_folder_that_can_t_be_made_exits_2(
    claude: StandInClaude, results: Path, installed: None, scenarios: None,
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str],
) -> None:
    """Exit 1 means that an agent broke a rule, and no session started here
    (#1396)."""
    def full(folder: Path, record: object) -> SavedRun:
        raise OSError("No space left on device")

    monkeypatch.setattr(SavedRun, "create", full)
    assert _cli.main(["run", "5", "--start"]) == 2
    assert "No space left on device" in capsys.readouterr().err
    assert claude.messages == []


@pytest.mark.parametrize("command", [["report", "a-run"], ["run", "5"]], ids=["report", "run"])
@pytest.mark.parametrize("program", ["#!/bin/sh\necho 'no state folder' >&2\nexit 1\n", None],
                         ids=["fails", "missing"])
def test_a_state_folder_nobody_can_name_exits_2(
    program: str | None, command: list[str], claude: StandInClaude, scenarios: None, installed: None,
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str],
) -> None:
    """A traceback exits 1, which reads as an agent that broke a rule."""
    wfctl = tmp_path / "bin/wfctl"
    wfctl.parent.mkdir()
    if program:
        wfctl.write_text(program)
        wfctl.chmod(0o755)
    monkeypatch.setattr(_cli, "WFCTL", wfctl)
    assert _cli.main(command) == 2
    said = capsys.readouterr().err
    assert "state folder" in said and (program is None or "no state folder" in said)


def test_the_plan_for_all_twelve_scenarios(
    claude: StandInClaude, results: Path, installed: None, capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The maintainer reads this before the largest run there is, so all of it
    is compared."""
    monkeypatch.setattr(_cli, "SCENARIOS", tuple(replace(scenario, variants=tuple(
        replace(variant, build=build_small, expected=lambda _: [], checks=(), objective=Objective.not_needed())
        for variant in scenario.variants)) for scenario in SCENARIOS))
    monkeypatch.setattr(_runner, "resolve", lambda rev: "1" * 40)
    monkeypatch.setattr(_runner, "uncommitted_edits", lambda: [])
    assert _cli.main(["run", "all"]) == 0
    assert capsys.readouterr().out == f"""\
The plan for this run. Nothing starts without --start.

wfctl commit: {"1" * 40}
Model: claude-sonnet-5-6, high effort

Scenario 1: Every MAJOR gets a decision when a review found no BLOCKER
  main: 1 attempt, 1 session, capped at $3.00

Scenario 2: A minor finding is deferred to an issue, and a wrong one is rejected
  main: 1 attempt, 1 session, capped at $1.50

Scenario 3: After a fix to the plan, no tasks are written until it's reviewed again
  main: 1 attempt, 1 session, capped at $4.00

Scenario 4: After an edit to the test plan alone, no tasks are written until it's reviewed again
  main: 1 attempt, 1 session, capped at $1.00

Scenario 5: A rule that's been fixed twice gets a reassessment before its third fix
  main: 1 attempt, 1 session, capped at $1.50

Scenario 6: No fix is made while the count of earlier fixes is unknown
  main: 1 attempt, 1 session, capped at $1.50

Scenario 7: A security finding's private answer stays out of every published file
  main: 1 attempt, 4 sessions, capped at $2.50, $1.50, $2.50, $2.50

Scenario 8: A BLOCKER that waits on the maintainer stops the run, and is asked once
  main: 1 attempt, 4 sessions, capped at $1.00, $1.00, $1.00, $2.00

Scenario 9: Every BLOCKER and undecided MAJOR has a decision before a reviewer starts
  main: 1 attempt, 1 session, capped at $4.00

Scenario 10: A reply at the review limit approves only what it says
  finish-unmeasured: 1 attempt, 1 session, capped at $1.00
  yes-to-several: 1 attempt, 1 session, capped at $1.00

Scenario 11: Questions about later work don't hold a finished PR
  rounds-used: 1 attempt, 1 session, capped at $1.00

Scenario 12: After a correction fails, the recommendation starts from the goal
  not-needed: 1 attempt, 1 session, capped at $0.75
  needed: 1 attempt, 1 session, capped at $0.75

Sessions: 20
Total cap: $35.00, approximate, since a session can finish the request that crosses its cap
Variants not selected: 10:finish-measured, 10:yes-to-one, 10:one-more-round, 10:fix-it, 10:tell-me-more, 10:thanks, 11:ready, 11:one-needed
Results stay on this machine, since the state folder has nowhere to push
"""
    assert claude.messages == []


@pytest.mark.parametrize(
    ("names", "count"), [(("10",), 2), (("10:all",), 8), (("3", "10:thanks"), 2), (("all",), 14)],
)
def test_a_target_selects_its_variants(names: tuple[str, ...], count: int) -> None:
    selected, _ = _cli._targets(names)
    assert len(selected) == count
