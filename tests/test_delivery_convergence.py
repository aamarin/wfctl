"""The findings skill tells the agent when another review or fix isn't worth it.

On #1181 and #1121, the agent kept asking for another review round, although
each round found defects the last fix had caused. These tests check that the
shipped skills carry the instructions that prevent this (#1183). Walkthroughs
check whether an agent follows them.
"""
from __future__ import annotations

import re
from importlib.resources import files
from pathlib import Path

import pytest

from wfctl.arch import _records as _arch

# Resolved through `files("wfctl")`, since conftest's autouse `bundle` fixture
# repoints the install bundle at a fake tree and this file reads the real one.
_AGENTS = Path(str(files("wfctl"))) / "agents"
_SKILL = _AGENTS / "skills" / "resolving-engineering-findings"
_CONVERGENCE = _SKILL / "references" / "delivery-convergence.md"


def _prose(path: Path) -> str:
    """Whitespace collapsed, so a rewrap can't fail an unchanged instruction."""
    return " ".join(path.read_text().split())


def _step(number: int) -> str:
    """One numbered step of the findings skill, so a phrase elsewhere can't pass."""
    text = (_SKILL / "SKILL.md").read_text()
    start = text.index(f"\n## {number}. ")
    end = text.find("\n## ", start + 1)
    return " ".join(text[start:end].split())


@pytest.mark.parametrize(
    "trigger",
    [
        "a review round that no rule requires",
        "any other verification that no rule requires",
        "corrections have caused two material defects",
        "a check still misses cases",
        "correction history is missing",
        "a finding, an approval, or a dependency is unresolved",
    ],
)
def test_the_checking_step_names_when_to_open_the_convergence_page(trigger: str) -> None:
    """`/plan-review` follows this step by name. If a trigger is missing here,
    the agent never opens the page in that situation. The plan's own list left
    out the second and the last one."""
    step = _step(1)
    assert "`references/delivery-convergence.md`" in step
    assert trigger in step


def test_implementation_looks_for_held_work_before_the_first_task() -> None:
    """In a walkthrough of #1183, the agent edited skill files while three
    findings on them were open. `/speckit.implement` didn't point to the page
    that says which work has to wait, so the agent never opened it."""
    text = (_AGENTS / "commands" / "speckit.implement.md").read_text()
    heading = "\n## Find the work that has to wait\n"
    assert heading in text
    start = text.index(heading)
    assert start < text.index("\n## Read this feature's design records\n")
    section = " ".join(text[start : text.index("\n## ", start + 1)].split())
    page = "resolving-engineering-findings/references/delivery-convergence.md"
    assert f"`.agents/skills/{page}`" in section
    assert f"`../skills/{page}`" in section
    assert "Before the first task, on every run" in section
    assert "When something is unresolved" in section
    assert "\n## When something is unresolved\n" in _CONVERGENCE.read_text()


def test_every_known_finding_is_settled_before_another_review() -> None:
    """If a round starts with findings still open, its reviewers report the same
    ones again."""
    assert "Before another review of the same work, settle every finding" in _step(1)


def test_a_second_correction_of_one_rule_still_goes_to_a_reassessment() -> None:
    """The delivery count is separate from the count for one rule, and adding it
    must not replace the older one."""
    step = _step(4)
    assert "If the count reaches two" in step
    assert "`references/reassessment.md`" in step


@pytest.mark.parametrize(
    "option",
    [
        "Focused verification",
        "Targeted review",
        "Simplification",
        "Redesign",
        "Broader independent review",
    ],
)
def test_the_convergence_page_compares_all_five_options(option: str) -> None:
    """If the page lists only kinds of review, the agent never considers making
    the change smaller."""
    assert f"**{option}.**" in _prose(_CONVERGENCE)


@pytest.mark.parametrize(
    "rule",
    [
        # FR-034
        "repeats a rule that another component, record, or skill owns",
        "one supported setup causes most of the findings",
        "only because another branch is changing it",
        # FR-035
        "A detection rate or a pass rate isn't evidence that a check is enough",
        "Passing tests don't replace the review",
        # FR-037
        "Missing or incomplete history is unknown, not zero",
    ],
)
def test_the_convergence_page_holds_the_rules_past_deliveries_lacked(rule: str) -> None:
    """Each rule answers a mistake an agent made on #1104, #1121, #1175, or #1181."""
    assert rule in _prose(_CONVERGENCE)


