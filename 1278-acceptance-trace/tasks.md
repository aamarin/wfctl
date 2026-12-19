# Tasks: Trace agreed criteria into the test plan and flag stale walkthroughs

**Input**: `plan.md`, `spec.md`, `data-model.md`, `research.md`, `contracts/cli.md`, `quickstart.md`, and `test-plan.md` in this spec folder
**Design records**: `plan-covers-agreed-criteria.md`, `walkthrough-evidence-goes-stale.md`, and `design/1278-coverage-prints-with-scope-check.md`

**Tests**: The testing policy asks each behavioral case to be committed failing before the code that makes it pass. Case IDs (`C<n>`) come from `test-plan.md`.

**Delivery**: One PR.

## Phase 1: Foundational

**Goal**: One reader for the test plan's tables.

**Independent Test**: `uv run pytest -q tests/test_scope.py` passes unchanged.

**Verification**: `uv run pytest -q tests/test_scope.py`, `uv run mypy`

- [x] T001 [O16] Add `plan_table(text, heading)` in `wfctl/evidence/_plan_tables.py` (rows of the first table under that `##` or `###` heading, keyed by header cells, backticks stripped, short rows left out) and use it in `_plan_inputs` in `wfctl/evidence/_scope.py`; verify with C16 and C17 in `tests/test_scope.py`
- [x] T002 Validate Phase 1 with `uv run pytest -q tests/test_scope.py` and `uv run mypy` (merge gate)

## Phase 2: User Story 1, a missing criterion is found before any code (P1)

**Goal**: `wfctl scope check` and pre-open report each agreed criterion no planned obligation covers.

**Independent Test**: An agreed scope with six criteria and a plan naming five reports the sixth by number and first words.

**Verification**: `uv run pytest -q tests/test_coverage.py tests/test_pre_open.py`

- [x] T003 [US1] [O1, O2, O3, O4, O5, O6, O7, O8, O9, O17, O23, O27] Write failing cases C1 - C9, C18, C22, and C26 in `tests/test_coverage.py`, running the command where the case is about what the user sees, and commit them
- [x] T004 [US1] [O10, O28] Write failing cases C27, C31, and C32 in `tests/test_coverage.py`. C32 asserts, for every coverage state in `contracts/cli.md`, both that state's printed line and exit 0 (PR-022: the exit code alone passes before the code exists). First add the `## Reassessment` note for this rule family to the test evidence, with `- Round: 003`; verify with `uv run pytest -q tests/test_coverage.py`
- [x] T005 [US1] Implement `agreed_criteria`, `coverage`, and `coverage_lines` in `wfctl/evidence/_coverage.py` with the strings in `contracts/cli.md`; verify with `uv run pytest -q tests/test_coverage.py`
- [x] T006 [US1] Print the coverage lines for `wfctl scope check` only, not on resume, with `wfctl/evidence/_scope.py` calling `_coverage` as `design/1278-coverage-prints-with-scope-check.md` says (this replaces the `cli.py` caller in `plan.md` step 4) and `wfctl/cli.py` printing them, keeping the scope's exit code, and resolve the spec folder the same way pre-open does; verify with C1, C31, and C32
- [x] T007 [US1] [O3, O7, O10, O25, O26, O28] Write failing cases C10, C24, C27's pre-open half, and C28 in `tests/test_pre_open.py` and commit them
- [x] T008 [US1] Add `coverage_problems` in `wfctl/evidence/_coverage.py` and the `acceptance-coverage` entry in `CHECKS` in `wfctl/evidence/_pre_open.py`, importing inside the wrapper; verify with `uv run pytest -q tests/test_pre_open.py`
- [x] T009 [US1] Validate Phase 2 with `uv run pytest -q tests/test_coverage.py tests/test_pre_open.py tests/test_scope.py` (merge gate)

## Phase 3: User Story 2, pre-open flags a walkthrough that ran on older code (P1)

