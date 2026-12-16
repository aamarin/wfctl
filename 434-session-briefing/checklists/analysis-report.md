## Specification Analysis Report

Feature: 434-session-briefing. Analyzed 2026-12-14 over `spec.md`, `plan.md`, and `tasks.md`, with `test-plan.md`, `data-model.md`, `contracts/session-report.md`, `research.md`, and `design.md` read beside them. This report is written after remediation, so each row's status is what stands now.

There's no `.specify/memory/constitution.md`. Pass D reads the accepted records in force instead (`wfctl arch context`: 44 of 77 apply to `session-continuity` and `agent-host`), as `plan.md § Constitution Check` does. Since no constitution MUST exists, pass D's automatic CRITICAL doesn't apply, and each pass D finding takes its severity from step 5's other clauses.

Design records: none. `design.md` records no level-3 decision, and both contexts carry a `brainstorm.software-design` claim.

| ID | Category | Severity | Location(s) | Summary | Status |
| --- | --- | --- | --- | --- | --- |
| B1 | Ambiguity | HIGH | spec.md FR-002, Story 4 scenario 3; data-model.md rule 1 | "The issue body is empty" has no definition wfctl can compute. A GitHub issue with a title and no body reads `ok`, and only the text after `--` is the body, which is GitHub's shape. | Accepted: choosing the test is a decision the artifacts haven't made. Not filed: waiting on the user. |
| C1 | Underspecification | MEDIUM | tasks.md T035; research.md R3 | The commit window's range isn't stated per branch kind. On a trunk branch `merge-base..HEAD` holds only unpushed commits, and with no trunk found it's the last 20. R3 also doesn't say what an earlier `end` with no digest does or which branch filter the walk uses. | Accepted: picking each range and rule is a decision. Not filed: waiting on the user. |
| C2 | Underspecification | MEDIUM | plan.md § Summary; tasks.md T043, T044 | The plan doesn't say whether three of today's step 7 and 8 rules stay: the `(no spec dir found)` design-passes answer, the `PR: failed` re-read, and step 7's placeholder sentence that `test_step_7_routes_the_placeholder_to_the_check_not_to_silence` pins, now that a notice covers it. | Accepted: keeping or dropping each is a decision. Not filed: waiting on the user. |
| D1 | Constitution alignment | HIGH | spec.md FR-008; plan.md § Summary, § Project Structure; tasks.md T044 | The step 8 rewrite didn't carry the rules accepted records and pinned tests require: the issue-text guard (`session-start-reads-branch-progress`), the `wfctl issue view` read the third call depends on, and the quote's single source. It also kept the "don't judge the handoff's age" line the check route replaces. Two pinning test files were missing from the plan. | Fixed |
| D2 | Constitution alignment | MEDIUM | spec.md FR-009; tasks.md T043 | FR-009 and T043 dropped quoting the In Flight entries word for word, which `session-briefing-covers-notices` item 2 requires. | Fixed |
| D3 | Constitution alignment | HIGH | tasks.md T022, T026; plan.md § Technical Context | `session-report-names-start-route § Decision` says the report ends with the `Start` line. The plan, contract, T022, and T026 print it above the handoff so the handoff stays last. | Accepted: the fix is amending an accepted record or reversing the handoff-last order, both outside the three artifacts. Not filed: waiting on the user. |
| E1 | Coverage gap | MEDIUM | spec.md § Edge Cases; tasks.md T016, T017, T028 | Three edge cases had no task: a `worktree-handoff` document counts as naming something, an empty handoff counts as none, and a stale stop on another branch in a shared state dir is ignored. | Fixed |
| F1 | Inconsistency | LOW | spec.md FR-008; plan.md § Summary | FR-008 gave step 8 two agent calls, and the plan gives three (PR-029). | Fixed |
| F2 | Inconsistency | HIGH | spec.md FR-008; tasks.md T044; contracts/session-report.md | Step 8's "follow the `Start` line" didn't say which line when the handoff, printed below wfctl's line, holds one of its own. | Fixed |
| F3 | Inconsistency | LOW | spec.md SC-001; tasks.md T041 | SC-001 said 4,424 characters, and `wc -c` and T041 measure bytes. | Fixed |
| F4 | Inconsistency | LOW | spec.md FR-007; plan.md § Phase 1 | FR-007's "the CLI contract" didn't name the file. The plan writes `contracts/session-report.md`. | Fixed |
| F5 | Inconsistency | LOW | tasks.md Phase 4 goal and checkpoint; T019, T024 | Phase 4 said it prints every route except `check`, while T019 and T024 already select `check`. | Fixed |
| F6 | Inconsistency | LOW | tasks.md T008, T012; spec.md FR-006 | T008 tests FR-006's six facts and T012 implements seven kinds, with nothing saying how they map. | Fixed |

