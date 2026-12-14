# Specification Analysis Report

Scanned spec.md, plan.md, and tasks.md, with test-plan.md, data-model.md, contracts/measurement-summary.md, and the three design records design.md lists. Every row of the test plan's `Inputs` table matches its file, and every `planned` obligation (O2 - O34) is carried by a tagged task.

| ID | Category | Severity | Location(s) | Summary | Recommendation |
| --- | --- | --- | --- | --- | --- |
| F1 | Inconsistency | MEDIUM | spec.md FR-006; plan.md § Where each rule's evidence comes from | FR-006 gives `implementation` to `implement` or a declared step. The plan gives it to any step that isn't built in, because the records don't list declared steps. | Accepted: the plan settles a case FR-006 leaves open, and the testing review read it the same way. Editing spec.md now would make the reviewed test plan stale. Reword FR-006 at the next spec edit. |
| F2 | Inconsistency | LOW | data-model.md § Context `windows`; plan.md § Where each rule's evidence comes from | data-model.md ends a never-completed run's window at any review start or step event. The plan ends it at a run start in the same group, a sign-off, or a `start` or `resume`. | Accepted: T010 and T022 follow the plan. Correct data-model.md before the PR. |
| E1 | Coverage gap | MEDIUM | spec.md FR-016, US6; tasks.md | FR-016 (rule 8, task counts) has no task. | Accepted: FR-016 is conditional on `step-events-carry-task-counts`, which waits for the maintainer (test plan E1). |
| F3 | Inconsistency | LOW | tasks.md T014, T015, T035, T036; test-plan.md C11, C22, C26, C29 | The tasks are stricter than the cases they cite: T015 pairs rules separately by call kind, T014 lists every sign-off closer, and T035 and T036 use `implementation` as the position value where C11 and C26 say `implement`. | Accepted: the tasks carry the corrected version of open testing findings TR-027, TR-028, and TR-031. Refine the test plan to match at its next run. |

**Coverage Summary Table:**

| Requirement Key | Has Task? | Task IDs | Verification? | Notes |
| --- | --- | --- | --- | --- |
| FR-001 | yes | T004 - T017, T019 - T023 | yes | |
| FR-002 | yes | T015, T019 - T023 | yes | rule 8 excluded, see E1 |
| FR-003 | yes | T006, T018 | yes | |
| FR-004 | yes | T010, T011 | yes | |
| FR-004a | yes | T014 | yes | |
| FR-005 | yes | T009 | yes | |
| FR-006 | yes | T008, T017 | yes | see F1 |
| FR-007 | yes | T035, T036 | yes | |
| FR-008 | yes | T028 | yes | |
| FR-009 | yes | T028 | yes | |
| FR-010 | yes | T028, T035 | yes | |
| FR-011 | yes | T028 | yes | |
| FR-012 | yes | T037, T039 | yes | |
| FR-013 | yes | T041, T044, T047 | yes | |
| FR-014 | yes | T042, T045 | yes | |
| FR-015 | yes | T043, T048 | yes | |
| FR-016 | no | | | conditional, see E1 |
| FR-017 | yes | T030 | yes | |
| FR-018 | yes | T029 | yes | |
| FR-019 | yes | T025, T026 | yes | |
| SC-001 | yes | T051 | manual | |
| SC-002 | yes | T028 | yes | |
| SC-003 | yes | T051 | manual | |
| SC-004 | yes | T030 | yes | |
| SC-005 | yes | T042, T045 | yes | |

**Constitution Alignment Issues:** none. `.specify/memory/constitution.md` is absent.

**Design-record contradiction (pass G):** none. Read `call-activity-from-evidence` (accepted), `step-events-carry-task-counts` (proposed), and `design/1180-activity-evidence-ladder` (proposed). T002 builds the rules in `_activity.py` as the ladder record decides, and no task adds task counts to step events.

**Unmapped Tasks:** none. T001 - T003 and T053 - T055 are setup and polish.

**Verification Gaps:** none. Every implementation task names the tests that verify it, and each phase ends with a merge gate.

**Metrics:**

- Total requirements: 25 (20 functional, 5 success criteria)
- Total tasks: 55
- Coverage: 96% (24 of 25)
- Ambiguity count: 0
- Duplication count: 0
- Critical issues count: 0

## Next Actions

No CRITICAL finding stands. Two MEDIUM and two LOW findings stand, accepted rather than fixed: the spec, data model, and test plan lag the plan in three places, and FR-016 waits on the maintainer. Proceed to `/speckit.decompose`, and correct data-model.md, FR-006, and the test plan's C11, C22, C26, and C29 before the PR opens.

Remediation: settled
