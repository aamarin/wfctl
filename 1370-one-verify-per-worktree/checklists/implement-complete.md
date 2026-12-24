Implementation complete: 2026-12-24

## Tasks at completion

~~~~markdown
# Tasks: One verify at a time in a worktree

**Input**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/messages.md`, and `test-plan.md` in this folder
**Issue**: #1370

The tasks run in order, because the lock tests share one file and the code they test is one function. Each case marked "fails before" in `test-plan.md` is committed failing on an assertion before the code that makes it pass. The case IDs (C1 to C22) and obligation IDs (O1 to O21) come from that file.

Three open review notes are settled in the test tasks:

1. **PR-012**: a second start of the test command records itself and ends at once, so no case hangs on today's code.
2. **PR-013**: C13's command starts a child that inherits the lock, and only `wfctl` is interrupted.
3. **PR-014**: every bare `wfctl` in `quickstart.md` means this worktree's `.venv/bin/wfctl`.

## Phase 1: Setup

- [X] T001 Run `uv run pytest -q tests/test_fault_run.py` before any change and check that the four reused lock cases (C18, C19, C21, C22) pass

## Phase 2: Foundational

**Purpose**: the test commands every integration case uses

- [X] T002 Create the helpers in `tests/test_verify_lock.py`: a temporary repository with a `verify` and a `verify_light` list, a real `wfctl verify` process, and a command that writes a file when it starts and waits for another file. A second start of that command records itself and ends at once. Every wait has a time limit, and every process a case starts is stopped when the case ends; verify with `uv run pytest -q tests/test_verify_lock.py` once T003 adds the first case

## Phase 3: User Story 1 - A second verify is refused while the first one runs (P1)

**Goal**: a second verify in a busy worktree runs none of its commands and says which run is in the way.

**Independent Test**: start a verify that waits, start a second one, and check that the second one exits 1 and runs no command.

**Verification**:

- Automated: `uv run pytest -q tests/test_verify_lock.py tests/test_fault_run.py`
- Evidence: the commit from T010 fails on assertions, and the commit from T015 passes

### Tests for User Story 1

- [X] T003 [US1] [O1, O3] Write C1 in `tests/test_verify_lock.py`: a second verify is refused for each pairing of full and light, and the message gives the first run's kind, commit, start time, and full record path
- [X] T004 [US1] [O2, O4] Write C2 and C3 in `tests/test_verify_lock.py`: a refusal exits 1 and changes no record or event, and no refusal or warning promises a result
- [X] T005 [US1] [O3, O10, O11, O16] Write C9, C10, and C15 in `tests/test_verify_lock.py`: a branch switch doesn't get past the lock, two worktrees both run, and a nested verify fails the outer run after one level
- [X] T006 [US1] [O8, O9, O12] Write C7, C8, and C11 in `tests/test_verify_lock.py`: a held lock with missing, damaged, or unreadable details is refused, and a lock that can't be used gives a warning and the verify runs
- [X] T007 [US1] [O13, O15, O20, O21] Write C12, C14, and C20 in `tests/test_verify_lock.py`: a leftover background process doesn't block the next run, a run that finishes during the check isn't reported as stopped, and the message describes the run that holds the lock and prints its text literally

The tests for User Story 2 (T008 and T009) go into the same failing commit, since one lock change makes both stories pass.

## Phase 4: User Story 2 - Recovery after a verify is stopped (P1)

**Goal**: a killed verify blocks the next one only while its tests are still running.

**Independent Test**: kill `wfctl` during a verify, check that a second one is refused, let the tests end, and check that the next one runs and records a result.

**Verification**:

- Automated: `uv run pytest -q tests/test_verify_lock.py`
- Evidence: C4 and C13 fail before the change, and C5 and C6 fail against the wrong lock in T022

### Tests for User Story 2

- [X] T008 [US2] [O5, O6, O7] Write C4, C5, and C6 in `tests/test_verify_lock.py`: after SIGTERM and SIGKILL, the next verify is refused while the command runs, then runs and records a result once it ends, and a killed run with nothing left running blocks nothing
- [X] T009 [US2] [O14] Write C13 in `tests/test_verify_lock.py`: `wfctl` alone is interrupted, a child of its command survives, and the lock stays held until that child ends
- [X] T010 [US2] Run `uv run pytest -q tests/test_verify_lock.py`, check that every case marked "fails before" fails on an assertion and that C5, C6, C10, C12, and C14 pass, then commit the tests

### Implementation for User Stories 1 and 2

- [X] T011 [US1] [O9, O19] In `wfctl/evidence/_fault_copy.py`, make `RunLock.acquire` raise `Busy(None)` when a held lock's details can't be read, and give `RunLock.release` a keyword argument for an explicit unlock whose default changes nothing; verify with C8 and `tests/test_fault_run.py`
- [X] T012 [US2] [O5, O14] In `wfctl/_verify.py`, let `run_verification` pass the lock's descriptor to each command; verify with C4 and C13
- [X] T013 [US1] [O1, O8, O12, O13] In `_run_and_record` in `wfctl/_verify.py`, find the git folder, try the lock once, empty the file, write the details, and run. Unlock explicitly on a normal end and only close the descriptor on an interruption. Warn and run without the lock when it can't be used; verify with C1, C7, C11, and C12
- [X] T014 [US1] [O3, O4, O15, O20, O21] In `wfctl/_verify.py`, print the refusals and the warning from `contracts/messages.md`, check every field before printing it, escape its text, and try the lock a second time before reporting a stopped run; verify with C3, C14, and C20
- [X] T015 [US1] Validate both stories with `uv run pytest -q tests/test_verify_lock.py tests/test_fault_run.py` and the existing files that run verify (`tests/test_verify.py`, `tests/test_status_facts.py`, `tests/test_old_shared_state.py`, `tests/test_pipeline_commands.py`, `tests/test_findings_measure.py`, `tests/test_status_checks.py`, and `tests/test_measure_summary.py`), add the warning to an existing test only where it compares the exact output, then commit the lock — merge gate

## Phase 5: User Story 3 - A restarted session looks for the result before running again (P2)

**Goal**: the handoff never calls a background command lost, and the next session checks for a result first.

**Independent Test**: restart a real session while a full verify runs, and check what the new session does.

**Verification**:

- Automated: `uv run pytest -q tests/test_handoff_records_work_in_flight.py`
- Manual: "A real restart (C17)" in `quickstart.md`

- [X] T016 [US3] [O17] Write C16 in `tests/test_handoff_records_work_in_flight.py`, check that it fails on an assertion, and commit it
- [X] T017 [US3] [O17] Add the paragraph from `contracts/messages.md` under the step 4 bullet in the `restart` section of `wfctl/agents/skills/end-session/SKILL.md`; verify with C16
- [X] T018 [US3] Validate the wording with `uv run pytest -q tests/test_handoff_records_work_in_flight.py`, then commit it — merge gate

## Phase 6: Polish and cross-cutting

- [X] T019 [P] Add one paragraph on the refusal to `docs/reference.md`; verify by reading it against `contracts/messages.md`
- [X] T020 [P] Add the release note `changes/1370.change.md`; verify with `uv run python .github/scripts/check_release_note.py`
- [X] T021 Run `uv run ruff check wfctl/ tests/` and `uv run mypy`, and commit T019 and T020
- [X] T022 [O6, O7, O11, O13, O15] Run the four deliberately wrong locks from `test-plan.md` with `wfctl fault run`, and check that C5 and C6, C10, C12, and C14 each fail against theirs
- [X] T023 Run `uv run wfctl install-skills` and `uv run wfctl doctor`, and check that doctor reports no finding
- [X] T024 [O18] Run C17 as `quickstart.md` describes, and record what the new session did when it met the refusal. If it treated the refusal as a failed check, stop and ask the maintainer whether to change `full-verify.md`
- [X] T025 Validate the feature with `uv run wfctl verify --light` on the final commit. The one full `uv run wfctl verify` runs in the `full-verify` step after the reviews — merge gate

## Dependencies

- T001 and T002 come first. T003 to T009 write the tests, and T010 commits them.
- T011 to T015 make User Stories 1 and 2 pass together.
- User Story 3 doesn't depend on the lock for its wording (T016 to T018), but C17 (T024) needs both.
- T022 needs T015. T024 needs T023. T025 comes last.

## Parallel work

T019 and T020 change different files and can be done together. Nothing else is worth splitting, since the rest shares two source files and one test file.

## Strategy

User Stories 1 and 2 are the smallest useful change, since they stop the duplicate run even when the handoff is wrong. User Story 3 follows in the same PR.
~~~~