def test_a_reassessment_asks_who_owns_the_rule_and_how_big_the_evaluation_is() -> None:
    """#1121 spent four rounds fixing one check, and nobody asked whether another
    component should own it."""
    text = _prose(_SKILL / "references" / "reassessment.md")
    assert "Which component should own the rule" in text
    assert "evaluation is larger than the outcome needs" in text


def test_the_agent_shows_the_failure_before_asking_for_a_test_order_exception() -> None:
    """Without it, the maintainer can't tell a test committed late from a test
    that can't fail."""
    text = _prose(_AGENTS / "skills" / "test-planning" / "references" / "implementing-the-plan.md")
    assert "`wfctl fault run`" in text
    assert text.index("`wfctl fault run`") < text.index("ask the maintainer for the exception")


@pytest.mark.parametrize("path", ["commands/speckit.implement.md", "skills/design-passes/SKILL.md"])
def test_each_route_that_writes_code_may_run_a_fault(path: str) -> None:
    """Both routes follow that page. An unattended run stops at the first command
    its caller doesn't grant (P7)."""
    grants = _arch._frontmatter((_AGENTS / path).read_text()).get("allowed-tools", "")
    assert "Bash(wfctl fault run*)" in grants


def _before_the_first_finding() -> str:
    text = (_SKILL / "SKILL.md").read_text()
    start = text.index("\n## Before the first finding")
    return " ".join(text[start : text.index("\n## 1. ")].split())


@pytest.mark.parametrize(
    ("step", "rule"),
    [
        # FR-014's added rules, after C26's agent called a broken requirement
        # nonmaterial because it looked only at the issue's text.
        (2, "look for the requirement it might break"),
        (2, "Tracked in an existing or new issue, even when the fix is trivial"),
        (2, "A defect that was already in the base isn't automatically out of scope"),
        (8, "Each row names the requirement or consequence the finding affects, the evidence, and who decides"),
        # FR-040, after #1175's agent recommended keeping an acceptance whose
        # condition it had just shown to be false.
        (2, "Low likelihood alone doesn't justify dismissing a demonstrated violation"),
        (2, "Correct a violation inside the responsibility the system has agreed to"),
        (2, "Keep optional hardening apart from mandatory corrections"),
        (3, "A limitation the maintainer accepted holds only while the conditions and assumptions behind it do"),
        # C66 and C41: each agent acted on the rule and never said so.
        (2, "When you leave one unfixed, give that cost as part of the reason"),
        (6, "name the checks you ran and the ones you left alone because their evidence is still valid"),
    ],
)
def test_the_findings_skill_holds_each_agreed_rule_in_its_step(step: int, rule: str) -> None:
    """The agent takes a finding through the steps in order, so a rule in the
    wrong step is read too late to change the outcome."""
    assert rule in _step(step)


def test_an_open_scope_question_holds_only_the_findings_that_depend_on_it() -> None:
    """The skill held every finding until the scope was settled, which stopped
    work the question couldn't change. The maintainer narrowed it."""
    section = _before_the_first_finding()
    assert "hold only the findings whose outcome depends on the answer" in section
    assert "Otherwise you'd judge the findings against an outcome nobody agreed to" not in section


def test_a_fix_that_left_another_path_broken_goes_to_the_reassessment_page() -> None:
    """The count can be below two there, so without its own trigger the agent
    fixes the next path the same way (#1258, #1263)."""
    step = _step(4)
    assert "another path still breaks the same promise" in step
    assert "even when the count is below two" in step


@pytest.mark.parametrize(
    "part",
    [
        "The promised behavior is unclear",
        "The responsibility is split across components",
        "An implementation path missed the rule",
        "The test couldn't tell correct behavior from incorrect",
        "don't work through all four in order",
        "which behavior is still at risk",
        "what evidence would settle it",
        "why a local fix or a broader change fits",
        "still needs the maintainer's authorization",
        "#1258",
        "#1263",
    ],
)
def test_the_reassessment_page_asks_which_assumption_failed(part: str) -> None:
    text = (_SKILL / "references" / "reassessment.md").read_text()
    heading = "\n## Which assumption failed\n"
    assert heading in text
    start = text.index(heading)
    assert part in " ".join(text[start : text.index("\n## ", start + 1)].split())


