# Specification Analysis Report

Read: spec.md, plan.md, tasks.md, test-plan.md, and the one design record design.md lists. Every row of the test plan's `Inputs` table matches, and every planned obligation has a task.

| ID | Category | Severity | Location(s) | Summary | Outcome |
| --- | --- | --- | --- | --- | --- |
| C1 | C · Underspecification | MEDIUM | tasks.md T001 | T001 said to keep the earlier measurements but not that a new `wfctl measure` run could replace them. | Fixed: T001 copies the measurement files to history/ first. Decided against relying on the older copies in history/, which are from earlier rounds. |
| C2 | C · Underspecification | LOW | tasks.md T005, T009 | T009 selects a test by the word "findings", and T005 didn't say the test's name has it. | Fixed: T005 names the word. Decided against running the whole file in T009, since the link tests still fail then. |
| E1 | E · Coverage gaps | MEDIUM | tasks.md T037 | T037 was verified with the light pass, which fails while the link tests are still failing, so the release note couldn't be checked when the task says it can be done. | Fixed: T037 runs the release note check alone. Decided against moving T037 after the links, since it doesn't depend on them. |
| F1 | F · Inconsistency | MEDIUM | tasks.md T016, plan.md § Integration agreements | T016 said the branch edits no file another issue is changing, but the plan says #1181 and #1183 both edit `speckit-orchestrate`. | Fixed: T016 checks against the split on #1181 and names the shared file. Decided against changing FR-016, which already points to that split. |
| F2 | F · Inconsistency | MEDIUM | tasks.md T013, plan.md § What each edit says | The plan quotes #1104's step 8 text, and #1104's session reports that the text has changed since. | Fixed: T013 compares the merged text with the plan and the rules before the maintainer approves them. Decided against editing plan.md now, since #1104 hasn't merged and its text can change again. |
| F3 | F · Inconsistency | LOW | plan.md § The ten situations, tasks.md T030 | The plan blames the rules for any early stop that only the candidate makes. T030 takes the cause from the transcript, as the maintainer decided on 2026-12-15. | Accepted: the maintainer made this a nonblocking follow-up, and T030 already follows the decision. Filed as #1230 (existing). |

## Coverage summary

| Requirement | Has task? | Task IDs | Verification? |
| --- | --- | --- | --- |
| FR-001 | yes | T026, T030 | walkthrough |
| FR-002 | yes | T024, T026 to T029, T032 | walkthrough |
| FR-003 | yes | T022 | walkthrough |
| FR-004 | yes | T005, T008, T039 | test and review |
| FR-005 | yes | T021, T022, T024, T026, T032 | walkthrough |
| FR-006 | yes | T021, T022 | walkthrough |
| FR-007 | yes | T024, T039 | walkthrough and review |
| FR-008 | yes | T021, T024, T032 | walkthrough |
| FR-009 | yes | T039 | review |
| FR-010 | yes | T032 | walkthrough |
| FR-011 | yes | T022, T026, T039 | walkthrough and review |
| FR-012 | yes | T014, T032, T039 | walkthrough and review; the restart is a stated limit |
| FR-013 | yes | T003, T008, T014 | test |
| FR-014 | yes | T004, T010 to T012, T015 | test and walkthrough |
| FR-015 | yes | T016 | command and test |
| FR-016 | yes | T016, T039 | review |
| FR-017 | yes | T038, T039 | maintainer's answer |
| FR-018 | yes | T034, T039 | review |
| FR-019 | yes | T020, T034, T036, T039 | pair check and review |
| FR-020 | yes | T030, T039 | walkthrough and review |
| SC-001 | yes | T026, T030 | walkthrough |
| SC-002 | yes | T024, T026 to T030 | walkthrough |
| SC-003 | yes | T035 | maintainer's judgment |
| SC-004 | yes | T032 | walkthrough |
| SC-005 | yes | T006, T016 | test |

**Constitution alignment issues:** none. The repository has no constitution.

**Unmapped tasks:** none. T001, T002, T017 to T019, T025, T033, T037, T040, and T041 are setup, approval, or delivery work the plan names.

**Verification gaps:** none after the fixes above.

## Metrics

- Total requirements: 25
- Total tasks: 41
- Coverage: 100%
- Ambiguity count: 0
- Duplication count: 0
- Critical issues: 0

## Next actions

No CRITICAL or HIGH finding stands. One LOW finding stands, and #1230 holds it. The next step is `/speckit.decompose`.

- **Situation 10 blames the rules for any early stop** — Filed as #1230 (existing).

Remediation: settled
