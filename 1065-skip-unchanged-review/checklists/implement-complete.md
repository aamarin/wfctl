Implementation complete: 2026-12-09

## Tasks at completion

~~~~markdown
# Tasks: Skip an unchanged plan review

**Input**: Design documents in this feature's spec folder (`wfctl feature-paths` prints it)
**Prerequisites**: plan.md, spec.md, test-plan.md, research.md, data-model.md, contracts/plan-review-command.md, quickstart.md

**Tests**: Every new case in `test-plan.md` is written first and committed failing on today's command text before `wfctl/agents/commands/plan-review.md` changes (O10, `testing-policy.md`). C16 is a regression guard and passes before and after.

**Organization**: One command file and one test file carry the whole change, so the stories share files and run in order. Each test task names the obligations it carries after its story label.

Design records: none (design.md records no level-3 decision).

## Format: `[ID] [P?] [Story] [Obligations] Description`

---

## Phase 1: Setup

**Purpose**: Confirm the files are still this branch's to edit, and pin the starting text.

- [X] T001 Check `gh pr list --search "plan-review.md in:files"` and the open PRs for #1039, #912, #1059 and #1064 for any edit to `wfctl/agents/commands/plan-review.md` or `tests/test_plan_review_skill.py`, and stop and ask if one does; verify by recording the result in the progress comment of T030
- [X] T002 Run `uv run pytest -q tests/test_plan_review_skill.py` on the unchanged tree and record that it passes, including C10, C11 and the P7 grant test; verify with the same command's exit code — merge gate

---

## Phase 2: Foundational

None. The change adds no shared helper; the new tests use the section and table readers `tests/test_plan_review_skill.py` already has.

---

## Phase 3: User Story 1 - A replayed plan review with nothing changed costs nothing (Priority: P1) 🎯 MVP

**Goal**: On a `done` pass with nothing changed, `/plan-review` starts no reviewer, writes nothing, says nothing changed, and hands back, whatever its arguments say.

**Independent Test**: Replay `/plan-review` bare and with `review it again` on a copy of a `done` spec folder, and check that no subagent started and the five review files hash the same (C7).

**Verification**:

- Automated: `uv run pytest -q tests/test_plan_review_skill.py` (C2, C5, C6, C13, C14, C15)
- Manual: quickstart.md C7 after `uv run wfctl install-skills`
- Evidence: the five hashes before and after C7 match, and the run printed one line saying nothing changed

### Tests for User Story 1 (write first, commit failing)

- [X] T003 [US1] [O2, O10, O12] Add C2 to `tests/test_plan_review_skill.py`: a mode table row starting `| \`done\`` that says every checked input row matches and ends in a `none:` outcome, read from the table rows rather than one phrase (P1)
- [X] T004 [US1] [O2, O8, O10] Add C5 to `tests/test_plan_review_skill.py`: the paragraph under the mode table says the no-run starts no testing reviewer and writes no report, plan copy or scan section, and the sentences "A person runs this command on a `done` pass to have the plan reviewed again" and "Neither is a reason to write nothing" are gone
- [X] T005 [US1] [O6, O10] Add C6 to `tests/test_plan_review_skill.py`: the input check's `plan.md` exclusion names a sign-off as well as a matching review
- [X] T006 [US1] [O10, O12] Add C13 to `tests/test_plan_review_skill.py`: the command says the invocation's arguments, including a request to review again, start no review on a `done` pass with nothing changed
- [X] T007 [US1] [O10, O13] Add C14 to `tests/test_plan_review_skill.py`: section 8, Hand back, names the run where a `done` pass has nothing to review
- [X] T008 [US1] [O10, O14] Add C15 to `tests/test_plan_review_skill.py`: on the `done` rows a report with no `## Reviewed inputs` table, or no row left to check, counts as changed; the four ways a row doesn't match (different hash, file gone, `absent` file that now exists, malformed identity) stay; "only ever chooses review" is gone (P2, P5)

### Implementation for User Story 1

- [X] T009 [US1] After T016, T019 and T020 are written too, run `uv run pytest -q tests/test_plan_review_skill.py` and confirm T003 to T008, T016 and T019 fail on today's text and T020 passes, record each test's failing line for the `Implementation` section of test-plan.md, and commit the tests alone; verify with that run's output
- [X] T010 [US1] In `wfctl/agents/commands/plan-review.md` section 1, replace the `done` row with the two rows in contracts/plan-review-command.md; verify with T003
- [X] T011 [US1] Rewrite the paragraph under the mode table per the contract's five points, keeping the `pending` sentence and its pointer to section 5; verify with T004 and T006
- [X] T012 [US1] Add the no-run sentence to the opening list of modes in `wfctl/agents/commands/plan-review.md`; verify with T006
- [X] T013 [US1] Reword the input check's `plan.md` exclusion to cover a sign-off, add the nothing-to-compare rule for the `done` rows, and reword the misfire sentence by row family; verify with T005 and T008
- [X] T014 [US1] Add the no-run hand back to section 8 of `wfctl/agents/commands/plan-review.md`; verify with T007
- [X] T015 [US1] Validate US1 with `uv run pytest -q tests/test_plan_review_skill.py` — merge gate

