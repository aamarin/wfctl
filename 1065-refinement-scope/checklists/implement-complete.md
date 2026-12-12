Implementation complete: 2026-12-09

## Tasks at completion

~~~~markdown
# Tasks: A test plan refinement fixes only what its caller asked for

**Input**: `plan.md`, `spec.md`, `test-plan.md`, `data-model.md`, `contracts/refinement-call.md`, `quickstart.md` in the spec folder, and the design record `docs/architecture/design/refinement-fixes-named-findings.md`.

**Design records**: one, found and proposed. No task below reverses it: every caller names its findings by ID, and `/test-planning` fixes only those.

**Tests**: the testing policy asks for a failing test committed before the text that makes it pass, so each story's test tasks come first and end in a commit of failing tests.

**Plan review leftovers**: PR-009 (the "When to run it" item 2 wording) is T009, and PR-010 (a third existing test on the old wording) is T006. PR-011 (spec and plan text still counting four callers) stays open in the spec folder, and the PR body names it.

## Format: `[ID] [P?] [Story] Description`

## Phase 1: Setup

- [x] T001 Check `gh pr list` for open PRs on `wfctl/agents/commands/plan-review.md`, `wfctl/agents/commands/speckit.implement.md`, `wfctl/agents/skills/test-planning/`, and `wfctl/agents/skills/design-passes/SKILL.md`, and post on #1065 with `wfctl issue comment` which files this branch changes. Verify: the comment is logged as `issue-comment`.

## Phase 2: Foundational

None. Every story edits text that already exists.

## Phase 3: User Story 1, plan review's refinement fixes only its BLOCKERs (P1)

**Goal**: `/test-planning` fixes only the findings named by ID, and plan review names its BLOCKERs by `PR` ID in section 4 item 6 and the revise mode.

**Independent test**: walkthroughs C9 and C16 in `quickstart.md`.

**Verification**: `uv run pytest -q tests/test_test_planning_skill.py tests/test_plan_review_skill.py tests/test_testing_review_skill.py`, then the walkthroughs on installed skills.

### Tests (written first, seen failing, committed)

- [x] T002 [P] [US1] [O1, O2, O3, O11, O12] Add tests to `tests/test_test_planning_skill.py` for cases C1, C2, C3, C12, C13: step 2 fixes only findings named by ID, finds the report from the `PR`/`TR` prefix, fixes none when none is named, may change shared text, reports a named ID that isn't open; the old "read each open finding in `FEATURE_DIR/plan-review.md`" and "...`testing-review.md`" sentences are gone; the escalated post-code sentence still says "change nothing else". Verify: C1, C2, C3, C13 fail on `main`'s text; C12 passes.
- [x] T003 [P] [US1] [O8] Add C8 to `tests/test_test_planning_skill.py`: the plan contract says findings reach the plan only as the caller names them, and "reach the plan when `/plan-review` or step 4 or step 5" is gone. Verify: fails on `main`'s text.
- [x] T004 [P] [US1] [O4, O13] Add C4 and C15 to `tests/test_plan_review_skill.py`: section 4 item 6 passes the BLOCKERs' IDs and "pass `/test-planning` the open BLOCKERs that cite" is gone; section 3 item 3 passes the finding's ID and "run `/test-planning` with the finding for" is gone. Verify: both fail on `main`'s text.
- [x] T005 [US1] [O4, O5] Change C11, `tests/test_testing_review_skill.py::test_a_refinement_for_a_changed_input_carries_the_open_blockers`, to assert the new line 174 and plan review wording. Verify: fails on `main`'s text.
- [x] T006 [US1] [O1, O8] Change `tests/test_testing_review_skill.py::test_the_planner_knows_step_5_hands_it_findings` (PR-010), whose `read-findings` and `contract` cases assert the step 2 and contract sentences this change replaces, to assert the new wording. Verify: fails on `main`'s text.

