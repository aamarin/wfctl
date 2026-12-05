# Feature Specification: Test implementation methodology

**Feature Branch**: `872-test-implementation-methodology`
**Created**: 2026-12-04
**Status**: Draft
**Input**: Issue #872, and the design in `design.md` written by brainstorm.

## Clarifications

### Session 2026-12-04

Nobody was there to answer, so each answer below is the recommendation, taken from the issue, the methodology accepted on #623, and the accepted records. The basis for each is in `scans/clarify.md`.

- Q: Which coverage does the gap analysis read, the changed code or the whole repository? → A: The changed code: decisions in the lines the branch adds or changes. The repository-wide figure is CI's to report (#892), and the agent doesn't chase it.
- Q: Line or branch coverage? → A: Branch coverage where the repository's tool supports it, and line coverage otherwise, saying which was used.
- Q: Which test levels can a case and its evidence name? → A: The plan contract's four: `unit`, `integration`, `end-to-end`, and `walkthrough`. A "system" test is recorded as `end-to-end`.
- Q: Which cases need a failing commit? → A: Every new case that shows a behavior the change adds or fixes. A new case for a behavior the change preserves can't fail before it, so its row says so instead.
- Q: When does the agent write the `Implementation` section? → A: Row by row as each test is committed, and complete before the implement step's completion record, so a restarted session sees what was already done.

## User Scenarios & Testing _(mandatory)_

The users are the implementing agent, the post-code testing reviewer, and the maintainer. The implementing agent reaches implement with a test plan whose obligations and cases were written before the code. Today the plan's row and cases are all it gets. After this change, it follows one written method to turn each case into a test, show the test failed for the right reason, reuse the tests the plan names, check what the changed code leaves uncovered, and record what it did.

### User Story 1 - Write each new case test-first, with checkable evidence (Priority: P1)

An implementing agent on either route writes a plan case as a test at the level the plan gives, runs it before the fix, and sees it fail on an assertion about the behavior. It commits the test, then the fix, and records the test's name, the commit where it failed, and the failure line in the plan's `Implementation` section.

**Why this priority**: The testing policy already requires a failing test committed before its fix, and nothing says how to show it. #947 showed that a failure on a missing module passes for evidence while proving nothing.

**Independent Test**: Read the installed guidance for a localized bug fix and follow it. The result is two commits, test then fix, and an `Implementation` row naming the first commit and an assertion failure.

**Acceptance Scenarios**:

1. **Given** a plan case for a bug, **When** the agent follows the guidance, **Then** it commits the test before the fix and the recorded failure is an assertion about the bug.
2. **Given** a case for a function that doesn't exist yet, **When** the test first fails on the missing name, **Then** the guidance says to add a stub that exists and gives the wrong result, and to record the assertion failure that follows, not the missing-name failure.
3. **Given** a case that can't fail before the change, such as help text for a new flag, **When** the agent records it, **Then** the row says why and names the commit where the stub's wrong output failed it.

---

### User Story 2 - Reuse tests and record changed ones (Priority: P1)

An implementing agent reuses the existing tests the plan names, unchanged where they still hold. When the change alters what a reused test expects, it records the test as changed, with the obligation that states the new expectation.

**Why this priority**: The accepted methodology asks for reuse, and an edited expectation is the one place an agent can quietly make a test agree with its code.

**Independent Test**: In the cross-boundary example, one reused test is unchanged and one is changed with its obligation named.

**Acceptance Scenarios**:

1. **Given** a reused case whose test still passes unchanged, **When** the agent records it, **Then** the row says reused and unchanged.
2. **Given** a reused test whose expected value has to change, **When** no obligation states the new value, **Then** the agent escalates it instead of editing the expectation.

---

### User Story 3 - Analyze coverage gaps without a percentage (Priority: P2)

After every case passes, the implementing agent runs the repository's coverage tool on the tests the change touches, reads what the changed lines leave uncovered, and gives each uncovered decision a supplemental test, a reason it needs none, or an escalation.

**Why this priority**: Coverage finds untested decisions in the change. A percentage proves nothing and is repository policy, not a shared default.

**Independent Test**: The cross-boundary example's `Implementation` section lists gaps, each with one of the three dispositions, and names no percentage.

**Acceptance Scenarios**:

1. **Given** an uncovered branch in the changed code whose outcome a source states, **When** the risk warrants it, **Then** the agent adds a supplemental test and records it.
2. **Given** an uncovered branch whose expected outcome no source states, **When** the agent finds it, **Then** it adds an entry to `Escalations` and writes no test that confirms the current behavior.
3. **Given** a repository with no coverage tool, **When** the agent reaches the gap analysis, **Then** it reads the diff's decisions by hand and records that it did so.
4. **Given** a gap analysis that finds nothing, **When** the agent records it, **Then** the section says the analysis ran and found no gap.

---

### User Story 4 - Choose the level, the dependencies, and the assertions (Priority: P2)

Any agent writing or reviewing a test, in any repository, reads one place for the craft: the lowest level that can show the behavior, real dependencies unless they're impractical or the test needs a controlled failure, assertions taken from the sources and about observable outcomes, and tests that are isolated and deterministic.

**Why this priority**: The code review group already reads this guidance, and the implementing agent needs the same.

**Independent Test**: The craft reference covers each topic and uses no wfctl plan term.

**Acceptance Scenarios**:

1. **Given** a behavior that depends on a real boundary, such as a subprocess or a file on disk, **When** a lower-level test can't show it, **Then** the guidance sends the test to the level that can.
2. **Given** an expected value no source states, **When** the agent writes an assertion, **Then** the guidance says not to copy the value from the implementation's output.

