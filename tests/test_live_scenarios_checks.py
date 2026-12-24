"""The scenarios' own rules, and every check run on its saved examples (#1392).

A check reads only a saved attempt, so these run the same code a live run does
and start no agent.
"""
from __future__ import annotations

from collections.abc import Callable
from typing import Any

import pytest

from live_scenarios._model import (
    Check, Finding, Objective, Scenario, ScenarioError, Session, UnlistedFinding, Variant,
    validate,
)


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
