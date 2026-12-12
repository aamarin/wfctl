# Specification Analysis Report: 810-pre-open-import-check

Read: spec.md, plan.md, tasks.md, test-plan.md, research.md, data-model.md,
contracts/pre-open-output.md, quickstart.md, and the records
`docs/architecture/design/810-import-check-existing-flags.md` (proposed) and
`docs/architecture/pre-open-runs-trunk-import-check.md` (accepted). No
constitution exists at `.specify/memory/constitution.md`.

## Findings

| ID | Category | Severity | Location | Summary | Outcome |
| --- | --- | --- | --- | --- | --- |
| F1 | Inconsistency | MEDIUM | spec.md FR-004; tasks.md T010; contracts | FR-004 said the rule problem's lines are the script's output, while the contract and T010 add a header line first | Fixed: FR-004 names the header line |
| F2 | Inconsistency | LOW | spec.md Functional Requirements | FR-013 sat above FR-012 | Fixed: reordered |
| C1 | Underspecification | LOW | tasks.md T006, T018 | T018 lowers `SCRIPT_TIMEOUT` with monkeypatch, which only works if `_run_script` reads it at call time; T006 didn't say so | Fixed: T006 says to read it at call time |

## Coverage

| Requirement | Tasks |
| --- | --- |
| FR-001 | T010, T016, T019 |
| FR-002 | T009 |
| FR-003 | T019 |
| FR-004 | T008, T010 |
| FR-005 | T016, T017 |
| FR-006 | T011, T012, T016 |
| FR-007 | T018 |
| FR-008 | T021, T022, T023 |
| FR-009 | T002, T005 |
| FR-010 | T024 |
| FR-011 | T003, T004 |
| FR-012 | T005, T027 |
| FR-013 | T015, T016 |

Requirement-to-task coverage: 13 of 13 (100%). Every `planned` obligation in
`test-plan.md` has a task naming its ID. Every `Inputs` row matches its file.

Pass G read two records. The tasks run the trunk's copy, read the approval
check in two passes, keep the rule check to one run, add two `CHECKS`
entries in a new module beside `_pre_open.py`, and share the path as one
constant, which is what both records' Decision and Consequences sections
bind. No task reverses either record.

## Metrics

- Requirements: 13
- Tasks: 28
- Coverage: 100%
- Ambiguities: 0
- Duplications: 0
- Critical issues: 0

## Next Actions

No finding stands. Proceed to `/speckit.decompose`.

Remediation: settled
