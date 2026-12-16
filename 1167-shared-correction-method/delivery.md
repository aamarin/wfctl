# Delivery Plan: Shared method for resolving engineering findings (1167)

**Feature**: `1167-shared-correction-method` | **Date**: 2026-12-13
**Source**: `tasks.md` (27 tasks)
**Parent issue**: #1167

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| the branch's PR | T001 - T027 | the new skill folder, the caller skills and commands, two retired skills, `wfctl/cli.py`, tests, records, `changes/1167.change.md` | L | full verify, review groups, and the maintainer's `vendor-upstream-skills` accept |

**Rationale**: Single PR. Issue #1167, approved by the maintainer, delivers #595
and #951 on the same branch, and retiring a skill before the method replaces it
would break its callers.

**PR closes**: `Closes #1167`, `Closes #595`, `Closes #951`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1167 | T001 - T027 | Shared method for resolving engineering findings. Obligations O1 - O43 | L | the branch's PR, `Closes #1167` |

**Grouping pattern**: Single issue
**Rationale**: One PR closes the feature, and the maintainer set the scope.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 1 | Sequential | T001 - T007 | failing tests committed |
| 2 | Sequential | T008 - T010 | the core exists |
| 3 | Sequential | T011 - T016 | callers point at the core |
| 4 | Sequential | T017 - T021 | retirement; full checks green |
| 5 | Sequential | T022 - T027 | replays, snapshot, follow-up issue |

---

## Agent Fanning Instructions

A single agent does this. The tasks share the core's wording, so splitting them
would cost more than it saves.