### Edge Cases

- A sub-feature branch from decompose writes its evidence into the parent's plan, in rows for the cases it delivers.
- A `/test-planning` rerun after implementation keeps the `Implementation` section unchanged.
- A consuming repository squashes PRs. The recorded commit ids still name commits on the PR's branch, and the spec folder holds the record.
- A test that fails before the change for an unrelated reason, such as a broken fixture, doesn't count as evidence.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: The plan contract MUST add an eleventh section, `Implementation`, as the last section after `Open clarifications`. The planning agent writes only its pending line on a new plan, and the implementing agent fills it in.
- **FR-002**: The `Implementation` section MUST link each case to its test as `path::name` (or the walkthrough performed), with its result at the commit the agent last ran it on.
- **FR-003**: The plan's `Fails before` column MUST mean "expected to fail on the code before the change", which covers a regression and every new case for added or fixed behavior. For each such case, the section MUST name the commit where the test was committed failing and the failure line. The contract, `test-planning/SKILL.md`, and the implement wrapper MUST state the same meaning.
- **FR-004**: A recorded failure MUST come from an assertion about the behavior. A failure on a missing name, an import, or a broken fixture MUST NOT count, and the guidance MUST say to add a stub and rerun.
- **FR-005**: The guidance MUST say to commit each failing test before the code that makes it pass, on both routes.
- **FR-006**: A reused test the change edits MUST be recorded as changed, naming the obligation that states the new expectation. With no such obligation, the agent MUST escalate instead of editing.
- **FR-007**: The section MUST list each uncovered decision in the changed code with one disposition: a supplemental case, a reason no test is needed, or an escalation. An empty list MUST say the analysis ran.
- **FR-008**: The guidance MUST set no coverage percentage and MUST defer the coverage command to the repository's own instructions or testing policy.
- **FR-009**: The implementing agent MUST NOT write `accepted risk` or an adequacy verdict for its own tests.
- **FR-010**: The plan-bound workflow MUST live in `test-planning/references/implementing-the-plan.md`, and both the implement wrapper and step 4 of the design passes MUST point at it.
- **FR-011**: Language-agnostic test craft MUST live in `clean-code/references/tests.md` and MUST use no wfctl plan vocabulary. It covers level selection, assertions, fixtures and test data, test doubles, isolation, determinism, run cadence (focused tests while developing, affected tests after, the full suite before merge), and coverage as a diagnostic.
- **FR-012**: The change MUST add no pipeline step, no wfctl check, no skill, and no edit to a Spec Kit-derived `SKILL.md`.
- **FR-013**: The test-planning examples MUST show, as illustrations, an `Implementation` section for a localized bug and for a cross-boundary feature, including a reused test, a regression, a cross-boundary test, and gaps with dispositions.
- **FR-014**: Each cited source MUST be one checked from here, or the source map MUST say it wasn't.
- **FR-015**: A follow-up issue MUST be filed for a wfctl check that reads the recorded failing commits.
- **FR-016**: The gap analysis MUST read the decisions in the lines the branch adds or changes, with branch coverage where the tool supports it, and MUST say which kind of coverage it used.
- **FR-017**: A new case for a behavior the change preserves MUST say it can't fail before the change, instead of naming a failing commit.
- **FR-018**: The agent MUST write each `Implementation` row as it commits the test, and MUST finish the section before the implement step's completion record on the spec route, and before step 6 of the design passes hands off on the no-spec route.
- **FR-019**: When the branch's history is rewritten after a row is recorded, such as by a rebase or an amend, the agent MUST re-record each affected commit by running the test at its new commit. The reference MUST say where a reader finds a squash-merged branch's commits, such as the PR's head ref.
- **FR-020**: Each sub-feature from decompose MUST write only the rows for the cases it delivers, and store the spec folder before the next wave starts.
- **FR-021**: The examples' `Implementation` sections MUST be marked illustrative and use placeholder commit ids that can't be mistaken for real ones.
- **FR-022**: Running tests during implementation reuses the repository's existing verification: focused tests while developing, `wfctl verify --light` after implement, and one full `wfctl verify` before the PR. The change adds no new run step.

### Key Entities

- **Implementation section**: the part of `test-plan.md` the implementing agent writes. It holds one row per case and one per coverage gap.
- **Failing commit**: the commit on the branch where a new test was committed and failed on an assertion about the behavior.
- **Coverage gap**: an uncovered decision in the changed lines, with its disposition.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: On this branch's own implementation, every new test case has a recorded failing commit whose failure is an assertion. The tests are written against the evidence contract while the reference is a stub, and the gap analysis and the rest of the section follow the installed reference.
- **SC-002**: Both examples carry an `Implementation` section with at least one reused test, one regression, one cross-boundary case, and one gap of each disposition between them.
- **SC-003**: The diff adds no Python file under `wfctl/` and no new skill folder.
- **SC-004**: A reader can check any recorded "fails before" claim on this branch by checking out the named commit and running the named test.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy` all pass.
- New tests in `tests/test_test_planning_skill.py` and a new `tests/test_clean_code_tests_reference.py` pin the contract's eleven sections, the reference's routing, and the craft topics.
- `uv run wfctl install-skills`, then follow the installed reference on this branch's own implement, as the walkthrough case.
- `uv run wfctl doctor` reports no drift.

## Assumptions

- Pre-specify design context loaded from `design.md`.
- The post-code testing reviewer (#879) reads the `Implementation` section. Its contract isn't written yet.
- wfctl merges with merge commits, and consuming repositories may squash.
