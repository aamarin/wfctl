## Specification Analysis Report

Scanned `spec.md`, `plan.md`, `tasks.md`, and `test-plan.md` on 2026-12-21. This report is written after remediation, so each finding below says what changed.

| ID | Category | Severity | Location(s) | Summary | Recommendation |
| --- | --- | --- | --- | --- | --- |
| F1 | Inconsistency | MEDIUM | tasks.md Phase 2 | The Foundational phase listed three implementation tasks that Phase 5 then ran after their tests, so the task IDs didn't follow execution order | Fixed: folded them into the implementation tasks T022 - T024, and Phase 2 holds only the code check T004 |
| F2 | Inconsistency | LOW | tasks.md phase order; plan.md § Order of work | The guidance phase came before the finding checks, while the plan puts the checks second | Fixed: the finding checks are Phase 4 and the guidance is Phase 5 |
| F3 | Inconsistency | LOW | tasks.md T054; spec.md FR-003 | The step 8 link to `## Explain the decision` waited on #1181's link check, but the section exists at HEAD and FR-003 requires the link | Fixed: T054 adds the link now, last among the step 8 edits, and moves it only if #1181 merges `## How much detail to give` |
| C1 | Underspecification | MEDIUM | tasks.md T032 | The C76 copy's path had no root, and commit 0c8376cb named no repository | Fixed: T032 gives the copy's absolute path in #1183's state folder and reads the paragraph from `specs-trunk` with `git -C` |
| C2 | Underspecification | MEDIUM | tasks.md T040; plan.md § Risks | The `specs(1183):` commit was left to `wfctl store specs`, which stores only this branch's folder, and this worktree's guard refuses git writes in the spec store | Fixed: T040 edits the two contracts with the file tools and hands the commit and push to the maintainer or a session in that checkout, with the exact command |
| C3 | Underspecification | LOW | tasks.md T002 | The fixture helper was verified by a test the test plan doesn't list | Fixed: T002 is verified through T008, the first test that loads a row |
| E1 | Coverage gaps | MEDIUM | plan.md § Order of work step 4; spec.md FR-012 | No task checked items 13 and 16 - 19 against the code before writing their tests, or closed an item that no longer holds | Fixed: T033 checks each item at HEAD and closes one that no longer holds with its reason |

**Coverage Summary Table:**

| Requirement Key | Has Task? | Task IDs | Verification? | Notes |
| --- | --- | --- | --- | --- |
| FR-001 | yes | T027, T029 | C14 | |
| FR-002 | yes | T027, T029 | C14 | |
| FR-003 | yes | T028, T029, T054 | C15 | |
| FR-004 | yes | T028, T029, T044 - T048 | C15, reruns | |
| FR-005 | yes | T029, T044 - T048 | reruns | |
| FR-006 | yes | T014, T019, T020, T022 - T024 | C26, C30, C35 | |
| FR-007 | yes | T008 - T011, T013, T022, T023 | C16 - C18, C32, C33 | |
| FR-008 | yes | T012, T015 - T018, T024 | C19, C29, C34, C36, C37 | |
| FR-009 | yes | T005, T006 | C13 | |
| FR-010 | reused | T059 | C8 - C10 | existing tests pass at a5c2ee9c |
| FR-011 | reused | T059 | C11 | existing test |
| FR-012 | yes | T033 - T039 | C21 - C25 | items 14 and 15 reused |
| FR-013 | yes | T040 | C12 | |
| FR-014 | yes | T042 - T048, T052 | rubric, graders | |
| FR-015 | yes | T032 | `diff` | |
| FR-016 | yes | T050 | C6 | |
| FR-017 | yes | T051 | C7 | |

**Test plan checks:** each row of `test-plan.md`'s `Inputs` table matches its file. `plan.md` and `contracts/finding-table.md` didn't match when `/speckit.tasks` started, since round 005's fix changed both, and that run updated the two rows once it confirmed the test plan already carried the change. Every `planned` obligation has a test task naming its ID.

**Constitution Alignment Issues:** none. The repository has no constitution, and the tasks keep the gates plan.md takes from `AGENTS.md` and the records: failing tests first, no spec-kit-derived `SKILL.md` edited, no import across a context, and a release note (T053).

**Design records:** none. design.md records no level-3 decision.

**Unmapped Tasks:** none. T001 - T004 are setup and checks for Phase 4.

**Verification Gaps:** none after remediation.

**Metrics:**

- Total requirements: 17 functional requirements, 4 success criteria
- Total tasks: 59
- Coverage: 100% (17 of 17 requirements have at least one task or a reused test)
- Ambiguity count: 0
- Duplication count: 0
- Critical issues count: 0

## Next Actions

No finding stands. The next step is `/speckit.decompose`. Before any PR, the maintainer still has to accept the amended record `finding-records-beside-reports`, and T040's commit to `specs-trunk` waits on them too.

Remediation: settled