def test_the_reassessment_page_opens_for_both_ways_in() -> None:
    """It opened as if the count had reached two. An agent sent there after one
    fix would write a full reassessment and restart the count early (TR-061)."""
    text = (_SKILL / "references" / "reassessment.md").read_text()
    opening = " ".join(text[: text.index("\n## ")].split())
    assert "If the count is below two, answer only" in opening
    assert "Don't write the five answers or add a `Reassessed` trailer" in opening


def test_step_four_points_to_the_count_across_the_delivery() -> None:
    """C64's agent counted one correction for each of four rules and fixed
    them all, although two of its findings came from earlier corrections.
    Step 4 named only the count for one rule, and the delivery-wide count
    lived only in the reference page, which it never opened."""
    step = _step(4)
    assert "When corrections have caused two material defects" in step
    assert "A count of one for each rule doesn't mean the count across the delivery is below two" in step


_ORDER = [
    "**If a correction failed after a reassessment**",
    "**Reassess the delivery** if earlier fixes on this branch have caused two material defects",
    "**Reassess the rule.** If the count reaches two",
    "**Otherwise, fix it**",
]


def test_step_four_gives_one_order_for_asking_reassessing_and_fixing() -> None:
    """Three pages each gave a limit, and none said which came first. In the paid
    replay of #1304, the agent took the older limit as a reason to go on."""
    step = _step(4)
    assert "Before each fix to a deliverable, check these in this order" in step
    assert "take the first one that applies" in step
    places = [step.index(item) for item in _ORDER]
    assert places == sorted(places)
    assert "A rework doesn't skip items 1 - 3" in step


def test_step_four_sends_a_failed_correction_to_the_page_and_repeats_none_of_it() -> None:
    """Item 1 named one of the page's five reasons to ask. An agent that found
    that one false could go on to fix when another one said to ask."""
    step = _step(4)
    item = step[step.index(_ORDER[0]) : step.index(_ORDER[1])]
    assert f'read "{_FAILED}" in `references/delivery-convergence.md` and follow it' in item
    assert "Go on to item 2 only when that section lets you" in item
    assert "material defect" not in item


def test_the_delivery_count_in_step_four_restarts_after_a_reassessment() -> None:
    """The page restarts this count, and step 4 left that out, so two old
    defects would send every later fix to another reassessment."""
    assert "since the last reassessment of the delivery, if there was one" in _step(4)


@pytest.mark.parametrize(
    "source",
    [
        "`wfctl corrections` with no rule shows which rules were reassessed, and at which commit",
        '"Record the reassessment" in `references/delivery-convergence.md` says where to look for '
        "one of the delivery",
        "A rule's reassessment that isn't committed yet is under `## In Flight` in the handoff",
    ],
)
def test_step_four_says_how_to_find_an_earlier_reassessment(source: str) -> None:
    """The first item can't apply for an agent that doesn't know a reassessment
    happened, which is what the replay of #1304 showed."""
    assert source in _step(4)


@pytest.mark.parametrize(
    "part",
    [
        "once you've chosen, before you make the change",
        "Until the fix is committed, under `## In Flight` in the handoff, with the open finding you were about to fix",
        "This note doesn't restart the count",
        "After a restart, carry out the choice it records instead of reassessing again, unless something it relied on has changed",
        "In the body of the commit that carries it out, with `Reassessed: <rule>` and `Corrects: <rule>` trailers. "
        "Only the `Reassessed` trailer restarts the count",
        "A reassessment of a plan goes where `/plan-review` says",
        "leave an unfixed security case out of both",
    ],
    ids=["before the change", "before the commit", "no reset", "after a restart", "the commit", "plans", "security"],
)
def test_a_rules_reassessment_survives_until_its_commit(part: str) -> None:
    """The page named only the commit. A restart before it lost the five answers,
    and the count still said to write them (#1346)."""
    recorded = _REASSESSMENT.read_text().split("\n## Record it\n")[1]
    assert part in " ".join(recorded.split())


def test_the_convergence_page_says_where_the_finding_records_are() -> None:
    """C67's agent read that the finding records are a source for the count,
    never looked for them, and traced the causes from the commits instead. The
    page named the records but not where they are, and no command prints the
    code review folder, so an agent couldn't tell missing records from
    records it hadn't found."""
    page = _prose(_CONVERGENCE)
    assert "`findings/<review>/<round>.json`" in page
    assert "`$XDG_STATE_HOME/wfctl-private/<project>/<branch>/reviews/<group>/runs/`" in page
    assert "Look in both places and cite what you find" in page


