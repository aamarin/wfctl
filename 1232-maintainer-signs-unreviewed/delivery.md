# Delivery Plan: Only the maintainer signs off on unreviewed commits (1232)

**Feature**: `1232-maintainer-signs-unreviewed` | **Date**: 2026-12-18
**Source**: `tasks.md` (45 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| (opens from this branch) | T001 - T045 | `wfctl/_review.py`, `wfctl/_review_notes.py`, `wfctl/_evidence.py`, `wfctl/cli.py`, `wfctl/evidence/_folders.py`, `wfctl/evidence/_deliveries.py` (modified); four skills under `wfctl/agents/skills/` (modified); about 15 test files (modified), `tests/_review_rounds.py` (created), `tests/test_review_agent_sign_off.py` (deleted); `AGENTS.md`, `docs/reference.md`, `changes/1232.change.md`, `.github/scripts/check_imports.baseline` | L by file count, mostly deletions | `wfctl verify` green, both review groups clean or signed off by the maintainer |

**Rationale**: Single PR. The worktree guard and the `review` check must stop counting the agent's sign-off in the same commit, or they disagree about the same PR, so no subset is a mergeable increment.

All four boundary signals say bundle. File conflict: every story edits `wfctl/cli.py` and `wfctl/_review.py`. Reviewability: a reviewer needs every reader's removal together to see that none still counts the agent. Mergeable increment: removing the command without the readers, or one reader without the other, leaves the guard and CI disagreeing. Story independence: the five stories share one coverage path. The file count is high because tests and skills that quote the removed path change with it, not because the change has separable parts, so the L size doesn't call for a split.

**PR closes**: `Closes #1232`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1232 (existing) | T001 - T045; obligations O1, O2, O3, O4, O5, O6, O9, O10, O11, O12, O14, O16, O17, O18, O19 | `[1232] Agent sign-off on unreviewed commits needs the maintainer` | L | Closes #1232 |

**Grouping pattern**: Single issue
**Rationale**: The branch's own issue covers the whole change, and one PR delivers it, so no issue is created.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001, T002 | helpers moved so later deletes don't break imports |
| 1 | Parallel | T003 ‖ T004 ‖ T005 ‖ T006 → T007 | failing tests committed before any removal |
| 2 | Parallel | T008 ‖ T009 ‖ T010 ‖ T011 ‖ T012 → T013 | failing tests committed |
| 3 | Sequential | T014 → T015 → T016 → T017 → T018 → T019 → T020 → T021 → T022 | the readers share `_review.py` and `cli.py` |
| 4 | Sequential | T023 → T024 → T025 | test cleanup after the readers are gone |
| 5 | Parallel | T026 ‖ T027 ‖ T029 ‖ T030 ‖ T031 → T028, T032 | regression guards |
| 6 | Mixed | T033 ‖ T034 → T035 → T036, T037 ‖ T038 → T039 → T040 | skills and check-body |
| 7 | Sequential | T041 → T042 → T043 → T044 → T045 | polish and full validation |

**Single-agent order** (recommended): T001 → T045 in order.

---

## Agent Fanning Instructions

Single agent recommended. The removals touch the same two modules in sequence, and the test-writing waves are small enough that fanning would cost more coordination than it saves.
