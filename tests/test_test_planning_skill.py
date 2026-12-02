"""The parts of the `test-planning` skill that show in a file a test can read.

The skill writes a change's test plan before its code, and the pipeline steps
reach it through sections in their wrappers. How well a plan reads is checked
by walking the installed skill through three cases, as `AGENTS.md` asks for a
change under `wfctl/agents/`. What a test can check is the wiring: the skill
ships with what it names, it carries every failure family, its contract keeps
the plan's ten sections, and each step that should send an agent to it does.
"""
from __future__ import annotations

import re
from importlib.resources import files
from pathlib import Path

import pytest

from wfctl.arch import _records as _arch

# Resolved through `files("wfctl")` rather than the working tree, as in
# `test_skill_cross_references`: conftest's autouse `bundle` fixture repoints
# the install bundle at a fake tree, and this file reads the real one.
_AGENTS = Path(str(files("wfctl"))) / "agents"
_SKILL_DIR = _AGENTS / "skills" / "test-planning"
_SKILL = _SKILL_DIR / "SKILL.md"
_CONTRACT = _SKILL_DIR / "references" / "plan-contract.md"
_PLAN_REVIEW_SKILL = _SKILL_DIR.parent / "plan-review" / "SKILL.md"
_FAMILIES = _SKILL_DIR / "references" / "techniques-and-families.md"
_WRAPPER = _AGENTS / "commands" / "test-planning.md"

# The plan's sections, in the order the contract gives them (FR-003). Pinned
# here so the contract can't drop, rename, or reorder one without this failing.
_SECTIONS = (
    "Inputs",
    "Policy",
    "Obligations",
    "Cases",
    "Failure families",
    "Escalations",
    "Assumptions",
    "Completion criteria",
    "Assessment",
    "Open clarifications",
)

# A backticked path into the skill's own `references/` or `examples/` folder.
_OWN_PATH = re.compile(r"`((?:references|examples)/[\w./-]+\.md)`")


def test_the_skill_and_its_command_ship_with_their_frontmatter() -> None:
    """The skill is reached two ways: by its name, from the description an agent
    host lists, and by `/test-planning`, which the wrapper makes callable on
    every host. A skill missing its `name` or `description` is never matched,
    and a wrapper missing its `description` lists as a blank command."""
    skill = _arch._frontmatter(_SKILL.read_text())
    assert skill.get("name") == "test-planning"
    assert skill.get("description")
    wrapper = _WRAPPER.read_text()
    assert _arch._frontmatter(wrapper).get("description")
    assert "skills/test-planning/SKILL.md" in wrapper


def test_every_reference_and_example_the_skill_names_ships() -> None:
    """A read of a missing file stops nothing, so an agent told to read the
    contract or an example that never shipped plans without it and reports no
    error (#829). The cross-reference test covers `references/`; this one adds
    `examples/`, which only this skill has."""
    named = set(_OWN_PATH.findall(_SKILL.read_text()))
    assert {"references/plan-contract.md", "references/techniques-and-families.md"} <= named
    missing = sorted(name for name in named if not (_SKILL_DIR / name).is_file())
    assert not missing, f"named by SKILL.md but not shipped: {missing}"


def test_the_families_reference_defines_p1_to_p11() -> None:
    """The plan gives every family a row (FR-006). The skill ships to
    repositories that don't have wfctl's defect evaluation, so a family the
    reference leaves out is one no plan anywhere considers."""
    rows = re.findall(r"^\| (P\d+) \|", _FAMILIES.read_text(), re.MULTILINE)
    assert rows == [f"P{n}" for n in range(1, 12)]


