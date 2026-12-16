# Delivery Plan: Close the gaps #1195 left in plan review (1190)

**Feature**: `1190-plan-review-gaps` | **Date**: 2026-12-15
**Source**: `tasks.md` in this folder (58 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| PR 1 | T001 to T058 | `wfctl/cli.py`, `wfctl/evidence/__init__.py`, `wfctl/evidence/_plan_corrections.py` (created), 7 shipped text files under `wfctl/agents/`, 3 changed and 3 created test files, `pyproject.toml`, `uv.lock`, 2 docs, 2 records, and `changes/1190.change.md` (created) | XL by file count | #1182 is merged, one full `uv run wfctl verify` passes, and the review groups have run |

**Rationale**: Single PR. The size table would flag this for a split, and `plan.md` already settles it: both parts ship in one PR. Part A alone would leave `/plan-review` granting `git show` for a rule wfctl already answers, and three of the stories edit the same file, `wfctl/agents/commands/plan-review.md`.

**PR closes**: `Closes #1190`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With | Obligations |
|-------|-------|-------|----------|-------------|-------------|
| #1190 | T001 to T058 | Plan review: verify three scenarios live and close the gaps #1195 left | XL | PR 1, `Closes #1190` | O1, O2, O3, O4, O5, O6, O7, O8, O9, O10, O11, O13, O14, O15, O16, O17, O18, O19, O20, O21, O22, O23, O24, O25, O26, O27, O28, O29, O30, O31, O32, O33, O34, O35, O36, O37, O38, O39, O40, O41, O42, O43, O44 |

**Grouping pattern**: Single issue
**Rationale**: One PR closes one issue, and #1190 is already open, so no issue is created. O12 is `reused` and needs no assignment.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 → T002 → T003 | T001 and T002 wait for the maintainer |
| 1 | Parallel | T004 ‖ T005 ‖ T009 | Failing tests for Part A, in three files |
| 2 | Parallel | T006 ‖ T007 ‖ T010 | Each follows its own test |
| 3 | Sequential | T008 → T011 | Part A gate |
| 4 | Sequential | T012 → T013 → T014 | Waits for #1182 to merge |
| 5 | Sequential | T015 → T016 → T017 → T018 → T019 → T020 → T021 | T016 to T019 and T021 edit one test file |
| 6 | Sequential | T022 → T023 → T024 → T025 → T026 → T027 → T028 → T029 | The count, and its gate |
| 7 | Sequential | T030 → T031 → T032 → T033 | The count in `/plan-review` |
| 8 | Parallel | T034 ‖ T035 | Failing tests, in two files |
| 9 | Parallel | T036 → T037 ‖ T038 | T036 and T037 share one commit |
| 10 | Sequential | T039 → T040 | Security rule gate |
| 11 | Sequential | T041 → T042 → T043 → T044 → T045 → T046 | All edit `plan-review.md` or its tests |
| 12 | Parallel | T047 ‖ T048 | Docs and the release note |
| 13 | Sequential | T049 → T050 | Light verify gate |
| 14 | Sequential | T051 → T052 → T053 → T054 → T055 → T056 → T057 → T058 | Live runs, then the full verify |

---

## Agent Fanning Instructions

Use one agent. The parallel tasks are small, and most of the work edits the same three files: `plan-review.md`, its test file, and `_plan_corrections.py`.
