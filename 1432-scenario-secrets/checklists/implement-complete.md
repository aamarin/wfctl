Implementation complete: 2026-12-31

## Tasks at completion

~~~~markdown
# Tasks: Live scenario evidence stays private, and only fixed results sync

**Input**: `spec.md`, `plan.md`, `research.md`, `data-model.md`, `contracts/cli.md`, `test-plan.md`, and the accepted records `scenario-evidence-stays-local` and `scenario-results-from-evidence`

**Before any task starts:** the plan review has no BLOCKER open. The maintainer accepted both records and approved these tasks on 2026-12-31. The merge and a live scenario run each need a separate yes.

**These tasks replace T001 to T066**, which built the first design. Its list of variables, empty home, short-lived login, cleanup after a kill, and costs stay, with their tests. `C` and `O` IDs are in `test-plan.md`.

## Required additions from the last plan review

On 2026-12-31, the maintainer approved adding the 13 findings of the last plan review to these tasks, with no other plan review. Each one is required. Its test fails before its code is written, the same as the cases marked `yes` in `test-plan.md`, and its evidence goes under `Implementation` there. `plan.md` and the planned part of `test-plan.md` stay as they were reviewed, so this table wins where they disagree with it.

| ID | Finding | What's required | Tasks |
| --- | --- | --- | --- |
| A1 | PR-069 / TR-042 | A run killed while its temporary files are deleted has already ended, so the report shows its recorded result and cost. C22's "started, unknown cost, and not a pass" covers only the earlier steps. C21 kills the runner during the write that records the end of an attempt | T119 |
| A2 | PR-070 / TR-043 | **Approved behavior:** an invalid value affects only its own attempt, which keeps its predefined reason and validated cost. Such an attempt also keeps its times and its evidence digest. The reader accepts that form, and the run is sent and read with its other results. `data-model.md` says so | T108, T109, T111, T113 |
| A3 | PR-071 / TR-044 | In a comparison of two runs that share a version of the checks, one run also has a newer version with another result. Both sides use the shared version | T116, T117 |
| A4 | PR-072 / TR-045 | A step's file that's deleted, cut off, or not named in the record changes no result | T116, T117 |
| A5 | PR-073 / TR-046 | A record with an unknown variant is still read. The report doesn't print the name and doesn't show a pass | T108, T109 |
| A6 | PR-074 / TR-047 | The plan's first line names the folder that a started run then uses | T111, T113 |
| A7 | PR-075 / TR-048 | A comparison of two records that differ only in the Claude Code version gives a warning | T116, T117 |
| A8 | PR-076 / TR-049 | A report on a run that's still going says so, and `contracts/cli.md` has the line | T116, T117 |
| A9 | PR-077 / TR-050 | The warning about `CLAUDE_CODE_OAUTH_TOKEN` has its own test, which fails first | T111, T113 |
| A10 | PR-078 / TR-051 | The two tests that keep a real login out of the test suite stop using `Known.read()`, and they still check the variables, Claude's login file, and `gh`'s | T102 |
| A11 | PR-079 | **Approved behavior:** a recheck keeps every recorded result it doesn't recognize, exactly as it was. The check before a replacement counts those results too, so none can be lost in the private repository. An unknown name has to match the approved format: small letters, digits, and hyphens, starting with a letter, and up to 40 characters. A record with any other name is refused. Tests cover a recheck, a send, and text in a check's name | T108, T109, T111, T113, T116 |
| A12 | PR-080 | A bad field that a recheck finds has its own line, which says that the earlier results stay. A record that's left out of a send has one too. `contracts/cli.md` has both | T108, T109, T111, T113 |
| A13 | PR-081 | If an attempt has no result from the shared version, it counts as not run in the comparison, and the output names it | T116, T117 |

## Phase 1: Remove the cleaning