# Every file that sends an agent to the skill, one per pipeline step that
# seeds, refines, reads, or assesses the plan, plus the no-spec route's step 4.
# The Spec Kit-derived specify, clarify, plan, tasks, analyze, and implement
# skills are absent on purpose: an edit there is reverted by the next upstream
# pull, so their wrappers carry it. `speckit-brainstorm` has no upstream, so it
# carries its own pointer.
_POINTERS = (
    "skills/speckit-brainstorm/SKILL.md",
    "commands/speckit.specify.md",
    "commands/speckit.clarify.md",
    "commands/speckit.plan.md",
    "commands/speckit.tasks.md",
    "commands/speckit.analyze.md",
    "commands/speckit.decompose.md",
    "commands/speckit.implement.md",
    "commands/plan-review.md",
    "skills/design-passes/SKILL.md",
)


@pytest.mark.parametrize("pointer", _POINTERS)
def test_each_step_that_uses_the_plan_names_the_skill(pointer: str) -> None:
    """A step that never names `/test-planning` never runs it, and the plan
    then stops at whichever step last did. Nothing downstream reports that,
    since a stale plan and a plan nobody refined read the same (P7)."""
    assert "/test-planning" in (_AGENTS / pointer).read_text()


def test_the_plan_review_method_stays_free_of_the_test_plan() -> None:
    """`plan-review-boundaries` keeps the review method free of anything
    specific to wfctl, and the method's boundaries make it read-only. The
    `Assessment` write belongs to the `/plan-review` command, so a pointer
    that drifted into the skill would break both."""
    method = (_AGENTS / "skills" / "plan-review" / "SKILL.md").read_text()
    assert "test-plan" not in method


# The brainstorm command names no plan step of its own, since its skill carries
# the pointer, but the skill it runs still recomputes the identities.
_GRANTING_WRAPPERS = [p for p in _POINTERS if p.startswith("commands/")] + [
    "commands/speckit.brainstorm.md",
]


@pytest.mark.parametrize("pointer", _GRANTING_WRAPPERS)
def test_each_wrapper_grants_what_the_identity_check_runs(pointer: str) -> None:
    """Each step recomputes the plan's input identities with `cat` piped into
    `git hash-object` and `wfctl issue content`. A wrapper whose `allowed-tools`
    lacks one stops an unattended run at the first recompute (P7). The `cat`
    grant carries a space before the `*`, since `Bash(cat*)` also matches any
    command whose name starts with `cat`, which the security review flagged."""
    grants = _arch._frontmatter((_AGENTS / pointer).read_text()).get("allowed-tools", "")
    for grant in ("Bash(cat *)", "Bash(git hash-object*)", "Bash(wfctl issue content*)"):
        assert grant in grants, f"{pointer}: {grant}"
    assert "Bash(cat*)" not in grants, pointer


@pytest.mark.parametrize("path", [_SKILL, _CONTRACT])
def test_the_issue_identity_hashes_the_title_and_body_alone(path: Path) -> None:
    """The issue row's identity was the hash of `wfctl issue view`, which prints
    the issue's links, labels, and comment count beside its text. #877's own
    plan went stale with its body untouched, and implement stops on a stale
    row, so a finished branch was sent back to `/test-planning`. The identity
    now hashes `wfctl issue content`, which prints the title and body alone."""
    text = path.read_text()
    assert "wfctl issue content <n> | git hash-object --stdin" in text
    assert "wfctl issue view <n> | git hash-object" not in " ".join(text.split())


@pytest.mark.parametrize("path", [_SKILL, _WRAPPER])
def test_the_skill_grants_no_git_show(path: Path) -> None:
    """The skill reads untrusted issue text, and it never runs `git show`. A
    `Bash(git show*)` grant also lets through `git show --output=<path>`, which
    writes any bytes to any path with no prompt, as the security review found."""
    grants = _arch._frontmatter(path.read_text()).get("allowed-tools", "")
    assert "Bash(git show" not in grants


def test_the_contract_lists_the_ten_sections_in_order() -> None:
    """Every step reads the plan by its section names, such as `Inputs` for the
    identities and `Assessment` for the assessor's verdict. A contract that
    renamed or dropped one would leave a step reading a section no plan has."""
    headings = re.findall(r"^### (.+)$", _section(_CONTRACT.read_text(), "## Sections"), re.MULTILINE)
    assert tuple(headings) == _SECTIONS


