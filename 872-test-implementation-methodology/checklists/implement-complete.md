Implementation complete: 2026-12-04

## Tasks at completion

~~~~markdown
# Tasks: Test implementation methodology

**Input**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/implementation-section.md`, `quickstart.md`, `test-plan.md`
**Design records**: `docs/architecture/implementation-evidence-in-test-plan.md`, `docs/architecture/design/872-test-guidance-split-by-reason-to-change.md`

Tests come first and each is committed failing on an assertion, with its failing commit recorded in the `Implementation` section of `test-plan.md` as it's committed (`contracts/implementation-section.md`).

## Format: `[ID] [P?] [Story] Description`

## Phase 1: Setup

- [x] T001 Create a stub `wfctl/agents/skills/test-planning/references/implementing-the-plan.md` holding only its title, so tests that read it fail on assertions rather than a missing file; commit it alone; verify with `ls`

## Phase 2: Tests (written and committed failing before any guidance)

- [x] T002 [US1] [O1] In `tests/test_test_planning_skill.py`, add `Implementation` last to the pinned `_SECTIONS` tuple and rename the test to say eleven sections; run it and see it fail; verify with `uv run pytest tests/test_test_planning_skill.py -q`
- [x] T003 [P] [US1] [O2, O8, O19, O20] Test that `plan-contract.md`'s `Implementation` subsection names the case link, the last-passed commit, the failing commit and failure line, a changed reused test with its obligation, the gap list, a history rewrite, a squash-merged branch's commits, and a sub-feature's own rows
- [x] T004 [P] [US1] [O3] Test that the contract and `implementing-the-plan.md` both say the implementing agent writes no `accepted risk` and no adequacy verdict, and escalates an unstated outcome
- [x] T005 [P] [US1] [O4] Test that `implementing-the-plan.md` ships, `SKILL.md` names it, and the implement wrapper and design passes step 4 point at it
- [x] T006 [P] [US1] [O6, O7, O16] Test that `implementing-the-plan.md` requires the failing test committed before its fix, rejects a failure on a missing name, import, file, or fixture, says to add a stub, and lets a preserved-behavior case say why it can't fail
- [x] T007 [P] [US3] [O9, O15] Test that `implementing-the-plan.md` reads the changed lines, prefers branch coverage, records which kind, defers the command to the repository, and names no percentage
- [x] T008 [P] [US4] [O5, O22] New `tests/test_clean_code_tests_reference.py`: `clean-code/references/tests.md` covers each craft topic in O5 and uses no `test-plan`, `obligation`, `Fails before`, or case id vocabulary
- [x] T009 [P] [US1] [O14] Test that `test-planning/SKILL.md`'s rules say a rerun never writes or removes `Implementation`
- [x] T010 [P] [US1] [O17] Test that the implement wrapper says to finish `Implementation` before `wfctl step complete implement`, and the design passes say to finish it before step 6
- [x] T011 [P] [US1] [O18] Test that the contract, `SKILL.md`, and the implement wrapper define `Fails before` as expected to fail before the change, and none says regression-only
- [x] T012 [P] [US2] [O11, O21] Test that both examples carry an `Implementation` section marked illustrative with placeholder ids, and between them a reused, a changed, and a regression case and a gap of each disposition
- [x] T013 [P] [US1] [O24] Test that `/plan-review` 5.6 places a missing `Assessment` before `Open clarifications`
- [x] T014 [US1] [O10] (Run as walkthrough C8, since a test of the diff depends on the checkout's history.) Check that the branch adds no `wfctl/*.py`, no new skill folder, and edits no `speckit-*/SKILL.md` but `speckit-brainstorm`; this one passes before and after, as a guard
- [x] T015 Run T002 to T013, record each assertion failure, commit the tests, and write their rows in `Implementation`

## Phase 3: User Story 1 and 2, the plan-bound workflow (P1)

- [x] T016 [US1] Write `implementing-the-plan.md`: order of commits, failing for the right reason, stubs, preserved behavior, reused and changed tests, escalation, evidence rows, history rewrites and squash merges, sub-feature rows, the gap analysis, when the section is complete on each route, and what the agent never writes; verify with T004 to T007
- [x] T017 [US1] Update `plan-contract.md`: eleventh section last, its rules, `Fails before` meaning, and the step table's implement and design passes rows; verify with T002, T003, T011
- [x] T018 [US1] Update `test-planning/SKILL.md`: name the reference as implement's, not planning's; `Fails before` meaning; rerun keeps `Implementation`; verify with T005, T009, T011
- [x] T019 [US1] Update `commands/speckit.implement.md`'s test section and `design-passes/SKILL.md` steps 4 and 5; verify with T005, T010, T011
- [x] T020 [US1] Update `commands/plan-review.md` 5.6's fallback placement; verify with T013

## Phase 4: User Story 4, test craft (P2)

- [x] T021 [US4] Extend `clean-code/references/tests.md` with level selection, assertions from sources, fixtures and test data, test doubles, isolation, determinism, run cadence, and coverage as a diagnostic; verify with T008
- [x] T022 [US4] [O12] Add the testing sources to `clean-code/references/source-map.md` from `research.md` R6, saying which were checked and which weren't

## Phase 5: Examples and repository notes

- [x] T023 [US2] Add an illustrative `Implementation` section to `examples/localized-bug.md` and `examples/cross-boundary-feature.md`; verify with T012
- [x] T024 Add wfctl's changed-code coverage command to `AGENTS.md`'s testing conventions

## Phase 6: Polish and walkthrough

- [x] T025 Write `changes/872.addition.md` with `uv run towncrier create`
- [x] T026 [O23] `uv run wfctl install-skills`, follow the installed reference for the gap analysis and the rest of this branch's `Implementation` section, and check one recorded failing commit with `git switch --detach`
- [x] T027 [O13] File the follow-up issue for a wfctl check that reads the recorded failing commits, and note its number for the PR body
- [x] T028 Run `uv run ruff check wfctl/ tests/` and `uv run mypy`

## Dependencies

T001 before T002 to T015. T015 before Phase 3. Phase 3 and Phase 4 can run in either order. T023 after T017. T026 after T016 to T024.
~~~~
