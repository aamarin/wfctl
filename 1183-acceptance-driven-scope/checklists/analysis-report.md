## Specification Analysis Report

Read: `spec.md`, `plan.md`, `tasks.md`, `test-plan.md`, both contracts, `data-model.md`, `research.md`, the listed design record, and the accepted decisions. This report describes the files after remediation.

| ID | Category | Severity | Location(s) | Summary | Recommendation |
| --- | --- | --- | --- | --- | --- |
| C1 | Underspecification | HIGH | tasks.md T003 | The walkthroughs would run the installed `wfctl` 0.32.0, which has no `scope` command, so none of them could pass | Fixed: T003 installs this worktree in a scratchpad virtual environment and puts it first on `PATH` |
| C2 | Underspecification | MEDIUM | tasks.md T022, T023 | `speckit-orchestrate` and `test-planning` have their own `allowed-tools` lines, and the tasks added the grants only to the commands | Fixed: both tasks name the skill line too |
| F1 | Inconsistency | MEDIUM | tasks.md T008, T015, T032 | C14 compares its list with every refusal in `_scope.py`, so it would fail from T018 until T032 | Fixed: T015 adds the `amended` and `declined` refusals, and T032 adds the `editorial` ones |
| F2 | Inconsistency | MEDIUM | tasks.md T017, T020 to T023 | Each task was verified with the whole of `test_scope_callers.py`, which passes only after T024 | Fixed: C12 has one case per file, and each task runs its own |
| F3 | Inconsistency | LOW | plan.md Order of work, tasks.md phases | The plan orders the work by slice and the tasks by story, with nothing linking the two | Fixed: the Dependencies section maps each slice to its tasks |
| F4 | Inconsistency | LOW | research.md R1, contracts/readers-and-callers.md, tasks.md T051 | research.md reads the issue only when `agreed-scope.md` exists, while the contract reads it when either file does | Fixed: T051 states the contract's condition and why |
| E1 | Coverage | LOW | tasks.md T002 | T002 was verified by running a file with no tests yet, which pytest reports as a failure | Fixed: T002 is verified with the T005 tests |

**Design records:** 1 listed in design.md

- docs/architecture/design/1183-agreed-text-apart-from-changes.md, `proposed`. No task reverses its Decision or Consequences.

**Test plan:** every `Inputs` row matches its file, and each of the 40 planned obligations has a task that names it and carries its cases.

**Coverage Summary Table:**

| Requirement Key | Has Task? | Task IDs | Verification? | Notes |
| --- | --- | --- | --- | --- |
| FR-001 | Yes | T005 | Yes | O1 |
| FR-002 | Yes | T005 | Yes | O2 |
| FR-003 | Yes | T015 | Yes | O3 |
| FR-004 | Yes | T006, T015, T016, T032, T041, T050 | Yes | O4 |
| FR-005 | Yes | T007, T031 | Yes | O5 |
| FR-006 | Yes | T006, T041, T050 | Yes | O6 |
| FR-007 | Yes | T050 | Yes | O7 |
| FR-008 | Yes | T041 | Yes | O8 |
| FR-009 | Yes | T016, T017, T026, T027, T035, T038 | Yes | O9 |
| FR-010 | Yes | T031, T034 | Yes | O10 |
| FR-011 | Yes | T008, T015, T029, T032 | Yes | O11, O27 |
| FR-012 | Yes | T015 | Yes | O12 |
| FR-013 | Yes | T015, T026, T029, T031 | Yes | O13, O36 |
| FR-014 | Yes | T026, T038 | Yes | O14, O33 |
| FR-015 | Yes | T038 | Yes | O14 |
| FR-016 | Yes | T039 | Yes | O15 |
| FR-017 | Yes | T048 | Yes | O16 |
| FR-018 | Yes | T042, T047 | Yes | O17, O30 |
| FR-019 | Yes | T048 | Yes | O16 |
| FR-020 | Yes | T015, T017, T028, T031, T035 | Yes | O18, O19, O32 |
| FR-021 | Yes | T059 | Yes | O20 |
| FR-022 | Yes | T017, T035, T059 | Yes | O20, O21 |
| FR-023 | Yes | T059 | Yes | O20 |
| FR-024 | Yes | T015, T029, T031 | Yes | O28, O29, O36 |
| FR-025 | Yes | T008, T028 | Yes | O34 |
| FR-026 | Yes | T008, T015, T028, T029, T032 | Yes | O35, O40 |
| SC-001 | Yes | T016, T017, T026, T027, T035, T038 | Yes | O9 |
| SC-002 | Yes | T015, T031, T034 | Yes | O10, O18 |
| SC-003 | Yes | T038 | Yes | O14 |
| SC-004 | Yes | T052 | Yes | O22 |
| SC-005 | Yes | T061 | Yes | O38 |

**Constitution Alignment Issues:** none could be checked, since the repository has no constitution. plan.md takes its gates from AGENTS.md instead.

**Unmapped Tasks:** T001 to T004, T012, T054 to T058, T060, and the merge gates support the delivery and carry no requirement of their own.

**Verification Gaps:** none after remediation.

**Metrics:**

- Total Requirements: 31
- Total Tasks: 62
- Coverage: 100%
- Ambiguity Count: 0
- Duplication Count: 0
- Critical Issues Count: 0

## Next Actions

No finding stands. Continue with `/speckit.decompose`.

Remediation: settled