_EXAMPLES = _SKILL_DIR / "examples"


def _header(text: str, field: str) -> str:
    """The value of a header line such as `Depth: light`."""
    match = re.search(rf"^{field}: (.+)$", text, re.MULTILINE)
    assert match, f"no {field} line"
    return match.group(1).strip()


def _obligation_sources(text: str) -> list[str]:
    """The `Source` cell of each row in the plan's `Obligations` table."""
    return re.findall(r"^\| O\d+ \| ([^|]+) \|", _section(text, "## Obligations"), re.MULTILINE)


def test_the_three_examples_differ_in_depth_as_their_risk_calls_for() -> None:
    """An agent sizes a new plan by the example closest to its change (SC-001).
    An exemption claim that carried obligations, a light plan grown past three,
    or a full plan that skipped a requirement would teach the wrong size, and
    nothing else reads the examples' contents."""
    exempt = (_EXAMPLES / "non-behavioral-edit.md").read_text()
    assert _header(exempt, "Depth") == "exemption claim"
    assert _section(exempt, "## Obligations").split("\n", 1)[1].strip() == "None."

    light = (_EXAMPLES / "localized-bug.md").read_text()
    assert _header(light, "Depth") == "light"
    assert 1 <= len(_obligation_sources(light)) <= 3

    full = (_EXAMPLES / "cross-boundary-feature.md").read_text()
    assert _header(full, "Depth") == "full"
    # The example is #877's own plan, whose spec states FR-001 to FR-020. The
    # count is pinned because a range up to the highest one traced would miss a
    # plan that dropped the last requirement.
    traced = {int(n) for src in _obligation_sources(full) for n in re.findall(r"FR-(\d+)", src)}
    assert traced == set(range(1, 21)), "a requirement has no obligation"


@pytest.mark.parametrize("example", ["non-behavioral-edit.md", "localized-bug.md"])
def test_a_no_spec_example_leaves_its_assessment_pending(example: str) -> None:
    """No assessor runs before code on the no-spec route, so its plan's
    `Assessment` stays pending (User Story 2, scenario 5). A no-spec example
    with a verdict there would teach the planning agent to grade its own plan,
    which the contract forbids."""
    text = (_EXAMPLES / example).read_text()
    assert _header(text, "Route") == "no-spec"
    body = _section(text, "## Assessment").split("\n", 1)[1].strip()
    assert body.startswith("Pending:"), body


def _section(text: str, heading: str) -> str:
    """The body of a `##` section, up to the next `##` heading."""
    start = text.index(heading + "\n")
    end = text.find("\n## ", start + len(heading))
    return text[start:] if end == -1 else text[start:end]


def _subsection(text: str, heading: str) -> str:
    """The body under `heading`, up to the next heading of any level."""
    start = text.index(heading + "\n")
    end = text.find("\n#", start + len(heading))
    return text[start:] if end == -1 else text[start:end]


def test_decompose_assigns_only_the_planned_obligations() -> None:
    """Decompose stops on an obligation no sub-feature delivers. A `reused`,
    `withdrawn`, `escalated`, or `accepted risk` obligation has no task to
    deliver it by design, so a section that assigned every obligation stopped
    decompose on all of them, as the second code review found."""
    wrapper = (_AGENTS / "commands" / "speckit.decompose.md").read_text()
    section = _section(wrapper, "## Assign the test plan's obligations")
    assert "`planned`" in section
    assert "assigns every obligation" not in section


def test_design_passes_lets_a_change_with_nothing_to_run_move_on() -> None:
    """An exemption claim needs a testing policy rule to name. A repository
    with no accepted policy can't claim one, so a step 4 whose only way out was
    the exemption asked a copy edit there for a failing test it can't have."""
    skill = (_AGENTS / "skills" / "design-passes" / "SKILL.md").read_text()
    step = _subsection(skill, "### 4. Test first")
    assert "nothing to run, say so" in step