No duplication finding. Spec edge case 1 restates FR-012, which is redundancy that changes nothing in execution.

### Remediation

- D1: FR-008 now names the guard, the `wfctl issue view` read, the quote's source, and the dropped age line. `plan.md § Summary` adds a paragraph stating the same, and `§ Project Structure` lists `tests/test_start_session_commands.py` and `tests/test_handoff_records_work_in_flight.py` as T049's gate. T044 carries all of it.
- D2: FR-009 and T043 now quote the In Flight entries word for word when that notice is present.
- E1: T016 adds the `worktree-handoff` document, T017 the empty handoff, and T028 the other branch's stale stop.
- F1: FR-008 lists the three calls as a numbered list.
- F2: FR-008, the new plan paragraph, and T044 say to follow the `Start` line above the `Handoff` heading, never one inside the handoff.
- F3: SC-001 says bytes.
- F4: FR-007 names `contracts/session-report.md`.
- F5: Phase 4's goal and checkpoint say `check` is selected there and gets its window in Phase 5.
- F6: T012 says FR-006's second fact gives `in-flight` or `in-flight-unfilled`.

### Test plan

- Inputs: every row of `test-plan.md § Inputs` matched before remediation, including both issues. This run then edited `spec.md` and `plan.md`, so their rows are now stale, and `/test-planning` has to refresh them. The fixes for D1, D2, E1, and F2 add expectations no case yet asserts (the `Start` line above the handoff, the In Flight quote, the `worktree-handoff` and empty handoff, the shared state dir), and the refresh should add them.
- Obligations: each `planned` obligation (O1 - O17, O20 - O24) has a task naming its ID. O18 and O25 are `reused`, and O19 is `escalated` under E1.

### Coverage Summary

| Requirement Key | Has Task? | Task IDs | Verification? | Notes |
| --- | --- | --- | --- | --- |
| FR-001 | yes | T016 - T020, T024 - T026 | yes | |
| FR-002 | yes | T016 - T020, T024 | yes | empty-body test undefined (B1) |
| FR-003 | yes | T016, T017, T024 | yes | |
| FR-004 | yes | T028, T029, T034, T035 | yes | trunk range undefined (C1) |
| FR-005 | yes | T030 | yes | |
| FR-006 | yes | T008 - T014 | yes | |
| FR-007 | yes | T013, T021, T025 | yes | |
| FR-008 | yes | T038, T044 | yes | |
| FR-009 | yes | T039, T043 | yes | |
| FR-010 | yes | T040, T045 | yes | |
| FR-011 | yes | T015, T027, T052 (reused O18, C19) | yes | issue-branch half has no case (TR-009) |
| FR-012 | yes | T031 | yes | |
| SC-001 | yes | T001, T041 | yes | |
| SC-002 | yes | T048 | walkthrough | |
| SC-003 | yes | T047 | walkthrough | |
| SC-004 | yes | T002, T051 | yes | |

Unmapped tasks: none. T001 - T007 are setup and foundation, and T049 - T052 are gates and polish.

Verification gaps: none. Every story has an `Independent Test` and a `Verification` block, and every implementation task names its command.

### Metrics

- Total requirements: 16 (12 FR, 4 SC)
- Total tasks: 52
- Coverage: 100% (16 of 16 with at least one task)
- Ambiguity count: 1
- Duplication count: 0
- Critical issues: 0
- Findings: 13 · Acted on: 9 · Accepted: 4

### Next Actions

No CRITICAL stands. Four findings stand after remediation, and each was written down for filing rather than fixed: B1 and D3 at HIGH, and C1 and C2 at MEDIUM. B1 and C1 leave inputs to `start_route()` and the window undefined, so settle them before T024 and T035, or the implementer picks the answer. D3 needs the record amended, or the plan's order noted, before the PR, since the guard reads the record. Run `/plan-review` (plan.md changed) and `/test-planning` next to refresh the stale `Inputs` rows and add cases for this run's fixes. `/speckit.implement` can then start, with T001 - T023 unaffected by the four open findings.

- **B1 · Empty issue body** — Not filed: waiting on the user.
- **C1 · Commit window rule** — Not filed: waiting on the user.
- **C2 · Remaining step 7 and 8 rules** — Not filed: waiting on the user.
- **D3 · Start line placement vs record** — Not filed: waiting on the user.

Remediation: settled
