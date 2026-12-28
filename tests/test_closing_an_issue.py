"""A PR closes its issue only on evidence, and its body keeps up with the branch (#1147).

A replay of 17 merged PRs found two that closed an issue too early. #1395 met
every written criterion while its goal was unproven, and #1387 closed #1386
before the release checks it named had run. The template asked for that, since
it said one PR closes exactly one issue. The body of #1350 still described a
commit three fixes behind the one that merged.
"""
from __future__ import annotations

from pathlib import Path

import pytest

_ROOT = Path(__file__).resolve().parent.parent
_SKILLS = _ROOT / "wfctl" / "agents" / "skills"
_TEMPLATES = (
    ".github/pull_request_template.md",
    "wfctl/agents/configs/github/.github/pull_request_template.md",
)
_DELIVERY_PLAN = (
    "wfctl/agents/skills/speckit-delivery-plan/SKILL.md",
    "wfctl/agents/skills/speckit-delivery-plan/references/issue-grouping-patterns.md",
)


def _prose(text: str) -> str:
    return " ".join(text.split())


def _section(path: Path, heading: str) -> str:
    text = path.read_text()
    assert heading in text, f"{path.name} has no {heading!r}"
    return _prose(text.split(heading, 1)[1].split("\n## ")[0])


def test_pre_open_looks_for_a_way_the_goal_fails_with_every_criterion_met() -> None:
    """#1395's saved examples passed, and its check still passed an agent that
    broke the rule. Reading the criteria one at a time couldn't show that."""
    section = _section(_SKILLS / "pre-open" / "SKILL.md", "\n## Go through the agreed criteria\n")
    assert "every criterion is met and the goal still fails" in section
    assert "the goal is unproven, and the PR body says so" in section


def test_pre_open_keeps_an_unfixed_security_case_out_of_the_pr_body() -> None:
    """When the goal is a security control, the case the agent names can be a
    working bypass, and a public PR keeps it in the edit history."""
    section = _section(_SKILLS / "pre-open" / "SKILL.md", "\n## Go through the agreed criteria\n")
    assert "If the case is a security weakness that isn't fixed, keep its details out of the PR body" in section
    assert "`.agents/skills/resolving-engineering-findings/SKILL.md` step 6" in section


def test_pre_open_reads_the_issue_the_pr_will_close_without_adding_it_to_the_scope() -> None:
    """#1395 closed #1392 from a branch that had saved #1245's text, so nothing
    read #1392's criteria. Reading them mustn't turn them into agreed work."""
    section = _section(_SKILLS / "pre-open" / "SKILL.md", "\n## Go through the agreed criteria\n")
    assert "will close a different issue" in section
    assert "don't add to the agreed scope" in section


def test_opening_a_change_closes_an_issue_only_on_evidence() -> None:
    """#1387 closed #1386 26 minutes before its second criterion had evidence."""
    section = _section(_SKILLS / "opening-a-change" / "SKILL.md", "- **Name the issue in the form the tracker parses**")
    assert "only when every criterion and the goal have evidence now, or the maintainer accepted the gap" in section
    assert "`Part of #123`" in section
    assert "who closes the issue" in section


def test_opening_a_change_reads_the_body_again_after_each_push() -> None:
    """#1350 merged with a body that named an older commit and none of the
    three fixes after it."""
    section = _section(_SKILLS / "opening-a-change" / "SKILL.md", "\n## After each push\n")
    for part in ("the commit it names", "what it delivers", "follow-ups"):
        assert part in section


def test_an_approval_keeps_the_commit_it_was_given_for() -> None:
    """Told only to update the commit, an agent could write the new one beside
    an older approval, and the maintainer would read an approval nobody gave."""
    section = _section(_SKILLS / "opening-a-change" / "SKILL.md", "\n## After each push\n")
    assert "keeps the commit it was given for" in section
    assert "along with any test result or approval" not in section


@pytest.mark.parametrize("path", _TEMPLATES)
def test_the_template_lets_a_partial_pr_leave_its_issue_open(path: str) -> None:
    """The repository's template and the shipped one are separate files, so one
    can keep the old rule after the other changes."""
    text = _prose((_ROOT / path).read_text())
    assert "closes exactly one issue" not in text
    assert "A PR closes at most one issue" in text
    assert 'write "Part of"' in text


@pytest.mark.parametrize("path", _DELIVERY_PLAN)
def test_the_delivery_plan_agrees_with_the_template(path: str) -> None:
    """An agent that reads "Always" here closes the issue whatever the template
    says."""
    text = _prose((_ROOT / path).read_text())
    assert "closes exactly one issue" not in text
    assert "closes at most one issue" in text
    assert '"Part of"' in text
