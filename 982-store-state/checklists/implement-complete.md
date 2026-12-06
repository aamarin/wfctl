Implementation complete: 2026-12-06

## Tasks at completion

~~~~markdown
# Tasks: Store the state dir when a worktree is removed

**Input**: Design documents in `/home/pfms/wfctl-specs/982-store-state/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/cli.md, test-plan.md

**Tests**: Every behavior change commits its failing test before the code that
makes it pass (`docs/architecture/testing-policy.md`). Each test task names the
test-plan obligations it carries as `[O…]`. A test task marked `Fails before`
in `test-plan.md` is run once and seen failing before its implementation task
starts. The git call order is `research.md §R3`, which supersedes the shorter
summary in `plan.md`.

**Organization**: grouped by user story. The store's core lives in the
Foundational phase because all three stories call it.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: can run in parallel (different files, no dependency on an incomplete task)
- **[Story]**: the user story from `spec.md`

## Phase 1: Setup

**Purpose**: make the four spec store helpers public, with no behavior change.

- [x] T001 Rename `_quiet_env`, `_NETWORK_TIMEOUT`, `_Git`, and `_check_remote` in `wfctl/_spec_store.py` to `quiet_env`, `NETWORK_TIMEOUT`, `Git`, and `check_remote`, updating every call site and docstring there (research R2); verify with `uv run pytest -q tests/test_spec_store.py`
- [x] T002 Update the five `_check_remote` references in `tests/test_spec_store.py`, the patch target in `tests/conftest.py` to `wfctl._spec_store.check_remote`, the fixture's docstring, the guard message ("a store in this test", naming `WFCTL_STATE_DIR` beside `WFCTL_SPEC_DIR`), and the `real_remote` marker description in `pyproject.toml` [O34]; verify with `uv run pytest -q tests/test_spec_store.py tests/test_worktree_remove.py`
- [x] T003 Validate Setup with `uv run ruff check wfctl/ tests/`, `uv run mypy`, and `uv run python .github/scripts/check_imports.py` — merge gate

**Checkpoint**: the spec store suite passes unchanged under the new names.

## Phase 2: Foundational

**Purpose**: the module, its result type, the test guard, and the store's core path, which every story calls.

- [x] T004 Create `wfctl/session/_state_store.py` with `Outcome` (thirteen values), `FAILED`, `StateStoreResult` with `exit_code` (data-model.md), a no-op `check_repo(top: str) -> None`, and `report_line(result) -> list[str]` returning FR-004's lines including the `N unpushed commits` form and `busy`'s second line; re-export `store_state` and `report_line` from `wfctl/session/__init__.py`; verify with T005
- [x] T005 [P] Write `tests/test_state_store.py::test_every_outcome_has_its_line_and_exit_code`, parametrized over all thirteen outcomes, asserting `report_line` and `exit_code` against FR-004's table [O1, O2, O5, O6, O9, O10, O13, O14, O15, O27, O28, O29, O35, O36, O39]
- [x] T006 Add the autouse fixture `_no_real_state_repo` to `tests/conftest.py`, replacing `wfctl.session._state_store.check_repo` with one that fails the test when `top` isn't under `tmp_path`, and register the `real_state_repo` marker in `pyproject.toml` (research R7)
- [x] T007 [P] Write `tests/test_state_store.py::test_a_state_repo_outside_tmp_path_fails_the_test_before_any_commit` (C23) and `::test_a_remote_outside_tmp_path_fails_through_the_remote_guard` (C22), both expected to fail the test via `pytest.raises(pytest.fail.Exception)` [O20, O21]
- [x] T008 Write the shared fixtures in `tests/test_state_store.py`: a bare remote and a clone under `tmp_path`, `WFCTL_STATE_DIR` pinned to the clone, and a helper that reads the remote's log
- [x] T009 Write `tests/test_state_store.py::test_changed_files_in_two_folders_and_an_untracked_file_are_committed_and_pushed` (C9) [O6, O7]
- [x] T010 Implement `store_state(repo_root, branch)` in `wfctl/session/_state_store.py` for the happy path of research R3: the start folder (R1) and its top folder (step 1), `check_repo` (step 5), `git add -A`, the count, the commit with R6's message (step 6), the upstream from config (step 7), the local unpushed count (step 8), `check_remote`, fetch, and push (steps 9 and 11). The allowed-folder comparison (step 2) is T017's; verify with T009 and T005
- [x] T011 Validate Foundational with `uv run pytest -q tests/test_state_store.py tests/test_spec_store.py` and `uv run mypy` — merge gate

**Checkpoint**: a clean store commits and pushes in a fixture repository.

## Phase 3: User Story 3 - wfctl never commits in a repository it doesn't own (Priority: P1)

**Goal**: commit only when the top folder is the state dir or `$XDG_STATE_HOME/wfctl` (FR-002).

**Independent Test**: a state dir inside a repository at a fake `$HOME` leaves that repository's `HEAD` and index unchanged.

### Verification

- `uv run pytest -q tests/test_state_store.py -k "own or repository or pinned or symlink or sibling"`

### Tests

- [x] T012 [P] [US3] Write `tests/test_state_store.py::test_a_plain_folder_prints_the_not_a_repository_line` (C1), parametrized with a pinned folder that doesn't exist [O1]
- [x] T013 [P] [US3] Write `tests/test_state_store.py::test_a_state_dir_inside_someone_elses_repository_is_left_alone` (C2), `::test_an_empty_dot_git_folder_inside_an_outer_repository_is_refused` (C3), and `::test_a_sibling_folder_starting_with_wfctl_is_refused` (C4), each asserting the outer `HEAD` and index are unchanged [O2]
- [x] T014 [P] [US3] Write `tests/test_state_store.py::test_a_repository_rooted_at_the_state_dir_commits_even_through_a_symlink` (C5) and `::test_a_repository_rooted_at_xdg_wfctl_commits_with_xdg_set_and_unset` (C6) [O3]
- [x] T015 [P] [US3] Write `tests/test_state_store.py::test_a_pinned_state_dir_below_xdg_wfctl_is_refused` (C7) [O4]
- [x] T016 [P] [US3] Write `tests/test_state_store.py::test_a_repository_git_refuses_to_open_is_not_read_as_no_repository` (C37) [O38]

### Implementation

- [x] T017 [US3] Implement the start folder and the ownership check in `wfctl/session/_state_store.py` (research R1, R3 steps 1 - 2): `realpath` equality against the allowed folders, a missing start folder as `not_repo`, and a git refusal other than "not a git repository" as `commit_failed`; verify with T012 - T016
- [x] T018 [US3] Validate User Story 3 with `uv run pytest -q tests/test_state_store.py` — merge gate

**Checkpoint**: no fixture outside an allowed top folder gains a commit.

## Phase 4: User Story 1 - Removing a worktree backs up its last session state (Priority: P1)

**Goal**: the removal hook stores the state as its last step and never stops a removal over it (FR-009).

**Independent Test**: `wfctl worktree-remove` with a state repository and a bare remote leaves a remote commit holding the span event.

### Verification

- `uv run pytest -q tests/test_worktree_remove.py`
- The quickstart walkthrough (C25), run once before the PR

### Tests

- [x] T019 [P] [US1] Write `tests/test_worktree_remove.py::test_removal_stores_the_state_after_the_span_event` (C19) [O17]
- [x] T020 [P] [US1] Write `tests/test_worktree_remove.py::test_no_store_outcome_changes_the_removals_exit_code`, parametrized over every outcome with `store_state` patched to return it (C20) [O18]
- [x] T021 [P] [US1] Write `tests/test_worktree_remove.py::test_a_store_that_raises_warns_and_the_removal_goes_on` (C30) [O31]
- [x] T022 [P] [US1] Write `tests/test_worktree_remove.py::test_the_catch_all_still_stores_the_state` (C31) [O32]

### Implementation

- [x] T023 [US1] Add `_store_state_at_removal(repo_root, branch)` to `wfctl/cli.py` and call it after both `_record_span` calls in `worktree_remove_cmd`, printing with `_print_plain` and catching `Exception` only (research R5); verify with T019 - T022
- [x] T024 [US1] Confirm `.workmux.yaml` and `wfctl/install/_workmux.py` are unchanged with `git diff --stat main -- .workmux.yaml wfctl/install/_workmux.py` and run `uv run pytest -q tests/test_workmux.py` (C21) [O19]
- [x] T025 [US1] Validate User Story 1 with `uv run pytest -q tests/test_worktree_remove.py tests/test_workmux.py` — merge gate

**Checkpoint**: removal backs up the state and still goes ahead on every outcome.

## Phase 5: User Story 2 - The user stores the state on demand (Priority: P2)

**Goal**: `wfctl store state` reports every outcome in FR-004 with its exit code.

**Independent Test**: each outcome in FR-004, run against a fixture repository, prints its line and exits with its code.

### Verification

- `uv run pytest -q tests/test_state_store.py`

### Tests

- [x] T026 [P] [US2] Write `tests/test_state_store.py::test_store_is_listed_under_store_help` (C26) [O26]
- [x] T027 [P] [US2] Write `tests/test_state_store.py::test_nothing_changed_prints_the_up_to_date_line` (C8) and `::test_nothing_unpushed_makes_no_network_call` (C36) [O5, O37]
- [x] T028 [P] [US2] Write `tests/test_state_store.py::test_an_earlier_unpushed_commit_is_pushed_and_says_so` (C10) [O8, O27]
- [x] T029 [P] [US2] Write `tests/test_state_store.py::test_a_branch_with_no_upstream_commits_and_warns` (C11) and `::test_a_clone_of_an_empty_remote_pushes_its_first_commit` (C38), and `::test_no_upstream_and_nothing_to_push_says_nothing_is_waiting` (C40) [O9, O38, O40]
- [x] T030 [P] [US2] Write `tests/test_state_store.py::test_an_unreachable_remote_prints_the_push_failed_line` (C12), `::test_every_git_call_runs_without_a_prompt_and_network_calls_time_out` (C13), `::test_a_push_that_times_out_is_a_failed_push` (C32), `::test_a_translated_git_still_reads_as_no_repository` (C41), and `::test_a_failure_after_the_commit_is_a_failed_push` (C42) [O10, O11, O22, O33, O41, O42]
- [x] T031 [P] [US2] Write `tests/test_state_store.py::test_a_remote_change_to_another_file_is_rebased_and_pushed` (C14) and `::test_two_clones_appending_one_jsonl_keep_both_lines` (C18) [O12, O16]
- [x] T032 [P] [US2] Write `tests/test_state_store.py::test_a_conflicting_remote_edit_aborts_the_rebase` (C15) and `::test_a_rebase_stopped_for_another_reason_is_aborted` (C35) [O13, O36]
- [x] T033 [P] [US2] Write `tests/test_state_store.py::test_an_unfinished_rebase_or_merge_is_left_as_found` (C16) and `::test_a_detached_head_is_left_as_found` (C28) [O14, O29]
- [x] T034 [P] [US2] Write `tests/test_state_store.py::test_a_rejected_commit_prints_gits_message` (C17), `::test_a_held_index_lock_prints_the_busy_line` (C27), and `::test_the_busy_line_names_the_lock_file` (C39) [O15, O28, O39]
- [x] T035 [P] [US2] Write `tests/test_state_store.py::test_each_failure_with_only_earlier_commits_uses_the_unpushed_form` (C34) [O35]
- [x] T036 [P] [US2] Write `tests/test_state_store.py::test_no_branch_and_no_host_fall_back_in_the_commit_message` (C29) [O30]

### Implementation

- [x] T037 [US2] Add `@store_app.command("state")` `store_state_cmd` to `wfctl/cli.py`, reading the checkout with `get_repo_root()` and treating its `SystemExit` as no checkout, printing `report_line` with `_print_plain`, and exiting with `exit_code`; verify with T026
- [x] T038 [US2] Implement the remaining outcomes in `wfctl/session/_state_store.py`: the in-progress and detached checks (R3 steps 3 - 4, `--git-path` joined onto the top folder), the no-network `up_to_date` (step 8), the rebase with abort and abort check (step 10), the failure order (`busy`, `push_failed` including failures after the commit, `commit_failed`), `LC_ALL=C` on the state store's `Git` env, the lock file path (R4), the timeout reason, the no-upstream counts (R3 step 8), and R6's fallbacks; verify with T027 - T036
- [x] T039 [US2] Validate User Story 2 with `uv run pytest -q tests/test_state_store.py` — merge gate

**Checkpoint**: every FR-004 row has a passing case.

## Phase 6: Polish & Cross-Cutting Concerns

- [x] T040 Write the release note with `uv run towncrier create 982.addition.md --content "..."` in `changes/982.addition.md`, saying what a wfctl user notices; verify with `uv run wfctl verify --light`
- [x] T041 Run the quickstart walkthrough in `/home/pfms/wfctl-specs/982-store-state/quickstart.md` with a temporary state repository and a bare remote, and record the result for the PR body's Test Details (C25) [O25]
  - Result (2026-12-06, run by the user with the branch's wfctl installed): `workmux remove 982-e2e-check` printed `✓ committed 2 files in the state dir and pushed them to origin/main (0bb78b5)`. The remote's HEAD is `store state from <host> (982-e2e-check)` with `events.jsonl` and `note.txt`. A second `wfctl store state` printed `✓ state is stored; origin/main has everything`. With the state dir at `<state>/sub`, it printed the "a repository wfctl doesn't own" line and exited 0.
- [x] T042 Validate the whole change with `uv run wfctl verify` (pytest, ruff, mypy, release note, import check) and `uv run wfctl doctor` (C24) [O23, O24] — merge gate

## Dependencies & Execution Order

- Setup (T001 - T003) comes first, since the store imports the renamed helpers.
- Foundational (T004 - T011) blocks every story.
- US3 (T012 - T018) and US1 (T019 - T025) can run in parallel after Foundational, since they touch different files (`_state_store.py` ownership code and `cli.py`).
- US2 (T026 - T039) follows US3, since both edit `_state_store.py`'s early steps.
- Polish (T040 - T042) comes last.

Within each story, every test task is written and seen failing before its implementation task.

## Parallel Example

```text
After T011:
  US3 tests T012 - T016 in parallel, then T017
  US1 tests T019 - T022 in parallel, then T023
After T018:
  US2 tests T026 - T036 in parallel, then T037 and T038
```

## Implementation Strategy

1. MVP: Setup, Foundational, US3, and US1. The removal backs up the state, and
   never into a repository wfctl doesn't own.
2. Then US2, which fills in every remaining outcome and the standalone command.
3. Then Polish, with the full `wfctl verify` once before the PR.
~~~~
