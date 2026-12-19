# Tasks: Session briefing says what matters

**Input**: Design documents from the `434-briefing-length` spec folder
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/, quickstart.md, test-plan.md

The tests come first and are committed failing, since `testing-policy.md` asks
for a failing test before the text that makes it pass. Each test task carries
the test plan's obligation IDs after its story label.

## Phase 1: Setup

- [x] T001 Confirm the tree is installed from this worktree with `uv run wfctl install-skills --prune --yes --agent claude`; verify with `uv run wfctl doctor --session`

## Phase 2: Foundational

The record's amendment, item 2 and its `Log` line, was committed in brainstorm
(0065529), so no task writes it.

## Phase 3: User Story 1 - A handoff with open work gets a short briefing (Priority: P1)

**Goal**: step 7 asks for a summary of In Flight, not a copy.

**Independent Test**: `uv run pytest -q tests/test_start_session_briefing.py tests/test_handoff_records_work_in_flight.py tests/test_session_report.py`

### Tests (commit failing first)

- [x] T002 [P] [US1] [O1, O14] Replace `test_step_seven_quotes_in_flight_word_for_word` with `test_step_seven_summarizes_in_flight_instead_of_copying_it` in tests/test_start_session_briefing.py (C1)
- [x] T003 [P] [US1] [O1, O14] Rewrite `test_start_session_reports_what_was_in_flight` to the new step 7 sentence in tests/test_handoff_records_work_in_flight.py (C2)
- [x] T004 [US1] [O3, O14] Add `test_the_rationale_gives_the_reason_for_the_summary` in tests/test_start_session_briefing.py (C4)
- [x] T005 [US1] [O4, O14] Add `test_the_record_no_longer_asks_for_in_flight_word_for_word` in tests/test_start_session_briefing.py (C5)
- [x] T006 [P] [US1] [O5, O14] Change the `in-flight` row of the notice parametrization to the text in contracts/in-flight-notice.md in tests/test_session_report.py (C6)
- [x] T007 [US1] Commit T002 to T006 with the tests failing; verify with `uv run pytest -q tests/test_start_session_briefing.py tests/test_handoff_records_work_in_flight.py tests/test_session_report.py`, which reports C1, C2, C4, and C6 failing

### Implementation

- [x] T008 [US1] Replace step 7's quoting sentence with "Summarize In Flight, keeping its decisions, limits, and questions." in wfctl/agents/skills/start-session/SKILL.md; verify with tests/test_start_session_briefing.py
- [x] T009 [P] [US1] Replace the paragraph "In Flight is quoted word for word" with "In Flight is summarized, not copied" in wfctl/agents/skills/start-session/references/rationale.md; verify with tests/test_start_session_briefing.py
- [x] T010 [P] [US1] Drop "quoted" from the `in-flight` notice text in wfctl/session/_session_report.py; verify with tests/test_session_report.py

## Phase 4: User Story 2 - An open question is asked once (Priority: P1)

**Goal**: an open question appears once, at the end of the briefing, on every route.

**Independent Test**: `uv run pytest -q tests/test_start_session_briefing.py tests/test_start_session_asks_conditionally.py`

### Tests (commit failing first)

- [x] T011 [US2] [O2] Add `test_an_open_question_is_asked_once_on_every_route` in tests/test_start_session_briefing.py, checking step 7, both route items by their opening, and the "Before you ask" bullet (C3); commit it failing, verified with `uv run pytest -q tests/test_start_session_briefing.py`

### Implementation

- [x] T012 [US2] Add "End on an open question, once." to step 7, ", unless it's an open question" to the "From the handoff" and "Check the handoff" items, remove the `waiting for a reply` bullet, and end the "Before you ask" bullet with "End the briefing on it, `waiting for a reply` too." in wfctl/agents/skills/start-session/SKILL.md, worded so `wfctl ask` reads as part of asking rather than work step 7 comes before (PR-011); verify with tests/test_start_session_briefing.py and tests/test_start_session_asks_conditionally.py
- [x] T013 [US2] Make the two cuts in plan.md §Changes 2.1.5 in wfctl/agents/skills/start-session/SKILL.md; verify with `tests/test_start_session_briefing.py::test_steps_seven_and_eight_are_shorter_than_they_were` (C7)
- [x] T014 [US2] Add a paragraph beside "A hook doesn't end the wait for an answer" saying why an open question is asked once in wfctl/agents/skills/start-session/references/rationale.md; verify with tests/test_start_session_briefing.py

## Phase 5: User Story 3 - Nothing material is dropped (Priority: P2)