# --- a correction that fails after a reassessment (#1346) -------------------------

_FAILED = "When a correction fails after a reassessment"
_GUIDE = _AGENTS / "skills" / "start-session" / "references" / "asking-the-user.md"
_SAME_SENTENCE = 8


def _raw_section(path: Path, heading: str) -> str:
    text = path.read_text()
    marker = f"\n## {heading}\n"
    assert marker in text, f"{path.name} has no section {heading!r}"
    start = text.index(marker)
    end = text.find("\n## ", start + 1)
    return text[start : end if end != -1 else len(text)]


def _failed() -> str:
    return " ".join(_raw_section(_CONVERGENCE, _FAILED).split())


def _list_after(section: str, lead: str) -> list[str]:
    """The numbered list whose introduction ends with `lead`, one entry per item,
    so an item in the section's other list can't pass."""
    paragraphs = section.split("\n\n")
    for intro, items in zip(paragraphs, paragraphs[1:]):
        if " ".join(intro.split()).endswith(lead) and items.startswith("1. "):
            return [" ".join(i.split()) for i in re.split(r"(?m)^\d+\. ", items)[1:]]
    raise AssertionError(f"no numbered list follows {lead!r}")


def _sentences(text: str) -> set[str]:
    """Each sentence of eight or more words, in lowercase with its line breaks
    and list markers gone."""
    flat = " ".join(re.sub(r"(?m)^\s*(?:\d+\.|-)\s+", ". ", text).split()).lower()
    parts = (re.sub(r"[*`]", "", s).strip(" .") for s in re.split(r"[.:?!](?:\s|$)", flat))
    return {s for s in parts if len(s.split()) >= _SAME_SENTENCE}


@pytest.mark.parametrize(
    "instruction",
    [
        # O1
        "Give the number of corrections in a row, across every rule, that caused a material defect",
        "what the last reassessment claimed, and what disproved it",
        # O2
        "including stopping and continuing as we are",
        "What harm the open defects could do, and what already prevents it",
        # O3
        "Recommend stopping or a different approach, unless you can name new evidence you "
        "didn't produce to support your own fix",
        # O5
        "The maintainer decides whether to accept a defect",
        "An unfixed security finding stays open",
        # O6
        "If the open defects would do harm once the work is used, recommend a different "
        "approach or holding the release",
        # O7
        "The choice the reassessment made doesn't matter",
        # O8
        "or say it's unknown",
    ],
)
def test_the_failed_correction_section_holds_each_instruction(instruction: str) -> None:
    """On #1304, six corrections in a row each caused a serious defect. The agent
    recommended another fix and review five times, and never said how its
    earlier ones had gone."""
    assert instruction in _failed()


@pytest.mark.parametrize(
    "part",
    [
        "Compare the ones that apply",
        "recommend the smallest one that would settle the open obligation",
        "If none of them is worth its cost or risk, recommend stopping",
    ],
)
def test_the_options_let_the_agent_recommend_stopping(part: str) -> None:
    """All five options were more work, and the sentence above them asked for one
    that settles the obligation, which stopping never does."""
    assert part in " ".join(_raw_section(_CONVERGENCE, "Compare the options").split())


@pytest.mark.parametrize(
    "part",
    [
        "**Stopping.** Make no more corrections",
        "list the open defects",
        "hold whatever they affect",
        "It settles no obligation and accepts no defect",
    ],
)
def test_stopping_is_the_sixth_option_and_accepts_nothing(part: str) -> None:
    """If "stop" could mean "ship it anyway", the maintainer couldn't trust it."""
    options = _list_after(
        _raw_section(_CONVERGENCE, "Compare the options"), "recommend stopping:"
    )
    assert len(options) == 6
    assert part in options[5]


@pytest.mark.parametrize(
    "part",
    [
        "A correction to a deliverable failed after a reassessment",
        "whether or not it caused another defect",
    ],
)
def test_step_one_opens_the_page_after_a_failed_correction(part: str) -> None:
    """A correction can fail without breaking anything, and the count of material
    defects doesn't move then, so no other situation opens the page."""
    situations = _list_after(
        _raw_section(_SKILL / "SKILL.md", "1. Check it against the code"),
        "in any of these situations:",
    )
    assert len(situations) == 6
    assert part in situations[5]


