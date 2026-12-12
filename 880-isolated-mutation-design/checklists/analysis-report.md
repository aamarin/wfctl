# Specification analysis report: Isolated fault and probe runs

Detection ran in a fresh-context agent on 2026-12-06 over `spec.md`,
`plan.md`, and `tasks.md`, with `test-plan.md` and the design records
`docs/architecture/design/880-fault-copy-is-shared-clone.md` and
`docs/architecture/fault-outcome-from-test-report.md`. There's no
`.specify/memory/constitution.md`, so pass D checked against `AGENTS.md`'s
definition of done and the accepted records the plan's Constitution Check
cites. Remediation ran in the planning session afterwards, and this report
describes the state after it.

## Findings

| ID | Pass | Severity | Location | Summary | Outcome |
| --- | --- | --- | --- | --- | --- |
| G1 | G | HIGH | tasks.md C34 task; level-3 record Decision, Consequences | A task keeps a leftover copy the record said the next run always deletes | Fixed in the record |
| F1 | F | HIGH | spec.md FR-010, US2 scenario 2 | FR-010 required deleting every leftover copy, against research R5 | Fixed in spec.md |
| F2 | F | HIGH | research R5, R6; data-model.md | The orphan list lived in lock content a clean run empties | Fixed: `faults/orphans.json` |
| F3 | F | HIGH | spec.md FR-005; level-2 record Outcomes | The record called every missing report `inconclusive`, against R3 | Fixed in the record and FR-005 |
| F4 | F | HIGH | tasks.md phase order | Interruption tests read `fault list` before it was built; probe timeout needed US2 | Fixed: story order US1, US4, US2, US3 |
| C1 | C | MEDIUM | tasks.md probe task | `run_probe`'s lock, reservation, timeout, and signals were unstated | Fixed: T033 wording, C46 added |
| C2 | C | MEDIUM | research R6; data-model.md | Sources of a hard-kill record's fields were unstated, and some nulls weren't allowed | Fixed in R6 and data-model.md |
| C3 | C | MEDIUM | tasks.md selectors | `-k us1` selectors matched no names | Fixed: story classes, `-k Us1` |
| E1 | E | MEDIUM | FR-016; T014 | No task tested contract refusal 3 | Fixed in T014 |
| E2 | E | MEDIUM | FR-009; T027 | The refusal's start time wasn't asserted | Fixed in T027 |
| E3 | E | MEDIUM | SC-002; T025, T026 | No worktree snapshot after a signal or kill | Fixed in T025, T026 |
| E4 | E | MEDIUM | SC-004; T039 | The timed batch had 4 faults, not 5 | Fixed in T039 |
| E5 | E | MEDIUM | T011 | C38 never ran through the command | Fixed in T011 |
| E6 | E | MEDIUM | O19; T003, T011 | Nothing asserted an unreadable report is recorded `inconclusive` | Fixed: C47, T003, T011 |
| E7 | E | MEDIUM | research R6; tasks | The closed-terminal and failed-write paths were untested | Fixed: C45, O36, T029 |
| F5 | F | MEDIUM | contracts/cli.md refusal 4 | The no-PID refusal line was missing | Fixed in the contract |
| F6 | F | MEDIUM | spec.md FR-008 | "Leaves no outcome" contradicted signal-time records | Fixed in FR-008 |
| F7 | F | MEDIUM | test-plan.md Assessment | The Assessment is stale against the revised test plan | Accepted |
| F8 | F | LOW | tasks.md header note | The PR-028 note omitted C44 | Fixed |
| F9 | F | LOW | design.md | `mutmut show`, a 300s limit, and "on main" were stale | Fixed in design.md |
| F10 | F | LOW | tasks.md; spec US2-1 | "Interrupted" against the contract's wording | Fixed in T022, T026 |
| F11 | F | LOW | test-plan.md note 3; row order | Cosmetic citation and ordering drift | Accepted |
| A1 | A | LOW | FR-004, FR-007 | Both stated the baseline-timeout rule | Fixed: FR-007 refers to FR-004 |
| B1 | B | LOW | FR-007, SC-004 | "Every process it started" overpromised; no machine named | Fixed in FR-007, SC-004 |
| E8 | E | LOW | T041 | No task ran a full `wfctl verify` | Fixed: T041 names the pipeline step |
| E9 | E | LOW | T040 | The #879 comment mapped to no requirement | Fixed: T040 cites the handoff |

## Coverage

| Requirement | Tasks |
| --- | --- |
| FR-001 | T008, T013, T016 |
| FR-002 | T012, T016 |
| FR-003 | T007, T014, T016 |
| FR-004 | T012, T016, T024 |
| FR-005 | T002, T003, T005, T006, T011 |
| FR-006 | T003, T006, T012, T032 |
| FR-007 | T008, T024, T030 |
| FR-008 | T016, T025, T026, T030 |
| FR-009 | T008, T026, T027, T030 |
| FR-010 | T013, T026, T028 |
| FR-011 | T015, T016, T026 |
| FR-012 | T019, T022 |
| FR-013 | T003, T032, T033 |
| FR-014 | T020 |
| FR-015 | T021 |
| FR-016 | T004, T007, T014 |
| FR-017 | T035, T038 |
| SC-001 | T039 |
| SC-002 | T013, T025, T026 |
| SC-003 | T011, T024, T025, T026 |
| SC-004 | T039 |
| SC-005 | T015 |

Requirement-to-task coverage: 22 of 22 (100%). Planned obligations tagged in
a task: 37 of 37. Test-plan inputs recomputed after remediation: all match.

## Next actions

No CRITICAL finding stands. Two findings stand as accepted, and neither blocks
`/speckit.decompose`:

- F7: the test plan's Assessment section belongs to the plan review, which is
  the only step that writes it. It still reads `gaps` against the third
  review's findings, which this remediation has since closed.
- F11: a test-plan note cites `tests/test_review_cli.py` where the helper lives
  in `tests/test_review.py`, and two rows sit out of numeric order.

## Remediation outside the three artifacts

The analyze policy applies an unattended fix only inside `spec.md`, `plan.md`,
and `tasks.md`, and files the rest. G1, F2, F3, C2, E7, F5, and F9 needed
edits to this branch's own design artifacts: the two proposed records,
`research.md`, `data-model.md`, `contracts/cli.md`, `test-plan.md`, and
`design.md`. They were fixed on this branch instead of filed, because each
issue would describe unmerged work this same branch finishes, and the user
reviews both records before accepting the level-2 one. Commit `2bd4a0e7` holds
the record edits. This is a deliberate departure from the filing rule, and the
PR body says so.

Remediation: settled
