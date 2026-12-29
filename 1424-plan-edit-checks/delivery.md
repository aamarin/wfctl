# Delivery Plan: Plan edits in scenarios 2, 5, 6, and 9 are judged correctly (1424)

**Feature**: `1424-plan-edit-checks` | **Date**: 2026-12-29
**Source**: `tasks.md` in this folder (33 tasks)
**Parent issue**: #1424

## PR Decomposition

| PR | Base | Tasks | Files Touched | Size | Merge Condition |
|----|------|-------|--------------|------|----------------|
| PR 1 | `main` | T001 - T023 | `live_scenarios/_attempt.py`, `live_scenarios/scenarios/s05.py`, `live_scenarios/README.md`, three test files (modified); `changes/1424.none.md` and the design records (created) | M | T023 and the full `wfctl verify` pass, and both review groups have reviewed HEAD |
| PR 2 | `main`, after PR 1 merges | T024 - T033 | `s02.py`, `s05.py`, `s06.py`, `s09.py`, `README.md`, the test files and examples (modified); `_plan_edits.py` and `_records.py` (created) | L | The maintainer approves it before any code. Then T033 and the full `wfctl verify` pass, and both review groups have reviewed HEAD |

**Rationale**: two PRs, as the approved plan says. #1396 waits only on scenario 5, and the second PR still has a rule to reassess.

**PR closes**: PR 1 says "Part of #1424" and closes nothing, since the issue's other criteria stay open. PR 2 closes #1424 if every criterion is met.

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1424 | T001 - T023 | `Scenario 5 lists every plan edit and checks the finished Round line` | M | nothing: PR 1 is part of #1424 |
| #1424 | T024 - T033 | `Scenarios 2, 6, and 9 judge plan edits from the same list` | L | PR 2 |

**Grouping pattern**: one issue with two PRs. The maintainer approved this split with the plan, so no new issue is needed.

**Test plan obligations**: each `planned` obligation goes to one PR.

- PR 1: O1 to O14
- PR 2: O15 to O26, and O28, which PR 1 checks for its own files

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 → T002 → T003 → T004 | The probes still show the defects |
| 1 | Sequential | T005 → T010, T016, T017 | Each new test is seen failing |
| 2 | Sequential | T011 → T014, T018, T015 | Every case passes |
| 3 | Sequential | T019 → T023 | T023 is the gate |
| 4 | Sequential | T024 → T033 | Waits for the maintainer |

**Single-agent order** (recommended): the waves in order, since most tasks edit the same two files.