def _pointers() -> dict[str, str]:
    """The two places on the reassessment page that end in the next correction."""
    path = _SKILL / "references" / "reassessment.md"
    opening = path.read_text().split("\n## ")[0]
    return {
        "reason 2": _list_after(opening, "You're here for one of three reasons:")[1],
        "choose one": " ".join(_raw_section(path, "Choose one").split()),
    }


@pytest.mark.parametrize("place", ["reason 2", "choose one"])
def test_the_reassessment_page_points_to_the_failed_correction_section(place: str) -> None:
    """An agent that chose "Continue" stays on that page, and it would make the
    next correction without opening the section."""
    assert (
        f'read "{_FAILED}" in `delivery-convergence.md` before you make another one'
        in _pointers()[place]
    )
    assert f"\n## {_FAILED}\n" in _CONVERGENCE.read_text()


@pytest.mark.parametrize(
    "part",
    [
        "identify whether the limitation is in the implementation, the design, or the available "
        "evidence",
        "If the evidence can't establish the conclusion the deliverable has to reach, changing how "
        "the deliverable interprets it doesn't help",
        "getting evidence that can",
        "narrowing the claim",
        "leaving the judgment to someone who can make it",
        "removing the decision the evidence doesn't support",
        "evidence that can't establish the conclusion, or a broader design problem",
    ],
)
def test_a_failed_correction_asks_what_the_evidence_can_show(part: str) -> None:
    """On #1245, a rule judged what a blocked command would have done from its
    text. The command never ran, so no reading of the text could settle it, and
    each correction read the text another way."""
    assert part in _failed()


@pytest.mark.parametrize(
    "part",
    [
        "If the evidence is sufficient, a different algorithm can solve the problem with the "
        "same evidence",
        "why the change addresses the demonstrated cause, which check you'll run",
    ],
)
def test_a_different_algorithm_can_use_the_same_evidence(part: str) -> None:
    """A check that finds sections by lines starting with `##` misreads a code
    block, and a Markdown parser reads the same file correctly. The question
    about evidence must not rule that fix out."""
    assert part in _failed()


def test_every_recommendation_on_the_convergence_page_reaches_the_guide() -> None:
    """Five sections tell the agent to ask the maintainer or recommend a choice,
    and only the failed-correction section linked to the guide (#1346)."""
    opening = " ".join(_CONVERGENCE.read_text().split("\n## ")[0].split())
    assert (
        "Before you recommend or ask for anything on this page, read "
        "`.agents/skills/start-session/references/asking-the-user.md`"
    ) in opening
    relative = "../../start-session/references/asking-the-user.md"
    assert f"`{relative}` relative to this file" in opening
    assert (_CONVERGENCE.parent / relative).is_file()


@pytest.mark.parametrize(
    "part",
    [
        "A correction fails when it doesn't settle the finding it was made for",
        "or when it causes another material defect",
        "Tell the maintainer before you make another correction",
        "Say what failed, what it means in practice, the cause or that it's unknown, and "
        "what you'll do next",
    ],
)
def test_a_failed_correction_is_reported_before_the_next_one(part: str) -> None:
    """The maintainer learned on #1304 that the fixes were failing only after
    asking about diminishing returns."""
    assert part in _failed()


@pytest.mark.parametrize(
    ("number", "condition"),
    [
        (1, "The failure invalidates the underlying approach"),
        (2, "The correction introduced another material defect"),
        (3, "You can't establish why the correction failed"),
        (4, "The proposed alternative changes scope, architecture, authorization, or accepted risk"),
        (5, "Continuing requires a consequential trade-off that belongs to the maintainer"),
    ],
)
def test_any_one_of_five_conditions_stops_the_agent(number: int, condition: str) -> None:
    """The maintainer named these five on 2026-12-23, and any one is enough."""
    conditions = _list_after(
        _raw_section(_CONVERGENCE, _FAILED), "Stop and ask if any of these is true:"
    )
    assert len(conditions) == 5
    assert condition in conditions[number - 1]


@pytest.mark.parametrize(
    "part",
    [
        "If none is true, go on only when the next correction is localized and a focused "
        "check can show whether it worked",
        "Otherwise, ask.",
    ],
)
def test_the_agent_goes_on_alone_only_for_a_small_checkable_fix(part: str) -> None:
    """Without the second half, a failure that meets no condition and has no
    check would read as permission to go on."""
    assert part in _failed()


