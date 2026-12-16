Implementation complete: 2026-12-14

## Tasks at completion

~~~~markdown
---
description: 'Task list for plan review convergence (#1039)'
---

# Tasks: Plan review converges on a sufficient plan

**Input**: `spec.md`, `plan.md`, `test-plan.md`, `data-model.md`, `contracts/report-and-handoff.md`, `research.md`, and `quickstart.md` in `/home/pfms/wfctl-specs/1039-plan-review-convergence/`
**Design records**: `docs/architecture/design/1039-plan-majors-resolved-in-review-run.md` and `docs/architecture/design/1039-plan-repeats-counted-from-report.md`

**Tests**: Every case `test-plan.md` marks `Fails before: yes` is committed failing before the text that makes it pass (`testing-policy`). Each test task carries the obligation IDs it shows, as `[O1, O4]`. Obligations whose disposition is `reused` (O13, O14, O37) need no new test and are run in the Polish phase. O23 is an accepted risk, and O20, O29, O30, and O31 are withdrawn.

**What changes**: prose in six shipped files and one test file, as `plan.md §Design` lists them. No wfctl code changes. wfctl still reads two lines from the report.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: can run in parallel, since it edits a different file and depends on no incomplete task
- **[Story]**: the user story from `spec.md` the task belongs to
- Every test lands in `tests/test_plan_review_skill.py` unless the task names another file, so test tasks are never `[P]` with each other.
- Every edit to `wfctl/agents/commands/plan-review.md` is sequential, since they share one file.

---

## Phase 1: Setup

**Purpose**: confirm the preconditions `plan.md §Summary` names before any edit.

- [X] T001 Confirm the three preconditions in `plan.md §Summary` hold: the maintainer accepted the design, #1174 is merged (`git log --oneline origin/main | grep '#1174'`), and the #696 split is settled with the `696-rereview-context` worktree. Record the answer for each in the handoff's `## In Flight`. Stop and ask the maintainer if any is unmet.
- [X] T002 Rebase onto `origin/main` and run `uv run wfctl install-skills` so the installed tree matches the source; verify with `uv run wfctl doctor` exiting 0.

---

## Phase 2: Foundational

**Purpose**: none. Each story edits its own section of the shipped files, and the report format (US3) is the only contract another story reads, so it is placed at the start of US3 rather than here.

---

## Phase 3: User Story 1 - Every open MAJOR gets a disposition before tasks (Priority: P1) 🎯 MVP

**Goal**: The planning agent takes every open BLOCKER and undecided MAJOR through `resolving-engineering-findings` before tasks. A review run with no open BLOCKER continues into the revise steps for the MAJORs itself, and a decision reserved for the maintainer or a material unresolved security weakness becomes a BLOCKER.

**Independent Test**: Run `/plan-review` on a plan whose report holds one open MAJOR and no BLOCKER, and check that the run ends with that MAJOR fixed, deferred with an issue, rejected with a check, or put to the user (`spec.md` US1).

### Verification

- `uv run pytest -q tests/test_plan_review_skill.py tests/test_plan_review_continuation.py`
- The walkthrough C12 in Polish covers the continuation, the fourth run's `done` pass, and the tasks command on an installed tree.

### Tests for User Story 1 (commit failing first)

