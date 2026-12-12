Implementation complete: 2026-12-06

## Tasks at completion

~~~~markdown
# Tasks: Pre-code testing review

**Input**: design documents in this folder (`plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/`, `quickstart.md`, `test-plan.md`)
**Tests**: required. Each `new:` case marked `Fails before` in `test-plan.md` is committed failing before the text that passes it (`testing-policy.md`).

Design records read: `docs/architecture/design/878-assessment-names-planned-part.md` (proposed). No task reverses it.

Open plan review MINOR findings folded in: PR-012 (T024), PR-013 (T019), PR-014 (T033), PR-015 (T015).

## Phase 1: Setup

- [x] T001 Create `wfctl/agents/skills/testing-review/` with `references/` and `examples/`; verify with `ls wfctl/agents/skills/testing-review`

## Phase 2: Foundational (the shared skill, User Story 5)

**Goal**: the `testing-review` skill ships with a section both modes use and a pre-code mode.
**Independent Test**: read `SKILL.md` and find the shared section, the pre-code section, and the post-code heading.
**Verification**: `uv run pytest -q tests/test_testing_review_skill.py`

- [x] T002 [US5] [O1, O2, O3, O4, O6, O11, O18, O21, O22, O28, O30, O32] Write failing tests in `tests/test_testing_review_skill.py` for the skill's shipping, sections, boundaries, report format, rubric, examples, and edge cases (C1, C2, C3, C4, C5 skill half, C6, C10, C23, C26, C27 skill half, C33, C36, C39 skill half); commit them failing; verify with `uv run pytest -q tests/test_testing_review_skill.py` reporting failures
- [x] T003 [US5] Write `wfctl/agents/skills/testing-review/SKILL.md`: frontmatter with no `allowed-tools`, `## Both modes` (Boundaries, Inputs and their identities, Findings, Dispositions and authority), `## Pre-code mode`, `## Post-code mode` naming #879; verify with T002's tests
- [x] T004 [P] [US5] Write `wfctl/agents/skills/testing-review/references/pre-code-rubric.md` naming each FR-004 dimension and the depth table; verify with T002's tests
- [x] T005 [P] [US5] Write `wfctl/agents/skills/testing-review/references/report-format.md` per `contracts/testing-review-report.md` and `contracts/assessment-section.md`; verify with T002's tests
- [x] T006 [P] [US5] Write `wfctl/agents/skills/testing-review/examples/light-plan-report.md` and `examples/exemption-claim-report.md`, marked illustrative; verify with T002's tests

## Phase 3: User Story 1, the spec route host (P1)

**Goal**: `/plan-review` runs the testing reviewer first and carries its findings.
**Independent Test**: C34, a seeded gap carried into `plan-review.md` at BLOCKER.
**Verification**: `uv run pytest -q tests/test_testing_review_skill.py tests/test_plan_review_skill.py tests/test_plan_review_cap.py tests/test_plan_review_continuation.py`

- [x] T007 [US1] [O4, O8, O12, O13, O20, O25, O27, O29, O32] Add failing tests to `tests/test_testing_review_skill.py` for `commands/plan-review.md` (C5 host half, C8, C11, C12, C25 plan-review half, C30, C32, C35, C39 host half); commit them failing; verify with pytest reporting failures
- [x] T008 [US1] Edit `wfctl/agents/commands/plan-review.md` §1 (planned part comparison, missing report chooses review, carried `TR` BLOCKER routing), §4 (the report as an input), §5.6 (the testing reviewer writes `Assessment`), §6 (order, one round), §7 (`Testing adequacy` row and its four statuses), and the exact `sed` grant; verify with T007's tests and C20, C21
- [x] T009 [US1] [O16, O17] Confirm the reused cases pass unchanged (C20, C21, C22); verify with `uv run pytest -q tests/test_plan_review_cap.py tests/test_plan_review_continuation.py tests/test_test_planning_skill.py::test_the_plan_review_method_stays_free_of_the_test_plan`

## Phase 4: User Story 2, the no-spec host (P1)

**Goal**: design passes step 4 runs the reviewer, reassesses once, and stops on an open BLOCKER.
**Independent Test**: C18 on a seeded no-spec plan.
**Verification**: `uv run pytest -q tests/test_testing_review_skill.py tests/test_test_planning_skill.py`

