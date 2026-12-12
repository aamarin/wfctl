# Feature Specification: A test plan refinement fixes only what its caller asked for

**Feature Branch**: `1065-refinement-scope`  
**Created**: 2026-12-09  
**Status**: Draft  
**Input**: `design.md` in this spec folder, written by `/speckit.brainstorm` for item 3 of #1065.

## Clarifications

### Session 2026-12-09

- Q: When the caller names an ID the planning agent can't find open in the report, what does the agent do? → A: It says so in its output and fixes nothing for that ID. It never falls back to fixing every open finding.
- Q: In the walkthroughs for SC-001, do the MAJOR and MINOR findings cite different text from the BLOCKER? → A: Yes. The fixture keeps their evidence on separate obligations, so "unchanged" is checkable byte for byte. The overlapping case is covered by FR-004 in the skill text, not by the walkthrough.

## User Scenarios & Testing _(mandatory)_

When a review finds gaps in a test plan, the step that ran it sends the plan back to the planning agent to fix them. This spec covers which findings that agent fixes. Today it fixes every open finding that cites the test plan, and after this change it fixes only the findings the review step named.

### User Story 1 - Plan review's refinement fixes only its BLOCKERs (Priority: P1)

The maintainer runs the spec pipeline. Plan review finds one BLOCKER in the test plan, plus a MAJOR and a MINOR finding that also cite it. The maintainer wants the BLOCKER fixed before tasks, and wants to decide the MAJOR and MINOR themselves, or leave them for the PR body.

**Why this priority**: This is item 3 of #1065 as filed, found by the walkthroughs of PR #1030. Every review after a refinement currently spends effort on changes nobody asked for.

**Independent Test**: Give the installed skills a plan review report with one test plan BLOCKER and an open MAJOR and MINOR citing `test-plan.md`, run the refinement in a fresh agent, and compare the test plan before and after.

**Acceptance Scenarios**:

1. **Given** a plan review report with one open BLOCKER, one open MAJOR, and one open MINOR, each citing `test-plan.md`, **When** plan review runs the planning agent to fix its findings, **Then** the agent changes the plan to fix the BLOCKER, and the text the MAJOR and MINOR cite is unchanged.
2. **Given** the same report with an input to the test plan changed since it was written, **When** plan review runs the planning agent, **Then** the agent updates the plan for the changed input and fixes the BLOCKER, and doesn't act on the MAJOR or MINOR.
3. **Given** a changed input and no open BLOCKER, only a MAJOR and a MINOR, **When** plan review runs the planning agent, **Then** the agent updates the plan for the changed input and acts on no finding.
4. **Given** an open BLOCKER that plan review carried from a testing review finding, **When** plan review runs the planning agent, **Then** the agent fixes it like any other named BLOCKER.

---

### User Story 2 - The no-spec route's refinement fixes only its BLOCKERs (Priority: P2)

The maintainer runs a change through the design passes instead of the spec pipeline. The testing review leaves one BLOCKER and one MAJOR open. The same rule applies: the refinement fixes the BLOCKER, and the MAJOR stays open for the PR body.

**Why this priority**: The maintainer chose to cover both routes, because one rule in the planning agent that applies to one caller and not the other is the inconsistency this change removes. The design passes skill already says "each open BLOCKER" in one place and "the findings" in two others.

**Independent Test**: Give the installed skills a testing review report with one BLOCKER and one MAJOR, run the design passes step 4 refinement in a fresh agent, and compare the test plan before and after.

**Acceptance Scenarios**:

1. **Given** a testing review report with one open BLOCKER and one open MAJOR, **When** design passes step 4 runs its first refinement, **Then** the agent fixes the BLOCKER, and the text the MAJOR cites is unchanged.
2. **Given** a person has answered a stop at step 4, **When** design passes runs the refinement with that answer, **Then** the agent applies the answer and fixes the named BLOCKERs only.
3. **Given** writing the cases at step 5 left a BLOCKER and a MAJOR open, **When** design passes step 5 runs its refinement, **Then** the agent fixes the BLOCKER only.

---

### User Story 3 - Implement's refinement names its BLOCKERs the same way (Priority: P3)

When implement finds a changed input, it sends the plan back to the planning agent with the open BLOCKERs from the testing review. It already names BLOCKERs, and now it names them by ID like the other callers.