def test_the_contract_resolves_an_input_path_in_the_spec_folder_first() -> None:
    """A plan derived from `contracts/x.md` in the spec folder writes that path
    in its `Inputs` row. Read against the repository root alone, the row never
    resolves, and every step sends the agent back to `/test-planning`.
    `/plan-review` already tries the spec folder first."""
    inputs = _subsection(_CONTRACT.read_text(), "### Inputs")
    assert "spec folder first" in inputs


def test_the_contract_resolves_a_bare_name_at_the_repo_root_too() -> None:
    """A plan can record a repository-root file such as `README.md` as a bare
    name. A contract that kept bare names in the spec folder hashed a
    missing file there, got the empty blob's id, and sent every step back to
    `/test-planning` on a plan nobody needed to change."""
    inputs = " ".join(_subsection(_CONTRACT.read_text(), "### Inputs").split())
    assert "A bare file name, such as `spec.md`, is in the spec folder." not in inputs
    assert "Every file row" in inputs


def test_the_contract_says_how_to_tell_a_missing_file() -> None:
    """`cat <path> | git hash-object --stdin` prints a hash even when `cat`
    finds no file, since the pipe's exit code is `git`'s. An agent that reads
    only the hash never sees the file is missing and never looks at the
    repository root, so the contract has to point it at `cat`'s error."""
    inputs = " ".join(_subsection(_CONTRACT.read_text(), "### Inputs").split())
    assert "`cat`'s error" in inputs


_PLAN_REVIEW_FILES = (
    _AGENTS / "commands" / "plan-review.md",
    _AGENTS / "skills" / "plan-review" / "SKILL.md",
    _AGENTS / "skills" / "plan-review" / "references" / "report-format.md",
)


@pytest.mark.parametrize("path", _PLAN_REVIEW_FILES, ids=lambda p: p.name)
def test_plan_review_hashes_through_stdin(path: Path) -> None:
    """The spec folder can be another worktree, and the worktree guard refuses
    `git hash-object <path>` on a file there. Piping the bytes through `cat`
    into `git hash-object --stdin` passes the guard and prints the same id,
    since `--stdin` applies no filter either. Whitespace is collapsed first,
    so a command wrapped across two lines still counts."""
    text = " ".join(path.read_text().split())
    instructions = text.replace("prints the same id as `git hash-object --no-filters <path>`", "")
    assert "git hash-object --no-filters" not in instructions
    assert "| git hash-object --stdin" in text


def test_decompose_resolves_the_spec_folder_before_reading_the_plan() -> None:
    """The delivery-plan skill decompose follows never runs `wfctl
    feature-paths`, so `FEATURE_DIR` has no value when the wrapper reads
    `FEATURE_DIR/test-plan.md`. Where the spec root sits outside the working
    tree, as it does in this repository, the agent then looks in the wrong
    folder or skips the assignment, as Codex found on PR #924."""
    wrapper = (_AGENTS / "commands" / "speckit.decompose.md").read_text()
    section = _section(wrapper, "## Check the test plan first")
    assert "wfctl feature-paths" in section


@pytest.mark.parametrize("artifact", ["research.md", "data-model.md", "quickstart.md", "contracts/"])
def test_the_skill_reads_what_the_plan_step_refines_it_against(artifact: str) -> None:
    """`/speckit.plan` runs `/test-planning` once Phase 1's artifacts exist, so
    the plan can be refined against them. A skill whose inputs stop at
    `plan.md` never reads or hashes them, and a later edit to a contract can't
    make the plan stale, as Codex found on PR #924."""
    step = " ".join(_subsection(_SKILL.read_text(), "## Steps").split())
    assert artifact in step


