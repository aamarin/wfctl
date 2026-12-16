# Delivery Plan: Review reports stay local unless the project allows sync (1175)

**Feature**: `1175-security-findings-policy` | **Date**: 2026-12-15
**Source**: `/home/pfms/wfctl-specs/1175-security-findings-policy/tasks.md` (46 tasks)
**Parent issue**: none

---

## PR Decomposition

| PR | Tasks | Files Touched | Size | Merge Condition |
|----|-------|--------------|------|----------------|
| One PR | T001-T046 | `wfctl/core/_private.py`, `wfctl/evidence/_folders.py`, and `wfctl/session/_release.py` (created), `wfctl/_review.py`, `wfctl/evidence/_findings.py`, `wfctl/evidence/_measure/`, `wfctl/session/_state_store.py`, `wfctl/cli.py`, five skills, and `docs/reference.md` (modified), plus tests, records, and the release note | XL | Every review group has reviewed HEAD, the required checks pass, and the maintainer merges |

**Rationale**: Single PR. `design.md` and `plan.md` already settled this, and the maintainer accepted `design.md` on 2026-12-15. Moving the reports without the sync setting would stop sync for everyone with no way to turn it back on, and adding the setting without the check on old commits could push old reports. The phases are separate commits, so a reviewer can read them one at a time.

**PR closes**: `Closes #1175`

---

## Issue Grouping Map

| Issue | Tasks | Title | Estimate | Closes With |
|-------|-------|-------|----------|-------------|
| #1175 | T001-T046 | A project's policy sets where security findings are stored and synced | XL | `Closes #1175` in the one PR |

**Grouping pattern**: Single issue
**Rationale**: One PR delivers the whole change, so it closes the issue that already exists. All 44 planned obligations in `test-plan.md`, O1 to O44, go to #1175.

---

## Parallelization Waves

| Wave | Mode | Tasks | Gate / Notes |
|------|------|-------|-------------|
| 0 | Sequential | T001 → T002 → T003 | The maintainer accepts the amended `finding-records-beside-reports.md` |
| 1 | Sequential | T004 → T005 → T006 → T007 → T008 → T009 | T009 passes |
| 2 | Parallel tests, then sequential code | T010 ‖ T011, then T012 → T013 → T014 → T015 → T016 → T017 | T017 passes |
| 3 | Parallel tests, then sequential code | T018 ‖ T019 ‖ T020, then T021 → T022 → T023 → T024 → T025 → T026 → T027 → T028 | T028 passes. Most of these tasks edit `_state_store.py` |
| 4 | Parallel tests, then sequential code | T029 ‖ T030 ‖ T031, then T032 → T033 → T034 → T035 → T036 → T037 → T038 | T038 passes |
| 5 | Sequential | T039 → T040 → T041 | T041 passes |
| 6 | T042 ‖ T043, then sequential | T042 ‖ T043, then T044 → T045 → T046 | T046 passes |

**Single-agent order**: T001 to T046, in order.

---

## Agent Fanning Instructions

One agent should write the code, since most tasks edit the same few files. In waves 2 to 4, the test files can go to separate agents, because each one is a new file.
