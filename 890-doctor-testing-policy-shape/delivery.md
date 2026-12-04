# Delivery Plan: doctor and accept report a testing policy that isn't shaped like one (890)

**Feature**: `890-doctor-testing-policy-shape` | **Date**: 2026-12-04
**Source**: `tasks.md` (14 tasks)
**Parent issue**: #623

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| one PR for #890 | T001-T014 | `wfctl/arch/_records.py` (modified), `wfctl/arch/__init__.py` (modified), `wfctl/cli.py` (modified), five test files (modified), `changes/890.addition.md` (created) | S | `wfctl verify` green and every review group run |

**Rationale**: Single PR. The doctor finding and the accept refusal read one function, and splitting them would ship a check that reports a record accept still takes.

**PR closes**: `Closes #890`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #890 | T001-T014 | `[890] wfctl doctor reports a malformed testing policy record` | S | this PR |

**Grouping pattern**: Single issue
**Rationale**: The branch's own issue covers the whole change, so no issue is created.

**Obligations**: #890 carries every `planned` obligation in `test-plan.md`: O1-O11 and O13-O19. O12 is `reused`.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 → T002 → T003 | the function exists before anything calls it |
| 1 | Parallel | T004-T005 ‖ T007-T009 ‖ T010 ‖ T011 ‖ T012 | each touches its own test file; T005 and T009 both edit `_records.py` in different functions |
| 2 | Sequential | T013 → T014 | release note, then the full definition of done |

**Single-agent order** (recommended for this S feature):
T001 → T002 → T003 → T004 → T005 → T006 → T007 → T008 → T009 → T010 → T011 → T012 → T013 → T014

---

## Agent Fanning Instructions

Single agent recommended for this S feature. The wave table is for reference.