- [x] T010 [US2] [O4, O14, O15, O26] Add failing tests to `tests/test_testing_review_skill.py` for design passes step 4 and the pending line (C5 design-passes half, C13, C19, C31); commit them failing; verify with pytest reporting failures
- [x] T011 [US2] Edit `wfctl/agents/skills/design-passes/SKILL.md` step 4: run the testing reviewer after `/test-planning`, one refinement and reassessment, go on when fixed, stop naming the finding and who decides, the matching-`Reviewed` hold, and FR-019's statement; verify with T010's tests
- [x] T012 [P] [US2] Change the no-spec pending line in `wfctl/agents/skills/test-planning/references/plan-contract.md`, `examples/localized-bug.md`, and `examples/non-behavioral-edit.md`; verify with T010's C19 test and `tests/test_test_planning_skill.py`
- [x] T013 [US2] Update `wfctl/agents/skills/test-planning/SKILL.md` rule 3 and description to name the testing reviewer as the `Assessment` writer on both routes; verify with `uv run pytest -q tests/test_test_planning_skill.py`
- [x] T014 [US2] Update existing tests in `tests/test_test_planning_skill.py` that pin the old pending line or `/plan-review` as the `Assessment` writer, only where the new requirement changes the expectation; verify with `uv run pytest -q tests/test_test_planning_skill.py`
- [x] T015 [US2] [O14] In `design-passes/SKILL.md` step 4, say what lifts the no-spec stop (a person answers in a source, `/test-planning` refines, and the reviewer reassesses) and how a restarted session sees that its one refinement is spent (the report's `Review type` reads `re-review`) (PR-015); verify with C13's test in `tests/test_testing_review_skill.py`

## Phase 5: User Story 3, staleness (P2)

**Goal**: a refinement after the assessment is detected.
**Independent Test**: C16.
**Verification**: `uv run pytest -q tests/test_testing_review_skill.py`

- [x] T016 [US3] [O7, O9, O20, O29, O31] Add failing tests to `tests/test_testing_review_skill.py` for the contract's planned part and the implement wrapper (C7, C9, C25 implement half, C38); commit them failing; verify with pytest reporting failures
- [x] T017 [US3] Add the planned part definition, its command, and the `Assessment` shape to `wfctl/agents/skills/test-planning/references/plan-contract.md`'s `### Assessment`; verify with T016's C7 test
- [x] T018 [US3] Edit `wfctl/agents/commands/speckit.implement.md`: the planned part check after the `Inputs` recompute, the three `Assessment` states, the recheck at step 9b, and the exact `sed` grant; verify with T016's C9, C25, C38 tests
- [x] T019 [US3] [O31] Make implement read a pending `Assessment`'s exemption from `FEATURE_DIR/exceptions/` with `cat` rather than `wfctl status`, which its wrapper doesn't grant (PR-013); verify with C38's test in `tests/test_testing_review_skill.py`

## Phase 6: User Story 4, exemptions (P2)

**Goal**: a claimed exemption is checked against the policy.
**Independent Test**: C17.
**Verification**: walkthroughs C17 and C28.

- [x] T020 [US4] Confirm the rubric's exemption check quotes the policy's conditions and names the maintainer for a claim outside them; verify with T002's C4 and C26 tests

## Phase 7: Polish and walkthroughs

- [x] T021 [O19] Run `uv run wfctl install-skills` twice and `uv run wfctl doctor` (C24); verify with doctor's exit code 0
- [x] T022 [O3, O5, O10, O11] Walkthrough C14 and C17 on copies of the two no-spec example plans; record results in `test-plan.md` `Implementation`
- [x] T023 [O5, O14, O26] Walkthrough C18 and C37 on seeded no-spec plans through design passes step 4; record results
- [x] T024 [O25] Update `plan-contract.md`'s step table: the `/plan-review` row names the testing review and no longer says the command writes `Assessment`, and the implement and design passes rows name the planned part check (PR-012); verify with C30's test in `tests/test_testing_review_skill.py`
- [x] T025 [O5, O12] Walkthrough C34 in a scratch folder; record results
- [x] T026 [O6, O7, O8] Walkthrough C16 on a scratch copy of this plan; record results
- [x] T027 [O23] Walkthrough C28 on a scratch copy of this plan at `light` depth; record results
- [x] T028 Write `changes/878.addition.md` with `uv run towncrier create`; verify with `wfctl verify`'s release note check
- [x] T029 [O24] Review C29: `git diff $(git merge-base origin/main HEAD) -- 'wfctl/*.py' 'wfctl/**/*.py'` shows no change; record the result
- [x] T030 Run the gap analysis from `implementing-the-plan.md` over the changed lines and finish `test-plan.md` `Implementation`; verify every obligation has a row
- [x] T031 Comment on #879, #681, and #912 with `wfctl issue comment`: the shared section, the no-spec input, and the planned part definition; verify each comment's URL prints
- [x] T032 Run `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`; verify all three exit 0
- [x] T033 [O6, O11, O12, O25] Walkthrough C15, `/plan-review` on this feature with the installed skill, and record whether it reached `adequate` or `gaps` (PR-014)
- [x] T034 [O33, O14] Add the rubric's cross-reference section and step 4's rule for a BLOCKER the reassessment finds; verify with C42's and C43's tests in `tests/test_testing_review_skill.py`
- [x] T035 [O9, O31] Walkthrough C41, implement's test plan check on five scratch plans, one per state; record results
- [x] T036 [O16] Run C40, `tests/test_plan_review_skill.py`, unchanged; verify it passes
- [x] T037 [O12, O14, O18, O7] Add C44 - C47's tests to `tests/test_testing_review_skill.py`; verify they pass, and that each names text or copies absent at the merge base
- [x] T038 [O18, O8, O26, O6] Record walkthroughs C48, C50, C51, and C52 in `test-plan.md` `Implementation`
- [x] T039 [O5] Walkthrough C49 on a copy of this plan with O27 and C32 removed; record results
- [x] T040 [O16] Run C53, `tests/test_plan_walkthrough_skill.py`, unchanged; verify it passes

## Dependencies

- T001 → T002 → T003 - T006. Phases 3 - 6 depend on Phase 2.
- T007 → T008 → T009. T010 → T011 → T015. T016 → T017, T018 → T019.
- Walkthroughs (T022 - T027, T033) follow T021.
- T030 follows every code change, and T032 runs last.

## Parallel examples

- T004, T005, and T006 change different files.
- T012 runs beside T011.

## Implementation strategy

Phase 2 and Phase 3 make the spec route work, and Phase 4 adds the no-spec route. Each phase commits its failing tests, then its text, then runs the light verify.
~~~~
