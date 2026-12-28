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

_PLAN_FORMS = (
    "wfctl/agents/skills/speckit-delivery-plan/assets/delivery-plan-template.md",
    "wfctl/agents/skills/speckit-delivery-plan/references/issue-grouping-patterns.md",
)
_FINDINGS = _SKILLS / "resolving-engineering-findings"
_ASSESSMENT = _FINDINGS / "references" / "delivery-assessment.md"


def _prose(text: str) -> str:
    return " ".join(text.split())


def _section(path: Path, heading: str) -> str:
    text = path.read_text()
    assert heading in text, f"{path.name} has no {heading!r}"
    return _prose(text.split(heading, 1)[1].split("\n## ")[0])


def test_one_page_says_how_to_assess_a_delivery_and_each_caller_opens_it() -> None:
    """The closing rule was copied into eight files, and each review round found
    a copy that had lost part of it. An installed project has no `wfctl/` folder,
    so a caller names the installed path."""
    assert _ASSESSMENT.is_file()
    page = "resolving-engineering-findings/references/delivery-assessment.md"
    callers = {
        _SKILLS / "pre-open" / "SKILL.md": "\n## Go through the agreed criteria\n",
        _SKILLS / "opening-a-change" / "SKILL.md": "\n## Before you recommend a merge\n",
        _FINDINGS / "references" / "delivery-convergence.md": "\n## When corrections have caused two material defects\n",
    }
    for path, heading in callers.items():
        section = _section(path, heading)
        assert page in section or "`delivery-assessment.md`" in section, path


def test_the_assessment_asks_what_shows_the_goal_apart_from_the_criteria() -> None:
    """Every written criterion of #1392 passed at #1395, and its issue closed while
    nothing showed the goal. Reading the criteria one at a time couldn't show that."""
    text = _prose(_ASSESSMENT.read_text())
    assert "The goal needs its own answer" in text
    assert "the goal is unproven" in text


def test_the_assessment_doesnt_claim_to_find_a_defect_the_tests_missed() -> None:
    """The page once told agents to look for a case that breaks each promise. In
    #1147's walkthroughs, nine sessions with it replayed three deliveries that each
    held a known defect, and all nine missed it. An agent that thinks it looked
    can report more confidence than it has."""
    text = _prose(_ASSESSMENT.read_text())
    assert "Look for a case that breaks the promise" not in text
    assert "It hasn't been shown to find a defect that the tests and reviews missed" in text
    assert "a case where the goal still fails" not in _prose((_SKILLS / "pre-open" / "SKILL.md").read_text())


def test_the_assessment_keeps_an_exception_apart_from_a_result() -> None:
    """The maintainer accepted five failed situations on #1257, and nothing said
    that they stay failed. #1147 also asks that a follow-up issue never stand in
    for the maintainer's decision to defer."""
    text = _prose(_ASSESSMENT.read_text())
    assert "An accepted failure is still a failure" in text
    assert "A follow-up issue doesn't authorize a deferral" in text


def test_the_assessment_reads_the_whole_change_before_the_next_correction() -> None:
    """On #1109, each round read only the newest fixes, and 50 of 77 commits went
    into a part the goal barely needed."""
    section = _section(_FINDINGS / "references" / "delivery-convergence.md",
                       "\n## When corrections have caused two material defects\n")
    assert "before another correction" in section
    assert "the whole change" in section
    assert "larger than the goal needs" in _prose(_ASSESSMENT.read_text())


def test_the_assessment_answers_merge_and_close_separately() -> None:
    """#1387 was ready to merge, and the release checks its issue named hadn't
    run yet."""
    section = _section(_ASSESSMENT, "\n## Recommend\n")
    assert "Ready to merge" in section and "Ready to close" in section
    assert "who decides" in section


def test_the_assessment_keeps_an_unfixed_security_gap_out_of_the_pr_body() -> None:
    """When the goal is a security control, the gap the agent names can be a
    working bypass, and a public PR keeps it in the edit history."""
    text = _prose(_ASSESSMENT.read_text())
    assert "If a gap is a security weakness that isn't fixed, keep its details out of the PR body" in text
    assert "step 6 of `SKILL.md`" in text


