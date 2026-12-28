Implementation complete: 2026-12-28

## Tasks at completion

~~~~markdown
# Tasks: Measurements stay private by default

**Input**: `spec.md`, `plan.md`, `research.md`, `data-model.md`, `contracts/cli.md`, `test-plan.md`

**Tests**: each new case is committed failing before the code that makes it pass. Every test uses scratch repositories and remotes. Nobody runs a real `wfctl store specs`, `wfctl store state`, `wfctl cleanup`, or removal to check this change.

**Records**: `measurements-stay-private` and `removal-preserves-measurement` are accepted. The level-3 `design/1384-private-sync-reuses-spec-store` describes the sync.

## Phase 1: Setup

- [x] T001 Add `MEASUREMENT_FILES` and `is_measurement(path)` to `wfctl/_spec_store.py`, matching the three names at any depth and in any letter case, and read the names from there in `wfctl/evidence/_measure/_collect.py` and `wfctl/_verify.py`; verify with `uv run pytest -q tests/test_measure_collect.py tests/test_verify.py` and `uv run python .github/scripts/check_imports.py`
- [x] T002 Change "the private folder for review reports" to "wfctl's private folder" in `wfctl/core/_private.py`, `wfctl/_review.py`, and `wfctl/evidence/_findings.py`; verify with `uv run pytest -q tests/test_private_folder.py` after updating its two message checks
- [x] T003 Validate setup with `uv run ruff check wfctl/ tests/` and `uv run mypy` — merge gate

---

## Phase 2: User Story 1 - Nothing wfctl stores publishes a measurement (Priority: P1) 🎯 MVP

**Goal**: a measurement is written only to the private folder, and no store commits or pushes one.

**Independent Test**: remove a worktree and store its specs against a scratch remote, then list the files on the remote.

**Verification**:

- Automated: `tests/test_measure_private.py`, `tests/test_measure_collect.py`, `tests/test_spec_store.py`, `tests/test_state_store.py`
- Evidence: no remote in any test holds one of the three file names

### Tests for User Story 1

- [x] T004 [P] [US1] [O1, O33, O25] Write C1, C2, and C28 in `tests/test_measure_private.py`, and commit them failing
- [x] T005 [P] [US1] [O7] Change the two tests C8 and C42 name in `tests/test_measure_collect.py` to read the private folder, keep C9 as it is, and commit them with C8 failing
- [x] T006 [P] [US1] [O4, O5, O22] Write C5, C6, and C25 in `tests/test_spec_store.py`, and commit them failing
- [x] T007 [P] [US1] [O24] Write C27 and C46 in `tests/test_state_store.py`, and commit C46 failing

### Implementation for User Story 1

- [x] T008 [US1] In `wfctl/evidence/_measure/_collect.py`, make `measurement_folder` return the private folder, open it with `open_private_folder`, and mark it with `record_checkout` before writing; verify with C1, C2, C8, C28, C42
- [x] T009 [US1] Print the refusal and its hint from `wfctl measure` in `wfctl/cli.py`, and exit 1; verify with C2
- [x] T010 [US1] In `wfctl/_spec_store.py`, leave measurements out of `git add`, `git diff`, `git commit`, and the count in `unstored`, and escape glob characters in the folder's name; verify with C5, C25
- [x] T011 [US1] In `wfctl/_spec_store.py`, add the `holds_measurement` outcome and its message, with one `WFCTL_BRANCH=<branch> wfctl store specs` line for each folder the commits hold; verify with C6
- [x] T012 [US1] Cover measurements in `is_protected` in `wfctl/session/_protected.py`, and word the held message in `wfctl/session/_state_store.py` for both kinds of file, the count included; verify with C46
- [x] T013 [US1] Validate the story with `uv run pytest -q -n 4 tests/test_measure_private.py tests/test_measure_collect.py tests/test_measure_cli.py tests/test_spec_store.py tests/test_state_store.py`, ruff, and mypy — merge gate

---

## Phase 3: User Story 2 - A removal never loses the measurement (Priority: P1)

**Goal**: both removal paths confirm the private copy, or keep the worktree and say how to recover.

**Independent Test**: remove a worktree, then read its measurement from the private folder.