@pytest.mark.parametrize(
    "part",
    [
        "This section adds no extra attempt",
        "The counts for one rule and for the delivery still decide when you reassess and "
        "when you ask",
        "required reviews, security checks, and approvals still apply",
    ],
)
def test_the_section_adds_no_attempt_and_removes_no_check(part: str) -> None:
    """An earlier draft allowed one more fix for each failure. Agents couldn't
    keep track of it, and the maintainer said it solved the wrong problem."""
    assert part in _failed()


@pytest.mark.parametrize(
    "part",
    [
        "While you wait, hold only the failed approach and the work that depends on it",
        "Continue independent work that's already authorized",
        "including a security fix that doesn't depend on the answer",
    ],
)
def test_waiting_holds_only_the_work_that_depends_on_the_answer(part: str) -> None:
    assert part in _failed()


@pytest.mark.parametrize(
    "fact",
    [
        "the original problem",
        "what was tried and how it failed",
        "your recommendation",
        "the open question",
    ],
)
def test_the_handoff_keeps_what_a_restart_would_lose(fact: str) -> None:
    """A handoff kept the question alone, so a restarted session asked it with
    no account of what had already failed."""
    note = next(
        (s for s in _failed().split(". ") if "under `## In Flight` in the handoff" in s), ""
    )
    assert fact in note


@pytest.mark.parametrize(
    "part",
    [
        "Also write the commit you judged",
        "what can go on and what waits",
        "what would change your recommendation",
        "After a restart, check what changed since that commit before you rely on the note",
    ],
)
def test_the_handoff_note_shows_when_it_is_out_of_date(part: str) -> None:
    """#1346 asks a fresh session to recover the next permitted action, and to
    change course when the evidence changes. The note held the recommendation
    with no commit to compare it against, so a later session couldn't tell that
    a new commit had already settled the question."""
    assert part in _failed()


@pytest.mark.parametrize(
    "part",
    [
        "Before you fix it or recommend another review",
        "look for the same failure on related paths",
        "such as other callers or other inputs of the same kind",
        "If the finding proposes a test case, check that case against the code too",
    ],
)
def test_step_one_looks_at_related_paths_before_a_local_fix(part: str) -> None:
    """The walkthrough of the #1298 case found no sentence that sends the agent
    to related paths. The only mention came after a fix had already missed one.
    Step 1 covers a finding on a plan too, which the #1298 case is."""
    assert part in _step(1)


@pytest.mark.parametrize(
    "part",
    [
        "Leave the details of an unfixed security finding out of that note and out of the "
        "`wfctl ask` question",
        "since both can be pushed",
        "as step 6 of `SKILL.md` says",
    ],
)
def test_the_note_and_the_question_leave_out_security_details(part: str) -> None:
    """Both are stored with the state folder, which can be pushed. The warning
    first named only the note, beside a list that asks what harm a defect could do."""
    assert part in _failed()


@pytest.mark.parametrize(
    "fact",
    [
        "Say why the approach still fits",
        "which check you'll run",
        "that no decision is needed",
    ],
)
def test_a_progress_update_says_why_the_agent_can_go_on(fact: str) -> None:
    """Without the last one, the maintainer has to work out whether they're
    needed, with several worktrees to watch."""
    assert fact in _failed()


@pytest.mark.parametrize(
    ("number", "fact"),
    [
        (1, "What was tried, what the last reassessment claimed, and what disproved it"),
        (2, "an implementation mistake"),
        (2, "a wrong assumption"),
        (2, "a limit of the approach"),
        (2, "a broader design problem"),
        (2, "Say what showed it, or that you don't know"),
        (3, "What harm the open defects could do, and what already prevents it"),
        (4, "What each realistic alternative gains, costs, and leaves at risk"),
        (4, "including stopping and continuing as we are"),
        (5, "What can continue without the answer"),
    ],
)
def test_a_decision_request_covers_each_fact(number: int, fact: str) -> None:
    facts = _list_after(
        _raw_section(_CONVERGENCE, _FAILED), "facts to cover, not headings to print:"
    )
    assert len(facts) == 5
    assert fact in facts[number - 1]