def test_implement_checks_the_plan_again_before_its_completion_record() -> None:
    """Implement checks the plan's inputs before the first task. An input that
    changes partway through the run went unnoticed until the next invocation,
    while the completion record closed the step against the old plan, as
    CodeRabbit found on PR #924. One more check before `wfctl step complete
    implement` stops the step closing on a stale plan."""
    wrapper = (_AGENTS / "commands" / "speckit.implement.md").read_text()
    section = " ".join(_section(wrapper, "## Check the test plan before the first task").split())
    assert "wfctl step complete implement" in section


def test_the_skill_reads_the_review_findings_it_is_sent_to_fix() -> None:
    """`/plan-review` runs `/test-planning` before re-reviewing an open
    BLOCKER that cites the test plan. A skill that never read
    `plan-review.md` refined nothing, since its input hashes still matched."""
    step = " ".join(_subsection(_SKILL.read_text(), "## Steps").split())
    assert "plan-review.md" in step


def test_implement_gives_an_obligation_added_partway_a_task() -> None:
    """A refinement inside implement can add a `planned` obligation that no
    task carries. Implement writes cases only for the IDs its tasks carry, so
    the step closed with that obligation untested after analyze had already
    run, as both code reviewers found."""
    wrapper = (_AGENTS / "commands" / "speckit.implement.md").read_text()
    section = " ".join(_section(wrapper, "## Check the test plan before the first task").split())
    assert "no task carries" in section


def test_the_contract_says_how_to_tell_a_failed_issue_lookup() -> None:
    """When `wfctl issue content` fails, the pipe still prints the empty blob's
    id and exits 0. A checking step then reads a false mismatch, and a
    refining run records that id as the issue's identity. A tracker without
    the verb prints a notice and exits 0 too, and its hash would then match on
    every run while tracking nothing. The contract also says what leaves the id
    alone, so a step doesn't send the agent back over a new label."""
    inputs = " ".join(_subsection(_CONTRACT.read_text(), "### Inputs").split())
    assert "`wfctl issue content`'s output" in inputs
    assert "doesn't support `content`" in inputs
    assert "A new comment, a label" in inputs


def test_tasks_reads_the_plan_from_the_spec_folder() -> None:
    """A bare `test-plan.md` reads against the working tree, and this
    repository's spec folder sits outside it. Every other step names
    `FEATURE_DIR/test-plan.md`."""
    wrapper = (_AGENTS / "commands" / "speckit.tasks.md").read_text()
    assert "FEATURE_DIR/test-plan.md" in _section(wrapper, "## Carry the test plan's obligations")


def test_implement_gives_a_case_added_after_its_task_was_ticked_a_task() -> None:
    """A refinement can add a case to an obligation whose test task is already
    ticked. The obligation's ID still sits in a task tag, so a check on IDs
    alone added nothing, and the step closed without the new case written or
    run, as CodeRabbit found on PR #924."""
    wrapper = (_AGENTS / "commands" / "speckit.implement.md").read_text()
    section = " ".join(_section(wrapper, "## Check the test plan before the first task").split())
    assert "after its task was ticked" in section


def test_a_failed_issue_lookup_stops_the_step() -> None:
    """The contract said a failed lookup isn't a changed issue, and no more. A
    step that read that as "not a mismatch" went on against a plan the issue
    may have changed, as CodeRabbit found on PR #924."""
    inputs = " ".join(_subsection(_CONTRACT.read_text(), "### Inputs").split())
    assert "A failed lookup stops the step" in inputs


_INPUT_CHECKS = (
    ("speckit.tasks.md", "## Carry the test plan's obligations"),
    ("speckit.analyze.md", "## The test plan's two findings"),
    ("speckit.decompose.md", "## Check the test plan first"),
    ("speckit.implement.md", "## Check the test plan before the first task"),
    # plan-review grades the plan, so a review right after a revise graded
    # it against a plan.md the revise had already changed (code panel, #877).
    ("plan-review.md", "## 4. What this pipeline names that the method does not"),
)


