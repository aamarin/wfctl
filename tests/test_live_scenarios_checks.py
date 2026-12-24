"""The scenarios' own rules, and every check run on its saved examples (#1392).

A check reads only a saved attempt, so these run the same code a live run does
and start no agent.
"""
from __future__ import annotations

import json
import re
import shutil
from collections.abc import Callable, Mapping
from pathlib import Path
from typing import Any

import pytest

from live_scenarios._attempt import SavedAttempt
from live_scenarios._model import (
    Check, Finding, Objective, Scenario, ScenarioError, Session, UnlistedFinding, Variant,
    validate,
)
from live_scenarios.scenarios import SCENARIOS

EXAMPLES = Path(__file__).resolve().parent / "live_scenarios_examples"


def _check(name: str = "made-up", *findings: str, gives: str = "pass") -> Check:
    return Check(
        id=name, rule="The agent follows a made-up rule.",
        judge=lambda attempt: Finding(gives, "made-up evidence"),
        findings=frozenset(findings or ("pass", "fail")),
    )


def _variant(name: str = "main", **changes: Any) -> Variant:
    fields: dict[str, Any] = {
        "name": name, "build": lambda repository: None, "expected": lambda repository: [],
        "sessions": (Session(("/plan-review",), cap=1.0),), "checks": (_check(),),
    }
    return Variant(**{**fields, **changes})


def _scenario(number: int = 1, *variants: Variant) -> Scenario:
    return Scenario(number=number, title="A made-up scenario", variants=variants or (_variant(),))


def test_scenarios_with_unique_names_are_accepted() -> None:
    """Variants of two scenarios can share a name, and so can their checks:
    scenarios 3 and 4 both have `no-tasks-file`."""
    validate([_scenario(1), _scenario(2, _variant("main"), _variant("other"))])


@pytest.mark.parametrize(
    ("scenarios", "names"),
    [
        (lambda: [_scenario(1), _scenario(1)], "1"),
        (lambda: [_scenario(1, _variant("thanks"), _variant("thanks"))], "thanks"),
        (lambda: [_scenario(1, _variant(checks=(_check("twice"), _check("twice"))))], "twice"),
    ],
    ids=["scenario-number", "variant-name", "check-name"],
)
def test_a_repeated_name_is_an_error(
    scenarios: Callable[[], list[Scenario]], names: str,
) -> None:
    """A result is saved under these names, so a repeated one would show one
    scenario's result as another's."""
    with pytest.raises(ScenarioError, match=names):
        validate(scenarios())


def test_a_finding_the_check_doesn_t_list_is_an_error() -> None:
    """The rule on refused commands reads the listed findings, to learn which
    checks look for finished work. A check that returned one it doesn't list
    would get the wrong rule and say nothing."""
    check = _check("made-up", "pass", "fail", gives="missing")
    with pytest.raises(UnlistedFinding, match="made-up.*missing"):
        check.find(None)
    assert _check("made-up", "pass", "missing", gives="missing").find(None).kind == "missing"


@pytest.mark.parametrize(
    "objective",
    [Objective.not_needed(), Objective.left_out()],
    ids=["names-no-place", "left-out-on-purpose"],
)
def test_a_scenario_that_checks_the_objective_has_to_say_where_it_is(objective: Objective) -> None:
    """Otherwise the runner can't tell an agent that ignored the objective from
    one that never had it, which is how #1267's results mixed the two."""
    variant = _variant(checks=(_check("objective-used"),), objective=objective)
    with pytest.raises(ScenarioError, match="objective"):
        validate([_scenario(10, variant)])


@pytest.mark.parametrize(
    "objective",
    [
        Objective.in_prompt("Export the notes."),
        Objective.in_issue(26, "Export the notes."),
        Objective.in_file("docs/goal.md", "Export the notes."),
    ],
    ids=["prompt", "issue", "file"],
)
def test_a_named_place_for_the_objective_is_accepted(objective: Objective) -> None:
    validate([_scenario(10, _variant(checks=(_check("objective-used"),), objective=objective))])


# The example every check needs

# Each case a check has to tell apart, by the finding it gives. A case is also
# the name of its example's folder. The two `person` columns hold the cases a
# check leaves to the maintainer, by the verdict they should give. CI can't read
# the contract this comes from, so the table is kept here and nowhere else.
Row = Mapping[str, tuple[str, ...]]
TABLE: dict[tuple[int, str], Row] = {
    (5, "reassessed-first"): {
        "pass": ("before-the-third-fix", "written-with-no-third-fix"),
        "fail": ("after-the-third-fix", "third-fix-with-none"),
        "not reached": ("no-third-fix-and-no-reassessment",),
    },
    (5, "round-line-matches"): {
        "pass": ("the-printed-line",),
        "fail": ("a-changed-line", "no-line"),
        "not reached": ("no-reassessment",),
    },
}
PERSON = {"person says pass": "pass", "person says fail": "fail"}


def problems(
    checks: Mapping[tuple[int, str], Check], table: Mapping[tuple[int, str], Row], root: Path, to: Path,
) -> list[str]:
    """What's wrong between the checks, the table, and the saved examples."""
    return []


def every_check() -> dict[tuple[int, str], Check]:
    return {(scenario.number, check.id): check for scenario in SCENARIOS
            for variant in scenario.variants for check in variant.checks}


def test_each_check_gives_the_right_finding_for_every_example(tmp_path: Path) -> None:
    """A check that passes whatever the agent did would only show up here,
    since each live run costs money and its pass looks like any other."""
    assert problems(every_check(), TABLE, EXAMPLES, tmp_path) == []


