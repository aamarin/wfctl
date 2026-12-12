# Delivery Plan: Delivery measurement as a tested wfctl command (1143)

**Feature**: `1143-measurement-capability` | **Date**: 2026-12-12
**Source**: `tasks.md` (41 tasks)
**Parent issue**: none

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|---------------|------|-----------------|
| 1 | T001–T041 | `wfctl/evidence/_measure/` (new), `wfctl/evidence/__init__.py`, `wfctl/cli.py`, `wfctl/_review.py`, `wfctl/tracker/_tracker.py` and the GitHub backend, the plan-review command, the fanning-out-code-review skill, `docs/reference.md`, `changes/1143.addition.md`, tests, and fixtures | XL | Every planned case passes under `wfctl verify`, and the walkthroughs have run |

**Rationale**: This ships as a single PR. The sizing rules require the maintainer's agreement to split a feature this large, and no split has been agreed.

**PR closes**: `Closes #1143`

## Size concern for the maintainer

This feature touches well over 12 files, which is the point where the sizing rules say to break it down first. The agent recommended three PRs and asked whether to split. Auto-approve continued the run before an answer arrived, so the agent kept one PR, which creates no public issues. If you want the split, these are the three PRs:

1. Run `wfctl measure` by hand to see what a branch cost (T001–T017).
2. Record why each review ran and what it found (T018–T028). This builds on PR 1.
3. Collect automatically, and recover a missed time range (T029–T036). This builds on PR 1.

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1143 | T001–T041 | Promote the measurement extractor into a tested wfctl command. Obligations O1–O47 | XL | Closes #1143 |

**Grouping pattern**: Single issue
**Rationale**: One PR closes one issue, and the maintainer hasn't agreed to a split.

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|--------------|
| 1 | Parallel | T001 ‖ T002 | Setup |
| 2 | Sequential | T003–T007 | Commit each test task failing before its code. T007 gates |
| 3 | Sequential | T008–T017 | User Story 1. T017 gates |
| 4 | Sequential | T018–T028 | User Story 2. T028 gates |
| 5 | Sequential | T029–T033 | User Story 3. T033 gates |
| 6 | Sequential | T034–T036 | User Story 4. T036 gates |
| 7 | Sequential | T037 ‖ T038, then T039, T040, T041 | Docs, release note, walkthroughs, and full verify |

**Single-agent order** (recommended): T001 to T041. The implementation tasks share `cli.py`, `_claude.py`, and `_sources.py`.

## Agent Fanning Instructions

Use a single agent. The user stories edit the same files, so parallel agents would collide.