- [X] T003 [US1] Write failing test C1 in `tests/test_plan_review_skill.py`: the revise steps name MAJOR beside BLOCKER and cite `resolving-engineering-findings` [O1]
- [X] T004 [US1] Write failing tests C2 and C34: the review row with no open BLOCKER and an undecided MAJOR continues into revise after the scan file, and each of the five places `plan.md §Design 4.3` lists names the continuation while "Only the `revise` row revises" and "Reached only when section 1 chose it" are gone [O2]
- [X] T005 [US1] Write failing tests C3 and C4: the hand-back with an open BLOCKER says the revise row resolves BLOCKERs and MAJORs together, and a fix makes the pass stale while a deferral or rejection leaves `plan.md` unchanged [O3, O4]
- [X] T006 [US1] Write failing tests C7 and C18: the `rejected:` line matches #1174's form, a deferral names `writing-an-issue` and writes `deferred: plan review <feature> <ID> "<title>" to #<n>` counting at any identity, a `rejected` MAJOR line counts only at its named identity, and a security MAJOR is never deferred or rejected alone [O7, O16, O18]
- [X] T007 [US1] Write failing tests C24, C25, and C26: revise and continuation take BLOCKER and MAJOR only with no MINOR disposition step, the command defines an undecided MAJOR and only undecided MAJORs reach revise, the continuation, and the table, and the stop row requires no undecided MAJOR with the edited and unchanged outcomes after revising [O24, O25, O26]
- [X] T008 [US1] Write failing tests C27 and C28: `allowed-tools` grants `wfctl issue create` and not `wfctl report-block`, every `.agents/skills/<name>` the command names resolves to `wfctl/agents/skills/<name>/SKILL.md`, and after an in-place review the continuation doesn't run and the hand-back says the next `/plan-review` resolves the undecided MAJORs [O27, O28]
- [X] T009 [US1] Write failing tests C32, C35, and C37: an undecided MAJOR citing only `test-plan.md` goes to `/test-planning` with its ID and the run edits `plan.md` for none of it, the `none` row requires no undecided MAJOR while a new `done` row selects revise and the input check paragraph names three `done` rows, and the stop row matches rejected or unanswered maintainer BLOCKERs and names the items [O36, O38, O40]
- [X] T010 [US1] Write failing tests C30 and C31: section 3 adds an "Open for the maintainer" item for a finding put to the maintainer or an `escalate` choice, names only the ID for a security finding, forbids answering, mooting, or `wfctl step sign-off` in both modes, and records an answer with who and where; the rubric's BLOCKER tests name a material unresolved security weakness and an unanswered reserved item, treat an answer without who and where as none, keep a nonmaterial security finding's priority, and name no pipeline section or skill, which the command's section 4 names instead [O34, O35]
- [X] T011 [US1] Write failing test C36: `wfctl/agents/commands/speckit.tasks.md` reads `plan-review.md` and the handoff's `## In Flight` lines before generating tasks, and runs `/plan-review` first when an open MAJOR has no counting `deferred` or `rejected` line [O39]
- [X] T012 [US1] Run `uv run pytest -q tests/test_plan_review_skill.py` and confirm each test from T003 - T011 fails on the text it names; commit them as one failing-test commit and record each failure line for the test plan's `Implementation` section.

### Implementation for User Story 1