def test_the_assessment_reads_the_issue_the_pr_will_close_without_adding_it_to_the_scope() -> None:
    """#1395 closed #1392 from a branch that had saved #1245's text, so nothing
    read #1392's criteria. Reading them mustn't turn them into agreed work."""
    section = _section(_ASSESSMENT, "\n## Read these first\n")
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


def test_opening_a_change_looks_for_a_closing_keyword_in_the_commits() -> None:
    """GitHub also closes an issue from a commit message, so a body that says
    "Part of" isn't enough when a commit on the branch still says "Closes"."""
    section = _section(_SKILLS / "opening-a-change" / "SKILL.md", "**The linked issue:")
    assert "the merge will close the issue" in section
    assert "say so in the PR body too" in section


def test_the_pr_body_says_who_reopens_an_issue_a_pushed_commit_will_close() -> None:
    """The body said the merge would close the issue, and nothing said who would
    reopen it, so a reader could take the closed issue as finished (#1419)."""
    section = _section(_SKILLS / "opening-a-change" / "SKILL.md", "**The linked issue:")
    assert "say so in the PR body too, along with who reopens it" in section


def test_the_commit_check_comes_before_the_push_and_the_reviews() -> None:
    """It first sat after the PR opened, when every commit was pushed and
    reviewed, so rewording one needed a force-push and another review."""
    section = _section(_SKILLS / "opening-a-change" / "SKILL.md", "\n## Order\n")
    assert "Before its push, read the message of each commit" in section
    assert "each review group has to review it again" in section
    assert "with one check added before its push" in section


@pytest.mark.parametrize("path", _TEMPLATES)
def test_a_parent_epic_closes_under_the_same_rule_as_the_issue(path: str) -> None:
    """The epic had a rule of its own, which first left out the goal and then
    left out a gap the maintainer accepted."""
    text = _prose((_ROOT / path).read_text())
    assert "The same rule decides whether it closes the epic" in text
    assert "every parent acceptance criterion" not in text


@pytest.mark.parametrize("path", _PLAN_FORMS)
def test_the_delivery_plan_forms_point_to_the_closing_rule(path: str) -> None:
    """These forms tested whether the PR delivers all of its issue, which isn't
    whether evidence shows it. An agent that filled one in could close an issue
    with its goal unproven."""
    text = _prose((_ROOT / path).read_text())
    assert "`opening-a-change` Step 4" in text
    assert "every parent acceptance criterion" not in text


