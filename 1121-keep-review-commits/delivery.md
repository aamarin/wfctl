# Delivery Plan: Keep review commits when a worktree is removed (1121)

**Feature**: `1121-keep-review-commits` | **Date**: 2026-12-15
**Source**: `/home/pfms/wfctl-specs/1121-keep-review-commits/tasks.md` (33 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| One PR | T001-T033 | `wfctl/evidence/_kept_heads.py` (created), `wfctl/core/_private.py` (taken from #1175 if it hasn't merged), `wfctl/core/__init__.py`, `wfctl/evidence/__init__.py`, `wfctl/cli.py`, and `docs/reference.md` (modified), one line in `wfctl/session/_state_store.py` if #1175 merged first, plus tests, two records, and the release note | L | Every review group has reviewed HEAD, the required checks pass, and the maintainer merges |

**Rationale**: Single PR, as `design.md` § MVP Scope already settled. The three stories build one module in order, and none of them is safe to ship alone. A bundle without the list can't tell a lost commit from one that never existed, and one without the privacy checks could reach a remote.

**PR closes**: `Closes #1121`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1121 | T001-T033 | Keep discarded review commits when a worktree is removed | L | `Closes #1121` in the one PR |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers the whole change, so it closes the issue that already exists. All 52 planned obligations in `test-plan.md` go to #1121: O1, O2, O3, O4, O5, O6, O7, O8, O9, O10, O11, O12, O13, O14, O15, O16, O17, O18, O19, O20, O21, O22, O24, O25, O26, O27, O28, O29, O30, O31, O32, O33, O34, O35, O36, O37, O38, O39, O43, O44, O45, O46, O49, O55, O56, O57, O58, O59, O60, O61, O62, O63. O63 is shared with #1175, so whichever branch merges first shows it. O56 and O57 need #1175's store code, and the PR body names them as not yet shown if this branch merges first.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 → T002 | T001 says whether #1175 has merged, which decides how T003 to T005 and T026 to T028 run |
| 1 | Sequential | T003 → T004 → T005 → T006 | T006 passes |
| 2 | Sequential | T007 → T008 → T009 → T010 → T011 → T012 → T013 → T014 → T015 → T016 → T017 | T017 passes |
| 3 | Sequential | T018 → T019 → T020 → T021 → T022 → T023 | T023 passes |
| 4 | Sequential | T024 → T025 → T026 → T027 → T028 → T029 | T029 passes |
| 5 | Parallel docs, then sequential | T030 ‖ T031, then T032 → T033 | T033 passes |

**Single-agent order**: T001 to T033, in order.

---

## Agent Fanning Instructions

One agent should write this change, since most tasks edit one module and one test file.