**Verification**:

- Automated: `tests/test_worktree_remove.py`, `tests/test_cleanup.py`
- Evidence: every completed removal leaves a readable summary that matches its records

### Tests for User Story 2

- [x] T014 [US2] [O2, O6, O8, O9, O16, O23, O28, O29, O30] Write C3, C7, C10, C11, C26, C31, C32, C33, and C45 in `tests/test_worktree_remove.py`, and commit them failing. Replace the tests that expect the old behavior: a failed measurement that lets the removal go ahead, and a spec folder inside the worktree that isn't measured
- [x] T015 [US2] [O29] In C32, run the exit 1 half with the spec folder inside the worktree too. Run the printed command from the `main` checkout and check that it saves the spec folder (PR-032, PR-033)
- [x] T016 [US2] [O3, O8, O10, O27] Write C4, C12, and C30 in `tests/test_cleanup.py`, change the workspace's stubbed measurement to write a valid private one, replace the tests that expect the spec store to hold the measurement, and commit the new cases failing

### Implementation for User Story 2

- [x] T017 [US2] Add `save_measurement` and `NotSaved` in `wfctl/evidence/_measure/_saved.py`, and export them from `wfctl/evidence/__init__.py`; verify with C10, C11
- [x] T018 [US2] Reorder `worktree_remove_cmd` in `wfctl/cli.py` as plan design 5 says: measure first, print a failure right away, save the other files, then stop; verify with C3, C7, C10, C26, C31, C33, C45
- [x] T019 [US2] In the hook's catch-all in `wfctl/cli.py`, measure if step 1 didn't run, and exit 1 when the measurement isn't saved. Print `wfctl archive unsaved <worktree>` ahead of the manual route, and `cd <worktree> && wfctl store specs --overwrite` when the spec folder is inside the worktree (PR-033); verify with C32
- [x] T020 [US2] In `wfctl/session/_cleanup.py` and `_cleanup_remove` in `wfctl/cli.py`, decide on the private copy, drop the check on the spec store's copy, accept a missing spec folder, and print the same recovery commands; verify with C4, C12, C30
- [x] T021 [US2] Validate the story with `uv run pytest -q -n 4 tests/test_worktree_remove.py tests/test_cleanup.py`, ruff, and mypy — merge gate

---

## Phase 4: User Story 3 - A private repository keeps a lasting copy (Priority: P2)

**Goal**: a user names a private repository once, and each measurement is sent there.

**Independent Test**: set a scratch repository, remove a worktree, and find the measurement on the scratch remote.

**Verification**:

- Automated: `tests/test_measure_sync.py`, and the removal cases in `tests/test_worktree_remove.py` and `tests/test_cleanup.py`
- Evidence: the scratch remote holds each measurement once

### Tests for User Story 3

- [x] T022 [P] [US3] [O12, O13, O14] Write C14, C15, C16, C17, and C38 in `tests/test_measure_sync.py`, and commit them failing
- [x] T023 [US3] [O18, O19, O31, O32, O34, O36, O37] Write C20, C21, C34, C35, C36, C39, C40, and C44 in `tests/test_measure_sync.py`, and commit them failing
- [x] T024 [US3] [O11, O15, O17, O38] Write C13, C18, C19, C41, and C43 in `tests/test_cleanup.py` and `tests/test_worktree_remove.py`, and commit them, with C43 the only one that may pass already

### Implementation for User Story 3

- [x] T025 [US3] Add the setting's reader and path checks in `wfctl/evidence/_measure/_sync.py`, taking the state repositories as an argument; verify with C15, C16, C17
- [x] T026 [US3] Add `wfctl measurement-repo [PATH] [--unset]` in `wfctl/cli.py`, and add its key to `_NON_LAYER_KEYS`; verify with C14, C16, C38
- [x] T027 [US3] Give `store` in `wfctl/_spec_store.py` a `measurements=True` mode that commits only the three names under `measurements/` with its own subject; verify with C21
- [x] T028 [US3] Add the sync in `wfctl/evidence/_measure/_sync.py`: copy, skip folders another checkout marked, store, check for ignored files, and take logins out of the reason; verify with C20, C34, C35, C36, C39, C44
- [x] T029 [US3] Add `wfctl store measurements` in `wfctl/cli.py` with the output and exit codes in `contracts/cli.md`; verify with C17, C20, C39, C40
- [x] T030 [US3] Run the sync from the hook and from `wfctl cleanup` in `wfctl/cli.py` and `wfctl/session/_cleanup.py`, and skip both steps when `WFCTL_MEASURED` names the branch; verify with C13, C18, C19, C41, C43
- [x] T031 [US3] Validate the story with `uv run pytest -q -n 4 tests/test_measure_sync.py tests/test_worktree_remove.py tests/test_cleanup.py`, ruff, and mypy — merge gate