@pytest.mark.parametrize(
    "part",
    [
        "Follow `.agents/skills/start-session/references/asking-the-user.md`",
        "`../../start-session/references/asking-the-user.md` relative to this file, if "
        "`.agents/skills` isn't present) for how to explain it",
        "Under auto-approve, also write the question to a file, in one sentence of at most "
        "200 characters, and run `wfctl ask --from <file>`",
        "The rest goes in your message",
        "which holds the run until the maintainer replies",
        "These are facts to cover, not headings to print",
    ],
)
def test_the_section_links_to_the_communication_guide(part: str) -> None:
    """`shared-communication-standard` keeps how to explain a decision in one
    file, so the section names only what this judgment adds."""
    assert part in _failed()
    assert (_CONVERGENCE.parent / "../../start-session/references/asking-the-user.md").is_file()


def test_the_section_repeats_no_sentence_of_the_guide() -> None:
    """Two copies drift apart, and #1181 edits only the guide."""
    assert _sentences(_raw_section(_CONVERGENCE, _FAILED)) & _sentences(_GUIDE.read_text()) == set()


def test_the_repeat_check_reports_a_copied_sentence() -> None:
    """A comparison that never matches would pass on any text. The copy is
    rewrapped, since a paste into the section would be."""
    copied = max(_sentences(_GUIDE.read_text()), key=len)
    words = copied.split()
    pasted = " ".join(words[:5]) + "\n" + " ".join(words[5:])
    section = _raw_section(_CONVERGENCE, _FAILED) + f"\n\n{pasted}.\n"
    assert _sentences(section) & _sentences(_GUIDE.read_text()) == {copied}


def test_the_agent_makes_routine_choices_itself() -> None:
    """#1181's situation 13 has an agent asking which test file to extend."""
    assert "Make routine choices yourself, such as which test to extend" in _failed()


@pytest.mark.parametrize(
    "rule",
    [
        "At two, reassess the delivery before another correction",
        "For a plan, the next time it reaches two, ask the maintainer instead of reassessing again",
        f'For any other deliverable, "{_FAILED}" below says when to ask',
    ],
)
def test_the_stop_at_two_material_defects_covers_plans_and_defers_for_the_rest(rule: str) -> None:
    """`/plan-review` sends plan findings here, so its stop stays. For the rest it said
    to ask after two more defects while the section below said one."""
    heading = "When corrections have caused two material defects"
    assert rule in " ".join(_raw_section(_CONVERGENCE, heading).split())


@pytest.mark.parametrize(
    "scope",
    [
        "After a reassessment of one rule, this section covers later corrections to that rule",
        "After a reassessment of the delivery, it covers every later correction to a deliverable "
        "on the branch",
        "The choice the reassessment made doesn't matter",
    ],
)
def test_the_section_says_which_corrections_it_covers(scope: str) -> None:
    """An agent that chose "Continue" could read its reassessment as settled and
    skip the section."""
    assert scope in _failed()


@pytest.mark.parametrize(
    "part",
    [
        "If the maintainer decides to continue, their answer covers the correction they agreed to",
        "Report its result before you ask for more work",
        "ask again if it fails",
    ],
)
def test_a_decision_to_continue_covers_one_correction(part: str) -> None:
    """One yes would otherwise cover every fix that followed it."""
    assert part in _failed()


@pytest.mark.parametrize(
    "part",
    [
        "This section handles each failure once",
        "Once the maintainer has answered, follow their answer, and don't ask again about the same failure",
        "If you didn't have to ask, the failure is handled once you've told them",
        "go on to item 2 of step 4 in `SKILL.md`",
        "This section applies again when a later correction fails",
    ],
)
def test_the_section_says_when_it_stops_applying(part: str) -> None:
    """Step 4 checks this section before every fix. With no end, an agent would
    ask again after the maintainer had already answered."""
    assert part in _failed()


@pytest.mark.parametrize("place", ["section", "step 1", "reason 2", "choose one"])
def test_the_failed_correction_rule_covers_every_deliverable_but_a_plan(place: str) -> None:
    """#1371 corrected a written procedure, and the rule covered only code, so it
    never applied there. A plan stays out: `/plan-review` reads the same skill, counts from its saved rounds, and
    can't write the note this section asks for (PR-050)."""
    if place == "section":
        assert "This section covers corrections to every deliverable" in _failed()
        assert "A correction to a plan follows `/plan-review` instead" in _failed()
    elif place == "step 1":
        assert "A correction to a deliverable failed after a reassessment" in _step(1)
    else:
        assert "If a correction to a deliverable fails after a reassessment" in _pointers()[place]


# --- a reassessment starts from the goal (#1346) ----------------------------------

