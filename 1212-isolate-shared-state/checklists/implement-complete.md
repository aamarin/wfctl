Implementation complete: 2026-12-16

## Tasks at completion

~~~~markdown
# Tasks: Isolate shared state

**Input**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/`, `quickstart.md`, and `test-plan.md`

**Tests**: `testing-policy.md` requires a failing test before the code it covers. A
test task commits its tests failing, and names the cases in `test-plan.md` it
writes. A tag such as `[O1]` is the obligation the test shows. Cases that pass today
are marked there, and they're committed passing.

**Findings**: A tag such as `[PR-036]` is a finding the second plan review left
open. The task corrects it, and `evidence/plan-review-round-2/dispositions.md` says
why it's here rather than in the plan.

**Verify with** names the check for each implementation task.

## Phase 1: Setup

- [x] T001 Rebase the branch on `main`, which brings in #1199; verify with `git merge-base --is-ancestor origin/main HEAD` and `uv run pytest -q tests/test_paths.py tests/test_review_rename.py`
- [x] T002 [PR-039] Save the list of default-layout tests from C22 in `evidence/default-layout-tests.txt` in the spec folder. Leave out each test that sets `WFCTL_STATE_DIR` or passes `pinned=True`; verify by collecting the list with `uv run pytest --collect-only -q`
- [x] T003 Time `wfctl hook auto-continue` 20 times before any change, as `quickstart.md` describes, and save the median in `evidence/hook-timing.md` in the spec folder; verify by reading back 20 times

## Phase 2: Foundational

- [x] T004 Add a fixture to `tests/conftest.py` that builds two real worktrees, `11-aaa` and `22-bbb`, sharing one folder and one commit; verify with the tests in T005
- [x] T005 Validate the fixture with `uv run pytest -q tests/test_shared_state_folder.py`, using one test that both worktrees resolve the same `WFCTL_STATE_DIR` (merge gate)

## Phase 3: User Stories 1 and 3 - Branches stay apart, and used rounds stay used (Priority: P1)

**Goal**: Each branch has its own folder under the shared one, and no rename or upgrade lowers a round count.

These two stories share a phase because T013 has to be one commit. Changing the
branch folders without the round lookup resets a renamed branch from 4 rounds to 0.

**Independent Test**: Share one folder between two worktrees. An approval on one isn't on the other, and a branch at 4 of 4 is still refused after a rename.

**Verification**:

- Automated: `tests/test_shared_state_folder.py`, `tests/test_review_rename.py`, `tests/test_review_gate.py`, `tests/test_worktree_guard.py`, and `tests/test_timings.py`
- Evidence: the counts of fixture changes and regressions

### Tests

- [x] T006 [US1] [O20] Write C25 for the folder lookups in `tests/test_paths.py`
- [x] T007 [US1] [O1, O2, O3, O11, O33] Write C1, C2, C3, C14, and C42 in `tests/test_shared_state_folder.py`
- [x] T008 [US1] [O4] Write C4 and C5 for the session restart in `tests/test_shared_state_folder.py`
- [x] T009 [US1] [O12, O18, O43] Write C15 in `tests/test_shared_state_folder.py`, and change the tests C23 and C56 name in `tests/test_review_gate.py` and `tests/test_worktree_guard.py`
- [x] T010 [US1] [O42] Change the test C55 names in `tests/test_timings.py`, and change `test_a_pinned_state_folder_is_one_log_split_by_each_events_branch` the same way
- [x] T011 [US3] [O5, O6, O10, O23] Write C6, C8, C13, C28, C29, and C30 in `tests/test_shared_state_folder.py`. C7 is an existing test
- [x] T012 [US3] [O7, O15, O21] Write C9, C10, C19, and C26 in `tests/test_old_shared_state.py`

### Implementation

- [x] T013 [US1] In one commit, make `project_state_dir` the only default lookup that reads the variable, add `unattributed_state_dir`, and change `resolve_agent_dir`, `resolve_round_dir`, and `state_root` in `wfctl/core/_paths.py`, `names_no_issue` in `wfctl/session/_issue_check.py`, and `_rounds_used`, `round_counts`, and run numbering in `wfctl/_review.py`; verify with T006, T007, T008, T011, and T012
- [x] T014 [US1] Remove `state_dir_pinned`, and change each caller that treats the variable as one shared folder in `wfctl/cli.py`, `wfctl/_review_gate.py`, `wfctl/evidence/_timings.py`, and `wfctl/evidence/_measure/_collect.py`. Correct the comments that describe one shared log in `wfctl/_stall.py`, `wfctl/_verify.py`, `wfctl/_review.py`, and `wfctl/evidence/_events.py`; verify with T009, T010, and `uv run mypy`
- [x] T015 [US1] Pass the folder and the branch instead of an exact path in `_contract_status_payload` in `wfctl/cli.py` and in `wfctl/_contract.py`; verify with `tests/test_status_contract.py`
- [x] T016 [US3] Add the path of the old rounds to `RoundCapReached` in `wfctl/_review.py`, and print it in the cap message in `wfctl/cli.py`; verify with C10
- [x] T017 [US1] Change the shared fixtures in `tests/conftest.py` to use the branch's own folder, then sort each test that still fails into a fixture change or a regression. Save both lists in `evidence/failure-sort.md` in the spec folder; verify with the full test suite
- [x] T018 [US1] Confirm that no assertion changed in the tests T002 lists, with `git diff main -- tests/`
- [x] T019 [US3] Validate this phase with `uv run pytest -q` and `uv run mypy` (merge gate)

**Checkpoint**: Two branches can share a folder, and no rename on the same issue resets a count.

## Phase 4: User Story 2 - A reused branch name starts with no approvals (Priority: P1)

**Goal**: Auto-approve and a sign-off's extra rounds count only for the branch they were given to.

**Independent Test**: Turn auto-approve on, delete the branch, create it again, and check that auto-approve is off.

**Verification**:

- Automated: `tests/test_branch_id.py`, `tests/test_review_agent_sign_off.py`, `tests/test_hook_auto_continue.py`, and `tests/test_status_contract.py`
- Evidence: mypy passes with no default on the ID argument

### Tests

- [x] T020 [US2] [O24, O25, O28] Write C31, C32, C33, and C36 in `tests/test_branch_id.py`
- [x] T021 [US2] [O26] [PR-037] Write C34 and C54 in `tests/test_branch_id.py`. Add a `sign-off.json` that isn't valid JSON to C54, and check that `wfctl status` and `wfctl start` don't crash and no extra rounds open
- [x] T022 [US2] [O27] Write C35 in `tests/test_review_agent_sign_off.py`
- [x] T023 [US2] [O29, O30] Write C37 and C38 in `tests/test_branch_id.py`
- [x] T024 [US2] [O31, O39] Write C39, C40, C50, and C53 in `tests/test_branch_id.py`. C53 is the blocker from the first plan review: an ID that can't be saved opens no extra rounds
- [x] T025 [US2] [O31] [PR-036] Add two runs to C53 in `tests/test_branch_id.py`. If `sign-off.json` can't be written, the command prints a `✗` line saying the sign-off wasn't saved and why, with no traceback. If the file is written and the event in `events.jsonl` can't be, the output says the sign-off is saved and the event isn't, and matches what `wfctl status` and `review start` then do
- [x] T026 [US2] [O25, O31] [PR-038] Write a test in `tests/test_branch_id.py` that runs `wfctl review sign-off --branch 11-aaa` from the `main` checkout, with `11-aaa` at the cap. The extra rounds open on `11-aaa`, the saved ID is that branch's, and `main` gets no ID
- [x] T027 [US2] [O32] [PR-041] Write C41, C58, and C60 in `tests/test_auto_approve_command.py` and `tests/test_status_contract.py`. Add a fixture state with an approval that has no ID, so the shipped contract lists `approval` and `reason`
- [x] T028 [US2] [O36, O37] Write C46 and C47 in `tests/test_branch_id.py`, and C48 in `tests/test_hook_auto_continue.py`

### Implementation

- [x] T029 [US2] Add `branch_id`, `ensure_branch_id`, and `BranchIdError` in `wfctl/core/_branch_id.py`, and export them from `wfctl/core/__init__.py`; verify with C50 and the import check in `uv run wfctl verify --light`
- [x] T030 [US2] Make the ID a required argument of the readers and the writer in `wfctl/evidence/_mode.py`, and add `uncounted_grant`; verify with T020, T021, and T023
- [x] T031 [US2] Make the ID a required argument of the readers and `sign_off` in `wfctl/_review.py`, and add `uncounted_window`, which treats an invalid `sign-off.json` as no approval; verify with T020, T021, and T022
- [x] T032 [US2] Save the ID in `auto-approve on` and `review sign-off` in `wfctl/cli.py`, holding the lock as `research.md` R3 says and using the branch `--branch` names. Have `review agent-sign-off` read the ID again under the lock with the grant, as `contracts/functions.md` says; verify with T022, T024, T026, and C47
- [x] T033 [US2] [PR-036] Print what succeeded and what failed in `review sign-off` in `wfctl/cli.py`, as `contracts/cli-output.md` and T025 say; verify with T024 and T025
- [x] T034 [US2] Read the ID in the Stop hook with a 2 second limit in `wfctl/session/_auto_continue.py`; verify with C48
- [x] T035 [US2] [PR-041] Add `uncounted_approvals` to the payload in `wfctl/_pipeline.py` and `wfctl/_evidence.py`, add the fixture state to `wfctl/_contract.py`, and run `uv run wfctl contract regenerate`; verify with T027
- [x] T036 [US2] Print each reason in `wfctl status` and `wfctl auto-approve` from the payload in `wfctl/cli.py`; verify with C41 and C60
- [x] T037 [US2] Validate this phase with `uv run pytest -q` and `uv run mypy` (merge gate)

**Checkpoint**: An approval counts only for the branch it was given to, in both setups.

## Phase 5: User Story 4 - Upgrading keeps old state and trusts none of it (Priority: P2)

**Goal**: Old files stay as they are, grant nothing, and are named to the user.

**Independent Test**: Put old approvals and 4 old rounds at the top of a shared folder. No branch gets an approval, and no file changes.

**Verification**:

- Automated: `tests/test_old_shared_state.py` and `tests/test_review_agent_sign_off.py`
- Evidence: the same file names and bytes before and after each command

### Tests

- [x] T038 [US4] [O8, O13] Write C11 and C16 in `tests/test_old_shared_state.py`, each on a folder one branch used and on one several branches used
- [x] T039 [US4] [O14] Write C17 and C18 in `tests/test_old_shared_state.py`
- [x] T040 [US4] [O9, O40, O41] [PR-044] Write C12, C51, and C52 in `tests/test_review_agent_sign_off.py`. Run C12 with old rounds in every group, and again with them only in `code` while `security` has rounds left

### Implementation

- [x] T041 [US4] Add `old_rounds_reach_cap` in `wfctl/_review.py`, and have `agent_may_sign` refuse on it; verify with C12 and C52
- [x] T042 [US4] [PR-044] Apply the same check in `pending_at_head` in `wfctl/_review.py`, beside its check for a blocker in a capped group, so `wfctl status` doesn't offer a sign-off that wfctl refuses; verify with the second run of C12
- [x] T043 [US4] Print the old state lines in `wfctl start` and `wfctl doctor` in `wfctl/cli.py`; verify with T039
- [x] T044 [US4] Validate this phase with `uv run pytest -q tests/test_old_shared_state.py tests/test_review_agent_sign_off.py` (merge gate)

**Checkpoint**: An upgrade loses no record and grants nothing.

## Phase 6: User Story 5 - Measurements say what they can't confirm (Priority: P3)

**Goal**: A measurement that may hold another branch's records is marked as uncertain.

This is written against the code on `main` and doesn't wait for #1182, which owns the
records of review findings. This phase doesn't touch those.

**Independent Test**: Measure a branch whose folder holds an event that names no branch. The result is marked as uncertain.

**Verification**:

- Automated: `tests/test_measure_collect.py` and `tests/test_measure_cli.py`
- Evidence: `measurement.json` has `uncertain` set to `true`

### Tests

- [x] T045 [US5] [O16, O19] Write C20, C21, and C24 in `tests/test_measure_collect.py` and `tests/test_measure_cli.py`

### Implementation

- [x] T046 [US5] Mark a measurement as uncertain in `wfctl/evidence/_measure/_collect.py` and `wfctl/evidence/_measure/_sources.py`, matching a review run on its ID, head, and start time; verify with C20 and C21
- [x] T047 [US5] Print the `Uncertain` line in `wfctl measure` in `wfctl/cli.py`; verify with `tests/test_measure_cli.py`
- [x] T048 [US5] Validate this phase with `uv run pytest -q tests/test_measure_collect.py tests/test_measure_cli.py` (merge gate)

## Phase 7: Polish

- [x] T049 [P] Change the shared handoff text in `wfctl/agents/commands/plan-review.md`, `wfctl/agents/skills/end-session/SKILL.md`, and `wfctl/agents/skills/resolving-engineering-findings/SKILL.md`; verify with T050
- [x] T050 [O35] Run `uv run wfctl install-skills`, then walk through C45 for all three files in `wfctl/agents/`
- [x] T051 [P] Change each passage in `docs/reference.md` that says branches share one log or folder, and add the FR-025 instructions; verify with T053
- [x] T052 [P] Add the release note `changes/1212.change.md` with `uv run towncrier create`; verify with the release note check in `uv run wfctl verify --light`
- [x] T053 [O34] Walk through C43, following each instruction in `docs/reference.md` and `changes/1212.change.md` in both setups
- [x] T054 [O38] Time the Stop hook again for C49, and add the median to `evidence/hook-timing.md` in the spec folder. It may rise by 20 ms at most
- [x] T055 Correct the comment on `_in_window` in `wfctl/_review.py`, since moving old files can lower a count; verify with `uv run ruff check wfctl/`
- [x] T056 Validate this phase with `uv run wfctl verify --light` (merge gate)

## Phase 8: After #1207 merges

#1207 has to merge before this branch does. Nothing here can start until then, and
the phases before it don't wait.

- [x] T057 Rebase on `main` with #1207 in it, keeping both fields in `sign-off.json` in `wfctl/_review.py`; verify with `tests/test_review_rename.py` and #1207's round tests
- [x] T058 [O44] Write C57 in `tests/test_shared_state_folder.py`
- [x] T059 [O23, O31] [PR-040] Write a test in `tests/test_branch_id.py` that renames a branch at the cap to another issue's number, signs off when no ID can be saved, and checks that the next `review start` is refused. Run it again with a sign-off that has `earlier` and no ID
- [x] T060 [PR-040] Use #1207's `earlier` count in `wfctl/_review.py` only if the sign-off's ID matches the branch's; verify with T059
- [x] T061 [PR-043] Add the line to `docs/architecture/review-round-window.md` saying a sign-off's extra rounds count only for the branch it was given to, then ask the maintainer to accept the record; verify with `wfctl arch check-accept review-round-window`
- [x] T062 [O22] Run the live check in `quickstart.md` for C27 in two real worktrees, and save its output in `evidence/live-check.md` in the spec folder for the PR
- [x] T063 Validate the combined code with `uv run wfctl verify` and `uv run wfctl doctor` (merge gate)

## Dependencies

1. Phases 1 and 2 come first.
2. Phase 3 comes before phases 4, 5, and 6, since each reads the new folders.
3. Phase 4 comes before phase 5, since `old_rounds_reach_cap` takes the branch ID.
4. Phase 6 needs only phase 3.
5. Phase 7 needs phases 3 to 6, and T054 needs T003.
6. Phase 8 needs #1207 on `main`, and phase 7.

Within a phase, the tests are committed failing before the implementation.

## Parallel work

- Phase 6 can run beside phase 4 in its own worktree. They share `wfctl/cli.py`, so the second one rebases.
- T049, T051, and T052 change different files.

## Implementation strategy

Phases 3 and 4 are the smallest useful version, since they fix the approvals in both
setups. They aren't safe to release without phase 5, which stops the agent from
signing off on old rounds alone.
~~~~
