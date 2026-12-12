# Test plan: Skip an unchanged plan review

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 480531d2eacfd39c0bc624beb6104a0e227e6ad0 |
| spec.md | de55f7bb88ca6b6ba0aac2dea5343e203c289741 |
| plan.md | 4835c0c845c9485f55d7e7c0fa3e48ea7a7a22d4 |
| research.md | 8ae5cc38fb889c9f0c7d30bdab971217562695c8 |
| data-model.md | 2413b322c57cc95df6e1d54e4ae1cab049e6e408 |
| quickstart.md | d7e0f19bf519c3949e5f0b071759b70b98b1e14d |
| contracts/plan-review-command.md | c4cc7a135bd32c4e958fbbb4008e0c895bc6bdd3 |
| issue #1065 | ac23a6248788f30653287c0b6941103a49bf8ec1 |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |
| docs/architecture/plan-edit-requires-new-review.md | f3de99cf11f873dde766ca89c014ceaa77b942b4 |
| docs/architecture/design/plan-review-boundaries.md | d42bf8973577c710e0c1e558f0bfc8fd204fa105 |

## Policy

`docs/architecture/testing-policy.md` applies. The change edits `wfctl/agents/commands/plan-review.md`, which is agent-facing, so no exemption is claimed. Each new case fails before the command text changes and is committed first, and the change is installed with `uv run wfctl install-skills` and exercised.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001, FR-002; US2 scenario 1 | The input check runs on the `N BLOCKER findings open` rows and the two `done` rows, and never on the scan row, so a scan run with a changed input still writes the scan section and starts no review | unit | planned | C1, C9 |
| O2 | FR-003; US1 scenario 1 | A `done` pass whose input check matches reviews nothing, whatever the arguments say: no testing reviewer, no report, no plan copy, no scan section, one line saying nothing changed, then hand back | unit | planned | C2, C5, C7 |
| O3 | FR-005; US3 scenario 3; SC-003 | A `done` pass whose testing review is owed (`testing-review.md` missing, or the last `Testing adequacy` row deferred because no reviewer could start) reviews, and one deferred for another reason leaves the other rows to decide | unit, walkthrough | planned | C3, C17 |
| O4 | FR-004; US3 scenarios 1 and 2 | A `done` pass with a checked input that doesn't match, or a test plan planned part that changed, reviews | unit | planned | C3, C8 |
| O5 | FR-006 before 2026-12-09; US3 scenario 4 before 2026-12-09 | A `done` pass whose invocation arguments ask for a review again reviews, and the round counts as any review does | unit | withdrawn (the user dropped the forced review, see E1 answered; O12 replaces it) | — |
| O6 | FR-007; US1 scenario 2 | A `done` pass that a sign-off answers, with `plan.md` edited since the report, takes the row 4 outcome, and the input check's reason for skipping `plan.md` covers a sign-off | unit | planned | C6 |
| O7 | FR-009; US3 scenario 4; SC-004 | An open BLOCKER pass still revises when the inputs match and reviews when they don't, including the test plan BLOCKER routing. C10 and C11 show the routing, and C16 shows the revise and review rows | unit | planned | C10, C11, C16 |
| O8 | FR-008 | The text below the mode table no longer says a `done` pass always reviews, and states the row 4 reason | unit | planned | C5 |
| O9 | testing-policy.md, Rules | The installed command replays as rows 1, 4 and 6 say on a real spec folder | walkthrough | planned | C7, C8, C9, C17 |
| O10 | testing-policy.md, Rules | Each new case fails before the command text changes | unit | planned | C1 to C3, C5, C6, C13 to C15 |
| O11 | FR-006 before 2026-12-09; spec.md Clarifications, Session 2026-12-09 | On a `done` pass with nothing changed, an argument that asks for something other than a review again, such as a focus, leads to no run | unit | withdrawn (merged into O12, since no argument starts a review now) | — |
| O12 | FR-003, FR-006; US1 scenario 3; E1 answered | On a `done` pass with nothing changed, the command's arguments, including a request to review again, start no review, and the command's text says so | unit, walkthrough | planned | C2, C7, C13 |
| O13 | FR-003; research.md R3; contracts/plan-review-command.md, Section 8 | Section 8 names the no-run outcome, so a run that reviews nothing hands back to `speckit-orchestrate` right away | unit | planned | C14 |
| O14 | FR-010; research.md R5 | On the `done` rows, a report with no `## Reviewed inputs` table, or no row left to check, counts as changed, and the text no longer says a misfiring check only ever chooses review | unit | planned | C15 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: the input check sentence names the `N BLOCKER findings open` rows and the `done` rows, and no longer says "the first two rows" | O1, O10 | yes |
| C2 | new: the mode table has a `done` row whose inputs all match, for any arguments, ending in a no-run outcome | O2, O10, O12 | yes |
| C3 | new: the mode table has a `done` row with a non-matching input or an owed testing review ending in `review of the same plan` | O3, O4, O10 | yes |
| C4 | withdrawn with O5 | — | |
| C5 | new: the no-run paragraph says it starts no testing reviewer and writes no report, plan copy, or scan section, and the old "A person runs this command on a `done` pass to have the plan reviewed again" reason is gone | O2, O8, O10 | yes |
| C6 | new: the input check's `plan.md` exclusion names a sign-off as well as a matching review | O6, O10 | yes |
| C7 | walkthrough: on a `done` pass with nothing changed, replay a bare `/plan-review`, then `/plan-review review it again`, and check after each that no subagent started and the hashes of `plan-review.md`, `plan-review.plan.md`, `testing-review.md`, `test-plan.md`, and `scans/plan-review.md` are unchanged | O2, O9, O12 | |
| C8 | walkthrough: on the same pass, change `spec.md` and replay `/plan-review`, and check that it chooses review; on a fresh copy, add a line to `test-plan.md` above `## Assessment` and replay, and check that it chooses review | O4, O9 | |
| C9 | walkthrough: on a pass whose scan file lacks its last section and whose `spec.md` changed, replay `/plan-review`, and check that it writes the scan section and starts no review | O1, O9 | |
| C10 | tests/test_plan_review_skill.py::test_the_mode_table_sends_an_open_test_plan_blocker_to_review | O7 | |
| C11 | tests/test_plan_review_skill.py::test_an_open_test_plan_blocker_sends_the_next_run_to_review | O7 | |
| C12 | withdrawn with O11 | — | |
| C13 | new: the command says the invocation's arguments, including a request to review again, start no review on a `done` pass with nothing changed | O12, O10 | yes |
| C14 | new: section 8, Hand back, names the run where a `done` pass has nothing to review | O13, O10 | yes |
| C15 | new: the input check says a report with no `## Reviewed inputs` table, or no row left to check, counts as changed on the `done` rows, keeps the four ways a row doesn't match (a different hash, a file now gone, an `absent` file that now exists, a malformed identity), and no longer says a misfiring check only ever chooses review | O14, O10 | yes |
| C16 | new: the mode table's `N BLOCKER findings open` rows still end in revise when every checked input matches and in review when one doesn't | O7 | no |
| C17 | walkthrough: on a copy of the C7 pass, remove `testing-review.md` and replay `/plan-review`, expecting review; on another copy, set the last `Testing adequacy` row to a `Deferred` reason other than no reviewer could start, expecting no run | O3, O9 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C2, C3: each test reads the table rows rather than one phrase, so a reworded cell still has to end in its outcome |
| P2 silence reads as success | C3, C15, C17: a missing `testing-review.md` or an empty `## Reviewed inputs` table chooses review, not the no-run outcome |
| P3 presence stands in for the condition | C9: a scan file that exists but lacks its last section still routes to scan |
| P4 two components disagree | C5, C6, C14: the prose under the table and the input check's exclusions agree with the table |
| P5 gate trusts an input the actor can change | C15: on the `done` rows the check can now skip a review, so a report it can't compare counts as changed, and wfctl's `done` state still decides whether the review matches `plan.md` |
| P6 fallback inherits another's state | no: the change adds no fallback |
| P7 shipped step can't be invoked | tests/test_plan_review_skill.py::test_the_command_is_granted_every_command_it_tells_the_agent_to_run, reused: the no-run outcome needs no command beyond the grants the input check already has |
| P8 second host behaves like the first | no: the routing is prose the agent reads, and the commands it runs are the ones the input check runs today |
| P9 install leaves state behind | no: the change adds no installed file |
| P10 hand-edited value crashes | no: no code changes |
| P11 instructions contradict the code | C7, C8, C9: the walkthroughs follow the installed command on a real spec folder |

