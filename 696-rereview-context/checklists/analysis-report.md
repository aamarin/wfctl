## Specification Analysis Report

Scanned `spec.md`, `plan.md`, and `tasks.md`, with `test-plan.md`, `research.md`, `data-model.md`, the three contracts, and the design record `696-brief-written-at-start.md`. The constitution file is absent, and the plan takes its gates from `AGENTS.md` and the accepted records.

| ID | Category | Severity | Location(s) | Summary | Recommendation |
| --- | --- | --- | --- | --- | --- |
| F1 | Inconsistency | HIGH | spec.md FR-006; tasks.md T020, T026; research.md R-005 | FR-006 required every commit to be listed as correcting a finding or having none. The tasks follow R-005, which uses `no recorded finding` beside an unrecorded run and one line when no run was recorded. The spec named neither, and "no earlier finding" next to an unrecorded run would contradict FR-007 (plan review PR-011). | Fixed: FR-006 now states the three labels and the one-line case. `test-plan.md` O10 and O19 were refined to match. |
| F2 | Inconsistency | MEDIUM | plan.md Structure Decision; tasks.md; test-plan.md Cases | The plan named the new test file `tests/test_review_brief.py`, saying the name matches `changed_tests.py`. That script maps `wfctl/evidence/_brief.py` to `tests/test_brief.py` and `tests/test_brief_*.py`, so a light verify would skip those tests (plan review PR-015). | Fixed: renamed to `tests/test_brief.py` in plan.md, tasks.md, and test-plan.md, and the plan's reason now quotes the mapping. |
| F3 | Inconsistency | LOW | tasks.md T037 | T037 branched on whether #1174 had merged. It merged as 73cc47e7 and is now merged into this branch (8e22fffc), so the open-PR branch of the task was dead. | Fixed: T037 now edits #1174's version and names both "six" counts. |

**Coverage Summary Table:**

| Requirement Key | Has Task? | Task IDs | Verification? | Notes |
| --- | --- | --- | --- | --- |
| FR-001 | yes | T010, T022 | yes | |
| FR-002 | yes | T011, T021 | yes | |
| FR-003 | yes | T011 | yes | |
| FR-004 | yes | T006, T018 | yes | |
| FR-005 | yes | T032 | yes, stub readers | Real reader waits on #1159 (E1) |
| FR-006 | yes | T026 | yes | Amended by F1 |
| FR-007 | yes | T007, T026, T030 | yes | |
| FR-008 | yes | T013 | yes | |
| FR-009 | yes | T012, T016 | yes | |
| FR-010 | yes | T014 | yes | |
| FR-011 | yes | T003, T015, T016, T030 | yes | |
| FR-012 | yes | T008, T022, T023 | yes | |
| FR-013 | yes | T005, T027 | yes | |
| FR-014 | yes | T029 | yes | |
| FR-015 | yes | T035, T037 | yes | |
| FR-016 | yes | T035 | yes | Existing test named in T035 |
| SC-001 | yes | T009, T011 | yes | |
| SC-002 | yes | T012 | yes | |
| SC-003 | yes | T013 | yes | |
| SC-004 | yes | T007 | yes | |
| SC-005 | no | none | no | A measurement under #1038's replay protocol, not buildable work here |

**Constitution Alignment Issues:** none. No constitution file exists, and the plan's substitute gates hold.

**Unmapped Tasks:** none. T001, T002, T024, T040, and T041 are setup, docs, and polish.

**Verification Gaps:** none. Every implementation task names its verifying tasks or command.

**Test plan:** every `Inputs` row matched before this run's fixes. Every `planned` obligation, O1 to O13 and O15 to O24, is carried by a task tag. O14 is `escalated` (E1).

**Design records (pass G):** 1 read, `docs/architecture/design/696-brief-written-at-start.md` (`proposed`). No task reverses its Decision or Consequences. T021 writes `brief.md` inside the start lock before `run.json`, and T033 reads a failed finding read as unrecorded, as the record says.

**Metrics:**

- Total requirements: 16 FR + 5 SC
- Total tasks: 41
- Coverage: 100% of FRs, and 20 of 21 requirements counting SC-005
- Ambiguity count: 0
- Duplication count: 0
- Critical issues count: 0

## Next Actions

No CRITICAL or HIGH finding stands. F1 was HIGH and is fixed. The fixes changed `spec.md`, `plan.md`, and the test plan's planned part, so `/speckit.implement` will send the run back to `/plan-review` for one more testing and plan review before its first task. The plan review's open MAJOR and MINOR findings are carried into tasks under their obligations.

Remediation: settled
