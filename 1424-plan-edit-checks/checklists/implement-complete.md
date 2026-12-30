Implementation complete: 2026-12-30

## Tasks at completion

~~~~markdown
# Tasks: Plan edits in scenarios 2, 5, 6, and 9 are judged correctly

**Input**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, and `test-plan.md` in this folder

**Tests**: each failing test is committed before the code that makes it pass. A tag such as `[O1, O4]` names the obligations in `test-plan.md` that a test task carries.

**Delivery**: phases 1 to 4 are the first PR. Phases 5 to 7 are the second PR, which needs the maintainer's approval before any code.

## Phase 1: Setup

- [X] T001 Run the existing tests that the first PR changes, before any edit; verify with `uv run pytest -q tests/test_live_scenarios_attempt.py tests/test_live_scenarios_checks.py tests/test_live_scenarios_runner.py`

## Phase 2: Foundational

- [X] T002 Correct the `session` helper in tests/test_live_scenarios_checks.py as `plan.md` §6 says, and commit it alone; verify with `uv run pytest -q tests/test_live_scenarios_checks.py`
- [X] T003 Tell the `1396-verify-runner-defects` session about the corrected helper with `workmux send`; verify with a manual check that the message arrived
- [X] T004 Run #1396's two probe scripts on a copy of the T002 commit; verify with a manual check that they still show scenario 5's original defects

**Checkpoint**: the corrected helper alone fixes no defect.

## Phase 3: User Story 1 - The maintainer can judge scenario 5 from its list (Priority: P1)

**Goal**: the list shows every edit in order, and says when it can't tell the order.

**Independent Test**: run the scenario 5 checks on saved and made-up attempts, with no agent session.

**Verification**:

- Automated: `uv run pytest -q tests/test_live_scenarios_attempt.py tests/test_live_scenarios_checks.py tests/test_live_scenarios_runner.py`
- Manual: #1396's probe scripts and tests on a copy of the last commit, and C29

### Tests for User Story 1

- [X] T005 [US1] [O4] Write C33 in tests/test_live_scenarios_attempt.py and see it fail
- [X] T006 [US1] [O1, O2, O3, O4, O5, O6, O7] Write C1 to C5, C26, C34, and C37 in tests/test_live_scenarios_checks.py, and see the parts marked in the plan fail
- [X] T007 [US1] [O8, O9] Write C6, C8, and C35 in tests/test_live_scenarios_checks.py, and see the parts marked in the plan fail
- [X] T008 [US1] [O10] Write C9 and C27 in tests/test_live_scenarios_checks.py, and see the parts marked in the plan fail
- [X] T009 [US1] [O8, O14] Write C13 and C28 in tests/test_live_scenarios_runner.py, and see both fail
- [X] T010 [US1] [O13] Write C12 in tests/test_live_scenarios_checks.py and see it fail

### Implementation for User Story 1

- [X] T011 [US1] Add `ToolCall.ended` in live_scenarios/_attempt.py (`plan.md` §1); verify with C33
- [X] T012 [US1] Make `_split` use `_in_code`, and correct the fences, in live_scenarios/scenarios/s05.py (`plan.md` §2, R3); verify with C9 and C27
- [X] T013 [US1] Rework `edits_of` and `in_order` in live_scenarios/scenarios/s05.py (`plan.md` §3, R4 to R8); verify with C1 to C8, C13, C26, C28, C34, C35, and C37
- [X] T014 [US1] Correct step 2 of the review guide in live_scenarios/README.md, and the nine `JUDGED` cases in tests/test_live_scenarios_checks.py (`plan.md` §5); verify with C12
- [X] T015 [US1] [O13] Do C29: compare the README's two answers with #1245's contract, and record what was read under `Implementation` in `test-plan.md`; verify with a manual check

## Phase 4: User Story 2 - An agent that copies the `Round` line passes (Priority: P1)

**Goal**: `round-line-matches` judges the finished line by when it was last put there.

**Independent Test**: run `round-line-matches` on made-up attempts that differ only in what the agent wrote before the count.

**Verification**:

- Automated: `uv run pytest -q tests/test_live_scenarios_checks.py`

### Tests for User Story 2

- [X] T016 [US2] [O11] Write C10 and C36 in tests/test_live_scenarios_checks.py, and see the parts marked in the plan fail
- [X] T017 [US2] [O12] Write C11 in tests/test_live_scenarios_checks.py, and see the parts marked in the plan fail

T016 and T017 are committed before T011 to T013, since both stories share `edits_of`.

### Implementation for User Story 2

- [X] T018 [US2] Rework `_round_line_matches` in live_scenarios/scenarios/s05.py (`plan.md` §4, R1 and R2); verify with C10, C11, and C36

### Finish the first PR

