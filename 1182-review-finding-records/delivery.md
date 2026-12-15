# Delivery Plan: Review rounds record their findings (1182)

**Feature**: `1182-review-finding-records` | **Date**: 2026-12-15
**Source**: `tasks.md` (27 tasks)
**Parent issue**: none. #1159 closes with this branch's PR.

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| _(this branch)_ | T001 to T027 | `wfctl/evidence/_rounds.py` (created), `wfctl/evidence/_findings.py`, `wfctl/evidence/_measure/`, `wfctl/_plan_review.py`, `wfctl/_evidence.py`, `wfctl/cli.py`, the plan review, testing review, and design passes instructions (modified), tests, `docs/reference.md`, `changes/1182.addition.md` | L | `wfctl verify` green, C30 and C40 walked through, rebased after #1195 |

**Rationale**: Single PR. The stories share one file format and one validator, and none of it is useful until the instructions tell an agent to record.

**PR closes**: `Closes #1182`, `Closes #1159`

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1182 | T001-T027 | `[1182] Review rounds record their findings` | L | this branch's PR. Obligations: every one of O1 to O30 whose disposition is `planned` |

**Grouping pattern**: Single issue

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 1 | Sequential | T001, T002, T004 to T010, T003, T011 to T014 | one module; tests are committed failing first |
| 2 | Parallel | T015 → T016 → T017 ‖ T018 → T019 | both read the file format |
| 3 | Sequential | T020 → T021 → T022 | needs the command |
| 4 | Sequential | T023 to T027 | finish |

A single agent does the work, since most tasks share `_rounds.py`.
