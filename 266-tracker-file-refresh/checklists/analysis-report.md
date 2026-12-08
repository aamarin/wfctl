# Specification Analysis Report

Read: `spec.md`, `plan.md`, `tasks.md`, and `test-plan.md`. This repository has no `.specify/memory/constitution.md`, so pass D read the gates `plan.md` takes from `AGENTS.md` and the accepted records.

Design records: 2 listed in design.md
  docs/architecture/design/266-backend-dir-placeholder.md (proposed)
  docs/architecture/design/266-github-copies-retired.md (proposed)

Test plan inputs: all 13 rows match their recomputed identities.

## Findings

| ID | Category | Severity | Location(s) | Summary | Recommendation |
| --- | --- | --- | --- | --- | --- |
| F1 | Inconsistency | MEDIUM | tasks.md T019, T024 | T019 moves the backend out of `wfctl/agents/trackers/` while the install copy loop still reads that path, and T024 removes the loop later, so install breaks between the two commits | Land T019 and T024 in one commit |
| F2 | Inconsistency | MEDIUM | tasks.md T037; contracts/cli.md | T037 printed `file(s)`, while the contract says the noun is `file` when the count is 1 | Match the contract |
| F3 | Coverage | MEDIUM | tasks.md T025, T039; research.md §1 | The six tests research.md lists as "Changed to a custom backend name" were assigned only through T039's doctor task, although four of them are install tests that break at T024 | Change all six in T025; T039 only withdraws the two doctor tests |
| F4 | Inconsistency | LOW | tasks.md T005 | T005's verification named T019, the folder move, instead of T023, which runs the six test files | Point at T023 |
| F5 | Coverage | LOW | tasks.md T002 | T002's verification read a line the CI log doesn't print | Verify with T027 passing in CI |

## Coverage summary

| Requirement | Has task? | Task IDs | Verification? |
| --- | --- | --- | --- |
| FR-001 | yes | T004, T021 | T007 |
| FR-002 | yes | T021 | T008 |
| FR-003 | yes | T021 | test_tracker_check_ok (O3, reused) |
| FR-004 | yes | T020, T021 | T009, T013 |
| FR-005 | yes | T021 | T010 |
| FR-006 | yes | T021, T022 | T012, T014 |
| FR-007 | yes | T024 | T015 |
| FR-008 | yes | T036, T037 | T028, T030, T032 |
| FR-009 | yes | T035, T036, T038 | T027, T029, T034 |
| FR-010 | yes | T036 | T031, T042 |
| FR-011 | yes | T036 | T041 |
| FR-012 | yes | T039, T043 | T032, T041 |
| FR-013 | yes | T019 | T018 |
| FR-014 | yes | T049 | T045 to T048 |
| FR-015 | yes | T019 | T016, T017 |
| FR-016 | yes | T051, T052 | T055 |
| SC-001 to SC-005 | yes | as FR-001, FR-008, FR-009, FR-014 | T028 to T032, T045 |

Every `planned` obligation in `test-plan.md` (O1, O2, O4 to O29) is named by at least one task. O3 is `reused`.

Unmapped tasks: none. Setup, merge gate, and polish tasks map to the definition of done.

## Metrics

- Total requirements: 16 FR, 5 SC
- Total tasks: 56
- Coverage: 100%
- Ambiguity count: 0
- Duplication count: 0
- Critical issues: 0

## Next actions

No finding stands. All five were fixed in `tasks.md`, so `/speckit.decompose` can run.

Remediation: settled