@pytest.mark.parametrize(("wrapper", "heading"), _INPUT_CHECKS)
def test_each_input_check_sends_an_input_with_no_row_to_refinement(
    wrapper: str, heading: str
) -> None:
    """A planning file added after the plan was written, such as
    `contracts/new.md`, has no `Inputs` row. Recomputing the rows that exist
    found nothing changed, so no step noticed the new file, as CodeRabbit
    found on PR #924."""
    text = (_AGENTS / "commands" / wrapper).read_text()
    section = " ".join(_section(text, heading).split())
    assert "has no row" in section


def test_the_contract_counts_only_a_planning_file_with_no_row_as_changed() -> None:
    """The first version of the rule took its set from everything the skill
    reads, which takes in the issue and the records that apply. A sub-feature
    branch then found its own issue missing from its parent's plan on every
    step, and listing the records needs a judgment the input-identity record
    rejected, as the code panel found on #877. The set is now the planning
    files in the spec folder, which any step can list."""
    inputs = " ".join(_subsection(_CONTRACT.read_text(), "### Inputs").split())
    assert "A planning file in the spec folder with no row counts as changed" in inputs
    assert "only through the rows the plan already has" in inputs


def test_the_full_example_lists_every_planning_file_it_was_written_from() -> None:
    """The full example is #877's own plan, written after the plan step, and
    it had no rows for `research.md`, `data-model.md`, `quickstart.md`, or its
    contract. An agent copying its shape would write a plan that every step
    then sends back for refinement."""
    example = (_EXAMPLES / "cross-boundary-feature.md").read_text()
    inputs = _section(example, "## Inputs")
    for name in ("research.md", "data-model.md", "quickstart.md", "contracts/test-plan-contract.md"):
        assert f"| {name} |" in inputs, name


def test_implement_handles_a_missing_row_before_its_completion_record() -> None:
    """The check before `wfctl step complete implement` said to handle "a
    mismatch the same way", so a planning file added partway through the run
    went unnoticed there."""
    wrapper = (_AGENTS / "commands" / "speckit.implement.md").read_text()
    section = " ".join(_section(wrapper, "## Check the test plan before the first task").split())
    assert "handle a mismatch or a missing row the same way" in section


def test_the_contract_table_names_a_missing_row_for_analyze_and_implement() -> None:
    """The table of what each step does is where a reader looks first, and it
    still said analyze and implement act only on an id that doesn't match."""
    table = _section(_CONTRACT.read_text(), "## How each step uses the plan")
    for step in ("| analyze |", "| implement |"):
        row = next(line for line in table.splitlines() if line.startswith(step))
        assert "no row" in row, row


def test_the_skill_names_a_missing_row_as_a_reason_to_run() -> None:
    """The contract and the steps that check the plan send a planning file
    with no row here, and the skill's own list of when it runs named only a
    row that doesn't match."""
    when = " ".join(_section(_SKILL.read_text(), "## When to run it").split())
    assert "has no row" in when


def test_the_full_example_allows_comment_edits_to_python() -> None:
    """C8 required an empty diff on `wfctl/*.py`, and #877 itself edits
    comments in two Python files, so the example's own completion criterion
    failed on the branch it describes. The branch later added the `content`
    tracker verb, which is one allowlist entry in `_tracker.py`, so C8 names
    that entry too."""
    example = (_EXAMPLES / "cross-boundary-feature.md").read_text()
    row = next(line for line in example.splitlines() if line.startswith("| C8 |"))
    assert "is empty" not in row
    assert "comments, docstrings, help text" in row
    assert "the `content` entry" in row


def test_the_skill_adds_a_row_for_an_input_with_none() -> None:
    """A refinement sent to fix a missing row has to write it. Updating only
    the rows that changed left the new file unrecorded, so the next step found
    it missing again and sent the agent back on every run."""
    steps = " ".join(_section(_SKILL.read_text(), "## Steps").split())
    assert "add a row for each input that has none" in steps


