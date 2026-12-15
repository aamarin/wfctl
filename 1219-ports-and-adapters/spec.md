# Feature Specification: Boundary guidance in architecture-design

**Feature Branch**: `1219-ports-and-adapters`  
**Created**: 2026-12-15  
**Status**: Draft  
**Input**: Issue #1219 and `design.md`

## Clarifications

### Session 2026-12-15

- Q: Should the guidance say what to do when a change has more than one requirement for a boundary? → A: Yes. One sentence tells the agent to combine what the requirements call for into one approach and compare three at most. The agent decided this, not the maintainer, because the edge case below already says it and `design.md` keeps the limit of three. The plan review found that one combined approach would skip FR-007's comparison of configuration with an extension contract, so FR-015 now says that each alternative to the direct design covers every requirement.

## User Scenarios & Testing _(mandatory)_

The user is an agent running `architecture-design`, and the maintainer who reads its recommendation.

### User Story 1 - Keep the direct design (Priority: P1)

An agent designs a change that has no requirement for a boundary. It recommends the direct design and says which requirement it looked for and didn't find.

**Why this priority**: The main risk of naming patterns is that agents start adding them. The direct design has to keep winning when it's enough.

**Independent Test**: Give a fresh agent a small change with no such requirement, and read its recommendation.

**Acceptance Scenarios**:

1. **Given** a change whose drivers and invariants state no requirement for a boundary, **When** the agent runs the skill, **Then** it recommends the direct design with a reason and adds no port, layer, or extension contract.
2. **Given** the same change, **When** the agent reaches step 5, **Then** it asks for no adapter test.

---

### User Story 2 - Find the invariant that isn't ranked first (Priority: P1)

An agent designs a change whose top-ranked driver needs no boundary, but a lower-ranked business invariant does. It recommends the boundary and cites the invariant.

**Why this priority**: Looking only at the top driver misses the rule whose failure costs the most.

**Independent Test**: Give a fresh agent a case where only the lower-ranked invariant needs a boundary, without pointing it out.

**Acceptance Scenarios**:

1. **Given** a lower-ranked invariant that depends on an external service tests can't make fail, **When** the agent runs the skill, **Then** it recommends a contract the application owns and cites that invariant as the reason.
2. **Given** that recommendation, **When** the agent reaches step 5, **Then** it names a check of the contract and a separate check of the adapter against the real service.

---

### User Story 3 - Stop at functional separation (Priority: P1)

An agent designs a change where a business rule needs testing apart from its I/O, and the real dependency already runs in tests. It separates the rule and adds no port.

**Why this priority**: Functional separation is the cheaper answer, and agents often add an interface instead.

**Independent Test**: Give a fresh agent a rule mixed with database reads, where the database runs in tests.

**Acceptance Scenarios**:

1. **Given** that case, **When** the agent runs the skill, **Then** it recommends a rule that takes plain facts, with the I/O in the caller, and no port.
2. **Given** that recommendation, **When** the agent reaches step 5, **Then** it names a check of the rule on its own and a check of its integration with the application, and no adapter test.

### Edge Cases

- Two requirements hold at once. Each alternative to the direct design covers both, so the comparison stays at three or fewer.
- Easier testing is the only reason given. The agent compares functional separation, not a port.
- Separating a rule would move a transaction or an authorization check. The agent leaves the check where it is.
- A fact is missing or stale. The separated rule receives that state as a fact instead of assuming a value.
- An accepted record already settles the boundary. The skill's existing skip rule applies.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: Step 3 MUST tell the agent to consider every material driver and every business invariant the change touches, not only the top-ranked driver.
- **FR-002**: Step 3 MUST name the requirement that leads to each approach: functional separation, Ports and Adapters, and an extension contract.
- **FR-003**: Step 3 MUST keep the direct design when it already meets the requirement, or when no driver or invariant states one.
- **FR-004**: Step 3 MUST say that wanting easier tests justifies functional separation, not a port.
- **FR-005**: Step 3 MUST say not to move a transaction or an authorization check to make a rule easier to test.
- **FR-006**: For Ports and Adapters, step 3 MUST say that the application owns the contract, that an adapter translates for each technology, and that source dependencies point toward the rule. It MUST NOT require Clean Architecture's layers.
- **FR-007**: For an extension contract, step 3 MUST compare configuration and built-in dispatch first. It MUST ask who versions the contract, what happens when an extension fails, and which decisions an extension can't make.
- **FR-008**: Step 5 MUST name these checks by approach:
  1. Functional separation: the rule on its own, and its integration with the surrounding application.
  2. Ports and Adapters: the contract the application owns, and the adapter against the real dependency.
  3. Microkernel: extension compatibility, failure behavior, and the decisions the core keeps.
- **FR-009**: Step 5 MUST ask only for the chosen approach's checks, and MUST NOT ask for an adapter test where no adapter exists.
- **FR-010**: Step 5 MUST say that one check doesn't stand in for another, and that a check nobody has run stays an assumption.
- **FR-011**: The text MUST point to `clean-code` for arranging code and to `test-planning` for cases, levels, and techniques, without repeating their rules.
- **FR-012**: The change MUST NOT add a skill file, pipeline step, gate, or required output.
- **FR-013**: Each addition in the #1096 draft MUST have a mark of retain, revise, delegate, or reject, with a reason.
- **FR-014**: The shipped text MUST NOT name a wfctl issue or assume a language, since other repositories install the skill.
- **FR-015**: When more than one requirement applies, step 3 MUST tell the agent that each alternative to the direct design covers all of them, so the comparison stays at three or fewer, including the direct design.
- **FR-016**: Step 3 MUST say that functional separation inside one component moves no boundary, so it needs no level-2 record on its own.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: In all three walkthroughs, a fresh agent reaches the expected recommendation without being told which boundary to consider.
- **SC-002**: In all three walkthroughs, the checks the agent names match the boundary it chose, with no adapter test where there's no adapter.
- **SC-003**: All 18 additions listed in `design.md` have a mark and a reason.
- **SC-004**: The change edits one skill file and adds none.

## Assumptions

- Pre-specify design context loaded from `design.md` in this folder.
- One run per case shows that the text can be followed. It doesn't measure how often agents follow it.
- The microkernel text is tested but not exercised by an agent.
- #1079 recommends the lightest verification method that can express the property. Choosing one isn't part of this change, so the text names none.

## Validation Strategy _(mandatory)_

- Tests in `tests/test_architecture_design_skill.py` check steps 3 and 5, and are committed failing before the text.
- `uv run wfctl install-skills`, then the three walkthroughs on the installed skill. The same cases run on the current skill first, for comparison.
- A review of `git diff main...HEAD` confirms that nothing in FR-012 was added.
- `uv run wfctl verify` in full, then `uv run wfctl doctor`.