- [x] T101 Merge `origin/main`, and run `uv run pytest -q -n 4 tests/test_live_scenarios_*.py` to show that it passes before any change
- [x] T102 Delete the modules, settings, and tests in `plan.md` § Part 1, and move the session's token to `live_scenarios/_login.py`. Verify that `grep -rniE "gitleaks|_cleaning|_secrets|_destination|REMOVED-" live_scenarios tests .github` finds nothing
- [x] T103 Restore `_look.py` and `_attempt.py` as `plan.md` § Part 1, item 2 says, and remove gitleaks and `xxd` from `.github/workflows/ci.yml`
- [x] T104 Record each finding of security run 008 with `wfctl review findings`, against the commit that deleted its code. First read that no part of the finding applies to code that's left
- [x] T105 [O1] Validate with the tests that stay, ruff, and mypy — merge gate

## Phase 2: User Story 1 - Nothing a session wrote leaves the machine (Priority: P1)

- [x] T106 [US1] [O2, O3, O5, O18] Write C2 to C6 and C43 in `tests/test_live_scenarios_record.py`, and change C40 in `tests/test_live_scenarios_cli.py`. See each case marked `yes` fail, and commit them
- [x] T107 [US1] [O2, O3, O18] Add `live_scenarios/_storage.py` with the folder, the lock, and the digest, and write evidence there from `_runner.py`. Correct what `live_scenarios/__init__.py` says about imports
- [x] T108 [US1] [O2, O4, O10, O12, O15, O16] Write C7, C8, C9, C29, C32, C33, C34, C35, C38, and C42 for the record in the same file, see them fail, and commit them
- [x] T109 [US1] [O2, O4, O10, O12, O15, O16] Add `live_scenarios/_record.py`, write the record from `_runner.py`, and check the model and the effort before the first session
- [X] T110 [US1] Validate with the live scenario tests, ruff, and mypy — merge gate

## Phase 3: User Story 2 - Costs and results go only where measurements go (Priority: P1)

- [X] T111 [US2] [O2, O6, O7, O8, O12, O17] Write C10 to C15, C31, C36, C39, and C44 in `tests/test_live_scenarios_sending.py`, and C30 in `tests/test_measure_sync.py`. See them fail, and commit them
- [X] T112 [US2] [O6] Add `private_repo` and `send_private_files` to `wfctl/evidence/_measure/_sync.py`, make `_sync` use both, and export them. Move `_state_repos` from `wfctl/cli.py` to `wfctl.session` as `state_repos`. Verify that the sync's existing tests pass unchanged, and that `.github/scripts/check_imports.py` passes
- [X] T113 [US2] [O2, O6, O7, O12, O17] Send records from `_cli.py` after a run and a recheck, with the lines in `contracts/cli.md`
- [X] T114 [US2] [O8] Leave the cost out of `live-scenarios.md`
- [X] T115 [US2] Validate with the live scenario tests, the measurement tests, ruff, and mypy — merge gate

## Phase 4: User Story 3 - A reader can tell what was checked again (Priority: P1)

- [x] T116 [US3] [O9, O10, O19] Write C16 to C20, C26, C27, C28, and C41 in `tests/test_live_scenarios_labels.py`, see them fail, and commit them
- [x] T117 [US3] [O9, O10, O19] Add the labels and the comparison from records to `_results.py`, and read a record from the clone's files
- [x] T118 [US3] Validate with the live scenario tests, ruff, and mypy — merge gate

## Phase 5: User Story 4 - A failure leaves no session and no login behind (Priority: P2)

- [x] T119 [US4] [O11, O12] Change C21, C23, and C37, and write C22, for evidence that stays after a kill. See each case marked `yes` fail, and commit them
- [x] T120 [US4] [O11] Make the cleanup command delete only the temporary folder
- [x] T121 [US4] Kill the runner 30 times at random moments (SC-003), and record the result in `test-plan.md` § Implementation — merge gate

## Phase 6: Polish

- [x] T122 [O13] Rewrite `live_scenarios/README.md`: delete the sections on what's removed and what can get through, and add what FR-024 lists. Verify with C24
- [x] T123 Rewrite `changes/1432.none.md`
- [x] T124 [O14] Say under `Implementation` in `test-plan.md` that C25 is open, for the PR body to repeat
- [ ] T125 Run `quickstart.md`, `uv run wfctl verify`, and `uv run wfctl doctor` — merge gate

## Dependencies & Execution Order

The phases run in order, because each one changes `_runner.py`. No live scenario runs until every phase is merged and the maintainer approves the run.
~~~~
