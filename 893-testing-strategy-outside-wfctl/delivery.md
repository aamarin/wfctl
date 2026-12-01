# Delivery Plan: testing-strategy outside wfctl (893)

**Feature**: `893-testing-strategy-outside-wfctl` | **Date**: 2026-12-01
**Source**: `specs/893-testing-strategy-outside-wfctl/tasks.md` (32 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| (to open) | T001-T032 | `wfctl/agents/skills/testing-strategy/SKILL.md` (modified), `wfctl/agents/commands/testing-strategy.md` (modified), `tests/test_testing_strategy_skill.py` (modified), `docs/architecture/design/893-testing-strategy-grants-uv-run.md` (modified), `changes/893.change.md` (created) | S | The suite, ruff, and mypy pass, `doctor` exits 0, and the pfms rerun reaches all four cases |

**Rationale**: Single PR. All four stories edit `SKILL.md`, and the pfms rerun
checks them together, so no subset is worth reviewing or merging alone.

**PR closes**: `Closes #893`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #893 | T001-T032 | `[893] testing-strategy rules for repositories that aren't wfctl` | S | this PR |

**Grouping pattern**: Single issue
**Rationale**: The change touches five files and ships as one PR, so the
branch's own issue covers it and no new issue is needed.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 → T002 | Baseline before any edit |
| 1 | Parallel | T003 ‖ T004 | Different files |
| 2 | Parallel | T005 ‖ T006 ‖ T007 ‖ T008 | Separate test functions in one file |
| 3 | Sequential | T009 → T010 → T011 → T012 → T013 → T014 | All edit `SKILL.md` |
| 4 | Sequential | T015 → T016 → T017 → T019, with T018 beside them | T018 edits a spec file |
| 5 | Sequential | T020 → T021 → T022 → T023 | T022 follows T017 in section 9 |
| 6 | Sequential | T024 → T025 → T026 | Grant tests fail first |
| 7 | Parallel | T027 ‖ T028 ‖ T029 | Different files |
| 8 | Sequential | T030 → T031 → T032 | Install before the rerun, then the full gate |

**Single-agent order** (recommended for this S feature):
T001 → T002 → T003 → T004 → T005-T008 → T009-T014 → T015-T019 → T020-T023 → T024-T026 → T027-T029 → T030 → T031 → T032

---

## Agent Fanning Instructions

A single agent is recommended for this S feature, since every story edits
`SKILL.md` in turn. The wave table above is for reference.
