Implementation complete: 2026-12-15

## Tasks at completion

~~~~markdown
# Tasks: Review rounds record their findings

**Input**: Design documents from `/home/pfms/wfctl-specs/1182-review-finding-records`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/round-records.md, test-plan.md

**Tests**: each test task is committed failing before the task that makes it pass, as `testing-policy.md` asks.

## Phase 1: Foundation

**Purpose**: read both reports, and let both forms of the command share the code review rules. Every story uses this.

**Verification**: `uv run pytest -q tests/test_rounds.py`

- [X] T001 Write the failing reader tests C9, C10, and C11 in `tests/test_rounds.py` [O6]
- [X] T002 Add `read_findings` to the new `wfctl/evidence/_rounds.py`; verify with T001
- [X] T004 Give `_shape_problems`, `_rule_problems`, `_branch_commits`, and `_resolve_commits` in `wfctl/evidence/_findings.py` the parameters the plan lists; verify that `tests/test_findings.py` passes unchanged (C7)

## Phase 2: User Story 1 - A round's findings are on record (Priority: P1)

**Goal**: one entry for every finding in a report, decided or not.
**Independent Test**: record a report with an empty table and find every finding in the file.
**Verification**: `uv run pytest -q tests/test_rounds.py`

- [X] T005 [US1] Write the failing recorder tests C1 to C5, C8, C12, C13, C31, C33, C34, and C37 in `tests/test_rounds.py` [O1, O2, O3, O5, O7, O8, O20, O22, O24]
- [X] T006 [US1] Add `record_round` and `missing_entries` to `wfctl/evidence/_rounds.py` and export them from `wfctl/evidence/__init__.py`; verify with T005
- [X] T007 [US1] Write the failing command tests C6 and C38 in `tests/test_rounds.py` [O4, O25]
- [X] T008 [US1] Add `--report` to `review_findings_cmd` in `wfctl/cli.py`; verify with T007 and C7

## Phase 3: User Stories 2 and 3 - Repeats and plan fixes (Priority: P1, P2)

**Goal**: a repeated finding links back and stays undecided, and a plan fix cites the plan's new identity.
**Independent Test**: record two rounds with a repeated MAJOR, then one round with a plan fix.
**Verification**: `uv run pytest -q tests/test_rounds.py`

- [X] T009 [US2] Write the failing link tests C14, C15, and C16 in `tests/test_rounds.py` [O9, O10]
- [X] T010 [US3] Write the failing identity tests C17, C18, C19, C35, C36, and C43 in `tests/test_rounds.py` [O11, O12, O23, O29]
- [X] T003 [US3] Split `identity` and add `planned_part` and `reviewed_identities` in `wfctl/_plan_review.py`; verify with C35 and C36 in T010
- [X] T011 [US2] Link repeats and check `same_as` in `wfctl/evidence/_rounds.py`; verify with T009
- [X] T012 [US3] Check a `doc` identity in `wfctl/evidence/_rounds.py`; verify with T010
- [X] T013 [US1] Write the failing withholding tests C20, C21, and C42 in `tests/test_rounds.py` [O13]
- [X] T014 [US1] Apply the withholding rule to rounds in `wfctl/evidence/_rounds.py`; verify with T013

## Phase 4: User Story 4 - Measurement counts review findings (Priority: P2)

**Goal**: rounds are counted by the reader that counts code review findings.
**Independent Test**: measure a branch with one recorded and one unrecorded round.
**Verification**: `uv run pytest -q tests/test_rounds_measure.py tests/test_findings_measure.py`

- [X] T015 [US4] Write the failing measurement tests C22 to C25, C39, C41, C44, and C45 in `tests/test_rounds_measure.py`, with C44's damaged file modified after the readable round was recorded, and change `test_a_plan_pass_has_no_run_folder_to_read` in `tests/test_findings_measure.py` to expect `not-recorded` [O14, O15, O16, O26, O28, O30]
- [X] T016 [US4] Read round files in `wfctl/evidence/_measure/_sources.py` and `_collect.py`; verify with C24 and C25
- [X] T017 [US4] Count rounds and match them to passes in `wfctl/evidence/_measure/_summary.py`, and show them in `_render.py`; verify with T015 and C32

## Phase 5: User Story 5 - Status reports an undecided MAJOR (Priority: P2)

**Goal**: `wfctl status` names undecided MAJOR findings and holds nothing.
**Independent Test**: read status with one undecided MAJOR in a finished plan review.
**Verification**: `uv run pytest -q tests/test_rounds_status.py tests/test_status_facts.py tests/test_report_verbs.py`

- [X] T018 [US5] Write the failing status tests C26, C27, and C28 in `tests/test_rounds_status.py`, and add the fifth line to `tests/test_status_facts.py` and `tests/test_report_verbs.py` [O17, O18]
- [X] T019 [US5] Add `undecided_majors` to `wfctl/evidence/_rounds.py` and `fact_plan_findings_decided` to `wfctl/_evidence.py`, and update the `facts` docstring; verify with T018

## Phase 6: User Story 6 - The review instructions say to record (Priority: P1)

**Goal**: an agent following the installed instructions records each round.
**Independent Test**: follow the installed `/plan-review` with no mention of recording.
**Verification**: `uv run pytest -q tests/test_rounds_skill.py tests/test_plan_review_skill.py`, then the walkthrough

- [X] T020 [US6] Write the failing instruction test C29 in `tests/test_rounds_skill.py`, and add the grant to the list in `tests/test_plan_review_skill.py` [O19]
- [X] T021 [US6] Add the two recording points to `wfctl/agents/commands/plan-review.md`, `wfctl/agents/skills/plan-review/SKILL.md`, `wfctl/agents/skills/testing-review/SKILL.md`, and `wfctl/agents/skills/design-passes/SKILL.md`; verify with T020
- [X] T022 [US6] Run `uv run wfctl install-skills`, then the walkthrough in `quickstart.md` (C30); verify by its steps 4 to 7 [O19]

## Phase 7: Finish

- [X] T023 Document `--report`, the round file, and the status line in `docs/reference.md`; verify by reading it beside `contracts/round-records.md`
- [X] T024 Commit `changes/1182.addition.md`; verify with the release note check
- [X] T025 Run the shipped reader over every stored report (C40); verify against SC-005 [O27]
- [X] T026 Run the gap analysis and complete `Implementation` in `test-plan.md`; verify by `implementing-the-plan.md`
- [ ] T027 Run `uv run wfctl verify` and `uv run wfctl doctor`; verify that both exit 0

## Dependencies

1. Phase 1 comes first. Phase 2 needs it, and Phase 3 needs Phase 2.
2. Phases 4 and 5 need Phase 3's file format.
3. Phase 6 needs the command from T008.
4. Phase 7 is last.
~~~~