## Escalations

- E1  No accepted record says who may ask for a re-review when nothing changed (design.md, row 7 and Open Questions; spec.md, Assumptions). Decides: maintainer. Held: the command reviews on a request in the invocation's arguments, as it does today, and the text says the agent shouldn't supply that request itself or copy it from a handoff, a session summary, or `next-step.md`. No obligation tests who may ask until the maintainer answers.

## Assumptions

- A restart may replay `/plan-review` with or without arguments. C7 replays both forms, so it doesn't depend on which one a restart sends.
- A run that reviews nothing can't reach the auto-continue hook's stall cap, since `wfctl status` never names `/plan-review` on a `done` pass (research.md R1).
- O6 has no walkthrough, since a pass that reads `done` by sign-off needs a person's sign-off on the branch. C6 shows the text the agent reads.
- The walkthroughs can run on a copy of a spec folder whose plan review reads `done`, so they don't spend a round on this branch's own plan review.

## Completion criteria

- C1 to C3, C5, C6, and C13 to C15 fail on the command text before the change and pass after it, and C16 passes before and after.
- C10, C11 and the reused P7 test still pass.
- C7, C8, C9 and C17 ran on an installed tree and showed the outcomes their rows give.

## Assessment

Verdict: gaps

- TR-005 (MAJOR) E1 in `Escalations` still holds the opposite behavior to the answered line in `Open clarifications` and to O12. Decides: maintainer.