**Why this priority**: Implement already behaves correctly by intent. The change keeps all callers in the same form, so the planning agent has one rule to follow.

**Independent Test**: Read implement's instruction and check that it passes the BLOCKERs by ID.

**Acceptance Scenarios**:

1. **Given** a changed input at implement and an open BLOCKER and MAJOR in `testing-review.md`, **When** implement runs the planning agent, **Then** it passes the BLOCKER by its ID and the agent doesn't act on the MAJOR.

---

### Edge Cases

- If fixing a named BLOCKER requires changing text that an unnamed finding also cites, the agent changes it as the fix needs. It doesn't target the other finding, and the next review decides whether that finding still holds.
- If a caller names no finding, the agent fixes none. Silence never means "fix everything".
- If a caller names an ID that isn't open in the report, the agent says so and fixes nothing for it.
- If the test plan is missing, the planning agent writes it from scratch, and no finding applies.
- Callers that don't send findings (specify, clarify, plan, and a changed input with no review) are unaffected.
- A run for an escalated post-code finding keeps its existing scope: one obligation, and nothing else.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: When a caller runs the planning agent to fix review findings, the planning agent MUST change the test plan only for the findings the caller names by ID.
- **FR-002**: The planning agent MUST read the rest of the review report for context only, and MUST NOT target an unnamed finding.
- **FR-003**: When a caller names no finding, the planning agent MUST fix no finding, and MUST still update the plan for any changed input.
- **FR-004**: A named fix MAY change text that an unnamed finding also cites, as far as the fix requires.
- **FR-005**: Plan review MUST name the open BLOCKERs that cite `test-plan.md` by their `PR` IDs when it runs the planning agent.
- **FR-006**: Design passes MUST name the open BLOCKERs in the testing review by their `TR` IDs at every point it runs the planning agent: step 4's first refinement, the refinement after a person lifts the stop, step 5's refinement, and the refinement a restarted session runs at step 4 or step 5. It MUST NOT say "with the findings" at any of them, or run the refinement naming no finding.
- **FR-011**: Plan review's revise mode MUST pass the ID of a BLOCKER that cites both `plan.md` and `test-plan.md` when it runs the planning agent for the test plan's half.
- **FR-007**: Implement MUST name the open BLOCKERs in the testing review by their `TR` IDs when a changed input sends it to the planning agent.
- **FR-008**: The test plan contract MUST say that open review findings reach the plan only as the caller names them.
- **FR-009**: The run for an escalated post-code finding MUST keep its current scope of one obligation and nothing else.
- **FR-010**: When a named ID isn't open in the report, the planning agent MUST say so in its output and MUST NOT fix any other finding in its place.

## Key Entities _(include if feature involves data)_

- **Review finding**: an entry in a review report with an ID (`PR-nnn` in plan review, `TR-nnn` in the testing review), a priority (BLOCKER, MAJOR, or MINOR), a status, and the evidence it cites.
- **Named finding**: a finding the caller passes to the planning agent by ID. Only these are fixed.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: In a refinement with one test plan BLOCKER and one MAJOR and one MINOR citing the test plan on separate obligations, the MAJOR and MINOR text is byte-identical before and after, in 1 out of 1 walkthroughs on each route.
- **SC-002**: The BLOCKER the caller named is fixed in the same walkthroughs, so the next review reports it fixed.
- **SC-003**: All nine places that run a refinement name the findings they pass by ID, and none says "with the findings". They are plan review's section 4 item 6 and its revise mode, design passes step 4 in four places (the first refinement, item 2, after a person lifts the stop, and a restarted session), design passes step 5 and its restarted session, and implement.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`, with new tests pinning FR-001 to FR-011 in the skill text, each seen failing before the text changes.
- `uv run wfctl install-skills`, then two walkthroughs in fresh agents (one per route) as SC-001 and SC-002 describe.
- `uv run wfctl doctor`, and `wfctl verify --light` after each review fix, then one full `wfctl verify` before the PR.

## Assumptions

- Pre-specify design context loaded from the spec folder's `design.md`.
- Both review reports keep their `PR` and `TR` IDs, so a caller can name each finding.
- Items 4 and 5 of #1065 are out of scope. They change who may continue past a stop, and wait for #1079 and a maintainer decision.
