# Specification Analysis Report

Scanned `spec.md`, `plan.md`, and `tasks.md`, with `data-model.md`, `research.md`, `contracts/cli-and-report.md`, `quickstart.md`, and `test-plan.md` beside them. The repository has no `.specify/memory/constitution.md`, so the gates are the ones `plan.md`'s Constitution Check takes from `AGENTS.md` and the accepted records. `design.md` lists no level-3 design record.

`wfctl scope check` reports that the issue matches the agreed scope, and that the agreed scope lists no acceptance criteria.

## Findings

| ID | Category | Severity | Location(s) | Summary | Recommendation |
| --- | --- | --- | --- | --- | --- |
| F1 | Inconsistency | MEDIUM | spec.md FR-019; tasks.md T039, T042; contracts/cli-and-report.md item 2 | FR-019 says a reader treats an older summary as unmarked and says so. The contract and the first draft of T039 and T042 printed a plain "unknown". | T039 asserts that the line says the summary has no ownership marks, and T042 prints it and brings the contract's item 2 into line. |
| F2 | Inconsistency | LOW | spec.md Key Entities ("Round entry"); data-model.md "Round entry"; tasks.md T025 | The spec calls the `review-round` event a "round entry", while `data-model.md` uses the same name for an item in the summary's `rounds` list. | tasks.md says which name means which, and the tasks use "the `review-round` event" and "the `rounds` list". |
| F3 | Inconsistency | LOW | research.md R7; tasks.md T005 | R7 puts `SCHEMA` and `RULES` in `_summary.py`, but they live in `_records.py` and `_activity.py`. | T005 names the files the constants are in. |
| E1 | Coverage gap | MEDIUM | spec.md Validation Strategy; tasks.md T052 | The spec asks that `wfctl measure` on this branch produces a summary with the ownership block and schema 2, and no task checked it. | T052 checks `measurement.json` after the fresh measurement. |

## Coverage summary

| Requirement | Has task? | Task IDs | Verification? |
| --- | --- | --- | --- |
| FR-001 | yes | T009, T031 | C8, C3, C4 |
| FR-002 | yes | T010, T011, T025, T026 | C9, C10 |
| FR-003 | yes | T012, T013, T025 | C11, C12 |
| FR-004 | yes | T014, T025 | C13 |
| FR-005 | yes | T017, T026, T027 | C18, C10 |
| FR-006 | yes | T017, T029 | C18, C8 |
| FR-007 | yes | T015, T026 | C16 |
| FR-008 | yes | T033, T035 | C15 |
| FR-009 | yes | T034, T036 | C14 |
| FR-010 | yes | T022, T023, T030 | C19, C27 |
| FR-011 | yes | T022, T030 | C19 |
| FR-012 | yes | T017, T022, T030 | C18, C19 |
| FR-013 | yes | T007, T022, T025 | C2, C19 |
| FR-014 | yes | T019, T028 | C25 |
| FR-015 | yes | T020 | C26 |
| FR-016 | yes | T023, T041 | C27 |
| FR-017 | yes | T040, T042 | C24 |
| FR-018 | yes | T038, T042 | C20 |
| FR-019 | yes | T039, T042, T045 | C21, C22 |
| FR-020 | yes | T005, T017 | C18 |
| FR-021 | yes | T021 | C28 |
| SC-001 | yes | T014, T017 | C13, C18 |
| SC-002 | yes | T015, T019, T029 | C16, C25 |
| SC-003 | yes | T009 | C8 |
| SC-004 | yes | T044 | C30 |
| SC-005 | yes | T039, T040, T042 | C21, C24 |

Every obligation in `test-plan.md` whose disposition is `planned` has a test task naming its ID. Every row of the test plan's `Inputs` table matches its file.

## Metrics

- Requirements: 21 functional, 5 success criteria
- Tasks: 52
- Coverage: 100% of requirements have at least one task, before and after remediation
- Ambiguity: 0
- Duplication: 0
- Critical issues: 0

## Next actions

Nothing stands. All four findings were fixed in `tasks.md`, so `/speckit.decompose` can run.

Remediation: settled
