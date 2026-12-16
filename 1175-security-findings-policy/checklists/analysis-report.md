# Specification Analysis Report

Every finding below was fixed in `tasks.md` during this run. `plan.md` and `spec.md` are unchanged.

| ID | Category | Severity | Location | Summary | Outcome |
| --- | --- | --- | --- | --- | --- |
| F1 | Inconsistency | HIGH | tasks.md introduction, plan.md § One store run | The task list said the plan always wins, while its own points on PR-069 and PR-070 differ from the plan | Fixed: the four points win over the plan |
| F2 | Inconsistency | MEDIUM | plan.md §§ Which files are sensitive and Unpushed commits, data-model.md § Private folder | The plan uses one function for what the store sends and what it unstages, shares four parts with #1121, and checks only the branch's folder. The agreement with #1121 changed all three | Fixed: points 3 and 4 in tasks.md state the new rules |
| E1 | Coverage | MEDIUM | tasks.md T046 | The last gate left out `wfctl doctor`, which `AGENTS.md` asks for | Fixed: T046 runs it |
| E2 | Coverage | MEDIUM | tasks.md T005, T012, Phases 4 and 5 | Some tasks named a case that passes only after a later task | Fixed: T005 and T012 name what they can pass, and the introduction says each phase's gate needs all of its cases |
| C1 | Underspecification | LOW | tasks.md T023, T039 | The line for an address that refuses a push had no wording, and C70 needs a fixed file name | Fixed: both tasks say what to do |

## Coverage

| Requirement | Tasks | Verification |
| --- | --- | --- |
| FR-001 | T010, T012, T018 | Cases in test-plan.md |
| FR-002 | T010, T012 | Cases in test-plan.md |
| FR-003 | T007, T008 | Cases in test-plan.md |
| FR-004 | T007, T008, T039 | Cases in test-plan.md |
| FR-005 | T010, T012 | Cases in test-plan.md |
| FR-006 | T011, T015, T029, T033 | Cases in test-plan.md |
| FR-007 | T015, T029 | Cases in test-plan.md |
| FR-008 | T030, T032, T033 | Cases in test-plan.md |
| FR-009 | T022, T023, T031, T036 | Cases in test-plan.md |
| FR-010 | T014, T029, T034 | Cases in test-plan.md |
| FR-011 | T011, T016, T029 | Cases in test-plan.md |
| FR-012 | T018, T019, T021, T025 | Cases in test-plan.md |
| FR-013 | T018, T019, T025 | Cases in test-plan.md |
| FR-014 | T011, T019, T031, T033 | Cases in test-plan.md |
| FR-015 | T030, T037 | Cases in test-plan.md |
| FR-016 | T019, T022, T030 | Cases in test-plan.md |
| FR-017 | T018, T027 | Cases in test-plan.md |
| FR-018 | T015, T029 | Cases in test-plan.md |
| FR-019 | T011, T015 | Cases in test-plan.md |
| FR-020 | T039, T040 | Cases in test-plan.md |
| FR-021 | T042, T044 | Cases in test-plan.md |
| SC-001 | T011, T019 | Cases in test-plan.md |
| SC-002 | T007, T011, T018, T019, T029, T030, T031 | Cases in test-plan.md |
| SC-003 | T011, T019, T031 | Cases in test-plan.md |
| SC-004 | T010, T012 | Cases in test-plan.md |
| SC-005 | T030, T037 | Cases in test-plan.md |

All 44 planned obligations have a test task, and all 69 cases to run are in a task. C23 reuses existing tests, and C46 is withdrawn.

**Constitution Alignment Issues:** None. This repository has no constitution, and `plan.md` § Constitution Check takes its gates from `AGENTS.md` and the accepted records.

**Unmapped Tasks:** T001, T002, T003, T043, T045, and T046 support the change and carry no requirement.

**Verification Gaps:** None.

## Metrics

- Total Requirements: 26 (21 functional, 5 success criteria)
- Total Tasks: 46
- Coverage: 100%
- Ambiguity Count: 0
- Duplication Count: 0
- Critical Issues Count: 0

## Next Actions

No finding is open, so `/speckit.decompose` can run. T001 needs the maintainer to accept the amended `finding-records-beside-reports.md` before any code.

Remediation: settled
