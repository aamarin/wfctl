## Specification Analysis Report

This second run, on 2026-12-08, reads `spec.md`, `plan.md`, and `tasks.md` after
FR-022 to FR-028 and T040 to T043 were added by hand. It also reads
`test-plan.md`, the two design records `design.md` lists, and the accepted
level-2 record. The repository has no constitution, so the plan's gates from
`AGENTS.md` stand in for it.

| ID | Category | Severity | Location(s) | Summary | Recommendation |
| --- | --- | --- | --- | --- | --- |
| F1 | Inconsistency | MEDIUM | tasks.md T040, T013, T023 | T040 is a US1 test, but its last assertion checks the reconciliation section that US3's T023 writes. US1's merge gate (T013) runs the whole module, so it would fail until US3 | Keep C24's rubric assertions in T040, and move its reconciliation assertion into T042 in US3. Fixed |
| F2 | Coverage gaps | MEDIUM | tasks.md US1 and US3 Verification blocks | The Independent Test and Verification blocks predate T040 to T043, so they name none of C20 to C25 | Add C20 to C22 and C24 to US1, and C23, C25, and C24's reconciliation assertion to US3. Fixed |
| F3 | Inconsistency | MEDIUM | tasks.md T003, T009, T023, T024 | #878's `SKILL.md` already has a `## Post-code mode` placeholder naming #879, while the tasks add a new `## Post-code review` heading. Implemented as written, the skill would carry two post-code sections | Have T003 adjust the headings as well as the paths, so T009 fills #878's placeholder. Fixed |
| F4 | Inconsistency | LOW | tasks.md T004 | T004 says to create the test module with its own `NO_COLOR` pin, but T029 to T031 already created it and `tests/conftest.py` pins `NO_COLOR` for every test | Reword T004 to add only the path helper, with the first US1 test that needs it. Fixed |

**Coverage Summary Table:**

| Requirement Key | Has Task? | Task IDs | Verification? | Notes |
| --- | --- | --- | --- | --- |
| FR-001 | yes | T009 | C8, T012 | |
| FR-002 | yes | T009 | T012 | |
| FR-003 | yes | T006, T007, T011 | C4 | |
| FR-004 | yes | T006, T007, T011 | C4 | |
| FR-005 | yes | T008, T011 | C4, T012 | |
| FR-006 | yes | T007, T018 | C4, C15 | |
| FR-007 | yes | T006, T007 | C4 | |
| FR-008 | yes | T006, T014 | C3, C4 | |
| FR-009 | yes | T009, T012 | C10 step 4 | |
| FR-010 | yes | T016, T018 | C3, C11 | |
| FR-011 | yes | T008 | C4, C10 | |
| FR-012 | yes | T008, T011 | C4, C10 | first sentence escalated (O30, E1) |
| FR-013 | yes | T022 to T027 | C5, C19, C10, C14 | |
| FR-014 | yes | T020, T024 | C5 | |
| FR-015 | yes | T011, T015, T016 | C3, C4 | |
| FR-016 | yes | T030 to T033 | C7, C18, `check config` | |
| FR-017 | reused | none | C2 | O8 reused; no task needed |
| FR-018 | yes | T036 | C13 | |
| FR-019 | yes | T008 | C10 | |
| FR-020 | yes | T021, T026 | C16 | |
| FR-021 | yes | T005, T010 | C17 | |
| FR-022 | yes | T008, T041 | C20 | |
| FR-023 | yes | T008, T041 | C21 | |
| FR-024 | yes | T008, T023, T040, T042 | C24 | |
| FR-025 | yes | T023, T042, T043 | C25, C23 | wording follows #1030 once it merges |
| FR-026 | yes | T008, T041 | C22 | |
| FR-027 | yes | T008, T040 | C24 | |
| FR-028 | yes | T008, T040 | C24 | |
| SC-001 | yes | T012 | C10 | |
| SC-002 | yes | T012 | C10 step 4 | |
| SC-003 | yes | T014 | C3 | |
| SC-004 | yes | T006, T012 | C4, C10 | |
| SC-005 | yes | T027 | C10 step 7 | |
| SC-006 | yes | T039 | full suite | |

**Constitution Alignment Issues:** none. No constitution exists. Each of the
plan's gates has a task: the tests are committed failing first, no task edits
`code-review` or `receiving-code-review`, T035 writes the release note, and no
task changes a package module.

**Unmapped Tasks:** none. T001 to T004 are setup, and T035 to T039 are polish.

**Verification Gaps:** none after remediation.

**Test plan:** every `Inputs` row matches its file, and the analysis edited
none of them. Every `planned` obligation has a task naming its ID, including
O40 to O50 through T040 to T043. The `reused` obligations (O4, O8, O14, O18)
and the escalated O30 need none. The `Assessment` still lists PR-034, which
C20 now covers. Only a review rewrites that section.

**Pass G:** two records read, both `proposed`. No task reverses either
record's Decision or Consequences. T023 puts the round-cap sign-off stop in
`testing-review`'s reconciliation section, and T024 adds only the pointer and
the word `escalated` to Step 5, as `879-testing-findings-reconciliation.md`
decides.

**Metrics:**

- Total requirements: 28 FR, 6 SC
- Total tasks: 43
- Coverage: 100% (FR-017 covered by the reused C2)
- Ambiguity count: 0
- Duplication count: 0
- Critical issues count: 0

### Next Actions

No CRITICAL or HIGH finding stands, and the four findings were fixed in
`tasks.md`. Implementation starts once #878's skill is on `main` (T001).

Remediation: settled