**Goal**: every notice and authorization boundary survives the shorter briefing.

**Independent Test**: the reused cases C7, C10, and C13 pass, and the walkthroughs below show it.

- [x] T015 [US3] Run the reused cases C7, C10, and C13 unchanged; verify with `uv run pytest -q tests/test_start_session_briefing.py tests/test_resolving_findings_skill.py`
- [x] T016 [US3] Ask the user to approve the cost of the walkthroughs C8 and C9 (clarify scan, Deferred), with the number of runs and an estimate; verify by the user's recorded answer under `## In Flight` in the handoff
- [x] T017 [US3] [O7] Run walkthrough C8 from quickstart.md once approved, after `uv run wfctl install-skills --agent claude`; verify by recording what the briefing showed under `Implementation` in test-plan.md (C8)
- [x] T018 [US3] [O8] Run walkthrough C9 from quickstart.md once approved; verify by recording what each briefing showed under `Implementation` in test-plan.md (C9)

## Phase 6: Polish & cross-cutting

- [x] T019 [O11, O14] Read spec.md's opening paragraph for the replaced FR-009, C26, and C37 of the first delivery; verify by recording it under `Implementation` in test-plan.md (C12)
- [x] T020 Add the release note with `uv run towncrier create 434.change.md --content "..."` in changes/434.change.md; verify with `uv run wfctl verify --light`
- [x] T024 Add the unsaved spec folder notice, as the maintainer approved under the evaluation baseline on 2026-12-19: failing tests first (8f334bd0) in tests/test_session_report.py, tests/test_store_specs_pass.py, and tests/test_cli_status.py, then the notice (4251a1fe) in wfctl/session/_session_report.py and wfctl/_evidence.py, item 7 of docs/architecture/session-briefing-covers-notices.md, and changes/434.change.md; verify with the three test files and `wfctl status --session` in the isolated S5 fixture
- [x] T025 Change step 7 so the briefing always carries the facts the user needs and saves only supporting detail for a request, as the maintainer approved on 2026-12-19 after the 18f6aa8e grades: failing tests first (f3bd83d7) in tests/test_start_session_briefing.py and tests/test_handoff_records_work_in_flight.py, then step 7, item 2 of docs/architecture/session-briefing-covers-notices.md, references/rationale.md, and changes/434.change.md (0733d06d); verify with the two test files and the final paid S5 round, graded in evaluation/baseline.md
- [x] T026 Report a merged or closed PR on the `PR` line and as `change_state`, as the maintainer approved on 2026-12-19 after the 0733d06d grades: failing tests first (36fedb0e, cdbdf572) in tests/test_github_tracker_scripts.py, tests/test_session_report.py, tests/test_full_verify_pass.py, and tests/test_measure_summary.py, then wfctl/tracker/backends/github/github-change-branch.sh, wfctl/tracker/_tracker.py, wfctl/session/_session_report.py, wfctl/_evidence.py, docs/architecture/tracker-reads-report-failure.md, and changes/434.change.md (af438e63, ab80573e); verify with the four test files. No paid run verifies that an agent states it.
- [ ] T021 Run the definition of done: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, and `uv run wfctl doctor`; verify with `uv run wfctl verify`
- [ ] T023 Ask the maintainer to accept the amended records `session-briefing-covers-notices` and `tracker-reads-report-failure` (amended by T026, added after the 2026-12-19 code review) in their own terminal (plan.md §Constitution Check, research.md §4), since the worktree guard refuses `wfctl arch accept` in auto mode; verify with `uv run wfctl arch check-accept session-briefing-covers-notices` before and the record's new `accepted` `Log` line after
- [ ] T022 [O10, O14] After the PR opens, edit #1209's second acceptance criterion with `wfctl issue edit 1209`, quoting the old text in the PR body (plan.md §Changes 3.2); verify with `wfctl issue view 1209` (C11)

## Dependencies

- T007 depends on T002 to T006. T008 to T010 depend on T007.
- T011 comes after T008, since both edit step 7. T012 to T014 depend on T011.
- T013 runs after T012, since the byte count is measured on the final text.
- T017 and T018 depend on T016 and on every Phase 3 and 4 task.
- T023 comes after T021. The PR waits on T023, and T022 waits on the PR.

## Parallel opportunities

- T002, T003, and T006 edit different test files and run in parallel. T004 and T005 share T002's file.
- T009 and T010 edit different files from T008.

## Implementation strategy

User Stories 1 and 2 are the MVP: they remove the copied In Flight entries and the repeated question. User Story 3 confirms nothing was lost, and its walkthroughs wait on the user's approval of their cost.
