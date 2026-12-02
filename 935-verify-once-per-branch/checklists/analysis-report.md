# Specification Analysis Report

Feature: `935-verify-once-per-branch`. Read `spec.md`, `plan.md`, and `tasks.md`, with `research.md`, `data-model.md`, `contracts/cli.md`, `quickstart.md`, and `design.md` as supporting context. This report reflects the artifacts after remediation.

The repository has no `.specify/memory/constitution.md`. Pass D checked the artifacts against the gates the plan uses in its place, which are `AGENTS.md`'s definition of done and the accepted records `wfctl arch context` prints for this branch.

## Findings

| ID | Category | Severity | Location(s) | Summary | Outcome |
| --- | --- | --- | --- | --- | --- |
| F1 | Inconsistency | MEDIUM | spec.md US5 scenario 2; tasks.md T041 | The spec and T041 named only `wfctl/_<name>.py` and `wfctl/<name>.py`. The record `935-light-list-matches-test-names` rule 3 and plan R11 also cover `wfctl/<path>/_<name>.py`. Without it, a change to `wfctl/evidence/_timings.py`, which T040 edits, selects no tests. | Fixed: scenario 2 and T041 now name all three forms, and T041 gives `wfctl/evidence/_timings.py` as an example. |
| E1 | Coverage gap | MEDIUM | spec.md SC-001; tasks.md Phase 9 | SC-001, exactly one full run across two review rounds, had no task. `quickstart.md` step 7 and the spec's Validation Strategy describe it, but no task ran them. | Fixed: added T049, which runs `quickstart.md` steps 4 to 7 and checks `events.jsonl` and `wfctl timings`. |
| E2 | Coverage gap | MEDIUM | spec.md Edge Cases; contracts/cli.md malformed row; tasks.md T008, T013 | T013 implements `wfctl verify --light` refusing a malformed `verify_light`, but it verified only against T008 and T009, which test the missing and empty cases. | Fixed: T008 now tests the malformed case too, with the same three checks. |
| F2 | Inconsistency | MEDIUM | tasks.md T001, T046 | T001 gave `tests/test_guard_entry.py`'s three known failures as its reason, but didn't run that file. T046 compares the full suite against T001's list, so those failures would read as new. | Fixed: T001 now runs `tests/test_guard_entry.py`. |
| E3 | Coverage gap | LOW | spec.md Edge Cases (tree changes during a light run); contracts/cli.md "tree moved" row; tasks.md T016 | No test covered a light run that ends inconclusive. | Fixed: T016 now adds a test for the tree changing during the light run. |
| F3 | Inconsistency | LOW | tasks.md User Story Dependencies | "US4 and US1 stand alone once Phase 2 is done" contradicted Phase Dependencies, since T016 calls the `--light` option that T013 adds. | Fixed: the line now says US1 builds on T013. |
| F4 | Inconsistency | LOW | spec.md FR-017; plan.md Project Structure, R12; tasks.md T045 | The plan and T045 edit `fanning-out-code-review`, but FR-017 named only three files. | Fixed: FR-017 now says the `fanning-out-code-review` skill tells a reviewer to run neither command. |

No CRITICAL or HIGH findings. No finding was filed.

## Coverage Summary

| Requirement Key | Has Task? | Task IDs | Verification? | Notes |
| --- | --- | --- | --- | --- |
| FR-001 | Yes | T003, T005, T011, T015 | Yes | |
| FR-002 | Yes | T011, T015 | Yes | |
| FR-003 | Yes | T004, T005, T006, T016, T020 | Yes | |
| FR-004 | Yes | T004, T005 | Yes | |
| FR-005 | Yes | T006, T007, T016, T039, T040 | Yes | |
| FR-006 | Yes | T017, T021 | Yes | |
| FR-007 | Yes | T024, T025, T029 - T032 | Yes | |
| FR-008 | Yes | T019, T023 | Yes | |
| FR-009 | Yes | T034, T037 | Yes | |
| FR-010 | Yes | T035, T037 | Yes | |
| FR-010a | Yes | T035, T037 | Yes | The no-cache clause has no test, since nothing in the plan caches. |
| FR-011 | Yes | T027, T033, T036, T038 | Yes | |
| FR-012 | Yes | T026 | Yes | |
| FR-013 | Yes | T018, T022 | Yes | |
| FR-014 | Yes | T010 - T012, T014, T015 | Yes | |
| FR-015 | Yes | T008, T009, T013 | Yes | Malformed case added (E2). |
| FR-016 | Yes | T039, T040 | Yes | |
| FR-017 | Yes | T044, T045 | Yes | Read after `install-skills`. |
| FR-018 | Yes | T041 - T043 | Yes | |
| SC-001 | Yes | T049 | Yes | Added (E1). |
| SC-002 | Yes | T048 | Yes | |
| SC-003 | Yes | T027, T036 | Yes | |
| SC-004 | Yes | T026 | Yes | |
| SC-005 | Yes | T017, T019, T024 | Yes | |

## Constitution Alignment Issues

None. There is no constitution file. Against the substitutes, T002 commits the release note (`change-carries-release-note`), every story writes its failing tests first (`testing-policy`), only `wfctl verify` writes either record (`wfctl-runs-the-verification`), and `_evidence` imports only the shared `tracker` package (`contexts-are-packages`).

## Design records

Design records: 2 listed in design.md

- docs/architecture/design/935-verify-kinds-in-separate-records.md
- docs/architecture/design/935-light-list-matches-test-names.md

Both are `proposed`. Pass G compared every task against each record's Decision and Consequences and found no task that reverses either. The two level-2 records `design.md` lists, `light-verify-between-review-rounds` and `open-pr-ends-local-full-verify`, were read the same way and agree with the tasks.

## Unmapped Tasks

T001, T002, T046, T047 are setup and definition-of-done tasks, which is expected.

## Metrics

- Total requirements: 24 (19 functional requirements and 5 success criteria)
- Total tasks: 49
- Coverage: 100% after remediation (96% before, with SC-001 uncovered)
- Ambiguity count: 0
- Duplication count: 0
- Critical issues count: 0

## Next Actions

No CRITICAL or HIGH finding stands, and every finding was fixed in the artifacts. The feature can proceed to `/speckit.decompose`.

Remediation: settled
