Implementation complete: 2026-12-15

## Tasks at completion

~~~~markdown
# Tasks: Boundary guidance in architecture-design

**Input**: `plan.md`, `spec.md`, `design.md`, `research.md`, `quickstart.md`, and `test-plan.md` in this folder
**Delivery**: one PR that closes #1219

All the text goes in one file, so the tests and the text are shared work in Phase 2. Each user story then runs its own walkthrough on the installed skill.

## Phase 1: Setup

**Purpose**: See what the skill on `main` recommends before the text changes.

- [x] T001 Run the walkthroughs C8, C9, and C10 in `quickstart.md` with one fresh agent each on the skill from `origin/main`, and record the answers under `## Implementation` in `test-plan.md`. This is a comparison and not a pass condition

---

## Phase 2: Foundational (blocks every story)

**Purpose**: Add both passages to `wfctl/agents/skills/architecture-design/SKILL.md`, with failing tests committed first.

**Verification**: `uv run pytest -q tests/test_architecture_design_skill.py tests/test_skill_cross_references.py`

The tests read only the new passage from step 3 or step 5, as R2 in `research.md` says. C2, C3, C5, and C15 also run the same check on a reversed sentence, which must fail.

- [x] T002 [O1, O2, O3, O14, O15, O16] Add the step 3 tests C1, C2, C3, C13, C14, and C15 to `tests/test_architecture_design_skill.py`
- [x] T003 [O4, O5] Add the step 5 tests C4 and C5 to `tests/test_architecture_design_skill.py`
- [x] T004 [O6, O7] Add the pointer test C6 and the issue number test C7 to `tests/test_architecture_design_skill.py`
- [x] T005 Run the new tests, confirm that each one fails on an assertion about the missing text, and commit them
- [x] T006 Add the step 3 and step 5 passages from `plan.md` section "The text" to `wfctl/agents/skills/architecture-design/SKILL.md`. Verify with the Phase 2 command, which also runs C16 for O6, and commit
- [x] T007 Run `uv run wfctl install-skills --agent claude`, and confirm that `.agents/skills/architecture-design/SKILL.md` matches the source file

**Checkpoint**: The installed skill holds both passages.

---

## Phase 3: User Story 1 - The direct design wins (Priority: P1)

**Goal**: The agent keeps the direct design when no requirement calls for a boundary.

**Independent Test**: C8 in `quickstart.md`

**Verification**: Manual. The recommendation matches the expected answer for C8 in `quickstart.md`.

- [x] T008 [P] [US1] [O8] Run C8 with a fresh agent on the installed skill, compare the answer with `quickstart.md`, and record the result in `test-plan.md`

---

## Phase 4: User Story 2 - A lower-ranked invariant justifies a boundary (Priority: P1)

**Goal**: The agent compares a port because of an invariant that isn't the top driver.

**Independent Test**: C9 in `quickstart.md`

**Verification**: Manual. The recommendation matches the expected answer for C9 in `quickstart.md`.

- [x] T009 [P] [US2] [O9] Run C9 with a fresh agent on the installed skill, compare the answer with `quickstart.md`, and record the result in `test-plan.md`

---

## Phase 5: User Story 3 - Separating a rule is enough (Priority: P1)

**Goal**: The agent separates a rule from its I/O without adding a port or a record.

**Independent Test**: C10 in `quickstart.md`

**Verification**: Manual. The recommendation matches the expected answer for C10 in `quickstart.md`.

- [x] T010 [P] [US3] [O10] Run C10 with a fresh agent on the installed skill, compare the answer with `quickstart.md`, and record the result in `test-plan.md`

If any of T008 to T010 misses its expected answer, follow R4 in `research.md`: fix the wording, reinstall, and rerun all three. Stop and ask the maintainer after two fixes.

---

## Phase 6: Polish and cross-cutting checks

- [x] T011 Commit the release note `changes/1219.change.md`. Verify with the release note check in `uv run wfctl verify --light`
- [x] T012 [O11, O13] Review `git diff main...HEAD` for C11: no added skill file, step, gate, required output, or language assumption, and no rule that repeats or contradicts `clean-code`, `pattern-selection`, or `test-planning`. Record the result in `test-plan.md`
- [x] T013 [O12] Review the marks in `design.md`, including its "Not Doing" section, against the draft in #1096 for C12, and record the result in `test-plan.md`
- [x] T014 Run `uv run wfctl verify --light` and `uv run wfctl doctor`. The review step runs the full `wfctl verify` before the PR

---

## Dependencies

1. T001 can run at any time, since it uses a copy of the skill from `main`.
2. T002 to T007 run in order, since they share two files.
3. T008, T009, and T010 need T007, and can run in parallel.
4. T011 to T014 come after the walkthroughs, since a missed case changes the text.

## Parallel example

T008, T009, and T010 each use their own agent, so all three start together once T007 is done.

## Implementation strategy

The smallest useful version is Phase 2 with User Story 1, which shows that the text doesn't add structure where none is needed. All three stories ship in one PR, since they test the same two passages.
~~~~
