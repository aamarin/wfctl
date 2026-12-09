# Delivery Plan: A test plan refinement fixes only what its caller asked for (1065)

**Feature**: `1065-refinement-scope` | **Date**: 2026-12-09
**Source**: the spec folder's `tasks.md` (18 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| (to open) | T001-T018 | `wfctl/agents/skills/test-planning/SKILL.md`, `wfctl/agents/skills/test-planning/references/plan-contract.md`, `wfctl/agents/skills/design-passes/SKILL.md`, `wfctl/agents/commands/plan-review.md`, `wfctl/agents/commands/speckit.implement.md` (modified); `tests/test_test_planning_skill.py`, `tests/test_plan_review_skill.py`, `tests/test_testing_review_skill.py` (modified); `changes/1065.fix.md` (created) | S | Review groups reviewed HEAD, `wfctl verify` green, walkthroughs recorded |

**Rationale**: Single PR. Every caller and `/test-planning` have to change together, since a split leaves one side following the old rule. That's the inconsistency the change removes.

**PR closes**: `Refs #1065`, not `Closes`, since items 4 and 5 of #1065 stay open.

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1065 | T001-T018 · O1-O14 | `[1065] A test plan refinement fixes only what its caller asked for` | S | Refs #1065; items 4 and 5 stay open |

**Grouping pattern**: Single issue
**Rationale**: item 3 of #1065 is one correction, and the issue's incremental delivery plan delivers each item as its own PR against the same issue.

Every `planned` obligation, O1 to O14, goes to this one issue.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 | no dependencies |
| 1 | Parallel | T002 ‖ T003 ‖ T004, then T005, T006, T012, T014 | tests only, all fail on `main`'s text |
| 2 | Sequential | T007 | commit the failing tests |
| 3 | Parallel | T008 → T009 ‖ T010 ‖ T011 ‖ T013 ‖ T015 | each edit makes its tests pass |
| 4 | Sequential | T016 → T017 → T018 | release note, walkthroughs, full checks |

**Single-agent order** (recommended for this S feature):
T001 → T002 → T003 → T004 → T005 → T006 → T012 → T014 → T007 → T008 → T009 → T010 → T011 → T013 → T015 → T016 → T017 → T018
