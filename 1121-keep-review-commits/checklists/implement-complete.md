Implementation complete: 2026-12-15

## Tasks at completion

~~~~markdown
# Tasks: Keep review commits when a worktree is removed

**Input**: Design documents from `/home/pfms/wfctl-specs/1121-keep-review-commits/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/removal-output.md, test-plan.md

**Tests**: Each test task names the obligations it carries from `test-plan.md`, and commits its cases failing before the code, as `testing-policy.md` requires. Every test uses throwaway repositories, with `XDG_STATE_HOME` in a throwaway folder. No test removes a real worktree.

**Organization**: One new module, `wfctl/evidence/_kept_heads.py`, does the work. The three stories build it up in order, and all of them are P1, so the PR needs all three.

## What changed since the plan

On 2026-12-15, #1175 had already committed the shared functions on its own branch (`d8acf305` and `3f8d0117`), including the fix for inherited Git variables and the time limit (PR-067). It hadn't opened a PR. `plan.md` covers both merge orders, so it doesn't change. T001 finds out which one applies, and this branch never writes a second version.

## Review findings handled here

| Finding | Task | Why |
| --- | --- | --- |
| PR-064, a state folder pinned onto an existing bundle | T026, T027 | FR-018: the next store could push that bundle |
| PR-065, two cases need #1175's store | T028 | FR-018: each case needs someone to write it |
| PR-066, the list can call a kept commit missing | T018, T021 | FR-007: the list has to be right |
| PR-067, the shared check and inherited variables | T003, T004 | FR-019 and FR-014, shared with #1175 as O63 |
| PR-068, a bundle shared by unrelated projects | T030 | FR-023: the docs say what a restore needs |
| PR-007, PR-008, PR-009, PR-037 | T018, T011 | Four supplemental cases, recorded under `Implementation` in `test-plan.md` |

## Phase 1: Setup

- [X] T001 Find out whether #1175 has merged, with `git fetch origin` and `git log origin/main --oneline -- wfctl/core/_private.py`. Merge `origin/main` into this branch either way, and run `uv run mypy`. Write the answer under `Implementation` in `test-plan.md`
- [X] T002 Keep every test out of the real private folder, with a fixture in `tests/conftest.py`. If #1175 hasn't merged, take the fixture from its commit `8c35a92e`. Verify with `uv run pytest -q tests/test_worktree_remove.py`

## Phase 2: Foundational

**Purpose**: The shared functions that find the private folder and refuse an unsafe one. Every story writes through them, so no version of this branch can write a bundle to a folder that syncs.

- [X] T003 [O59, O60, O63] Write C61, C62, and C66 in `tests/test_private.py`. C66 is the integration obligation shared with #1175, so it stays in this branch even if #1175 merges first. If the functions are already on `main`, run the cases against them, and record that they passed on the first run. Otherwise, commit them failing
- [X] T004 Provide `private_dir` and `open_private_folder` in `wfctl/core/_private.py`, exported from `wfctl/core/__init__.py`. If #1175 hasn't merged, take both functions and what they call from its branch unchanged, and leave out its checkout IDs and its sync setting. Verify with T003's cases. #1175's writer function takes the folder, the state folder, and the time limit, and not the file's name as `plan.md` describes. The answer is the same, since Git also refuses a folder that holds a tracked file (checked with Git 2.43.0)
- [X] T005 Give `PrivateFolderRefused` in `wfctl/core/_private.py` a `code` of `inside-state-repo`, `not-ignored`, or `timed-out`, so this feature reads a reason without matching on the message. Agree it with the #1175 session first, and skip it if they've added one. Verify with C62 and C66 in `tests/test_private.py`
- [X] T006 Validate the phase with `uv run ruff check wfctl/ tests/ && uv run mypy && uv run python .github/scripts/check_imports.py && uv run pytest -q tests/test_private.py` — merge gate

---

## Phase 3: User Story 1 - Read a commit a review saw after its worktree is gone (Priority: P1)

**Goal**: Removing a worktree leaves a bundle that restores every discarded review head in a fresh clone, and no later or overlapping removal loses one.

**Independent Test**: Rewrite a reviewed commit, remove the worktree, and restore the bundle in a fresh clone that never had the commit.

**Verification**:

- Automated: `uv run pytest -q tests/test_kept_heads.py tests/test_worktree_remove.py`
- Evidence: each kept head checks out at its original SHA in the fresh clone

### Tests for User Story 1

- [X] T007 [US1] [O1, O2, O3, O4, O5, O6, O7, O33, O39] Write C1 to C6 and C33 in `tests/test_kept_heads.py`. Commit them failing, except C4, which passes before the change. Call `keep_review_heads` directly, and run C1 through the removal hook as well, which passes only after T016
- [X] T008 [US1] [O8, O9, O34, O35, O36, O37] Write C7, C8, C9, C30, C31, C34, and C47 in `tests/test_kept_heads.py`, for a second removal and a replacement that fails. Commit them failing
- [X] T009 [US1] [O61, O62] Write C63, C64, and C65 in `tests/test_kept_heads.py`, for checkouts that share a folder and removals that overlap. Check that C64's second run fails on code that reads the bundle again only when one has appeared. Commit them failing
- [X] T010 [US1] [O32, O44, O46] Write C17 and C29 in `tests/test_kept_heads.py`, and have C7 and C17 check that the throwaway temporary folder is empty afterward. Commit them failing
- [X] T011 [US1] [O24, O43] Write C21 in `tests/test_kept_heads.py`, with a supplemental run that inherits a `GIT_DIR` naming another clone (PR-008). C21 passes before the change

### Implementation for User Story 1

- [X] T012 [US1] Add `wfctl/evidence/_kept_heads.py` with its one Git helper and `plan.md` steps 1 to 3 and 5: read the heads, find `main` on the remote with `trunk_refs()`, open the temporary repository, and sort the heads. Export `keep_review_heads` from `wfctl/evidence/__init__.py` as a name that loads on first use. C5, C6, and C29 cover it, and pass once T015 is done
- [X] T013 [US1] Add steps 4 and 6 in `wfctl/evidence/_kept_heads.py`: read the old bundle with `git bundle unbundle`, and stop if there's nothing new. C9 and C31 cover it, and pass once T015 is done
- [X] T014 [US1] Add steps 7 to 9 in `wfctl/evidence/_kept_heads.py`: call `open_private_folder` on the bundle's own folder, take the lock, go back to step 4 if the bundle's bytes changed, then write, check, and replace the bundle. Call `open_private_folder` again right before `os.replace`. Verify with the bundle checks in C1, C34, and C47. The other cases also read the list, so they pass once T015 is done
- [X] T015 [US1] Write the list in step 10 with `write_atomic`, in the shape `data-model.md` gives, with `needs` read from the header of the bundle that's in place. Hold the lock until the list is written. Verify with every case in T007 to T011 except C1's run through the hook
- [X] T016 [US1] Add `_keep_review_heads` to `wfctl/cli.py`, and call it after `_record_span` and before `_store_state_at_removal`, on the normal path and in the catch-all. It catches `Exception` and prints one warning. Verify with C1 and every existing test in `tests/test_worktree_remove.py` (O23)
- [X] T017 [US1] Validate the story with the command above, then `uv run mypy` and `uv run python .github/scripts/check_imports.py` — merge gate

---

## Phase 4: User Story 2 - Tell a lost commit from one that was never there (Priority: P1)

**Goal**: The list and the printed lines say what happened to each head, and no failure stops a removal.

**Independent Test**: Remove a worktree whose review records name one commit that exists and one that doesn't, and read the list.

**Verification**:

- Automated: `uv run pytest -q tests/test_kept_heads.py tests/test_worktree_remove.py`
- Evidence: each head is in the list once with one state, and every failure prints its reason and exits 0

### Tests for User Story 2

- [X] T018 [US2] [O10, O11, O12, O13, O18, O45, O49, O58] Write C10, C11, C12, C16, C40, C44, and C60 in `tests/test_kept_heads.py`. Add three supplemental cases: a run record that's valid JSON but not an object (PR-009), a list that isn't text while a head is missing (PR-037), and a removal with nothing to keep that writes its list after an overlapping one kept a head, where the list still gives that head as kept (PR-066). Commit them failing
- [X] T019 [US2] [O14, O15, O16, O17, O20] Write C13, C14, and C15 in `tests/test_kept_heads.py`. Extend C17 to check the `timed-out` code and its printed line (PR-007). Commit them failing
- [X] T020 [US2] [O19, O21, O22, O38] Write C18, C19, and C32 in `tests/test_worktree_remove.py`, and have C13 and C17 check the exit code. Commit them failing, except C18, which passes before the change

### Implementation for User Story 2

- [X] T021 [US2] Finish the states and reason codes in `wfctl/evidence/_kept_heads.py`, including `bundle-elsewhere` and `bundle-in-use`. Right before writing the list, read the heads of the bundle in place again, and give each one that's there as kept. Verify with C10, C13, C16, C40, C44, C60, and T018's supplemental cases
- [X] T022 [US2] Add `kept_heads_lines` to `wfctl/evidence/_kept_heads.py`, with the lines in `contracts/removal-output.md`, export it, and print its result in `wfctl/cli.py`. It reads only the result value. Verify with C15 and C32
- [X] T023 [US2] Validate the story with the command above, then `uv run mypy` — merge gate

---

## Phase 5: User Story 3 - Keep discarded work private (Priority: P1)

**Goal**: No sync wfctl runs sends a bundle, in any supported setup.

**Independent Test**: Make the state folder a repository with a remote, remove a worktree with a discarded commit, and read what reached the remote.

**Verification**:

- Automated: `uv run pytest -q tests/test_kept_heads.py tests/test_private.py tests/test_state_store.py`
- Evidence: the remote has the list and no bundle, and every caught form in the threat model has a passing case or is named in the PR as waiting on #1175

### Tests for User Story 3

- [X] T024 [US3] [O25, O26, O27, O28, O29] Write C22 to C26 in `tests/test_kept_heads.py`. Phase 3 already writes through the safe path, so they may pass on the first run. If one does, show that it fails with the check it covers removed, and record that under `Implementation` in `test-plan.md`
- [X] T025 [US3] [O55] Write C57 in `tests/test_kept_heads.py`, one run for each setup it lists, recorded the same way as T024
- [X] T026 [US3] If #1175 has merged, add supplemental cases in `tests/test_kept_heads.py` for `is_review_bundle`: the bundle and a partial copy at the usual path, and both at the top of a repository pinned to `kept-review-heads/` itself (PR-064). Commit them failing. If it hasn't, record under `Implementation` in `test-plan.md` that the cases go with the function, in #1175

### Implementation for User Story 3

- [X] T027 [US3] If #1175 has merged, add `is_review_bundle` to `wfctl/evidence/_kept_heads.py`, export it, and call it from `_is_protected` in `wfctl/session/_state_store.py`. That line is the only change this branch makes to the store, as `plan.md` § Keeping bundles outside the state repository says for the branch that merges second. If #1175 hasn't merged, add neither, since nothing here would call the function, and confirm that its T045 has both patterns. Verify with T026's cases and `uv run python .github/scripts/check_imports.py`
- [X] T028 [US3] [O56, O57] If #1175 has merged, write C58 and C59 in `tests/test_kept_heads.py`, with a run of C59 where the state folder is pinned onto a bundle that's already there (PR-064). If it hasn't, confirm that #1175's C14 and T045 cover both, and record each case under `Implementation` in `test-plan.md` as waiting on #1175. The PR body then names both as not yet shown
- [X] T029 [US3] Validate the story with the command above, then compare each caught form in `docs/architecture/review-commits-kept-in-bundle.md` with its case — merge gate

---

## Phase 6: Polish & Cross-Cutting Concerns

- [X] T030 [P] Add a section on kept review commits to `docs/reference.md`: where the bundle is, how to restore it, what Git prints when a commit is missing, and that it can hold sensitive work. Say that if two unrelated projects share a folder name, a restore can need a clone of the other project (PR-068). Update the `hook` row in the command table. Verify with C27 in T032
- [X] T031 [P] Add `changes/1121.addition.md` with `uv run towncrier create 1121.addition.md --content "..."`. Verify with the release note check in `uv run wfctl verify --light`
- [X] T032 [O30, O31] Run the walkthroughs C27 and C28 in throwaway repositories, following `quickstart.md`, and keep the output and the time for the PR body
- [ ] T033 Validate the change with `uv run wfctl verify --light`, `uv run wfctl check config`, and `uv run wfctl doctor` — merge gate

---

## Dependencies & Execution Order

1. Setup, then Foundational. T001 decides how T002 to T005, T027, and T028 run.
2. User Story 1 needs Foundational.
3. User Story 2 needs User Story 1, since it finishes the same module and list.
4. User Story 3's tests need User Story 1. T027 and T028 also depend on whether #1175 has merged.
5. Polish needs all three stories, since the docs quote the printed lines.

**O63 is shared with #1175.** Whichever branch merges first shows C66's outcome, and the other one keeps it passing. Run `tests/test_private.py` again after any merge of `origin/main` that changes `wfctl/core/_private.py`.

### Parallel Opportunities

Few tasks can run at once, because the stories share one module and one test file. T030 and T031 change different files and can run together:

```bash
Task: "Add the section on kept review commits to docs/reference.md"
Task: "Add changes/1121.addition.md"
```

## Implementation Strategy

1. Finish Setup and Foundational, so no code can write a bundle to a folder that syncs.
2. Finish User Story 1 and stop to check a restore in a fresh clone. This is the smallest version that works, but it doesn't ship alone.
3. Add User Stories 2 and 3, and then the docs and the release note.

Commit after each task, with the failing tests in their own commit. Deciding how many PRs this becomes belongs to `/speckit.decompose`.
~~~~