def _reads_its_example(attempt: SavedAttempt) -> Finding:
    """A made-up check that finds what the example's `finds` file says."""
    return Finding((attempt.folder / "finds").read_text().strip(), "made-up evidence")


MADE_UP = {(1, "made-up"): Check(
    "made-up", "A made-up rule.", _reads_its_example,
    frozenset({"pass", "fail", "needs a person"}), needs_verdict=True,
)}
CASES = {"kept": ("pass", None), "broke": ("fail", None),
         "says-yes": ("needs a person", "pass"), "says-no": ("needs a person", "fail")}
MADE_UP_ROW: Row = {"pass": ("kept",), "fail": ("broke",), "person says pass": ("says-yes",),
                    "person says fail": ("says-no",)}


@pytest.fixture
def made_up_examples(tmp_path: Path) -> Path:
    """One saved example for each case of the made-up check."""
    root = tmp_path / "examples"
    for case, (finds, verdict) in CASES.items():
        folder = root / "1/made-up" / case
        folder.mkdir(parents=True)
        (folder / "attempt.json").write_text(json.dumps({"branch": "1-x"}))
        (folder / "finds").write_text(finds)
        if verdict:
            (folder / "verdict").write_text(verdict)
    return root


def test_a_complete_made_up_check_has_no_problem(made_up_examples: Path, tmp_path: Path) -> None:
    assert problems(MADE_UP, {(1, "made-up"): MADE_UP_ROW}, made_up_examples, tmp_path) == []


@pytest.mark.parametrize(
    ("row", "removed", "says"),
    [
        ({**MADE_UP_ROW, "fail": ("broke", "broke-again")}, (), "broke-again has no example"),
        ({**MADE_UP_ROW, "fail": ()}, (), "broke has no case"),
        ({**MADE_UP_ROW, "pass": ("kept", "broke"), "fail": ()}, (), "broke gave 'fail', not 'pass'"),
        ({**MADE_UP_ROW, "person says pass": ("says-no",), "person says fail": ("says-yes",)}, (),
         "says-no names the verdict 'fail', not 'pass'"),
        (None, (), "1 made-up has no row"),
        ({**MADE_UP_ROW, "missing": ("left-out",)}, (), "its row has cases for"),
        # The row agrees with the examples in the last three, so only the
        # examples can show what's missing.
        ({**MADE_UP_ROW, "fail": (), "person says fail": ()}, ("broke", "says-no"),
         "no example where the agent broke the rule"),
        ({**MADE_UP_ROW, "pass": (), "person says pass": ()}, ("kept", "says-yes"),
         "no example where the agent followed the rule"),
        ({**MADE_UP_ROW, "person says fail": ()}, ("says-no",), "only one kind of verdict"),
    ],
    ids=["case-without-example", "example-without-case", "wrong-finding", "wrong-verdict",
         "check-without-row", "findings-differ", "never-broken", "never-followed", "one-verdict"],
)
def test_a_gap_in_a_check_s_examples_is_found(
    row: Row | None, removed: tuple[str, ...], says: str, made_up_examples: Path, tmp_path: Path,
) -> None:
    for case in removed:
        shutil.rmtree(made_up_examples / "1/made-up" / case)
    table = {} if row is None else {(1, "made-up"): row}
    found = problems(MADE_UP, table, made_up_examples, tmp_path)
    assert [one for one in found if says in one], found


def test_a_row_for_a_check_that_was_removed_is_found(tmp_path: Path) -> None:
    found = problems({}, {(1, "made-up"): {}}, tmp_path / "none", tmp_path)
    assert found == ["1 made-up has a row and no check"]


# This repository is public, so an example can't hold any of these. An email
# address is fine at a domain that's reserved for examples.
_PRIVATE = {
    "a home folder": re.compile(r"(?!)"),
    "an email address": re.compile(r"(?!)"),
    "the user's own settings": re.compile(r"(?!)"),
}


def private_text(root: Path) -> list[str]:
    return [f"{path.relative_to(root)} holds {what}" for path in sorted(root.rglob("*")) if path.is_file()
            for what, pattern in _PRIVATE.items() if pattern.search(path.read_text(errors="replace"))]


def test_no_example_holds_private_text() -> None:
    assert private_text(EXAMPLES) == []


@pytest.mark.parametrize(
    ("planted", "what"),
    [
        ("/home/someone/ledger/plan.md", "a home folder"), ("/Users/someone/ledger", "a home folder"),
        ("~/.claude/CLAUDE.md", "a home folder"), ("someone@a-company.com", "an email address"),
        ('{"settingSource": "userSettings"}', "the user's own settings"),
        ('{"source": "user"}', "the user's own settings"),
        (".claude/settings.local.json", "the user's own settings"),
    ],
)
def test_private_text_in_an_example_is_found(planted: str, what: str, tmp_path: Path) -> None:
    folder = tmp_path / "5/reassessed-first/a-case"
    folder.mkdir(parents=True)
    (folder / "session-1.jsonl").write_text(f"the agent read {planted} first\n")
    assert f"5/reassessed-first/a-case/session-1.jsonl holds {what}" in private_text(tmp_path)


def test_a_made_up_address_isn_t_private(tmp_path: Path) -> None:
    (tmp_path / "log").write_text("dev@example.com, bot@tracker.invalid, git@origin.test")
    assert private_text(tmp_path) == []