- [X] T013 [US1] In `wfctl/agents/commands/plan-review.md` section 1, edit the mode table as `plan.md §Design 4.1` says: widen the revise row's third clause to "or an undecided MAJOR is open", give the stop row its two clauses, add "and no undecided MAJOR is open" to the `none` row, add the new `done` row that selects revise, change the input check paragraph's "the two `done` rows" to three, add the `deferred` entry to the handoff paragraph, and define an undecided MAJOR; verify with C24 - C26, C35, and C37
- [X] T014 [US1] In section 3, extend the revise steps as `plan.md §Design 4.3` says: step 1 takes undecided MAJORs, step 2 applies the shared method with the `deferred` and `rejected` forms, a security MAJOR is fixed or put to the user, step 3's write list grows to the handoff and filed issues, and an undecided MAJOR citing only `test-plan.md` goes to `/test-planning`; verify with C1, C4, C7, C18, and C32
- [X] T015 [US1] In section 3, add the maintainer-decision step from `plan.md §Design 4.6`, and in section 4 add the three names from `§Design 4.10` ("Open for the maintainer", `## Complexity Tracking`, and the materiality test in `resolving-engineering-findings` step 2); verify with C30 and the command half of C31
- [X] T016 [US1] In section 8, add the continuation from `plan.md §Design 4.7`, and in section 6 add the in-place sentence from `§Design 4.9`; verify with C2, C3, and C28
- [X] T017 [US1] Name the continuation as the second way in at the five places `plan.md §Design 4.3` lists (the frontmatter `description`, the opening list item 2, "Only the `revise` row revises", "Reached only when section 1 chose it", and section 8's "in the revise mode, once `plan.md` is edited"), and add `Bash(wfctl issue create*)` to `allowed-tools`; verify with C34 and C27
- [X] T018 [P] [US1] In `wfctl/agents/skills/plan-review/references/review-rubric.md`, add the two BLOCKER bullets from `plan.md §Design 3.5`, naming no section, skill, or template heading of this pipeline; verify with the rubric half of C31
- [X] T019 [P] [US1] In `wfctl/agents/commands/speckit.tasks.md`, add the step from `plan.md §Design 7` before task generation; verify with C36
- [X] T020 [US1] Validate User Story 1 with `uv run pytest -q tests/test_plan_review_skill.py tests/test_plan_review_continuation.py` and `uv run ruff check wfctl/ tests/`; every test from T003 - T011 passes, and C16 passes unchanged — merge gate

**Checkpoint**: a review run resolves MAJORs itself, the mode table routes every `done` and `in_progress` case to one row, and maintainer decisions hold as BLOCKERs.

---

## Phase 4: User Story 2 - The user approves MAJOR dispositions when auto-approve is off (Priority: P1)

**Goal**: With auto-approve off, the agent shows one table of undecided MAJORs and their proposed dispositions and acts on no row until the user answers. With auto-approve on, it acts and names where each disposition stays traceable.

**Independent Test**: With auto-approve off, run the review on a plan with one open MAJOR, and check that the agent shows the table and edits nothing before the user answers (`spec.md` US2).

### Verification

- `uv run pytest -q tests/test_plan_review_skill.py`
- C12's two runs, one in each mode, in Polish.

### Tests for User Story 2 (commit failing first)

- [X] T021 [US2] Write failing tests C5, C6, and C21 in `tests/test_plan_review_skill.py`: the command reads `auto_approve` from `wfctl status --json` and treats absent or failed as off with the command granted; with auto-approve off it shows the finding, proposed disposition, and reason table, acts on no row before the answer, and says what accept, a different disposition, and "stands" do; with auto-approve on it sets each disposition except a maintainer decision, names `plan-review.md`, the filed issue, and `## Reassessment` as where each stays traceable, and doesn't say the PR body lists them [O5, O6, O22, O32]
- [X] T022 [US2] Run the T021 tests, confirm each fails, and commit them as a failing-test commit.

### Implementation for User Story 2

- [X] T023 [US2] In `wfctl/agents/commands/plan-review.md`, add the `auto_approve` read to section 1 (`plan.md §Design 4.2`) and the approval split to section 3 (`§Design 4.5`), keeping BLOCKERs out of the table; verify with C5, C6, and C21
- [X] T024 [US2] Validate User Story 2 with `uv run pytest -q tests/test_plan_review_skill.py`; T021's tests pass and US1's still pass — merge gate

**Checkpoint**: an attended run waits on the user, and an unattended run leaves every disposition in an artifact that outlasts the session.

---

## Phase 5: User Story 3 - A repeated defect family triggers a reassessment by its third instance (Priority: P2)

**Goal**: The reviewer links a repeated defect with `Repeats`, `report-format.md` is the one definition of the family and its count, and the agent writes `## Reassessment` into `plan.md` before the third fix.

**Independent Test**: Give the reviewer an earlier report with two fixed findings of one family and a plan with a third instance, and check that the new finding carries `Repeats` and the agent writes `## Reassessment` before it edits the plan (`spec.md` US3).

### Verification

- `uv run pytest -q tests/test_plan_review_skill.py`
- C12's two families in Polish.

### Tests for User Story 3 (commit failing first)

- [X] T025 [US3] Write failing test C8 in `tests/test_plan_review_skill.py`: `report-format.md` lists `- Repeats: PR-NNN` as an optional field after `Corroborated by`, carries the family and count text `plan.md §Design 1.1` gives, and its example's `PR-002` carries one [O8]
- [X] T026 [US3] Write failing test C9: `SKILL.md` step 6 names `Repeats`, points to `report-format.md` for what it names, and files the MAJOR `Assumption Challenge` for a family of three fixed findings whose `### <first ID in the family>` subsection is missing or lacks the five answers and a choice; the family's definition, such as "either direction", appears in `report-format.md` and in no other shipped file [O9]
- [X] T027 [US3] Write failing tests C10 and C19: the command counts the family as `report-format.md` defines it without restating it, writes `## Reassessment` at two as a `### <first ID in the family>` subsection, points item 3 at the report's earlier findings and `## Reviewed inputs` identities, cites the reassessment reference by a path that exists in `wfctl/agents/skills/`, names `design-levels` for a boundary redesign, and reports a dangling link; with auto-approve off the reassessment's choice goes in the table and waits [O10, O19, O21]
- [X] T028 [US3] Run the T025 - T027 tests, confirm each fails, and commit them as a failing-test commit.

### Implementation for User Story 3

- [X] T029 [P] [US3] In `wfctl/agents/skills/plan-review/references/report-format.md`, add the `Repeats` field and its family definition (`plan.md §Design 1.1`) and one `Repeats` line on the example's `PR-002`, leaving the `## Summary` lines and the plan identity row unchanged; verify with C8, C14, and C15
- [X] T030 [P] [US3] In `wfctl/agents/skills/plan-review/SKILL.md` step 6, add finding field 10 and the `Assumption Challenge` sentence (`plan.md §Design 2.2` and `2.3`), leaving step 3 to #696; verify with C9
- [X] T031 [US3] In `wfctl/agents/commands/plan-review.md` section 3, add the repeat-rule step from `plan.md §Design 4.4` and put the reassessment's choice in the attended table; verify with C10 and C19
- [X] T032 [US3] Check that `spec.md`, `design.md`, `data-model.md`, the contract, and `test-plan.md` point to `report-format.md` rather than restating the family definition (`grep -rn 'either direction' wfctl/` prints only `report-format.md`); verify with C9's single-definition assertion
- [X] T033 [US3] Validate User Story 3 with `uv run pytest -q tests/test_plan_review_skill.py tests/test_plan_review_reader.py`; T025 - T027 pass, and C14 and C15 pass unchanged — merge gate

**Checkpoint**: a third instance of one defect family produces a reassessment before the fix.

---

## Phase 6: User Story 4 - Every plan justifies what it adds beyond the simplest approach (Priority: P2)

**Goal**: Lens 8 runs on every review and files an unjustified addition as a MAJOR `Scope Expansion`.

**Independent Test**: Review a plan that adds an extension point with no caller and no written future need, and check that the report holds a MAJOR `Scope Expansion` finding naming it (`spec.md` US4).

### Verification

- `uv run pytest -q tests/test_plan_review_skill.py`
- C12's seeded extension point in Polish.

### Tests for User Story 4 (commit failing first)

- [X] T034 [US4] Write failing test C11 in `tests/test_plan_review_skill.py`: `SKILL.md` step 5's required lenses include lens 8, the rubric's lens 8 runs on every review, reads the plan's own table of justified complexity first without naming `Complexity Tracking`, gives the three justifications, and names MAJOR `Scope Expansion` rather than `Enhancement Suggestion`, and the command's section 4 names `## Complexity Tracking` [O11]; run it, confirm it fails, and commit it

### Implementation for User Story 4

- [X] T035 [P] [US4] In `wfctl/agents/skills/plan-review/SKILL.md` step 5, add lens 8 as required item 4, **Scope and simplicity** (`plan.md §Design 2.1`); verify with C11
- [X] T036 [P] [US4] In `wfctl/agents/skills/plan-review/references/review-rubric.md`, edit lens 8 and the MAJOR priority test as `plan.md §Design 3.1` - `3.4` say; verify with C11
- [X] T037 [US4] Validate User Story 4 with `uv run pytest -q tests/test_plan_review_skill.py`; C11 passes — merge gate

**Checkpoint**: every review applies lens 8.

---

## Phase 7: User Story 5 - At the cap, the user sees every open BLOCKER and MAJOR with its disposition (Priority: P3)

**Goal**: Every review or revise hand-back that leaves an open BLOCKER or MAJOR lists each with its disposition, so the third review's hand-back is the table at the cap.

**Independent Test**: Reach the cap with one open BLOCKER and one deferred MAJOR, and check that the agent shows both rows and doesn't advance the pipeline (`spec.md` US5).

### Verification

- `uv run pytest -q tests/test_plan_review_skill.py tests/test_plan_review_cap.py`

### Tests for User Story 5 (commit failing first)

- [X] T038 [US5] Write failing test C13 in `tests/test_plan_review_skill.py`: section 8 lists every open BLOCKER and MAJOR with its disposition at each review or revise hand-back, and the command doesn't name `wfctl report-block` [O12]; run it, confirm it fails, and commit it

### Implementation for User Story 5

- [X] T039 [US5] In `wfctl/agents/commands/plan-review.md` section 8, add the disposition table at every hand-back (`plan.md §Design 4.8`); verify with C13
- [X] T040 [US5] Validate User Story 5 with `uv run pytest -q tests/test_plan_review_skill.py tests/test_plan_review_cap.py tests/test_plan_review_signoff.py`; C13 passes, and C22 and C23 pass unchanged — merge gate

**Checkpoint**: the cap shows the user every open finding with its disposition.

---

## Phase 8: Polish and cross-cutting

**Purpose**: source notes, the measurement fixture, the walkthrough, the release note, and the full definition of done.

- [X] T041 Write failing test C17 in `tests/test_plan_review_skill.py`: `open-source-notes.md` has a `## Convergence (#1039)` section naming rows 16, 17, 19, 21, 22, 23, 25, and 27, each with adopt, adapt, or reject [O15]; run it, confirm it fails, and commit it
- [X] T042 [P] In `wfctl/agents/skills/plan-review/references/open-source-notes.md`, add the `## Convergence (#1039)` section from `plan.md §Design 5`; verify with C17
- [X] T043 [P] Extend `tests/test_measure_collect.py::test_a_plan_review_section_stays_after_its_scan_is_gone` with a second `## Review` section so the count reads 2 for the branch (C29, `Fails before: no`) [O33]; verify with `uv run pytest -q tests/test_measure_collect.py`
- [X] T044 Run the reused cases unchanged: `uv run pytest -q tests/test_plan_review_skill.py::test_the_report_example_carries_both_lines_wfctl_reads tests/test_plan_review_reader.py tests/test_plan_review_continuation.py tests/test_plan_review_cap.py tests/test_plan_review_signoff.py tests/test_plan_review_skill.py::test_the_refinement_gets_the_ids_of_the_test_plan_blockers` (C14, C15, C16, C22, C23, C33) [O13, O14, O37]
- [X] T045 Run the walkthrough C12 after `uv run wfctl install-skills`, with the fixture `test-plan.md` describes: one run with auto-approve off, one on, a third with an unanswered "Open for the maintainer" item checked across a session restart and a context compaction, and a fourth with an undecided MAJOR on a `done` pass, then a compaction, then `/speckit.tasks`. Record the section 1 row each run chose and what each showed [O2, O6, O10, O11, O17, O19, O22, O32, O34, O37, O38, O39]
- [X] T046 Create the release note with `uv run towncrier create 1039.change.md --content "…"`, saying a plan review run now gives open MAJOR findings a disposition before tasks; verify with the `release-note` check in `uv run wfctl verify --light`
- [X] T047 Write the `## Implementation` section of `test-plan.md`: link each case to its test, name the commit where each new test failed and the line it failed with, give C12's row, and list every uncovered decision in the changed text (`implementation-evidence-below-planned-part`)
- [X] T048 Run `uv run wfctl doctor` and `uv run wfctl check config`, and confirm both exit 0
- [ ] T049 Validate the whole change with `uv run wfctl verify` (pytest, ruff, mypy, and the two checks) — merge gate

---

## Dependencies and execution order

### Phase dependencies

- **Setup (Phase 1)** blocks everything. T001 can stop the branch until the maintainer answers.
- **US1 (Phase 3)** comes first. US2's table and US5's hand-back extend the revise steps US1 writes.
- **US2 (Phase 4)** depends on US1's section 3 edits.
- **US3 (Phase 5)** depends on US1 for the command's section 3, and on US2 for the attended table C19 extends. T029 and T030 depend on nothing and can start once Setup is done.
- **US4 (Phase 6)** is independent of the other stories. It edits the skill's step 5 and the rubric's lens 8.
- **US5 (Phase 7)** depends on US1's section 8 continuation.
- **Polish (Phase 8)** follows every story. T042 and T043 can start anytime after Setup.

### Within each story

1. Failing tests first, committed as their own commit.
2. Then the text, one section of the command at a time.
3. Then the story's merge gate.

### Parallel opportunities

- T018 (rubric), T019 (tasks command), T029 (report format), T030 (skill step 6), T035 (skill step 5), T036 (rubric lens 8), T042 (source notes), and T043 (measure fixture) edit different files. T018 and T036 both edit `review-rubric.md`, and T030 and T035 both edit `SKILL.md`, so each pair runs in sequence.
- Every test task edits `tests/test_plan_review_skill.py`, and every command task edits `wfctl/agents/commands/plan-review.md`, so neither group runs in parallel within itself.

### Parallel example: after Setup

```text
T029 report-format.md Repeats field
T019 speckit.tasks.md pre-generation step
T042 open-source-notes.md Convergence section
T043 measure fixture with a second review section
```

## Implementation strategy

### MVP

US1 alone closes gap 1 of the spec: no MAJOR reaches tasks undecided, and maintainer decisions hold. Stop after T020 and check it with C12's fourth run before going on.

### Incremental delivery

1. US1, then US2, completes the P1 behavior: dispositions in both approval modes.
2. US3 and US4 add the repeat rule and lens 8, and either can follow the other.
3. US5 adds the table at every hand-back.
4. Polish runs the walkthrough on an installed tree and the full verification.

`/speckit.decompose` decides PR boundaries. This list doesn't.

## Notes

- The pipeline asks for a testing review before implementation, since the test plan's planned part changed after the last testing review read it. That review isn't a task here.
- MINOR findings stay recorded with no disposition step (FR-015, O24). Their disposition is #1184.
- `wfctl step sign-off` stays open to the agent, and §Design 4.6 forbids using it on a maintainer decision. Enforcing that is #100.
~~~~