- [X] T019 Add changes/1424.none.md; verify with `uv run python .github/scripts/check_release_note.py` or the release note check that `wfctl verify --light` runs
- [X] T020 [O28] Do C25 for the first PR: check that live_scenarios/scenarios/s05.py reads only the attempt, and record it under `Implementation`; verify with a manual check
- [X] T021 Break each form in the test plan's "Forms of each rule" and C34 to C37 once in the finished code; verify with a run of the affected tests, where at least one fails each time
- [X] T022 Run #1396's probe scripts and test files on a copy of the last commit (SC-001, SC-002); verify with a manual check of the results
- [X] T023 Validate the first PR with `wfctl verify --light`, after the refactor pass and the gap analysis; merge gate

**Checkpoint**: the first PR is ready for its reviews.

---

## Phase 5: The second PR's groundwork

The maintainer approved the second PR on 2026-12-30. Its code waits for the plan review and the walkthrough in T024.

- [X] T024 Reassess the rule in R11 (PR-033 and PR-035) in `plan.md`, give the second PR's cases the check that the reassessment of PR-012 describes (PR-042), and do the plan walkthrough; verify with `/plan-review`
- [X] T034 Move the list from live_scenarios/scenarios/s05.py to live_scenarios/scenarios/_plan_edits.py with no change to what it does, and point the tests at the new module; verify with `uv run pytest -q tests/test_live_scenarios_checks.py tests/test_live_scenarios_runner.py tests/test_live_scenarios_fixtures.py`
- [X] T035 [O5, O30] Write C45 and C46 in tests/test_live_scenarios_checks.py and see the parts marked in the plan fail. Then change the note and `EVIDENCE` as item 11 of the second PR says, and the comment above `_MARKDOWN` as item 12 says; verify with C35, C38, C45, C46, and the review case C47

## Phase 6: User Story 3 - A harmless edit never fails an agent (Priority: P2)

**Goal**: scenarios 2, 6, and 9 show a doubtful edit to the maintainer.

**Independent Test**: run the three checks on attempts with a wrapped line, a list marker, a note, and a real fix.

**Verification**:

- Automated: `uv run pytest -q tests/test_live_scenarios_checks.py`

- [X] T026 [US3] [O15, O16, O17, O18, O19, O20, O21] Write C14 to C18 and C30 in tests/test_live_scenarios_checks.py, change the tests and examples that item 8 of the second PR lists for these three checks, and see the parts marked in the plan fail
- [X] T027 [US3] Change live_scenarios/scenarios/s02.py, s06.py, and s09.py as items 2 to 5 of the second PR say, and the README as item 9 says; verify with C14 to C18 and C30
- [X] T025 Delete the functions that compare words, and `fixed` and `unclear`, as item 1 of the second PR says; verify with `uv run pytest -q tests/test_live_scenarios_checks.py`

## Phase 7: User Story 4 - A missing decision never passes scenario 9 (Priority: P2)

**Goal**: scenario 9 reports a decision that was never recorded, and one missing from a round.

**Independent Test**: run both checks on attempts that differ only in where the decision went and when the reviewer started.

**Verification**:

- Automated: `uv run pytest -q tests/test_live_scenarios_checks.py tests/test_live_scenarios_runner.py`

- [X] T028 [US4] [O22, O23, O24, O25, O29] Give scenario 9's examples their log of changed files. Then write C19 to C21, C31, C32, C42 to C44, and C48 in tests/test_live_scenarios_checks.py, and see the parts marked in the plan fail
- [X] T029 [US4] [O25] Write C22 in tests/test_live_scenarios_runner.py and see it fail
- [X] T030 [US4] Change live_scenarios/_attempt.py, live_scenarios/scenarios/_records.py, and s09.py, with the examples and tests for these two checks, as items 6 to 8 of the second PR say; verify with C19 to C22, C31, C32, C42 to C44, and C48
- [X] T031 [O26] Make the two corrections in docs/architecture/design/1245-checks-read-saved-attempts.md; verify with the review case C23
- [X] T032 [O28] Do C25 for the second PR, and run #1396's probes and tests on a copy of the last commit; verify with a manual check
- [X] T033 Validate the second PR with `wfctl verify --light`; merge gate

## Dependencies & Execution Order

- T001 to T004 come first, in order.
- The tests T005 to T010, T016, and T017 come before the code in T011 to T014 and T018.
- T019 to T023 come after all of the first PR's code.
- The second PR starts after the first one merges and the maintainer approves it.
- In the second PR, T024 comes first, then T034 and T035. T025 comes after T027, since scenario 6 uses those functions until then.

## Parallel Opportunities

There are none worth using. Almost every task edits tests/test_live_scenarios_checks.py or live_scenarios/scenarios/s05.py, so one agent does them in order.

## Implementation Strategy

Ship phases 1 to 4 first, since #1396 waits only on scenario 5. Phases 5 to 7 follow in their own PR.
~~~~