_TEMPLATE_RULE = (
    "Use the tracker's closing keyword only if every criterion and the goal of the issue"
    " have evidence now, or the maintainer accepted the gap.",
    "The same rule decides whether it closes the epic",
)
_ACCEPTED_GAP = {
    "repository-template": (_TEMPLATES[0], "\n## Related work\n", _TEMPLATE_RULE),
    "shipped-template": (_TEMPLATES[1], "\n## Related work\n", _TEMPLATE_RULE),
    "delivery-plan-template": (
        _PLAN_FORMS[0],
        "\n## PR Decomposition\n",
        (
            "If this is the final PR for a parent epic, add the parent close separately:"
            " `{Closes #{parent}}`. `opening-a-change` Step 4 decides which form each issue gets",
        ),
    ),
    "issue-grouping-patterns": (
        _PLAN_FORMS[1],
        "\n**PR closing convention:**\n",
        (
            "`opening-a-change` Step 4 decides whether it closes its issue",
            "The parent close follows the same rule",
        ),
    ),
    "issue-grouping-core-rule": (
        _PLAN_FORMS[1],
        "\n## Core Rule\n",
        (
            "When a PR opens, `opening-a-change` Step 4 decides whether it closes the issue and the"
            " epic or says \"Part of\".",
        ),
    ),
    "issue-grouping-sub-features": (
        _PLAN_FORMS[1],
        "\n## Pattern 2: Sub-Feature Split\n",
        ("the final PR may also close the parent, under the condition Pattern 4 gives",),
    ),
    "delivery-plan-skill": (
        "wfctl/agents/skills/speckit-delivery-plan/SKILL.md",
        "\n## Issue Grouping Rules\n",
        (
            "`opening-a-change` Step 4 decides whether it closes the issue or says \"Part of\","
            " and the parent epic follows the same rule.",
        ),
    ),
    "delivery-plan-existing-issue": (
        "wfctl/agents/skills/speckit-delivery-plan/SKILL.md",
        "\n## Process (7 Steps)\n",
        (
            "That's the plan, and `opening-a-change` Step 4 decides the form when the PR opens.",
            "If the existing issue covers more work, `Closes With` says the PR references that issue"
            " rather than closing it",
        ),
    ),
    "delivery-plan-checklist": (
        "wfctl/agents/skills/speckit-delivery-plan/SKILL.md",
        "\n## Verification Checklist\n",
        ("`opening-a-change` Step 4 decides the form when the PR opens",),
    ),
    # The reminder is in speckit-specify, which comes from Spec Kit, so its
    # condition is in the command that wraps it.
    "specify-reminder": (
        "wfctl/agents/commands/speckit.specify.md",
        "\n## When you remind the user about the tracker\n",
        (
            "The issue closes only when every criterion and the goal have evidence, or the user"
            " accepted the gap, as `opening-a-change` Step 4 says.",
            "`end-session` asks the user before it closes an issue, and says what it will do if"
            " nobody answers.",
        ),
    ),
    "commit-check": (
        "wfctl/agents/skills/opening-a-change/SKILL.md",
        "\n## Order\n",
        ("If a commit would close an issue that Step 4 says to leave open, reword it",),
    ),
    "step-4": (
        "wfctl/agents/skills/opening-a-change/SKILL.md",
        "\n## Step 4: Fill every section\n",
        (
            "Use a closing keyword only when every criterion and the goal have evidence now,"
            " or the maintainer accepted the gap.",
        ),
    ),
    "linked-issue-check": (
        "wfctl/agents/skills/opening-a-change/SKILL.md",
        "\n## Step 6: Fill the sidebar\n",
        ("If the list names an issue that Step 4 says to leave open, take the closing keyword out",),
    ),
    "after-each-push": (
        "wfctl/agents/skills/opening-a-change/SKILL.md",
        "\n## After each push\n",
        ("whether it still closes its issue, as Step 4 says",),
    ),
    "digest": (
        "wfctl/agents/skills/opening-a-change/digest.md",
        "\n4. ",
        ('only on evidence or a maintainer-accepted gap, else "Part of"',),
    ),
    "delivery-assessment": (
        "wfctl/agents/skills/resolving-engineering-findings/references/delivery-assessment.md",
        "\n## Recommend\n",
        (
            "**Ready to close.** Every criterion and the goal have evidence now, or the"
            " maintainer accepted the gap.",
        ),
    ),
    "end-session": (
        "wfctl/agents/skills/end-session/SKILL.md",
        "\n## Workflow\n",
        (
            "only if every criterion and the goal have evidence, or the user accepted the gap,"
            " since the tracker can close the issue",
            # The tracker step offered to close the issue right after a commit step
            # that asked for evidence.
            "Recommend closing it only if every criterion and the goal have evidence, or the"
            " user accepted the gap.",
        ),
    ),
}


@pytest.mark.parametrize("place", _ACCEPTED_GAP)
def test_each_place_that_closes_an_issue_allows_a_gap_the_maintainer_accepted(place: str) -> None:
    """The epic rule and the commit check each left out an accepted gap, so an
    agent would keep an epic open after the maintainer had accepted what was
    missing (#1419). A place that points to Step 4 is right only while Step 4
    allows the gap, so this reads Step 4 too."""
    path, heading, rules = _ACCEPTED_GAP[place]
    section = _section(_ROOT / path, heading)
    for rule in rules:
        assert rule in section, f"{path} no longer says: {rule}"


# What a section shows when it tells an agent which form to use, and what it has to
# say beside it. A bare "Step 4" counts only in `opening-a-change`, since
# `speckit-delivery-plan` has a Step 4 of its own.
_SHOWS_A_FORM = ("Closes #", "`Closes`", "closing keyword", '"Part of"')
_GIVES_THE_CONDITION = (
    "the goal have evidence now, or the maintainer accepted the gap",
    "the goal of the issue have evidence now, or the maintainer accepted the gap",
    "the goal have evidence, or the user accepted the gap",
    "evidence or a maintainer-accepted gap",
    "`opening-a-change` Step 4",
)