Reviewed: test-plan.md (planned part) 7170251c231c769c1b398196505cf03df80b5278 on 2026-12-09T16:55Z

## Open clarifications

- E1 answered: the user left a forced review out of this change, so on a `done` pass with nothing changed the command reviews nothing, whatever its arguments say (this session, 2026-12-09). O12 tests it.

## Implementation

Coverage: none applies. The change is Markdown the agent reads plus tests that read it, so each decision in the changed lines of `wfctl/agents/commands/plan-review.md` was read by hand against the cases below.

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_plan_review_skill.py::test_the_input_check_names_its_rows_and_never_the_scan_row | failed at d8a5d97f: `AssertionError: assert 'first two rows' not in '### The inp...'`; passes at 50679bfb |
| C2 | tests/test_plan_review_skill.py::test_a_done_pass_with_nothing_changed_reviews_nothing | failed at d8a5d97f: `AssertionError: ['| `done` | review of the same plan, ...']` (no `done` row ends in `none:`); passes at 50679bfb |
| C3 | tests/test_plan_review_skill.py::test_a_done_pass_with_something_new_still_reviews | failed at d8a5d97f: `AssertionError: ['| `done` | review of the same plan, ...']` (no `done` row names an owed testing review); passes at 50679bfb |
| C4 | withdrawn with O5 | not written: withdrawn |
| C5 | tests/test_plan_review_skill.py::test_the_no_run_writes_nothing_and_the_old_done_reason_is_gone | failed at d8a5d97f: `AssertionError: assert 'A person ru...viewed again' not in '`no review ...rites then. '`; passes at 50679bfb |
| C6 | tests/test_plan_review_skill.py::test_the_plan_md_exclusion_covers_a_sign_off | failed at d8a5d97f: `AssertionError: assert 'sign-off' in '1. `plan.md`. The pass has already compared it, ...'`; passes at 50679bfb |
| C7 | walkthrough | ran at ba3eb380 on a scratch copy of this branch's spec folder, skills installed from the working copy (wfctl 0.31.0). A bare `/plan-review` and `/plan-review review it again`, each in its own fresh agent and copy, matched the no-run row, started no subagent, and printed the nothing-changed line. The five hashes (`plan-review.md`, `plan-review.plan.md`, `testing-review.md`, `test-plan.md`, `scans/plan-review.md`) were the same before and after on both copies |
| C8 | walkthrough | ran at ba3eb380. With a line added to `spec.md`, the agent found the `spec.md` row not matching and chose review. With a line added to `test-plan.md` above `## Assessment`, every checked row matched, the planned part hashed to 9cd55146 against 7170251c, and it chose review. Both stopped at the mode choice |
| C9 | walkthrough | ran at ba3eb380 with `scans/plan-review.md` removed and `spec.md` changed, which `wfctl status` reads as `done`, `no scan file`. The agent matched the scan row, ran no input check, wrote one scan section from the report, and started no reviewer; the pass then read `done` with no annotation. Removing only the last `## Review` section left earlier sections that satisfy wfctl, so the walkthrough removed the file instead |
| C10 | tests/test_plan_review_skill.py::test_the_mode_table_sends_an_open_test_plan_blocker_to_review | reused, unchanged; passes at 50679bfb |
| C11 | tests/test_plan_review_skill.py::test_an_open_test_plan_blocker_sends_the_next_run_to_review | reused, unchanged; passes at 50679bfb |
| C12 | withdrawn with O11 | not written: withdrawn |
| C13 | tests/test_plan_review_skill.py::test_the_arguments_start_no_review_on_an_unchanged_done_pass | failed at d8a5d97f: `AssertionError: assert 'arguments' in '`no review recorded` means ...'`; passes at 50679bfb |
| C14 | tests/test_plan_review_skill.py::test_the_hand_back_covers_a_run_that_reviewed_nothing | failed at d8a5d97f: `AssertionError: assert '`done`' in "## 8. Hand back Invoke ..."`; passes at 50679bfb |
| C15 | tests/test_plan_review_skill.py::test_a_report_the_check_cannot_compare_counts_as_changed | failed at d8a5d97f: `AssertionError: assert 'no `## Reviewed inputs` table' in '### The input check, before revising ...'`; passes at 50679bfb |
| C16 | tests/test_plan_review_skill.py::test_the_blocker_rows_still_revise_on_a_match_and_review_on_a_change | can't fail before: shows the open BLOCKER rows this change keeps; passed at d8a5d97f and passes at 50679bfb |
| C17 | walkthrough | ran at ba3eb380. With `testing-review.md` removed, the agent matched the review row because a testing review is owed. With the last `Testing adequacy` row set to `Deferred (testing review did not run: test-plan.md missing)`, every row and the planned part matched, and it took the no-run; the five hashes were unchanged |
| C18 | tests/test_plan_review_skill.py::test_an_owed_testing_review_is_defined_where_the_done_rows_read_it, for O3 | supplemental, from code review c2 on run 001: failed at db2e1e73: `AssertionError: assert 'a testing review is owed when' in '### The input check, before revising ...'`; passes at d39b4dcb |
| C19 | tests/test_plan_review_skill.py::test_an_unreadable_planned_part_row_counts_as_changed, for O14 | supplemental, from code review c1 and c2 on run 002: failed at 35c04a76: `assert "`test-plan.md (planned part)` row, or one that isn't 40 lowercase hex characters" in '### The input check, before revising ...'`; passes at b57dd1e6 |
| P7 | tests/test_plan_review_skill.py::test_the_command_is_granted_every_command_it_tells_the_agent_to_run | reused, unchanged; passes at 50679bfb |

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| G4 | `wfctl/agents/commands/plan-review.md`, a `testing-review.md` with no readable planned part row on the `done` rows (code review c1, c2) | supplemental case C19, and the fix at b57dd1e6 counts it as changed |
| G3 | `wfctl/agents/commands/plan-review.md`, the `done` rows' "a testing review is owed" with no definition in one place (code review c2) | supplemental case C18, and the fix at d39b4dcb defines it |
| G1 | `wfctl/agents/commands/plan-review.md`, the sentence after the list of three modes saying a `done` pass with nothing changed is none of them | no test: it restates the mode table's no-run row, which C2 reads, and section 8's hand back, which C14 reads |
| G2 | the same file, the reworded misfire sentence for the `N BLOCKER findings open` rows ("can only choose review") | no test: C15 shows the old sentence is gone, and the new one changes no routing; C16 holds the rows it describes |