### Implementation

- [x] T007 [US1] Commit T002 to T006 failing, as `test(...)` with `#1065`. Record each failure line for the plan's `Implementation` section.
- [x] T008 [US1] Rewrite step 2 of `wfctl/agents/skills/test-planning/SKILL.md` as `plan.md` §Edits 1 says. Verify: T002 passes.
- [x] T009 [US1] In `wfctl/agents/skills/test-planning/SKILL.md` "When to run it" item 2, replace "with the testing review's findings" with wording that names the BLOCKERs by ID (PR-009), and extend C1's test to assert the old phrase is gone. Verify: C1 passes.
- [x] T010 [P] [US1] Replace the sentence in `wfctl/agents/skills/test-planning/references/plan-contract.md` as `plan.md` §Edits 5 says. Verify: T003 and T006 pass.
- [x] T011 [P] [US1] Edit `wfctl/agents/commands/plan-review.md` section 4 item 6 and section 3 item 3 as `plan.md` §Edits 2 says. Verify: T004 and T005 pass.

## Phase 4: User Story 2, the no-spec route fixes only its BLOCKERs (P2)

**Goal**: design passes names the open BLOCKERs by `TR` ID at all six places it runs `/test-planning`.

**Independent test**: walkthrough C10 in `quickstart.md`.

**Verification**: `uv run pytest -q tests/test_testing_review_skill.py`, then the walkthrough.

### Tests

- [x] T012 [US2] [O5, O6] Add C5 and C6 to `tests/test_testing_review_skill.py`: step 4 item 2 and its restarted session, and step 5 and its restarted session, name BLOCKERs by `TR` ID, and "with the findings" is gone from both steps. Verify: both fail on `main`'s text; commit them failing.

### Implementation

- [x] T013 [US2] Edit the six places in `wfctl/agents/skills/design-passes/SKILL.md` as `plan.md` §Edits 3 says. Verify: T005 and T012 pass.

## Phase 5: User Story 3, implement names its BLOCKERs by ID (P3)

**Goal**: implement passes the open BLOCKERs' `TR` IDs.

**Verification**: `uv run pytest -q tests/test_testing_review_skill.py`.

### Tests

- [x] T014 [US3] [O5, O7] Add C7 to `tests/test_testing_review_skill.py` and change C14, `test_every_refinement_gets_the_open_blockers`, to the new line 227 and implement wording. Verify: both fail on `main`'s text; commit them failing.

### Implementation

- [x] T015 [US3] Edit `wfctl/agents/commands/speckit.implement.md` line 40 as `plan.md` §Edits 4 says. Verify: T014 passes.

## Phase 6: Polish and verification

- [x] T016 Add the release note with `uv run towncrier create 1065.fix.md --content "…"`, after checking `changes/` has no `1065` note. Verify: `wfctl verify --light` passes the release note check.
- [x] T017 [O9, O10, O14] Run `uv run wfctl install-skills`, then walkthroughs C9, C16, and C10 in fresh agents as `quickstart.md` says. Verify: each named fix lands and every unnamed finding's lines hash the same before and after; record each in `test-plan.md` `Implementation`.
- [x] T018 Run `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, `uv run wfctl doctor`, and `wfctl verify --light`. Verify: all green; fill in the `Implementation` section's `Coverage` line and `Gaps` table.

## Dependencies

- T001 first. US1's tests (T002 to T006) before T007, and T007 before T008 to T011.
- US2 and US3 each commit their failing tests before their text edit. T005 is shared by US1 and US2, since C11 pins both plan review and line 174.
- T016 to T018 after all stories.

## Parallel opportunities

- T002, T003, T004 touch different tests and can be written together.
- T010 and T011 edit different files.

## Implementation strategy

US1 is the MVP: it fixes the case #1065 item 3 reports. US2 and US3 follow in the same PR, since the maintainer chose to cover every caller in one change.
~~~~
