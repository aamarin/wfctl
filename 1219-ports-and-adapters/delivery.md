# Delivery Plan: Boundary guidance in architecture-design (1219)

**Feature**: `1219-ports-and-adapters` | **Date**: 2026-12-15
**Source**: `tasks.md` (14 tasks)
**Parent issue**: #1096

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| PR 1 | T001 - T014 | `wfctl/agents/skills/architecture-design/SKILL.md` (modified), `tests/test_architecture_design_skill.py` (modified), `changes/1219.change.md` (created), and the design record and drawing already committed | S | `wfctl verify` passes, and the three walkthroughs match their expected answers |

**Rationale**: Single PR. All three stories test the same two passages, so a reviewer needs them together.

**PR closes**: `Closes #1219`. It references #1096, which has other work packages open.

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1219 | T001 - T014 | Establish the Ports and Adapters design method in architecture-design. Obligations O1 - O16 | S | PR 1 |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers the whole feature, and its issue is already open.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Parallel | T001 | Reads a copy of the skill from `main`, so it can run beside wave 1 |
| 1 | Sequential | T002 → T003 → T004 → T005 → T006 → T007 | The tests share one file, and the text follows the failing commit |
| 2 | Parallel | T008 ‖ T009 ‖ T010 | Needs the installed skill from T007 |
| 3 | Sequential | T011 → T012 → T013 → T014 | Starts once all three walkthroughs match |

**Single-agent order**: T001 → T002 → ... → T014

---

## Agent Fanning Instructions

One agent does the work. T001 and wave 2 each start three fresh agents with the prompt in `quickstart.md`.