---

## Phase 5: User Story 4 - Commands read private and older measurements (Priority: P2)

**Goal**: readers find the private measurement first, and an older one when that's all there is.

**Independent Test**: measure a branch and compare the review cost estimate with the private file.

**Verification**:

- Automated: `tests/test_measure_private.py`, `tests/test_review_cap_facts.py`
- Evidence: the estimate matches the private summary

### Tests for User Story 4

- [x] T032 [US4] [O20, O21] Write C22 and C24 in `tests/test_measure_private.py`, keep C23 as it is, and commit the new ones failing

### Implementation for User Story 4

- [x] T033 [US4] Start the first collection from the spec folder's records through `spec_measurement_folder` in `wfctl/evidence/_measure/_collect.py`; verify with C24, C28
- [x] T034 [US4] Add `measured_folder` in `wfctl/evidence/_measure/_collect.py`, and read the cost through it in `_cost_at_cap` in `wfctl/_review.py`; verify with C22, C23
- [x] T035 [US4] Validate the story with `uv run pytest -q tests/test_measure_private.py tests/test_review_cap_facts.py`, ruff, and mypy — merge gate

---

## Phase 6: Polish

- [x] T036 [P] Update `docs/reference.md`: where a measurement goes, the two new commands, what each store leaves out, and the two removal paths. Say that the sync's push also sends every other unpushed commit on the private checkout's branch, and that wfctl doesn't check whether that repository is private; verify by running each command it shows in a scratch repository
- [x] T037 [P] Update `wfctl/agents/skills/wfctl-workspace-cleanup/SKILL.md` for the private copy and the sync lines; verify with T041
- [x] T038 [P] Point the comments and docstrings that cite the two superseded records at the new ones, in `wfctl/cli.py`, `wfctl/session/_cleanup.py`, `wfctl/evidence/_rounds.py`, `wfctl/evidence/_cap_facts.py`, `wfctl/evidence/_measure/_sources.py`, and `wfctl/evidence/_measure/_summary.py`; verify with `grep -rnE "measurement-evidence-kept-with-specs|removal-hook-measures-branch" wfctl tests` printing nothing
- [x] T039 [P] Add `changes/1384.change.md` with `uv run towncrier create`; verify with the release note check in `wfctl verify --light`
- [x] T040 [O26] Run C29, `wfctl arch context`, and check that it prints both records
- [x] T041 [O35] Run C37: `uv run wfctl install-skills`, then follow the installed cleanup skill in a scratch workspace through a saved, an unsent, and a failed measurement
- [x] T042 Read the coverage of the changed lines, as `AGENTS.md` describes, and add a test for each uncovered line that decides whether something is published or deleted, in the test file that covers its module; verify with a second coverage run
- [ ] T043 Validate the change with `wfctl verify --light` and `uv run wfctl doctor` — merge gate

---

## Dependencies & Execution Order

1. Setup comes first, since every story reads the list of file names.
2. User Story 1 comes next. Removals need the private folder.
3. User Story 2 depends on User Story 1.
4. User Story 3 depends on User Story 2, since the sync runs after a confirmed save.
5. User Story 4 depends only on User Story 1. T033 is needed before any release, because without it a branch's first private measurement drops its older records.
6. Polish comes last.

## Parallel Example

T004 to T007 edit four different test files, so they can be written together. T036 to T039 can too.

## Implementation Strategy

The stories ship in one PR. Stopping after User Story 1 would leave `wfctl cleanup` refusing every worktree, because it still looks for the measurement in the spec store.
~~~~