**Goal**: A `ran at` row older than a code change is reported before the PR.

**Independent Test**: In a scratch repository, a row recorded before a code commit is reported stale with that commit listed.

**Verification**: `uv run pytest -q tests/test_walkthrough.py tests/test_pre_open.py`

- [x] T010 [US2] [O11, O12, O13, O14, O15, O24, O29, O30] Write failing cases C11 - C15, C23, C29, and C30 in `tests/test_walkthrough.py` and commit them, with one and two later commits (no `…and` line), an uncommitted edit, and ids of 6, 40, and 41 characters
- [x] T011 [US2] Implement `stale_walkthroughs` in `wfctl/evidence/_walkthrough.py` using `git log --full-history` as `plan.md` step 3 says, with the diff alone deciding staleness; verify with `uv run pytest -q tests/test_walkthrough.py`
- [x] T012 [US2] Add the `stale-walkthrough` entry in `CHECKS` in `wfctl/evidence/_pre_open.py`, importing inside the wrapper; verify with a pre-open case in `tests/test_pre_open.py` that a covered plan with a current row reports no problem for either check
- [x] T013 [US2] Validate Phase 3 with `uv run pytest -q tests/test_walkthrough.py tests/test_pre_open.py` (merge gate)

## Phase 4: User Story 3 and the skill text (P2)

**Goal**: The agent acts on both checks, and a covered delivery gets one line.

**Independent Test**: On an installed tree, a covered plan with current walkthroughs prints one coverage line and pre-open reports nothing for either check.

**Verification**: walkthroughs C19 and C20 after `uv run wfctl install-skills --agent claude`

- [x] T014 [P] [US3] [O18] Update `wfctl/agents/skills/test-planning/references/plan-contract.md` and `wfctl/agents/skills/test-planning/SKILL.md` so `Source` names `AC<n>` and both checks are described; verify with C19
- [x] T015 [P] [US3] [O18] In `wfctl/agents/commands/plan-review.md` section 4 record `✗ acceptance-coverage` as a BLOCKER and `⚠` as a maintainer decision, and in `wfctl/agents/commands/speckit.analyze.md` record `✗` as CRITICAL; verify with C19
- [x] T016 [P] [US3] Say what to do for each new problem, including rerunning a stale walkthrough, in `wfctl/agents/skills/pre-open/SKILL.md`; verify with C19
- [ ] T017 [US3] [O18] Run `uv run wfctl install-skills --agent claude`, then walkthrough C19, and record the commit in `test-plan.md` under `Implementation`. Open: only the plan review half ran, so T015's analyze instruction is unverified
- [x] T018 [US3] [O19] Run walkthrough C20 (missing criterion, stale walkthrough, fully covered delivery) in a scratch feature folder and record the commit in `test-plan.md`

## Phase 5: Polish

**Verification**: the full definition of done

- [x] T019 [O20] Write the replay notes for #1212 / PR #1276 and #1181 / PR #1257 in `evidence/`, giving the earliest gap and the step that could have caught it, marking unknowns, for the PR body (FR-015); verify with C21
- [ ] T020 [P] Update the `git log` call in this folder's `research.md` to match `plan.md` step 3; verify by reading both. Not applied, as `test-plan.md` explains under Gaps: `research.md` is a plan input, so the edit would send the plan back to review
- [x] T021 Add `changes/1278.addition.md` with `uv run towncrier create`; verify with `uv run wfctl verify --light`
- [ ] T022 Validate with `uv run wfctl verify` and `uv run wfctl doctor` (merge gate)

## Dependencies

Phase 1 comes first. Phases 2 and 3 both need it and can run in either order. Phase 4 needs both. T018 and T022 come after the last code commit, so the walkthroughs aren't stale.

## Parallel opportunities

T014, T015, and T016 edit different files.

## Implementation strategy

Phase 2 alone is the smallest useful slice, since it finds a missing criterion before any code.