def test_every_shipped_file_that_shows_a_closing_keyword_gives_the_condition() -> None:
    """Review rounds kept finding a place that closed an issue with no
    condition, after a search by hand had missed it. So this reads every section
    of every shipped file. It can't tell two places in one section apart, and it
    can't see a place that uses none of the words in `_SHOWS_A_FORM`, such as the
    specify step's reminder, or a section that covers the issue and leaves out its
    epic. The table above holds the ones we know of. It also can't show that an
    agent follows the condition."""
    agents = _ROOT / "wfctl" / "agents"
    shown, missing = 0, []
    for path in sorted(agents.rglob("*.md")):
        name = str(path.relative_to(agents))
        gives = _GIVES_THE_CONDITION + (("Step 4",) if name == "skills/opening-a-change/SKILL.md" else ())
        for section in path.read_text().split("\n## "):
            prose = _prose(section)
            if any(form in prose for form in _SHOWS_A_FORM):
                shown += 1
                if not any(rule in prose for rule in gives):
                    missing.append(f"{name}: {section.splitlines()[0]}")
    assert shown, "no shipped file shows a closing keyword, so this test reads nothing"
    assert not missing


def test_the_digest_asks_for_a_reread_and_for_no_bare_closing_keyword() -> None:
    """The digest prints on every prompt, long after the skill was read. It
    asked for a closing keyword with no condition, and the table above holds the
    condition it gives now."""
    digest = _prose((_SKILLS / "opening-a-change" / "digest.md").read_text())
    assert "the closing keyword your tracker parses" not in digest
    assert "Reread the body after each push" in digest


def test_the_digest_lets_the_template_decide_which_section_to_leave_out() -> None:
    """The digest has almost no room left under its 500 characters. A trim to
    'unless "Omit" applies' lost that the template's own line decides, so it could
    read as the agent's choice (#1419)."""
    digest = _prose((_SKILLS / "opening-a-change" / "digest.md").read_text())
    assert '"N/A" over deletion unless its "Omit" line holds' in digest


def test_the_tracker_reminder_doesnt_say_every_unattended_run_closes_the_issue() -> None:
    """The reminder said a run nobody is watching goes ahead. An automatic restart
    leaves the tracker alone, so a user could be told an issue was closed when it
    wasn't (#1419)."""
    path = _ROOT / "wfctl" / "agents" / "commands" / "speckit.specify.md"
    section = _section(path, "\n## When you remind the user about the tracker\n")
    assert "goes ahead" not in section


def test_end_session_puts_a_closing_keyword_in_a_commit_only_on_evidence() -> None:
    """Its commit step asked for the keyword on any commit, and GitHub closes
    the issue once that commit reaches the default branch."""
    text = _prose((_SKILLS / "end-session" / "SKILL.md").read_text())
    assert "include your tracker's close keyword if it has one" not in text
    assert "Add a closing keyword (e.g. GitHub `Closes #N`) only if every criterion and the goal" in text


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
    assert "plus its parent epic if it finishes the epic" in text


@pytest.mark.parametrize("path", _TEMPLATES)
def test_the_template_default_line_closes_nothing_until_the_author_chooses(path: str) -> None:
    """The line was "Closes #(issue number)", so an author who only filled in
    the number closed the issue."""
    last = (_ROOT / path).read_text().split("## Related work", 1)[1].split("-->", 1)[1]
    assert "- Closes #" not in last
    assert "- (Closes or Part of) #(issue number)" in last


@pytest.mark.parametrize("path", _DELIVERY_PLAN)
def test_the_delivery_plan_agrees_with_the_template(path: str) -> None:
    """An agent that reads "Always" here closes the issue whatever the template
    says."""
    text = _prose((_ROOT / path).read_text())
    assert "closes exactly one issue" not in text
    assert "closes at most one issue" in text
    assert '"Part of"' in text


def test_the_delivery_plan_forms_allow_a_pr_that_closes_nothing() -> None:
    """The checklist said "no exceptions", and the plan template gave only the
    closing keyword, which an agent copies into the PR body."""
    skill = _SKILLS / "speckit-delivery-plan"
    checklist = _section(skill / "SKILL.md", "\n## Verification Checklist\n")
    assert "no exceptions" not in checklist
    assert "a PR that turns out partial says \"Part of\"" in checklist
    template = _prose((skill / "assets" / "delivery-plan-template.md").read_text())
    assert "or `Part of #{issue-for-this-PR}`" in template
