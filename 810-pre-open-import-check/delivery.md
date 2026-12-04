# Delivery Plan: The pre-open step runs the import check (810)

**Feature**: `810-pre-open-import-check` | **Date**: 2026-12-04
**Source**: `specs/810-pre-open-import-check/tasks.md` (28 tasks)
**Parent issue**: #815

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| (opens from this branch) | T001 - T028 | `wfctl/evidence/_import_check.py` (created), `wfctl/evidence/__init__.py` (modified), `wfctl/evidence/_pre_open.py` (modified), `wfctl/_review_notes.py` (modified), `wfctl/cli.py` (modified), `wfctl/agents/skills/pre-open/SKILL.md` (modified), `tests/test_pre_open.py` (modified), `tests/test_guard_entry.py` (modified), `changes/810.addition.md` (created) | M | the six required checks pass and every review group has reviewed HEAD |

**Rationale**: Single PR. Nine files is at the edge of L, but four of them
change by one or two lines (`__init__.py`, `_pre_open.py`, `cli.py`, and the
release note), and the two checks, the trailer, and the skill text only make
sense together: a check without the skill text gives the agent a problem the
skill doesn't explain.

**PR closes**: `Closes #810`

#815 has other open children (#811, #813), so this PR doesn't close the parent.

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #810 | T001 - T028 | `[810] The pre-open step runs the import check on the final branch` | M | this branch's PR |

**Grouping pattern**: Single issue
**Rationale**: one PR delivers the whole feature, and #810 already exists, so
there is nothing to create.

**Obligations**: #810 carries every `planned` obligation in `test-plan.md`:
O1 - O13, O15 - O21. O14 is `reused`, so no task delivers it.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 | no dependencies |
| 1 | Parallel | T002 ‖ T003 | failing tests first |
| 2 | Sequential | T004 → T005 → T006 → T007 | the module, the shared path, then the fixture |
| 3 | Parallel | T008 ‖ T009 ‖ T011 ‖ T012 ‖ T013 ‖ T014 ‖ T015 ‖ T022 | one test file; write together, see each fail |
| 4 | Sequential | T010 → T016 | `import_rules`, then `import_approval` |
| 5 | Parallel | T017 ‖ T018 ‖ T019 ‖ T020 ‖ T021 | failure, absence, and changed assertions |
| 6 | Parallel | T023 ‖ T024 | trailer and skill text |
| 7 | Sequential | T025 → T026 → T027 → T028 | lint, light verify, diff check, walkthrough |

**Single-agent order** (recommended for this M feature):
T001 → T002 → … → T028, in the order tasks.md lists them.

---

## Agent Fanning Instructions

Single agent recommended. Most tasks edit `tests/test_pre_open.py`, so
parallel agents would conflict on one file.
