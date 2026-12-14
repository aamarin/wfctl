## Specification Analysis Report

Scanned `spec.md`, `plan.md`, and `tasks.md` on 2026-12-14, after remediation. There's no constitution file, so the plan's gates come from `AGENTS.md` and the accepted records, as plan.md's Constitution Check says.

| ID | Category | Severity | Location(s) | Summary | Recommendation |
| --- | --- | --- | --- | --- | --- |
| F1 | Inconsistency | MEDIUM | plan.md Summary item 1, Technical Context Constraints | The plan still says the security block "discloses nothing about any vulnerability" and that "no security finding's summary, evidence ref, rule, or commit SHA is written anywhere". FR-008e keeps the full record when the trunk opts in. This is plan review PR-045. | Bring both lines in line with FR-008e the next time plan.md is edited. |
| F2 | Inconsistency | LOW | spec.md US3a acceptance scenarios | The scenarios are numbered 1, 2, 4, 5, 3. This is plan review PR-049. | Renumber them 1 to 5 on the next spec edit. |
| F3 | Inconsistency | LOW | spec.md Validation Strategy | The strategy lists only C1 to C17, and the test plan has C1 to C60 across three test files. This is plan review PR-049. | List C1 to C60 and the three files on the next spec edit. |
| E1 | Coverage gap | MEDIUM | spec.md FR-013b; tasks.md T031 | No implementation task produced the per-finding `effort` list with `tokens` reading `not-attributable`. Only the test, C26, named it. | Fixed: T031 now names the effort list and verifies with C26. |
| C1 | Underspecification | MEDIUM | tasks.md T020; research.md R14 | T020 has a format refusal write `<slot>.before-format.md` itself, which is plan review PR-043's suggested response. Research R14 doesn't decide this, since it has the coordinator make the copy. | The user decides whether wfctl or the coordinator makes the copy, and research R14 records the answer before T020 starts. |

**Coverage Summary Table:**

| Requirement Key | Has Task? | Task IDs | Verification? | Notes |
| --- | --- | --- | --- | --- |
| FR-001 | yes | T015, T022 | C32, `--help` | |
| FR-002 | yes | T008, T009 | C39 | |
| FR-003 | yes | T007 | C23 to C25 | |
| FR-004 | yes | T009, T011, T015 | C2, C7, C18 | |
| FR-005 | yes | T011 | C19, C33 | |
| FR-006 | yes | T013 | C4, C5, C51 | |
| FR-007 | yes | T025 | C8 | |
| FR-008, FR-008a, FR-008b | yes | T035 | C9, C41 | |
| FR-008c | yes | T011, T016 | C28, C34 | |
| FR-008d | yes | T009, T011 | C7, C28 | |
| FR-008e | yes | T036 | C59, C60 | |
| FR-009 | yes | T018 | C1 | |
| FR-010 | yes | T018, T029 | C20, C31 | |
| FR-011 | yes | T003 | C16 | |
| FR-012, FR-012d, FR-012e, FR-012f | yes | T047, T048, T020 | C17, C37, C56 | |
| FR-012a, FR-012b, FR-012c | yes | T003, T007 | C16, C23 to C25, C55 | |
| FR-013, FR-013a | yes | T029, T040 | C26, C36 | |
| FR-013b | yes | T031 | C26 | fixed by E1 |
| FR-014 | yes | T031, T032 | C3, C21, C44, C46 | |
| FR-015 | yes | T029, T031 | C6, C21 | |
| FR-016 | yes | T031 | C10, C43, C59 | |
| FR-017 to FR-020 | yes | T043 | C11, C12, C14, C15, C30, C47, C52 | |
| FR-021 | yes | T045 | C13, C22, C35, C48, C53, C54 | |
| SC-005 | yes | T053 | C49 | |

**Constitution Alignment Issues:** none. There's no `.specify/memory/constitution.md`.

**Unmapped Tasks:** none. T001, T005, T023, T027, T033, T041, T046, T052, and T054 are checkpoints.

**Verification Gaps:** none. Every implementation task names a test or a command, and every planned test plan obligation (66) is carried by a task.

**Test plan:** every row of its `Inputs` table matches the file on disk, and no planning file lacks a row.

**Design records:** 1 listed in design.md, `docs/architecture/design/1159-finding-identity-from-report-position.md` (`proposed`). No task reverses its Decision or Consequences.

**Metrics:**

- Total requirements: 33 (FR-001 to FR-021 with their lettered parts, and SC-005)
- Total tasks: 54
- Coverage: 100%
- Ambiguity count: 0
- Duplication count: 0
- Critical issues count: 0

### Next Actions

No CRITICAL finding stands, and E1 was fixed in tasks.md. F1, F2, F3, and C1 stand at MEDIUM and LOW and weren't fixed:

1. F1, F2, and F3 aren't fixed here because editing plan.md reopens plan review and editing spec.md reopens the testing review, for text that changes no requirement. They're the same text plan review PR-045 and PR-049 already report.
2. C1 needs the user to choose who makes the format copy.

None of the four is filed yet, since this session is attended and the user is asked first.

Remediation: settled
