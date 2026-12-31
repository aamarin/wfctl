# Tasks: Live scenario evidence stays private, and only fixed results sync

**Input**: `spec.md`, `plan.md`, `research.md`, `data-model.md`, `contracts/cli.md`, `test-plan.md`, and the proposed records `scenario-evidence-stays-local` and `scenario-results-from-evidence`

**Before any task starts:** the maintainer accepts both records and approves implementation. Neither has happened. Review rounds, the PR, the merge, and a live run each need a separate yes.

**These tasks replace T001 to T066**, which built the first design. Its list of variables, empty home, short-lived login, cleanup after a kill, and costs stay, with their tests. `C` and `O` IDs are in `test-plan.md`.

## Phase 1: Remove the cleaning

- [ ] T101 Merge `origin/main`, and run `uv run pytest -q -n 4 tests/test_live_scenarios_*.py` to show that it passes before any change
- [ ] T102 Delete the modules, settings, and tests in `plan.md` § Part 1, and move the session's token to `live_scenarios/_login.py`. Verify that `grep -rniE "gitleaks|_cleaning|_secrets|_destination|REMOVED-" live_scenarios tests .github` finds nothing
- [ ] T103 Restore `_look.py` and `_attempt.py` as `plan.md` § Part 1, item 2 says, and remove gitleaks and `xxd` from `.github/workflows/ci.yml`
- [ ] T104 Record each finding of security run 008 with `wfctl review findings`, against the commit that deleted its code. First read that no part of the finding applies to code that's left
- [ ] T105 Validate with the tests that stay, ruff, and mypy — merge gate

## Phase 2: User Story 1 - Nothing a session wrote leaves the machine (Priority: P1)

- [ ] T106 [US1] [O2, O3, O5] Write C2, C3, C4, C5, and C6 in `tests/test_live_scenarios_record.py`, see them fail, and commit them
- [ ] T107 [US1] [O2, O3] Add `live_scenarios/_evidence.py` with the folder and the digest, and write evidence there from `_runner.py`
- [ ] T108 [US1] [O2, O4] Write C7, C8, and C9 for the record in the same file, see them fail, and commit them
- [ ] T109 [US1] [O2, O4] Add `live_scenarios/_record.py`, and write the record from `_runner.py`
- [ ] T110 [US1] Validate with the live scenario tests, ruff, and mypy — merge gate

## Phase 3: User Story 2 - Costs and results go only where measurements go (Priority: P1)

- [ ] T111 [US2] [O6, O7, O8] Write C10 to C15 in `tests/test_live_scenarios_sending.py`, see them fail, and commit them
- [ ] T112 [US2] [O6] Add `send_beside_measurements` to `wfctl/evidence/_measure/_sync.py`, and make `_sync` use it. Verify that the sync's existing tests pass unchanged
- [ ] T113 [US2] [O6, O7] Send records from `_cli.py` after a run and a recheck, with the lines in `contracts/cli.md`
- [ ] T114 [US2] [O8] Leave the cost out of `live-scenarios.md`
- [ ] T115 [US2] Validate with the live scenario tests, the measurement tests, ruff, and mypy — merge gate

## Phase 4: User Story 3 - A reader can tell what was checked again (Priority: P1)

- [ ] T116 [US3] [O9, O10] Write C16 to C20 in `tests/test_live_scenarios_record.py`, see them fail, and commit them
- [ ] T117 [US3] [O9, O10] Add the labels and the comparison from records to `_results.py`, and read a record from the clone's files
- [ ] T118 [US3] Validate with the live scenario tests, ruff, and mypy — merge gate

## Phase 5: User Story 4 - A failure leaves no session and no login behind (Priority: P2)

- [ ] T119 [US4] [O11, O12] Change C21 to C23 for evidence that stays after a kill, see the changed parts fail, and commit them
- [ ] T120 [US4] [O11] Make the cleanup command delete only the temporary folder
- [ ] T121 [US4] Kill the runner 30 times at random moments (SC-003), and record the result in `test-plan.md` § Implementation — merge gate

## Phase 6: Polish

- [ ] T122 [O13] Rewrite `live_scenarios/README.md`: delete the sections on what's removed and what can get through, and add what FR-024 lists. Verify with C24
- [ ] T123 Rewrite `changes/1432.none.md`
- [ ] T124 [O14] Say under `Implementation` in `test-plan.md` that C25 is open, for the PR body to repeat
- [ ] T125 Run `quickstart.md`, `uv run wfctl verify`, and `uv run wfctl doctor` — merge gate

## Dependencies & Execution Order

The phases run in order, because each one changes `_runner.py`. No live scenario runs until every phase is merged and the maintainer approves the run.