def test_plan_review_says_how_to_tell_a_missing_input() -> None:
    """The method's own identity step piped `cat` into `git hash-object
    --stdin` without saying the pipe prints the empty blob's id when `cat`
    finds no file. A reviewer following it recorded `e69de29b…` for the
    constitution this repo lacks, and the wrapper's input check then read the
    file as gone on every run and spent a round of the cap (code panel, #877)."""
    step = " ".join(
        _subsection(_PLAN_REVIEW_SKILL.read_text(), "### 2. Bind the review to the exact inputs").split()
    )
    assert "`cat`'s error" in step
    assert "`absent`" in step


def test_plan_review_rechecks_a_row_that_does_not_match() -> None:
    """Run 007 found plan-review graded the test plan against a `plan.md` a
    revise had already changed. The no-row test above pins only half of the
    sentence that fixed it, so an edit could drop the mismatch clause and keep
    the suite green."""
    text = (_AGENTS / "commands" / "plan-review.md").read_text()
    section = " ".join(_section(text, "## 4. What this pipeline names that the method does not").split())
    assert "a row of its `Inputs` table doesn't match" in section


def test_the_contract_table_says_plan_review_recomputes_before_grading() -> None:
    """The table is where a reader looks first, and its `/plan-review` row
    still said the review only reads the plan, after plan-review began
    refining it on a mismatch or a missing row."""
    table = _section(_CONTRACT.read_text(), "## How each step uses the plan")
    row = next(line for line in table.splitlines() if line.startswith("| `/plan-review` |"))
    assert "no row" in row, row


def test_the_contract_gives_the_pending_line_for_each_route() -> None:
    """The contract said a new plan starts with "the pending line" on both
    routes, but gave only the no-spec route's, which says no assessor runs.
    A spec-route plan copying it would deny the review that is coming."""
    section = " ".join(_subsection(_CONTRACT.read_text(), "### Assessment").split())
    assert "Pending: plan review hasn't assessed this plan yet." in section


def test_decompose_may_edit_the_plan_it_adds_an_escalation_to() -> None:
    """Decompose lists an obligation no sub-feature delivers under the plan's
    `Escalations`, which edits a file that exists. With only `Write` granted,
    an unattended run rewrites the whole plan or stops at the prompt."""
    grants = _arch._frontmatter(
        (_AGENTS / "commands" / "speckit.decompose.md").read_text()
    ).get("allowed-tools", "")
    assert "Edit" in grants.split()


def test_decompose_assigns_obligations_before_it_creates_issues() -> None:
    """The wrapper sent the agent through the whole delivery-plan workflow and
    back, so the issues already existed when the rule to list obligation IDs in
    their bodies arrived, and the wrapper grants no `wfctl issue edit`. A stop
    on an undelivered obligation came after `delivery.md` was keyed, which
    reads as decompose done (code panel run 009)."""
    text = (_AGENTS / "commands" / "speckit.decompose.md").read_text()
    section = " ".join(_section(text, "## Assign the test plan's obligations").split())
    assert "don't create the issues" in section


def test_decompose_anchors_the_obligations_to_the_skills_own_steps() -> None:
    """The wrapper said the map came from Step 5 and the issues from Step 6. In
    the skill, Step 4 draws the map, Step 5 writes `delivery.md`, and Step 7
    creates the issues, so a walkthrough assigned obligations after the plan was
    written and patched them in. The numbers are read from the skill, so a
    renumbering upstream fails here rather than in a walkthrough."""
    skill = (_AGENTS / "skills" / "speckit-delivery-plan" / "SKILL.md").read_text()
    steps = {
        int(m.group(1)): m.group(2)
        for m in re.finditer(
            r"\*\*Step (\d+) — (.*?)(?=\n\*\*Step \d+ — |\n---)", skill, re.S
        )
    }
    map_step = next(n for n, body in steps.items() if "task→issue map" in body)
    write_step = next(n for n, body in steps.items() if "write `delivery.md`" in body)
    text = (_AGENTS / "commands" / "speckit.decompose.md").read_text()
    section = " ".join(_section(text, "## Assign the test plan's obligations").split())
    assert f"after the workflow's Step {map_step}" in section
    assert f"before its Step {write_step} writes `delivery.md`" in section


