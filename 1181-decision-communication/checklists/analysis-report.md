## Specification Analysis Report

Analyzed 2026-12-21, after remediation: `spec.md`, `plan.md` (c50e87a, signed off), and `tasks.md` (50 tasks), with `test-plan.md`, `data-model.md`, `research.md`, and the contracts beside them. The repository has no `.specify/memory/constitution.md`, so the gates come from `AGENTS.md` and `docs/architecture/testing-policy.md`, as plan.md § Constitution Check records. `design.md` lists no level-3 design record.

| ID | Category | Severity | Location(s) | Summary | Recommendation |
| --- | --- | --- | --- | --- | --- |
| C1 | Underspecification | MEDIUM | tasks.md T019, T021, Phase 3 Verification, Parallel opportunities | T019 put C30 in a new `tests/test_asking_exceptions.py`, a file plan.md § Project Structure doesn't list. The plan places the inventory tests in `tests/test_asking_rules.py`. | Fixed: C30 now goes in `tests/test_asking_rules.py`, and the commands and the parallel note were updated to match. |
| E1 | Coverage gaps | MEDIUM | agreed-scope.md AC3, AC6, AC8, AC12; test-plan.md O20 - O22 | Four agreed criteria have no planned verification. Each one's obligation is escalated to the maintainer, and `wfctl scope check` reports them as waiting on the maintainer. | Accepted: the maintainer answered E1 - E3 on 2026-12-21. AC3 is approved at PR review, AC6 and AC12 stay unverified with no paid run, and AC8 keeps the exceptions with a table of what's outstanding. The PR names #1181 without a closing keyword, so the issue stays open for all four. |

**Coverage Summary Table:**

| Requirement Key | Has Task? | Task IDs | Verification? | Notes |
| --- | --- | --- | --- | --- |
| FR-001 | yes | T022, T027 | C13 | |
| FR-002 | yes | T023, T027 | C14 | |
| FR-003 | yes | T022, T027 | C13 | |
| FR-004 | yes | T027, T028 | C15 | |
| FR-005 | yes | T017 | C11 | |
| FR-006 | yes | T004, T015 | C1, C2 | |
| FR-007 | yes | T005, T006, T015 | C3, C4 | |
| FR-008 | yes | T007, T015 | C5 | |
| FR-009 | yes | T008, T015 | C6, C7 | |
| FR-010 | yes | T009, T015 | C8 | |
| FR-011 | yes | T010, T011, T015 | C9, C21 | |
| FR-012 | yes | T016 - T018, T045 | C11, C23 | owner check at PR review |
| FR-013 | yes | T012, T018, T047 | C22, C35 | |
| FR-014 | yes | T039, T040 | C17 | |
| FR-015 | yes | T028, T044 | C15, C19 | |
| FR-016 | yes | T031, T037 | C18, C29 | |
| FR-017 | yes | T024, T027, T048 | C26, C36 | |
| FR-018 | yes | T032 - T034 | C24, C27, C28 | |
| FR-019 | yes | T019, T020, T049 | C30, C31 | |
| FR-020 | yes | T037, T049 | C29, C31 | |
| FR-021 | yes | T025, T027, T048 | C32, C36 | |
| FR-022 | yes | T035, T036 | C33, C34 | |
| SC-001 | yes | T004, T017 | C1, C11 | |
| SC-002 | yes | T016, T045 | C11, C23 | |
| SC-003 | yes | T031 | C18 | |
| SC-004 | yes | T031, T038 | C18 | |
| SC-005 | yes | T039 | C17 | |
| SC-006 | yes | T033, T034 | C27, C28 | |
| SC-007 | yes | T035 | C33 | |

**Constitution Alignment Issues:** none. No constitution file exists, and the `AGENTS.md` gates are each carried: failing tests first (T014, T026, T039), `install-skills` with an exercise of the guide (T032, T043), the full verify (T044), and the release note (T042).

**Unmapped Tasks:** none. T001 - T003 are setup for US2, and T042 - T050 are the definition of done and the pre-PR walkthroughs.

**Verification Gaps:** none. Every user story has an `Independent Test` and a `Verification` block, and every implementation task names its verification.

**Test plan:** every `Inputs` row matches its file. Every `planned` obligation is named by a task.

**Design records:** none, since design.md records no level-3 decision.

**Metrics:**

- Total requirements: 29 (22 functional, 7 success criteria)
- Total tasks: 50
- Coverage: 100% of requirements have at least one task
- Ambiguity count: 0
- Duplication count: 0
- Critical issues count: 0

### Next Actions

No CRITICAL or HIGH finding stands. One MEDIUM finding was fixed in `tasks.md`. The other MEDIUM finding stands as the maintainer decided, with #1181 kept open for it. Proceed to `/speckit.decompose`.

Remediation: settled
