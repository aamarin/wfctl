Implementation complete: 2026-12-13

## Tasks at completion

~~~~markdown
# Tasks: The next session says when the handoff wasn't refreshed

**Input**: plan.md, spec.md, data-model.md, contracts/cli.md, research.md, quickstart.md, test-plan.md in this folder
**Design record**: docs/architecture/design/354-end-records-the-handoff-hash.md (followed, not reversed)

Each test task is committed failing before the code that makes it pass, where
its case is marked `yes` under `Fails before` in test-plan.md.

## Phase 1: Setup

- [x] T001 Create tests/test_stale_handoff.py with the fixtures the session tests use (`storyctl_dir`, the CLI runner, `NO_COLOR` pinned) and a helper that runs `wfctl start`, writes or leaves the handoff, runs `wfctl end`, and runs `wfctl start` again; verify with `uv run pytest -q tests/test_stale_handoff.py` collecting with no error

## Phase 2: Foundational

- [x] T002 Write failing tests [O1, O2, O3] for `handoff_digest` and the shared heading constant (C9, C17) in tests/test_stale_handoff.py; verify with `uv run pytest -q tests/test_stale_handoff.py` failing on the missing behavior
- [x] T003 Add `RESTART_NOTE_HEADING` and `handoff_digest` to wfctl/session/_session.py, and have `amend_summary_for_late_events` in wfctl/session/_restart.py import the heading inside the function; verify with T002's tests and tests/test_restart_hook_cli.py::test_a_push_recorded_after_the_handoff_is_folded_in_before_the_clear (C24)
- [x] T004 Write failing tests [O11] for `last_stop_event` agreeing with `last_stop` (C16) and skipping another branch's stop (C12) in tests/test_stale_handoff.py; verify with `uv run pytest -q tests/test_stale_handoff.py` failing on the missing behavior
- [x] T005 Add `last_stop_event` to wfctl/evidence/_events.py, rewrite `last_stop` to read through it, and export it from wfctl/evidence/__init__.py; verify with T004's tests and `uv run pytest -q tests/test_session_stopped_not_finished.py`

## Phase 3: User Story 1, the next session warns about an unrefreshed handoff (P1)

**Goal**: `wfctl start` prints the stale line when the last stop kept a handoff nobody changed since.
**Independent Test**: `end` over an existing handoff, leave it, `start` prints the line with the stop's time.

**Verification**: tests/test_stale_handoff.py cases C1, C3, C8, C10, C18, C19, C2; C13 walkthrough.

- [x] T006 [US1] Write failing tests [O9] that `end` records `summary_written` and `summary_sha256` (C10) in tests/test_stale_handoff.py; verify with `uv run pytest -q tests/test_stale_handoff.py` failing on the missing fields
- [x] T007 [US1] Have `end` in wfctl/session/_session.py read the handoff after writing or keeping it and add `summary_written` and `summary_sha256` to its event, leaving the read unguarded until T013; verify with T006's tests
- [x] T008 [US1] Write failing tests [O1, O3, O8, O11, O15] for the stale line (C1, C3, C8, C18, C19) and the refreshed case [O2] (C2) in tests/test_stale_handoff.py; verify with `uv run pytest -q tests/test_stale_handoff.py` failing on the missing line
- [x] T009 [US1] Add `stale_handoff_since` to wfctl/session/_session.py per data-model.md § Staleness, and export it from wfctl/session/__init__.py; verify with T008's tests
- [x] T010 [US1] Add `_report_stale_handoff` to wfctl/cli.py and call it in `start_cmd` right after `_report_unfilled_in_flight`, printing the line in contracts/cli.md; verify with T008's tests

## Phase 4: User Story 2, the warning stays quiet when it has nothing true to say (P2)

**Goal**: no stale line in any quiet state.
**Independent Test**: each quiet case runs `start` and sees no stale line and exit 0.

**Verification**: tests/test_stale_handoff.py cases C4, C5, C6, C7, C15, C20, C22, C23, C25, C26.

- [x] T011 [US2] Write tests [O4, O5, O6, O7, O14, O17, O18] for the quiet states (C4, C5, C6, C7, C15, C20, C22, C23, C25, C26) in tests/test_stale_handoff.py; verify with `uv run pytest -q tests/test_stale_handoff.py` passing after T009 and T010

## Phase 5: User Story 3, stopping never fails because of the check (P3)

**Goal**: `end` records the stop whatever the handoff holds, and its output doesn't change.
**Independent Test**: `end` over invalid UTF-8 exits 0 and the stop is recorded.

**Verification**: tests/test_stale_handoff.py cases C11, C21; reused C14.

- [x] T012 [US3] Write a failing test [O10] for `end` over invalid UTF-8 (C11) and a test [O13] pinning `end`'s full output over a kept handoff (C21) in tests/test_stale_handoff.py; verify with `uv run pytest -q tests/test_stale_handoff.py`, where C11 fails before T007's read is guarded
- [x] T013 [US3] Guard `end`'s read in wfctl/session/_session.py so an `OSError` or `ValueError` leaves `summary_sha256` off; verify with T012's tests and tests/test_session_stopped_not_finished.py::test_a_handoff_already_on_disk_is_kept_under_either_kind (C14)

## Phase 6: Polish

- [x] T014 Add `changes/354.addition.md` with `uv run towncrier create 354.addition.md --content "…"`; verify with `uv run wfctl verify --light`
- [x] T015 Run the quickstart walkthrough (C13) [O12] on this branch: stop without refreshing and run `/start-session`, then stop, refresh, and run `wfctl start`; verify by recording both outputs in test-plan.md § Implementation
- [ ] T016 Run `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, and `uv run wfctl doctor`; verify all exit 0

## Dependencies

Phase 2 blocks Phases 3 - 5. T007 precedes T009, and T009 precedes T010. Phase 4's tests need T009 and T010. T013 refines T007's read. Phase 6 runs last.

## Parallel opportunities

None. Every test task writes tests/test_stale_handoff.py, and the code tasks run in order.

## Implementation strategy

User Story 1 is the MVP: Phases 1 - 3 deliver the warning. Phases 4 and 5 make it quiet in the right places and keep `end` safe.
~~~~