**Checkpoint**: Story 1's text tests pass; the walkthrough waits for T025.

---

## Phase 4: User Story 2 - Recording a missing scan section never starts a review (Priority: P1)

**Goal**: The input check names the rows it runs on, and the scan row isn't one.

**Independent Test**: quickstart.md C9: with the last scan section removed and `spec.md` changed, `/plan-review` writes the scan section and starts no reviewer.

**Verification**:

- Automated: `uv run pytest -q tests/test_plan_review_skill.py` (C1)
- Manual: quickstart.md C9
- Evidence: the scan section is back, and no subagent started

### Tests for User Story 2 (write first, commit failing)

- [X] T016 [US2] [O1, O10] Add C1 to `tests/test_plan_review_skill.py`: the input check sentence names the `N BLOCKER findings open` rows and the `done` rows, says the scan row never runs the check, and no longer says "the first two rows"; commit it failing with T003 to T008 in T009

### Implementation for User Story 2

- [X] T017 [US2] Replace "So on the first two rows" in the input check of `wfctl/agents/commands/plan-review.md` with the sentence the contract gives; verify with T016
- [X] T018 [US2] Validate US2 with `uv run pytest -q tests/test_plan_review_skill.py` — merge gate

---

## Phase 5: User Story 3 - A real reason to review still reviews (Priority: P2)

**Goal**: A changed input, a refined test plan, or an owed testing review still reviews a `done` pass, and the open BLOCKER rows are untouched.

**Independent Test**: quickstart.md C8 and C17: a changed `spec.md` or test plan, or a missing `testing-review.md`, chooses review; a `Deferred` row for another reason leads to no run.

**Verification**:

- Automated: `uv run pytest -q tests/test_plan_review_skill.py` (C3, C16, and the reused C10, C11)
- Manual: quickstart.md C8 and C17
- Evidence: each run chose the mode its row gives

### Tests for User Story 3

- [X] T019 [US3] [O3, O4, O10] Add C3 to `tests/test_plan_review_skill.py`: a mode table row starting `| \`done\`` that names a non-matching input and an owed testing review and ends `| review of the same plan`; commit it failing in T009
- [X] T020 [US3] [O7] Add C16 to `tests/test_plan_review_skill.py`: the `N BLOCKER findings open` rows still end in revise when every checked input matches and in review when one doesn't; confirm it passes on today's text before T010
- [X] T021 [US3] [O7] Confirm C10 (`test_the_mode_table_sends_an_open_test_plan_blocker_to_review`) and C11 (`test_an_open_test_plan_blocker_sends_the_next_run_to_review`) pass unmodified after T010 to T017; verify with `uv run pytest -q tests/test_plan_review_skill.py`

### Implementation for User Story 3

- [X] T022 [US3] Check that the review row added in T010 lists all three reasons (changed input, changed planned part, owed testing review) and that the open BLOCKER rows are unedited in `git diff`; verify with T019 and T020
- [X] T023 [US3] Validate US3 with `uv run pytest -q tests/test_plan_review_skill.py` — merge gate

---

## Phase 6: Polish & Cross-Cutting

- [X] T024 Add the release note with `uv run towncrier create 1065.fix.md --content "…"` in `changes/1065.fix.md`; verify with `wfctl verify --light`
- [X] T025 Run `uv run wfctl install-skills` and `uv run wfctl doctor`, and record the wfctl version and the commit installed from; verify by `doctor` exiting 0
- [X] T026 [O2, O9, O12] Walk C7 from quickstart.md on a scratch copy of a `done` spec folder via `WFCTL_SPEC_DIR`; verify the five hashes match
- [X] T027 [O4, O9] Walk C8 from quickstart.md; verify both replays choose review
- [X] T028 [O1, O9] Walk C9 from quickstart.md; verify the scan section is written and no reviewer starts
- [X] T029 [O3, O9] Walk C17 from quickstart.md; verify review on a missing `testing-review.md` and no run on a `Deferred` row for another reason
- [X] T030 Fill the `Implementation` section of `test-plan.md`: each case's test, the commit where it failed and its failing line, and the uncovered decisions; post the progress comment on #1065 naming the files changed and the walkthrough results; verify with `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy` — merge gate

---

## Dependencies & Execution Order

- T001, T002 first.
- T003 to T008, T016 and T019 are written before any command edit and committed together failing in T009. T020 is written then too and passes.
- T010 to T014 (US1), T017 (US2) and T022 (US3) all edit `wfctl/agents/commands/plan-review.md`, so they run in order after T009.
- T024 to T030 follow all three stories. The walkthroughs need T025's install.

### Parallel Opportunities

None worth taking. Every task edits one of two files, and the walkthroughs share one installed tree. T026 to T029 can run on separate scratch copies once T025 is done.

## Implementation Strategy

1. T001 to T009: tests first, committed failing.
2. T010 to T022: the command edit, one section at a time, each verified by its test.
3. T024 to T030: release note, install, walkthroughs, evidence, progress comment.

US1 alone is the MVP, but US2 changes the same sentence the US1 rows depend on, so the three stories ship as one PR. `/speckit.decompose` decides that.
~~~~
