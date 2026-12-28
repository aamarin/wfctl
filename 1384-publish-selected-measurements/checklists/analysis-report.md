# Specification Analysis Report

| ID | Category | Severity | Location(s) | Summary | Recommendation |
| --- | --- | --- | --- | --- | --- |
| E1 | Coverage gap | MEDIUM | `design/1384-private-sync-reuses-spec-store.md` Consequences, tasks.md T036 | The record says the reference page tells the user that the sync pushes every unpushed commit in the private checkout. No task said so. | Fixed: T036 now says it, and says wfctl doesn't check that the repository is private |
| F1 | Inconsistency | LOW | plan.md Scale/Scope, design 7 | The plan counts one new module and one new command. Its design section, the contract, and the tasks have two of each. | Accepted: see below |

## Coverage

| Requirement | Has task? | Tasks | Verification? |
| --- | --- | --- | --- |
| FR-001 | yes | T004, T008, T012 | yes |
| FR-002 | yes | T006, T010 | yes |
| FR-003 | yes | T006, T011 | yes |
| FR-004 | yes | T005, T014 | yes |
| FR-005 | yes | T014, T016 to T018, T020 | yes |
| FR-006 | yes | T014 to T020 | yes |
| FR-007 | yes | T016, T020, T024 | yes |
| FR-008 | yes | T022, T026 | yes |
| FR-009 | yes | T022, T025 | yes |
| FR-010 | yes | T024, T030 | yes |
| FR-011 | yes | T023, T028, T029 | yes |
| FR-012 | yes | T023, T027 | yes |
| FR-013 | yes | T032, T034 | yes |
| FR-014 | yes | T032, T033 | yes |
| FR-015 | yes | T006, T010 | yes |

Every obligation, O1 to O38, is named by a test task, and every case, C1 to C46, is named by a task.

**Unmapped tasks**: T001 to T003 are setup, and T036 to T043 are polish.

**Constitution**: the repository has none.

**Open plan review findings**: PR-032 and PR-033 are carried by T015 and T019. PR-034 isn't material. T012 names the files correctly in the message, and the message gives no command that clears the commit.

## Metrics

- Requirements: 15
- Tasks: 43
- Coverage: 100%
- Ambiguity: 0
- Duplication: 0
- Critical: 0

## Next actions

One LOW finding stands. It was accepted because it changes nothing anyone builds, and an edit to `plan.md` would call for a fourth plan review. Go on to `/speckit.decompose`.

Remediation: settled
