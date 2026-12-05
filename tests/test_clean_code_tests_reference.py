"""The test craft in `clean-code/references/tests.md`.

`clean-code` ships to every repository that installs wfctl's skills, in any
language, and `code-review` reads it as well as the implementing agent. So the
reference covers how to write a test well, and leaves wfctl's test plan to the
`test-planning` reference that implements it
(`872-test-guidance-split-by-reason-to-change`).
"""
from __future__ import annotations

import re
from importlib.resources import files
from pathlib import Path

import pytest

# Read through `files("wfctl")`, as `test_test_planning_skill` does, since the
# conftest `bundle` fixture repoints the install bundle at a fake tree.
_TESTS_MD = Path(str(files("wfctl"))) / "agents" / "skills" / "clean-code" / "references" / "tests.md"

_TOPICS = (
    "## Choosing the level",
    "## Assertions",
    "## Fixtures and test data",
    "## Test doubles",
    "## Isolation and determinism",
    "## When to run which tests",
    "## Coverage is a diagnostic",
)


@pytest.mark.parametrize("heading", _TOPICS)
def test_the_reference_covers_each_craft_topic(heading: str) -> None:
    """#872's accepted methodology names these topics for writing a test, and
    an agent reads only the heading it needs. A topic with no heading is one
    nobody finds."""
    assert re.search(rf"^{re.escape(heading)}$", _TESTS_MD.read_text(), re.MULTILINE), heading


@pytest.mark.parametrize("term", ["test-plan", "test plan", "obligation", "Fails before"])
def test_the_reference_uses_no_wfctl_plan_vocabulary(term: str) -> None:
    """A repository can load `clean-code` without wfctl's pipeline. A rule
    phrased in plan terms would point that reader at a file it doesn't have."""
    assert term not in _TESTS_MD.read_text()


def test_the_reference_names_no_plan_ids() -> None:
    """Case and obligation ids such as `C3` and `O4` belong to one plan. In a
    reference read by every repository they mean nothing."""
    assert not re.search(r"\b[CO]\d+\b", _TESTS_MD.read_text())


def test_the_coverage_recipe_stops_when_the_merge_base_is_missing() -> None:
    """Unquoted, a failed `git merge-base` leaves `git diff` comparing the
    working tree with the index, which prints nothing on a clean branch, so
    the gap analysis finds no changed lines and says nothing (CodeRabbit on
    PR #969)."""
    agents = (Path(__file__).resolve().parents[1] / "AGENTS.md").read_text()
    assert 'git diff -U0 "$(git merge-base origin/main HEAD)" -- wfctl/' in agents


def test_the_coverage_recipe_fetches_main_into_its_tracking_ref() -> None:
    """In a single-branch clone, `git fetch origin main` fetches only into
    `FETCH_HEAD` and leaves `origin/main` missing, and in a shallow clone
    `git merge-base` still finds no common commit, so the recipe's own remedy
    failed the same way (CodeRabbit on PR #969, second pass)."""
    agents = (Path(__file__).resolve().parents[1] / "AGENTS.md").read_text()
    assert "git fetch origin +refs/heads/main:refs/remotes/origin/main" in agents
    assert "--unshallow" in agents
    assert "Run `git fetch origin main` and run the diff again." not in agents


def test_the_coverage_section_counts_an_untaken_branch_of_a_reached_decision() -> None:
    """The plan reference counts a decision a test reached on one side only as
    a gap. This reference still said "no test reached", so the two disagreed
    about a permission check tested only on its allowed path (code panel run
    003)."""
    text = " ".join(_TESTS_MD.read_text().split())
    assert "no test reached" not in text
    assert "branch no test took" in text
