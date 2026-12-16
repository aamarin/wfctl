Implementation complete: 2026-12-15

## Tasks at completion

~~~~markdown
# Tasks: Finish the domain-modeling skill comparison

**Input**: `spec.md`, `plan.md`, and `test-plan.md` in this folder
**Organization**: one PR. The tests come first, and each story's text follows.

## Phase 1: Failing tests

- [x] T001 [US1] [O1] Write C1 in `tests/test_model_the_domain_skill.py`: the tactical section of `process.md` covers every part of O1
- [x] T002 [US2] [O2] Write C2 in the same file: the sketch table pairs each question with its sketch, and §2 step 8 is conditional
- [x] T003 [US3] [O3, O4, O5] Write C3, C4, and C5 in the same file: the header lines, the maintenance rules, and the template's `Amended` line
- [x] T004 [US4] [O6] Write C6 in the same file: the source map's Domain Events and Distillation rows
- [x] T005 Run the new file, see C1 - C6 each fail on its own assertion, and commit the tests

**Verification**: `uv run pytest -q tests/test_model_the_domain_skill.py` fails six tests with assertion errors about the missing text.

## Phase 2: User Story 1 - Model a domain event (P1)

- [x] T006 [US1] Add *When something else has to react* to `references/process.md` §4, and point the Domain Event row of `references/ddd-heuristics.md` to it; verify with C1

## Phase 3: User Story 2 - Pick a sketch, or none (P2)

- [x] T007 [US2] Add the question table to `references/visual-language.md`, make step 8 of `references/process.md` §2 conditional, and change the Explore row in `SKILL.md`; verify with C2

## Phase 4: User Story 3 - Keep an accepted page current (P2)

- [x] T008 [US3] Add *Keeping an accepted page current* and *Which lines wfctl reads* to `references/evidence.md`, with the exception for a meaning already decided (PR-020), and point `SKILL.md` to the second section (PR-021); verify with C3 and C4
- [x] T009 [US3] Add the optional `Amended` line to `domain-model-template.md`; verify with C5

## Phase 5: User Story 4 - See what was left out, and why (P3)

- [x] T010 [US4] Correct the Vernon 6 and Evans 15 rows of `references/source-map.md`; verify with C6
- [x] T011 [US4] [O7] Run C7, `wfctl arch check-accept level-2-routes-by-what-is-contested`

**Checkpoint**: C1 - C7 pass. Commit the text.

## Phase 6: Walkthrough and finish

- [x] T012 Run `uv run wfctl install-skills` and `uv run wfctl doctor`
- [x] T013 [US1] [US2] [O8] Run C8 with a fresh agent on the installed skill, and record what it produced
- [x] T014 [US3] [O9] Run C9 with a fresh agent on the installed skill, and record what it produced
- [x] T015 [US4] [O11, O12] Run C11 and C12 with a fresh agent, and record what it found
- [x] T016 [O10] Run C10 on the branch diff, and record the line counts
- [x] T017 Fix what T013 - T016 show, and rerun the cases the fix affects
- [x] T018 Write the release note under `changes/`; verify with the release note check
- [x] T019 Run `uv run wfctl verify --light`, ruff, and mypy

**Verification**: every case in `test-plan.md` has a row under `Implementation`.
~~~~
