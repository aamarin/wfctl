# Delivery Plan: Finish the domain-modeling skill comparison (1096)

**Feature**: `1096-business-centric-ddd` | **Date**: 2026-12-15

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| PR 1 | T001-T019 | the `model-the-domain` skill (7 files), the routing record and its drawing, one new test file, one release note | M | `wfctl verify` passes, the review groups have no open blocker, and the maintainer has accepted the routing record |

**Rationale**: Single PR. The record and the source map each hold half of the comparison, so a reviewer needs both.

**PR closes**: nothing. The PR references #1096, which stays open for its later work packages.

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1096 | T001-T019 | First work package: finish the skill comparison | M | Not closed. The PR references it, and its checklist is updated |

**Rationale**: The epic's own checklist tracks this package, so no child issue is created.

**Test plan obligations**: #1096 carries O1 to O12.

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 1 | Sequential | T001 → T005 | Tests fail and are committed |
| 2 | Sequential | T006 → T011 | C1 - C7 pass |
| 3 | Parallel | T012, then T013, T014, T015, T016 | Walkthrough agents run side by side |
| 4 | Sequential | T017 → T019 | Light verify passes |
