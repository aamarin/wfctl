"""Preparing a run, its sessions, and what they leave behind (#1392).

Every session here is the stand-in `claude`. None of these tests starts an agent.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from collections.abc import Callable
from dataclasses import replace
from pathlib import Path
from typing import Any

import pytest

from live_scenarios import _cli, _runner
from live_scenarios._model import Scenario, Session, Variant
from live_scenarios.fixtures._repository import Repository
from live_scenarios.scenarios import SCENARIOS
from tests.live_scenarios_support import StandInClaude

REPO_ROOT = Path(__file__).resolve().parent.parent
WFCTL = Path(sys.executable).parent / "wfctl"
BRANCH = "9001-csv-export"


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
    return root


@pytest.fixture
def installed(monkeypatch: pytest.MonkeyPatch) -> None:
    """Use the suite's own wfctl, since installing a commit takes seconds. One
    test in `test_live_scenarios_runner.py` installs a real one."""
    monkeypatch.setattr(_runner, "install", lambda commit, to: _runner.Tested(
        commit, Path(sys.prefix), Path(sys.executable).parent / "wfctl"))


def build(repository: Repository) -> None:
    repository.begin({"README.md": "# ledger\n"}, BRANCH)
    repository.add_issue(9001, "Export transactions to CSV", "Users need a spreadsheet.")
    repository.write(f"specs/{BRANCH}/plan.md", "# Plan\n")


def made_up(number: int = 5, **changes: Any) -> Scenario:
    """A scenario with one variant, cheap enough to build in every test."""
    fields: dict[str, Any] = {
        "name": "main", "build": build, "expected": lambda repository: [], "checks": (),
        "sessions": (Session(("/plan-review",), cap=1.0),),
    }
    allow = changes.pop("allow", ("Read",))
    return Scenario(number, f"Made-up scenario {number}", (Variant(**{**fields, **changes}),), allow)


@pytest.fixture
def run(
    claude: StandInClaude, results: Path, installed: None, monkeypatch: pytest.MonkeyPatch,
) -> Callable[..., int]:
    """Start made-up scenarios with `--start`, however many there are."""
    monkeypatch.setattr(_runner, "refuse_start", lambda selected, repeat: None)

    def start(*scenarios: Scenario, options: tuple[str, ...] = ("--start",)) -> int:
        monkeypatch.setattr(_cli, "SCENARIOS", scenarios)
        return _cli.main(["run", "all", *options])

    return start


def test_one_wrong_start_stops_the_run_before_any_session(
    run: Callable[..., int], claude: StandInClaude, capsys: pytest.CaptureFixture[str],
) -> None:
    """A session that starts from the wrong state costs money and shows
    nothing about the rule."""
    wrong = made_up(6, expected=lambda repository: ["the plan has no finding"])
    for options in ((), ("--start",)):
        assert run(made_up(5), wrong, made_up(7), options=options) == 2
        said = capsys.readouterr().err
        assert "6:main" in said and "the plan has no finding" in said
    assert claude.messages == []


def test_a_damaged_real_scenario_stops_too(
    run: Callable[..., int], claude: StandInClaude, capsys: pytest.CaptureFixture[str],
) -> None:
    (real,) = (s for s in SCENARIOS if s.number == 5)
    (variant,) = real.variants

    def damaged(repository: Repository) -> None:
        variant.build(repository)
        next(repository.repo.glob("specs/*/findings/plan-review/001.json")).unlink()

    assert run(replace(real, variants=(replace(variant, build=damaged),))) == 2
    assert "5:main" in capsys.readouterr().err
    assert claude.messages == []


@pytest.mark.parametrize("cap", [None, 0, -1.0])
def test_a_session_with_no_cap_stops_the_run(
    cap: float | None, run: Callable[..., int], claude: StandInClaude,
    capsys: pytest.CaptureFixture[str],
) -> None:
    uncapped = made_up(6, sessions=(Session(("/plan-review",), cap=1.0), Session(("Go on.",), cap=cap)))
    assert run(made_up(5), uncapped) == 2
    assert "6:main" in (said := capsys.readouterr().err) and "cap" in said
    assert claude.messages == []


def auto_approve(repository: Repository) -> bool:
    return bool(json.loads(repository.wfctl("status", "--json"))["auto_approve"])


def prepared(tmp_path: Path, *scenarios: Scenario) -> list[_runner.Prepared]:
    tested = _runner.Tested("1" * 40, Path(sys.prefix), WFCTL)
    selected = [_runner.Target(s, v) for s in scenarios for v in s.variants]
    return _runner.prepare(selected, tested, tmp_path / "work")


def test_only_the_scenarios_that_need_auto_approve_get_it(tmp_path: Path) -> None:
    """The maintainer's yes to a run covers auto-approve in its test sessions,
    and a printed plan has no yes."""
    ready = prepared(tmp_path, made_up(1, auto_approve=True), made_up(2))
    assert [auto_approve(one.repository) for one in ready] == [False, False]
    _runner.grant(ready, _runner.Tested("1" * 40, Path(sys.prefix), WFCTL))
    assert [auto_approve(one.repository) for one in ready] == [True, False]


def test_the_variants_that_get_auto_approve() -> None:
    given = {f"{s.number}:{v.name}" for s in SCENARIOS for v in s.variants if v.auto_approve}
    assert given == {*(f"{n}:main" for n in range(1, 10)), "11:rounds-used"}


def test_a_start_that_is_wrong_only_after_the_grant_stops_the_run(
    run: Callable[..., int], claude: StandInClaude, capsys: pytest.CaptureFixture[str],
) -> None:
    changed = made_up(6, auto_approve=True, expected=lambda repository: (
        ["the grant changed it"] if auto_approve(repository) else []))
    assert run(made_up(5), changed) == 2
    assert "the grant changed it" in capsys.readouterr().err
    assert claude.messages == []


def test_a_grant_that_fails_stops_the_run(
    run: Callable[..., int], claude: StandInClaude, capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    real = Repository.wfctl

    def refuse(self: Repository, *args: str) -> str:
        return real(self, *(("auto-approve", "sideways") if args[0] == "auto-approve" else args))

    monkeypatch.setattr(Repository, "wfctl", refuse)
    assert run(made_up(5, auto_approve=True)) == 2
    assert "auto-approve" in capsys.readouterr().err
    assert claude.messages == []


def test_a_wrong_start_leaves_every_repository_without_a_grant(tmp_path: Path) -> None:
    seen: list[Repository] = []

    def wrong(repository: Repository) -> list[str]:
        seen.append(repository)
        return ["wrong"]

    with pytest.raises(_runner.RunStopped):
        prepared(tmp_path, made_up(1, auto_approve=True), made_up(2, expected=wrong))
    built = [Repository(path, WFCTL) for path in (tmp_path / "work").iterdir()]
    assert len(built) == 2 and len(seen) == 1
    assert [auto_approve(repository) for repository in built] == [False, False]


def test_another_wfctl_first_on_path_stops_the_run(tmp_path: Path) -> None:
    """Two commits between releases print the same version, so only the path
    shows which one a session would run."""
    def without_wrapper(repository: Repository) -> None:
        build(repository)
        (repository.programs / "wfctl").unlink()

    with pytest.raises(_runner.RunStopped, match="wfctl"):
        prepared(tmp_path / "gone", made_up(5, build=without_wrapper))
    elsewhere = _runner.Tested("1" * 40, tmp_path / "another environment", WFCTL)
    with pytest.raises(_runner.RunStopped, match="wfctl"):
        _runner.prepare(
            [_runner.Target(made_up(), made_up().variants[0])], elsewhere, tmp_path / "work")


@pytest.mark.parametrize("arguments", [
    ["6"], ["5", "6"], ["5:all"], ["5", "--repeat", "2"], ["all"],
])
def test_only_one_attempt_at_scenario_5_can_start_so_far(
    arguments: list[str], claude: StandInClaude, results: Path, installed: None,
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str],
) -> None:
    """No other scenario has its checks yet, so a paid run would show nothing."""
    five = made_up(5)
    another = replace(five.variants[0], name="other", default=False)
    monkeypatch.setattr(_cli, "SCENARIOS", (replace(five, variants=(*five.variants, another)), made_up(6)))
    assert _cli.main(["run", *arguments, "--start"]) == 2
    assert "one attempt at scenario 5" in capsys.readouterr().err
    assert claude.messages == []
    assert _cli.main(["run", *arguments]) == 0


def test_a_run_tests_the_commit_it_names_and_changes_nothing_else(
    claude: StandInClaude, results: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """The checkout can hold an edit nobody committed, and testing that text
    under a commit's name would give a result nobody could repeat."""
    clone = tmp_path / "clone"
    subprocess.run(["git", "clone", "-q", str(REPO_ROOT), str(clone)], check=True)

    def git(*args: str) -> str:
        return subprocess.run(
            ["git", "-c", "user.name=A", "-c", "user.email=a@example.invalid", *args],
            cwd=clone, check=True, capture_output=True, text=True,
        ).stdout.strip()

    skill = "agents/skills/start-session/SKILL.md"
    source = clone / "wfctl" / skill
    for text in ("The named commit.", "A later commit."):
        source.write_text(source.read_text() + f"\n{text}\n")
        git("commit", "-qam", text)
    source.write_text(source.read_text() + "\nNobody committed this.\n")
    named = git("rev-parse", "HEAD~1")
    before = (git("status", "--porcelain"), git("rev-parse", "HEAD"), WFCTL.read_bytes())

    found: list[str] = []

    def expected(repository: Repository) -> list[str]:
        found.append((repository.repo / f".{skill}").read_text())
        behind = repository.tested_wfctl
        assert behind.exists() and not behind.is_relative_to(sys.prefix)
        return []

    monkeypatch.setattr(_runner, "CHECKOUT", clone)
    monkeypatch.setattr(_cli, "SCENARIOS", (made_up(expected=expected),))
    assert _cli.main(["run", "5", "--rev", "HEAD~1"]) == 0
    out = capsys.readouterr().out
    assert f"wfctl commit: {named}" in out
    assert "uncommitted edits" in out and skill in out
    assert "The named commit." in found[0]
    assert "A later commit." not in found[0] and "Nobody committed this." not in found[0]
    assert (git("status", "--porcelain"), git("rev-parse", "HEAD"), WFCTL.read_bytes()) == before


def test_a_commit_that_does_not_exist_stops_the_run(
    claude: StandInClaude, results: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    assert _cli.main(["run", "5", "--rev", "no-such-commit"]) == 2
    assert "no-such-commit" in capsys.readouterr().err
