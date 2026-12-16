# Delivery Plan: An unanswered question stops an unattended run (1104)

**Feature**: `1104-autocontinue-waits` | **Date**: 2026-12-15
**Source**: `tasks.md` (24 tasks)
**Parent issue**: none

This ships as one PR that closes #1104.

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| Not open yet | T001 - T024 | 5 Python files under `wfctl/` (modified), 2 skills (modified), 3 test files (modified), `AGENTS.md` (modified), `changes/1104.change.md` (created), and the records already on the branch | L | `uv run wfctl verify` passes, and both review groups cover the newest commit |

**Rationale**: Single PR. If the hook merged without the status change, it would log a
question that nothing reports. If the status change merged alone, it would do nothing,
since no question would be logged.

**PR closes**: `Closes #1104`

### Size

The change edits about 12 files, which the sizing guide flags for the maintainer. Most
edits are a few lines, and the new code is two short functions. A split would add a
review without giving either half a use of its own, so this plan keeps one PR.

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Obligations | Closes With |
|-------|-------|-------|----------|-------------|-------------|
| #1104 | T001 - T024 | An unanswered question stops an unattended run | L | O1, O2, O3, O4, O5, O6, O7, O8, O9, O10, O11, O12, O13, O14, O15, O16, O17, O18, O19, O20, O21, O22, O23, O24, O25, O26, O27, O28 | Closes #1104 |

**Grouping pattern**: Single issue
**Rationale**: #1104 is already open, so there's nothing to create.

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 → T002 | Done |
| 1 | Sequential | T003 → T004 → T005 | The new tests fail and are committed |
| 2 | Sequential | T006 → T007 → T008 → T009 | The tests from wave 1 pass |
| 3 | Sequential | T010 → T011 → T016 → T017 → T012 | The new tests fail and are committed |
| 4 | Sequential | T013 → T014 | Every test in the three files passes |
| 5 | Parallel | T015 ‖ T018 ‖ T019 | They edit different files |
| 6 | Sequential | T020 → T021 → T022 → T023 → T024 | T024 passes |

## Agent Fanning Instructions

One agent does the work, since each wave depends on the one before it.
