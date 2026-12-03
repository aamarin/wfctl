## Specification Analysis Report

| ID | Category | Severity | Location(s) | Summary | Recommendation |
| --- | --- | --- | --- | --- | --- |
| E1 | Coverage gaps | MEDIUM | spec.md SC-004; tasks.md T020, T024 | SC-004 asks for guard / status / `review` job parity in every test, and the only parity test (T008) covers US1 coverage, not the first-group sign-off. | Fixed: T020 adds a parity test for a first-group sign-off read from the state directory and from the notes. |
| E2 | Coverage gaps | MEDIUM | spec.md US3 Scenario 2; tasks.md T027, T028 | Scenario 2 says `review start` refuses no group on account of a branch-added first group. T027 tests that `extra` owes every commit, and nothing tests `review start`. | Fixed: T028 adds a test that `review start code` isn't refused when the branch adds `extra` as first. |
| F1 | Inconsistency | LOW | plan.md §Summary third paragraph | The plan says the sign-off command "needs one change", beside the `--group` option described a paragraph earlier, so the command has two changes. | Accepted: tasks T011 and T025 carry both changes. Editing plan.md for this wording would reopen the plan review. |

**Coverage Summary Table:**

| Requirement Key | Has Task? | Task IDs | Verification? | Notes |
| --- | --- | --- | --- | --- |
| FR-001 | yes | T002, T003 | yes | |
| FR-002 | yes | T032, T033, T034 | yes | three findings, every copy |
| FR-003 | yes | T027, T029, T030 | yes | |
| FR-004 | yes | T006, T010, T017, T022 | yes | |
| FR-005 | yes | T008, T009, T011 | yes | |
| FR-006 | yes | T013 - T016 | yes | refusal before the rounds cap |
| FR-006a | yes | T017 - T025 | yes | `--head`, nothing owed, note repair |
| FR-007 | yes | T015, T028, T030 | yes | |
| FR-008 | yes | T013 | yes | |
| FR-009 | yes | T006, T007 | yes | |
| FR-010 | yes | T006 | yes | |
| FR-011 | yes | T035, T037 | yes | |
| FR-012 | yes | T002, T004, T035 - T039 | yes | |
| SC-001 | yes | T036, T041 | manual | quickstart step 8 |
| SC-002 | yes | T007, T013, T017, T019, T027, T032 | yes | all nine forms |
| SC-003 | yes | T006, T013, T017 | yes | all five forms |
| SC-004 | yes | T008, T020 | yes | E1 fixed |

**Constitution Alignment Issues:** none. `.specify/memory/constitution.md` is absent. The gates `plan.md` takes from `AGENTS.md` are met: test-first in every story, the release note in T040, and `install-skills` plus `doctor` in T041.

**Unmapped Tasks:** none. T001 is the baseline run.

**Verification Gaps:** none after E1 and E2.

**Design records:** 1 listed in design.md

- docs/architecture/design/945-first-group-rule-in-unreviewed.md (proposed). No task reverses its Decision, and T015 asks `unreviewed` rather than keeping its own copy of the rule.

**Metrics:**

- Total Requirements: 17 (13 FR, 4 SC)
- Total Tasks: 43
- Coverage: 100%
- Ambiguity Count: 0
- Duplication Count: 0
- Critical Issues Count: 0

**Next Actions:** no CRITICAL or HIGH finding stands. One LOW stands, accepted rather than fixed. Proceed to `/speckit.decompose`.

Remediation: settled
