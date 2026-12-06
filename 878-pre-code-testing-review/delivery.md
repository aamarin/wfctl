# Delivery Plan: Pre-code testing review (878)

**Feature**: `878-pre-code-testing-review` | **Date**: 2026-12-06
**Source**: `878-pre-code-testing-review/tasks.md` (33 tasks)
**Parent issue**: #623

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| (opened at pre-open) | T001 - T033 | `wfctl/agents/skills/testing-review/` (5 files created), `wfctl/agents/commands/plan-review.md` (modified), `wfctl/agents/commands/speckit.implement.md` (modified), `wfctl/agents/skills/design-passes/SKILL.md` (modified), `wfctl/agents/skills/test-planning/SKILL.md` (modified), `wfctl/agents/skills/test-planning/references/plan-contract.md` (modified), `wfctl/agents/skills/test-planning/examples/localized-bug.md` and `non-behavioral-edit.md` (modified), `tests/test_testing_review_skill.py` (created), `tests/test_test_planning_skill.py` (modified), `changes/878.addition.md` (created) | L | All CI checks green, every review group reviewed HEAD, and the maintainer approves |

**Rationale**: Single PR. The epic #623 already split this work into packages, and #878 is one of them. The 15 files touch L on the sizing table, which asks for discussion rather than an automatic split. We kept one PR because the two hosts and the contract name the new skill, so a PR carrying the hosts without the skill would ship instructions pointing at a file that doesn't exist. The five skill files are one new unit, and every other file is a short edit to text a test already pins.

**PR closes**: `Closes #878`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #878 | T001 - T033 | `[878] Pre-code testing review` | L | the PR above |

**Grouping pattern**: Single issue
**Rationale**: The branch's own issue covers the whole package, so there's no issue to create.

**Obligations**: every `planned` obligation in `test-plan.md` goes to #878: O1 - O15 and O18 - O32. O16 and O17 are `reused`.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 → T002 | no dependencies |
| 1 | Parallel | T003 ‖ T004 ‖ T005 ‖ T006 | T002's failing tests committed |
| 2 | Sequential | T007 → T008 → T009 | Phase 2 green |
| 3 | Sequential | T010 → T011 → T012 → T013 → T014 → T015 | T008 done, since both edit text the same tests read |
| 4 | Sequential | T016 → T017 → T018 → T019 → T020 | T012 done, since T017 edits `plan-contract.md` too |
| 5 | Sequential | T021 → T022 - T027 → T033 | skills installed |
| 6 | Sequential | T024 → T028 → T029 → T030 → T031 → T032 | everything above done |

**Single-agent order** (recommended):
T001 → T002 → T003 → T004 → T005 → T006 → T007 → T008 → T009 → T010 → T011 → T012 → T013 → T014 → T015 → T016 → T017 → T018 → T019 → T020 → T024 → T021 → T022 → T023 → T025 → T026 → T027 → T033 → T028 → T029 → T030 → T031 → T032

---

## Agent Fanning Instructions

One agent runs the whole plan. The edits are short and read by the same test module, so fanning out would cost more in merging than it saves. The walkthroughs each run in a fresh-context subagent, because the reviewer they exercise has to start without this session's context.