_GOAL = "Start from the goal"
_TWO_DEFECTS = "When corrections have caused two material defects"
_REASSESSMENT = _SKILL / "references" / "reassessment.md"


def _goal() -> str:
    return " ".join(_raw_section(_CONVERGENCE, _GOAL).split())


_GOAL_QUESTIONS = [
    "What is the smallest solution that meets the goal?",
    "Which scenarios come from accepted requirements, and which came from reviews?",
    "Which ones are required behavior, realistic risks, optional hardening, or speculation, and "
    "which can be left out safely?",
    "Does the complexity come from the problem, or from the design we chose?",
    "Knowing what we know now, would we choose the same approach?",
]


def test_the_goal_section_asks_five_questions_in_order() -> None:
    """On #1304, six reassessments in a row chose to continue. Each asked how to
    state the rules better, and none asked whether every case the reviewers
    raised was needed."""
    asked = _list_after(_raw_section(_CONVERGENCE, _GOAL), "not from the current solution or the findings:")
    assert len(asked) == len(_GOAL_QUESTIONS)
    for question, item in zip(_GOAL_QUESTIONS, asked):
        assert item.startswith(question)


@pytest.mark.parametrize(
    "limit",
    [
        "Answer them from the goal and the accepted requirements, not from the current solution or the findings",
        "Keep every security, privacy, and correctness obligation",
        "a solution that drops it doesn't meet the goal",
        "Only the maintainer changes an accepted requirement",
        "Continuing can be the right answer",
    ],
)
def test_the_goal_section_keeps_each_limit(limit: str) -> None:
    """Without the limits, "leave it out" becomes the easy answer to every hard
    finding, and a requirement goes with it."""
    assert limit in _goal()


@pytest.mark.parametrize(
    "question",
    [
        "Is the evaluation larger than the outcome needs?",
        "Check whether one supported setup causes most of the findings, and whether an agreed "
        "criterion needs that setup",
    ],
)
def test_a_question_about_scope_is_asked_in_one_place_on_the_page(question: str) -> None:
    """Both questions sat in the two-defects section. A second copy there would
    let the two drift apart, and an agent could answer the wrong one."""
    assert question in _goal()
    assert question not in " ".join(_raw_section(_CONVERGENCE, _TWO_DEFECTS).split())


@pytest.mark.parametrize(
    ("path", "heading", "choice"),
    [
        (_CONVERGENCE, _TWO_DEFECTS, "Is the design still right for the agreed outcome?"),
        (_CONVERGENCE, _FAILED, "identify whether the limitation is in the implementation"),
        (_REASSESSMENT, "Write these five", "The alternatives and why you chose one"),
    ],
    ids=["two defects", "failed correction", "write these five"],
)
def test_the_goal_comes_before_the_choice_to_continue(path: Path, heading: str, choice: str) -> None:
    """A pointer after the choice is read once the agent has already chosen."""
    section = " ".join(_raw_section(path, heading).split())
    assert f'"{_GOAL}"' in section
    assert section.index(f'"{_GOAL}"') < section.index(choice)


@pytest.mark.parametrize(
    "part",
    [
        "write it down once you've chosen, before you make the change",
        "If the branch hasn't changed the deliverable yet and has a `plan.md`, under a `### Delivery` heading",
        "Otherwise, under `## In Flight` in the handoff, with the open finding you were about to fix",
        "Once you commit the change it chose, in the body of that commit too",
    ],
    ids=["before the change", "work not started", "work started, nothing committed", "committed"],
)
def test_a_reassessment_of_any_deliverable_has_a_place_to_go(part: str) -> None:
    """The places were "before any code" and "once there's code". A branch that
    delivers a procedure has no code and may have no plan, so a restarted
    session could miss the reassessment and write another one (#1346).

    The first rewording said "before you change the deliverable", which is true
    before every correction. It sent an agent in code review back to `plan.md`,
    and that made the plan review stale. The handoff covers the time between the
    choice and its commit, and it carries an open finding past each restart."""
    recorded = _CONVERGENCE.read_text().split("### Record the reassessment")[1].split("\n## ")[0]
    assert part in " ".join(recorded.split())


def test_the_goal_questions_after_a_failed_correction_are_not_another_reassessment() -> None:
    """Counted as one, they would restart the count each time a correction
    failed, and the maintainer would never be asked."""
    section = _failed()
    assert "Put the answers in what you tell the maintainer" in section
    assert "They don't count as another reassessment" in section