def test_decompose_checks_the_test_plan_before_the_workflow_starts() -> None:
    """The recompute sat in the obligations section, after the map was drawn, so
    a mismatch sent the agent to `/test-planning`, whose refinement could change
    the obligations the map was already grouped around."""
    text = (_AGENTS / "commands" / "speckit.decompose.md").read_text()
    recompute = text.index("recompute each row of its `Inputs` table")
    workflow = text.index("for the complete decompose workflow")
    assert recompute < workflow


def test_plan_review_keeps_the_assessment_write_outside_the_method() -> None:
    """Section 6 told the fresh reviewer to write the test plan's `Assessment`
    while the method it runs says it writes only the report and the plan copy.
    A reviewer obeying the method left the section pending (code panel run 009)."""
    text = (_AGENTS / "commands" / "plan-review.md").read_text()
    section = " ".join(_section(text, "## 6. Independence").split())
    assert "not the method's" in section


def test_the_contract_gives_no_row_to_a_file_the_change_edits() -> None:
    """Two examples hashed the files their change edits. On the spec route,
    implement recomputes the rows before its completion record, so such a row
    always mismatches and sends a finished change back to `/test-planning`
    (code panel run 009, c1 and c2)."""
    inputs = " ".join(_subsection(_CONTRACT.read_text(), "### Inputs").split())
    assert "A file the change will edit gets no row" in inputs


@pytest.mark.parametrize(
    ("example", "edited"),
    [("localized-bug.md", "wfctl/_session_report.py"), ("non-behavioral-edit.md", "README.md")],
)
def test_an_example_records_no_file_its_change_edits(example: str, edited: str) -> None:
    """An agent sizes its plan by the closest example, so an example that
    hashes its own edited file teaches the mismatch the contract rules out."""
    inputs = _section((_EXAMPLES / example).read_text(), "## Inputs")
    assert f"| {edited} |" not in inputs


def test_the_contract_gives_no_row_to_the_review_report() -> None:
    """The skill reads `plan-review.md` when plan-review sends it findings, and
    the report is replaced on every review. A row for it would mismatch after
    each review and send the agent back for nothing (code panel run 009)."""
    inputs = " ".join(_subsection(_CONTRACT.read_text(), "### Inputs").split())
    assert "`plan-review.md`" in inputs


def test_the_contract_table_says_tasks_and_decompose_recompute() -> None:
    """The wrappers for tasks and decompose recompute the identities first, and
    the table a reader looks at first said only what each step writes."""
    table = _section(_CONTRACT.read_text(), "## How each step uses the plan")
    for step in ("| tasks |", "| decompose |"):
        row = next(line for line in table.splitlines() if line.startswith(step))
        assert "Recomputes the identities" in row, row


@pytest.mark.parametrize("example", ["localized-bug.md", "cross-boundary-feature.md"])
def test_a_new_case_says_what_it_does_rather_than_naming_a_test(example: str) -> None:
    """The contract writes a new case as `new: <what it does>` and keeps
    `path::name` for an existing test. A `new:` cell holding a path taught both
    forms at once (code panel run 009)."""
    cases = _section((_EXAMPLES / example).read_text(), "## Cases")
    tests = re.findall(r"^\| C\d+ \| new: ([^|]+) \|", cases, re.MULTILINE)
    assert tests
    assert not [t for t in tests if "::" in t]


def test_tasks_says_only_an_incomplete_retagged_task_reopens_implement() -> None:
    """wfctl compares only incomplete tasks against the completion record's
    copy, so retagging a ticked task changes nothing. The wrapper said any
    retag reopens the step (code panel run 009)."""
    text = " ".join((_AGENTS / "commands" / "speckit.tasks.md").read_text().split())
    assert "retagging a task that's still incomplete" in text
