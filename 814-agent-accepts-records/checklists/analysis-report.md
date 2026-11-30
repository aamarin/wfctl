## Specification Analysis Report

Read after remediation. Design records: none — design.md records no level-3 decision.

| ID | Category | Severity | Location(s) | Summary | Disposition |
| --- | --- | --- | --- | --- | --- |
| F1 | Inconsistency | MEDIUM | plan.md § Changes, change 5; Order of work step 1; tasks.md correction 2 | The plan said `has_threat_model` becomes case-insensitive everywhere, while tasks.md keeps it case-sensitive with an `any_case` flag for the agent's accept, since two tests pin `reviewing-security`'s grep. | Fixed in plan.md to match tasks.md. |
| F2 | Inconsistency | LOW | plan.md Summary, Order of work steps 2 and 8 | The plan still said four "can't tell" cases and T8 only, where change 2 gives three cases and change 4 adds T6. | Fixed in plan.md. |
| F3 | Inconsistency | MEDIUM | spec.md FR-010; plan.md change 6; tasks.md T010 | FR-010 named only `accepted` lines, while the plan and tasks also read `redrawn` lines. | Fixed in spec.md FR-010, which now names both. |
| E1 | Coverage gap | LOW | spec.md Edge Cases; tasks.md T011 | The edge case "a commit message naming `wfctl arch agent-accept` passes the guard" had no task. | Fixed: T011 adds that guard test. |
| E2 | Coverage gap | MEDIUM | spec.md SC-001 | No task observes an unattended run reaching specify, since this branch's record has a threat model and waits for the user. | Accepted and filed as #906. |

**Coverage Summary Table:**

| Requirement Key | Has Task? | Task IDs | Verification? | Notes |
| --- | --- | --- | --- | --- |
| FR-001 | yes | T008 | T007 | |
| FR-002 | yes | T008 | T007 items 1, 3, 4 | |
| FR-003 | yes | T008 | T007 item 2 | |
| FR-004 | yes | T005, T008 | T007 items 5 to 7, trunk override | |
| FR-005 | yes | T005, T008 | T003, T007 item 9 | |
| FR-006 | yes | T004, T008 | T002, T007 item 8 | |
| FR-007 | yes | T006, T008 | T007 item 10 | |
| FR-008 | yes | T008 | T007 no-terminal test | |
| FR-009 | yes | T004, T010 | T002, T010 | |
| FR-010 | yes | T010 | T010 | |
| FR-011 | yes | T011, T012 | T011, T012 | |
| FR-012 | yes | T006, T011 | existing accept and guard tests | |
| FR-013 | yes | T007 | T007 unchanged-bytes check | |
| FR-014 | yes | T013 to T016 | skill tests, reading installed skills | |
| FR-015 | yes | T018 | read back | |
| FR-016 | yes | T013, T014 | skill tests | |
| SC-001 | no | none | none | Filed as #906 |
| SC-002 | yes | T007, T011 | 11 items | |
| SC-003 | yes | T007, T011 | 5 items | |
| SC-004 | yes | T023 | manual; the prompt check is the user's in auto mode | |
| SC-005 | yes | T010, T021 | T010 | |

**Constitution Alignment Issues:** none. `.specify/memory/constitution.md` is absent, and plan.md takes its gates from `AGENTS.md` and the accepted records.

**Unmapped Tasks:** T001 (the user's accept), T009 (docstring), T017 (`AGENTS.md`), T019 (release note), T020 (definition of done), T022 (review groups), and T024 (the PR) map to the definition of done rather than a requirement.

**Verification Gaps:** SC-001, filed as #906.

**Metrics:**

- Total Requirements: 21 (16 FR, 5 SC)
- Total Tasks: 24
- Coverage: 95% (20 of 21 with at least one task)
- Ambiguity Count: 0
- Duplication Count: 0
- Critical Issues Count: 0

## Next Actions

No CRITICAL stands. One MEDIUM stands, E2, and it was filed as #906 rather than fixed, since observing an unattended run needs a branch whose record has no threat model. Implementation can start after T001, the user's accept. plan.md changed in this run, so the plan review reads stale and runs again before implement.

- **SC-001 has no end-to-end check on this branch** — Filed as #906.

Remediation: settled
