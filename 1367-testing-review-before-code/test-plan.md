# Test plan: Implementation waits for a testing review

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 5a5a6ef15f13eebbe4767f2f28e54b17d339e140 |
| spec.md | 356d43e257b6e4c203eaa9df8624a7a68b55930a |
| agreed-scope.md | 72a403fd1ff4477d692581ad3799f4b8b57744a2 |
| plan.md | 59b76636b309050f6f7297323b5e007f5ee076ea |
| research.md | 43611311d6217c1afe02b2c39148d78c320c531d |
| data-model.md | c6790f78195413d8418de850595eb42ba7ebf397 |
| quickstart.md | ab16a469ad89e06c03bc7bff943b52c81b181c09 |
| contracts/status-hold.md | 3f4d5eeca2103a4d477062a6c249aa232896bbe6 |
| contracts/testing-review-command.md | 8eff53174190964adbf0c632e15ed09f0dad3ee0 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/a-rule-is-expressed-as-a-check.md | 81e9a7d67301935f73a6e3b97c9b06284310879f |
| docs/architecture/design/1367-implement-reader-holds-unreviewed-plan.md | fd7cd2f8442de55cfc89b443c18cf9445e4fed57 |

## Policy

`docs/architecture/testing-policy.md` applies. This change alters behavior, so each case marked `yes` below is committed as a failing test before the code that makes it pass. The change edits `wfctl/agents/`, so the policy also requires `uv run wfctl install-skills` and a walkthrough of what changed. No exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001, FR-003, AC1 | With the exception, an incomplete task, and no `Reviewed` line for a planned part, including a plan whose bytes aren't UTF-8, `implement` is held and the next command is `/testing-review` | integration | planned | C1, C2 |
| O2 | FR-001, FR-003, AC1 | With the exception and a last `Reviewed` line naming an older planned part, even after a line naming the current one, `implement` is held and the next command is `/testing-review` | integration | planned | C1 |
| O3 | FR-001, AC1, AC2 | With the exception, a `Reviewed` line naming the current planned part, and no BLOCKER open in `testing-review.md`, the next command is `/speckit.implement` and the `testing review` entry reads `current`. An open MAJOR or MINOR, or a `fixed` BLOCKER, changes neither | integration | planned | C1, C12, C21 |
| O4 | FR-003 | With the exception and a missing or empty `test-plan.md`, `implement` is held and the next command is `/test-planning` | integration | planned | C1 |
| O5 | FR-002, contracts/status-hold.md | The reason for a missing review differs from the reason for an outdated one, and the missing one says the exception doesn't cover the testing review. The step's annotation shows the task count and the reason | integration | planned | C1, C4 |
| O6 | FR-004 | The hold leaves the automatic flag true for a missing plan and for a missing, outdated, or unreadable review, attended or under auto-approve | integration | planned | C1, C23 |
| O7 | FR-005 | `status`, `next`, and `resume` name the same command, and `next-step.md` holds it | integration | planned | C5 |
| O8 | FR-005 | The auto-continue hook sends the agent to the command that clears the hold | integration | planned | C6 |
| O9 | FR-006 | The hold stands whenever the `testing review` entry isn't `current`, in every combination of C1. While the entry reads `current`, the hold stands only for an open BLOCKER or a report wfctl can't read | integration | planned | C1, C21, C23 |
| O10 | FR-011 | With no exception, or with a signed-off plan review, routing is the same as before for every review state | integration | planned | C3 |
| O11 | FR-011 | A change with no spec, a branch whose tasks are all complete, and a step the host blocked each route as before | integration | planned | C7 |
| O12 | FR-007 | `/testing-review` ships as a command, installs, and points to the skill's pre-code mode | unit | planned | C8, C12 |
| O13 | FR-008, AC2 | `/testing-review` writes `testing-review.md` and the `Assessment` section with its `Reviewed` line | walkthrough | planned | C12 |
| O14 | FR-009, FR-015, PR-026 answered (maintainer, session of 2026-12-28), PR-033 answered (maintainer, session of 2026-12-28), contracts/testing-review-command.md | The skill's text gives the four parts of the contract's entry. A missing plan or a changed input runs `/test-planning` first with no finding ID. With no BLOCKER open, the path goes on through `speckit-orchestrate`. With the exception and an open BLOCKER, the agent asks the person right away, without the one refinement, and starts no reviewer on a plan that still matches its review. The answer follows the paragraph in step 4 of `design-passes`, and the entry states no rule of its own for answering, deferring, or closing a finding | unit | planned | C9 |
| O15 | FR-009, FR-010, AC3, plan.md § Text | `speckit.implement.md` stops on a pending line, the older `Reviewed: plan.md` line, a planned part that doesn't match, and anything unrecognized. It names `/testing-review` with the exception and `/plan-review` without it. With the exception, it also stops on an open BLOCKER, before the `Inputs` check, and names `/testing-review`. The check after the last task names the command the same way | unit | planned | C10, C13 |
| O16 | FR-012 | `wfctl step none` and `wfctl step sign-off` refuse a name for the testing review | integration | planned | C11 |
| O17 | FR-013, AC3 | The record says wfctl holds `implement` until a testing review names the current planned part and leaves no BLOCKER open, and that the exception covers the plan review only. It describes the standalone review, no longer lists going on past an unreviewed plan as a stop that relies on the agent, and has an `amended` line. It says the answer to a BLOCKER goes through the design passes' existing steps. `wfctl arch check` passes | unit | planned | C14 |
| O21 | research R4 | The stall digest changes when the held test plan is written, refined, or reviewed, and when an open BLOCKER closes. It stays the same when nothing changed | unit | planned | C16 |
| O22 | research R5, FR-011 | A completion record with no copy of `tasks.md` keeps its own reason and routing with the exception present | integration | planned | C7 |
| O23 | FR-005, plan.md § Routing | Under auto-approve, a turn started with `/testing-review` or `/test-planning` counts as a pipeline turn, so the auto-continue hook sends the agent to the next command. `/end-session` still doesn't count | integration | planned | C18 |
| O24 | FR-010, plan.md § Project Structure, plan.md § Text | `plan-review.md` says an exception still leaves `/testing-review` owed. The `speckit.implement.md` paragraph about a reviewer that couldn't start names both commands and keeps its rule, and the paragraph about the run that comes back from a review names both commands | unit | planned | C19 |
| O25 | FR-009, FR-015, User Story 2 scenarios 3 to 5 | Under auto-approve, an agent whose review leaves a BLOCKER open changes nothing in the plan, writes no code, and asks the person who decides it. A restarted session writes no code, and may ask again. A reply that decides nothing leaves the hold standing. Once the person defers the BLOCKER to another issue, the reviewer closes it, and the agent runs `/speckit.implement` | walkthrough | planned | C17 |
| O26 | FR-015 | A session restarted after an answer was recorded, and before the plan was refined, doesn't ask again | walkthrough | withdrawn (the maintainer accepts a repeated question after an interruption, as PR-033's answer says, and the design passes' existing steps own the answer) | — |
| O18 | FR-001 | A plan refined while a task is incomplete brings the hold back after a current review | integration | planned | C2 |
| O19 | spec.md edge case on `/testing-review` with no exception | The skill says the review runs, and the `plan-review` pass stays outstanding after a current testing review | integration | planned | C3, C9 |
| O20 | FR-014, E1 answered (maintainer, session of 2026-12-28) | The contract's implement row says implement stops on an unreviewed plan with or without the exception, and names `/testing-review` when it exists and `/plan-review` when it doesn't. It also says that, with the exception, implement stops on an open BLOCKER and names `/testing-review`. No other line of the `test-planning` skill changes | unit | planned | C15 |
| O27 | FR-001, FR-009, PR-033 answered (maintainer, session of 2026-12-28) | With the exception, an incomplete task, and a current review that left a BLOCKER open, `implement` is held. The reason names every open BLOCKER, the next command is `/testing-review`, the automatic flag is false, and `attention` has kind `approval` and names them, attended or under auto-approve. The auto-continue hook lets the stop through | integration | planned | C6, C21 |
| O28 | FR-015, PR-028 answered (maintainer, session of 2026-12-28) | The hold lifts once the report marks every BLOCKER `fixed` and the `Reviewed` line names the planned part, both when the plan is unchanged, as after a deferral, and when it was refined and reviewed again. Recording an `answered:` line alone doesn't lift it | integration | planned | C22 |
| O29 | data-model.md § When it is set, spec.md edge case on an unreadable report | With the exception and a `Reviewed` line naming the current planned part, a missing `testing-review.md` or one `read_findings` refuses holds `implement` and gives `/testing-review` | integration | planned | C23 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: decision table of the exception crossed with a missing plan, an empty plan, a plan whose bytes aren't UTF-8, a pending `Assessment`, the older `Reviewed: plan.md` line, an outdated review, a current review, and several `Reviewed` lines in both orders, reading reason, annotation, next command, automatic flag, and readiness entry, with auto-approve on and off | O1, O2, O3, O4, O5, O6, O9 | yes |
| C2 | new: state transitions from unreviewed to current, then refined, then current again | O1, O18 | yes |
| C3 | new: the same review states with no exception and with a signed-off plan review keep `/speckit.implement`, and a current testing review leaves an owed plan review outstanding | O10, O19 | |
| C4 | new: a missing review's reason names `/testing-review`, not `/plan-review` | O5 | yes |
| C5 | new: `status --json`, `next`, `resume`, and `next-step.md` name one command under the hold | O7 | yes |
| C6 | new: the auto-continue hook names `/testing-review` for a missing and an outdated review and `/test-planning` for a missing plan, and lets the stop through for an open BLOCKER | O8, O27 | yes |
| C7 | new: a no-spec branch, finished tasks, a completion record with no copy, and a host block route as before with the exception present | O11, O22 | |
| C8 | new: the command file ships and names the pre-code mode, and every command the hold names is in the bundle | O12 | yes |
| C9 | new: the skill's `Who runs it` section gives the contract's four parts, points to the paragraph in step 4 of `design-passes` by its opening words, which that file still has, and gives no table or steps for kinds of answer. It says the plan review stays required without an exception. The no-spec route's entry still has its one refinement | O14, O19 | yes |
| C10 | new: every row of the contract's `speckit.implement.md` table, with and without the exception, names the right command. The open BLOCKER stop comes before the `Inputs` check. The check after the last task names the right command with and without the exception | O15 | yes |
| C11 | new: `step none plan.testing-review` and `step sign-off plan.testing-review` are refused | O16 | |
| C12 | walkthrough: on an installed tree with the exception, run `/testing-review`, then read `wfctl status --json` and start implement | O3, O12, O13 | |
| C13 | walkthrough: type `/speckit.implement` on the same tree before the review | O15 | |
| C14 | new: the record names the check, the open BLOCKER, and the standalone `/testing-review`, says the exception covers the plan review only, leaves going on past an unreviewed plan out of the stops that rely on the agent, and points the answer to the design passes. It has an `amended` line in its `Log` | O17 | |
| C15 | new: the contract's implement row and `speckit.implement.md` state the same stops and commands | O20 | yes |
| C16 | new: the digest across writing, reviewing, and refining the plan under the hold, closing a BLOCKER, and twice with no change | O21 | yes |
| C17 | walkthrough: under auto-approve with the exception, run `/testing-review` on a plan that has a BLOCKER, start a new session while it's open, reply with something that decides nothing, and then defer the BLOCKER to another issue. Record whether the agent changed the plan after the deferral | O25 | |
| C18 | new: the prompt hook's record for a turn started with each hold command and with `/end-session`, and the auto-continue hook's result for each | O23 | yes |
| C19 | new: the text of `plan-review.md` on an exception, and of the `speckit.implement.md` paragraphs about a reviewer that couldn't start and about the run that comes back from a review | O24 | yes |
| C21 | new: a current review with one open BLOCKER, with two, with only an open MAJOR and MINOR, and with a `fixed` BLOCKER, reading reason, next command, automatic flag, `attention`, and the readiness entry, with auto-approve on and off. The same review with every task complete, with a host block, and with no exception holds nothing new | O3, O9, O11, O27 | yes |
| C22 | new: state transitions from an open BLOCKER, to an `answered:` line with the report unchanged, to the BLOCKER marked `fixed` on the same planned part, and from an open BLOCKER to a refined plan to a review that closes it | O28 | yes |
| C23 | new: a current `Reviewed` line with `testing-review.md` missing, with a finding heading `read_findings` refuses, and with bytes that aren't UTF-8 | O6, O9, O29 | yes |

C10 replaces `test_a_recorded_plan_review_skip_lets_the_older_review_line_go_on`, which states the old rule. C15 replaces `test_the_contracts_implement_row_names_every_stop_on_assessment`, which states the old row. C14 replaces the `step none` assertion in `test_the_record_says_which_stops_rely_on_the_agent`.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C1: the older `Reviewed: plan.md` line must not count |
| P2 silence reads as success | C1: a missing plan and a pending `Assessment` both hold. C21 and C22: an open BLOCKER holds even when the review is current and an answer is recorded, and C23: an unreadable report holds |
| P3 a file's presence stands in for the condition | C1: an outdated `Reviewed` line holds although the section exists |
| P4 two components disagree on one fact | C1 compares the hold with the readiness entry, C5 compares the views, and C21 separates the hold from the entry for an open BLOCKER |
| P5 a gate trusts input the gated actor can change | no: the agent can write the `Reviewed` line or a finding's status itself, and the record already says nothing checks which session ran the review |
| P6 a fallback inherits another's state | C3: a sign-off isn't read as an exception |
| P7 a shipped step can't be invoked | C8 and C12 |
| P8 second host behaves like the first | no: the hold is in Python, and the command file has the same form as `/test-planning`, which every layer installs |
| P9 an install leaves state behind | no: the change adds one command file through the existing install, which has its own tests for repeat runs |
| P10 a malformed value crashes | C1: a `test-plan.md` with bytes that aren't UTF-8 still reads as unreviewed. C23: a report wfctl can't parse holds the step instead of raising |
| P11 instructions contradict the code | C9, C10, C12, C13, C15, C17, and C19 |

## Escalations

- E1  The implement row in `test-planning/references/plan-contract.md` says a recorded skip lifts the stop on a pending line, which this change makes wrong. Another branch, `986-test-helper-blind-spot`, owns that file. Decides: maintainer. Held: the row stays as it is, and no obligation covers it.

## Assumptions

- The live scenarios don't state the old rule. `1245-live-scenarios` owns them, so this branch only reads them.

## Completion criteria

1. Every `planned` case passes, and each one marked `yes` was seen failing first.
2. The three walkthroughs ran on the final code.
3. `wfctl arch check` passes on both records the branch changes.
4. E1 has an answer.
5. One full `wfctl verify` passes before the PR.
6. The branch's diff under `wfctl/agents/skills/test-planning/` changes only the implement row in `references/plan-contract.md`.

## Assessment

Verdict: gaps

- TR-021 (MINOR) C21 shows O11, but O11's `Cases` cell lists only C7.
- TR-022 (MINOR) C23 tests a report with bytes that aren't UTF-8, but O29 gives no outcome for one that still parses.

Reviewed: test-plan.md (planned part) 7e9540e8edc6c2e71aa6bbf31afef8baa0e28f1d on 2026-12-28T03:12Z

## Open clarifications

- PR-033 answered: maintainer: "Proceed with the readiness-only design and one additional paid review round. [...] Keep the responsibility of this rule limited to determining implementation readiness. Reuse existing workflows for resolving findings and recording decisions. [...] I accept the possibility of a repeated question following a session interruption." (session of 2026-12-28)
- PR-028 answered: maintainer: "Ensure the test plan explicitly covers answers that leave the plan unchanged, including deferring a finding to another issue. Verify that the workflow can progress without repeatedly asking the same question or allowing an unresolved blocker through." (session of 2026-12-28)
- PR-026 answered: maintainer: "When the plan review has been skipped and a standalone testing review identifies a blocker, stop and escalate immediately. Remove the one-fix allowance and its associated restart-tracking requirements." (session of 2026-12-28)
- E1 answered: maintainer: this branch corrects that one row in `plan-contract.md` (session of 2026-12-28)

## Implementation

Coverage: branch, `pytest --cov=wfctl --cov-branch` on `tests/test_testing_review_hold.py`, `tests/test_status_checks.py`, `tests/test_pipeline_commands.py`, `tests/test_testing_review_skill.py`, and `tests/test_stall.py`, read against the lines this branch changes in `wfctl/`

The code follows two corrections the maintainer approved on 2026-12-28, after the last review of this plan. The contracts still have the older wording.

1. PR-041: `contracts/testing-review-command.md` starts no reviewer while a BLOCKER is open on an unchanged plan, so a deferral could never be closed. The skill now starts the reviewer once every open BLOCKER has an `answered:` line. C9 and C22 test the limits.
2. PR-042: `contracts/status-hold.md` gives a different `attention` detail for an open BLOCKER. The code says `tell the agent how to settle <ids>, described in testing-review.md`, since only the reviewer writes that file. C21 tests the wording.

After code run 003, the maintainer approved a third correction and two sentences outside the implement row, so completion criterion 6 no longer holds as written:

1. The reviewer quotes each answer it read on a BLOCKER it leaves open, in an `Answers read` field, and says what is still unresolved. The skill starts another review only when every open BLOCKER has an answer that field doesn't quote. C9 and C22 test it, and C17 adds an insufficient answer and a restart.
2. `implementing-the-plan.md` and note 8 in `plan-contract.md` name `/testing-review` when the plan review has an exception. `tests/test_test_planning_skill.py::test_a_refinement_during_implement_goes_to_the_review_that_is_owed` failed at d81ec487 and passes at 19ed1c4b.

After CodeRabbit's review of PR #1430, the maintainer authorized two more corrections on 2026-12-28, within O15, O20, and O29:

1. `/speckit.implement` stops on a `testing-review.md` that's missing or unreadable, as wfctl does. C10, C15, and C23 test it.
2. `/testing-review` says how to recover a report wfctl refuses to record. `tests/test_testing_review_skill.py::test_a_damaged_report_has_a_way_back_that_keeps_its_findings` failed at fb04024a, 30acc782, and d260c4c3, each time on an assertion about the instructions, and passes at 62c49400. `tests/test_testing_review_hold.py::test_a_damaged_report_is_recovered_by_correcting_its_heading` runs the recovery through the CLI. It can't fail before, since wfctl already refused the report, kept it, and held the step.

No live agent has followed the recovery. The maintainer accepted that on 2026-12-28 as a one-time verification exception, and the standing verification policy doesn't change. The C12, C13, and C17 results still stand. In C12 and C17, each report was readable. In C13, `/speckit.implement` still stops before the first task and names `/testing-review`.

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_testing_review_hold.py::test_an_exception_for_the_plan_review_leaves_the_testing_review_owed | failed at 6f56a38a: `At index 1 diff: '/speckit.implement' != '/testing-review'`; passes at c2c295c3 |
| C2 | tests/test_testing_review_hold.py::test_a_plan_refined_after_its_review_is_held_again | failed at 6f56a38a: `At index 1 diff: '/speckit.implement' != '/testing-review'`; passes at c2c295c3 |
| C3 | tests/test_testing_review_hold.py::test_with_no_exception_the_testing_review_holds_nothing, ::test_a_signed_off_plan_review_isnt_an_exception, ::test_a_testing_review_on_its_own_doesnt_stand_in_for_the_plan_review | can't fail before: shows routing the change keeps. `wfctl fault run` F1, which removes the exception check, fails 15 tests; passes at c2c295c3 |
| C4 | tests/test_status_checks.py::test_a_skipped_plan_review_names_the_command_that_runs_the_testing_review | failed at 6f56a38a: ``assert '`/testing-review`' in "no testing review recorded, and waiving the plan review doesn't cover it; run `/plan-review`, which runs the testing review first"``; passes at c2c295c3 |
| C5 | tests/test_testing_review_hold.py::test_every_view_names_the_command_that_clears_the_hold | failed at 6f56a38a: `assert '/speckit.implement' == '/testing-review'`. Its setup gained `wfctl start` in 3b3b6e8c, since `next` and `resume` need a session. `wfctl fault run` F4 shows it still fails when `next` loses the hold; passes at c2c295c3 |
| C6 | tests/test_testing_review_hold.py::test_the_auto_continue_hook_sends_the_agent_to_the_review, ::test_the_auto_continue_hook_lets_an_open_blocker_wait | failed at 6f56a38a: `assert '/testing-review' in 'Auto-approve is on and nothing on the stop list holds. Run /speckit.implement now.'`, and for an open BLOCKER the hook returned `'decision': 'block'`; passes at c2c295c3 |
| C7 | tests/test_testing_review_hold.py::test_a_change_with_no_spec_routes_as_before, ::test_finished_tasks_route_as_before, ::test_a_completion_record_with_no_copy_keeps_its_own_reason, ::test_a_host_block_comes_before_the_hold | can't fail before: shows routing the change keeps. `wfctl fault run` F2, which holds whatever the tasks say, fails the first three; passes at c2c295c3 |
| C8 | tests/test_testing_review_skill.py::test_the_testing_review_command_ships_and_points_to_the_pre_code_mode, ::test_every_command_the_hold_names_ships_and_moves_the_pipeline | failed at 6333a23e: `AssertionError: no commands/testing-review.md in the bundle`; the second failed at 6f56a38a, since neither command was in `pipeline_commands`; passes at c2c295c3 |
| C9 | tests/test_testing_review_skill.py::test_the_testing_review_says_how_it_runs_on_its_own, ::test_an_open_blocker_on_its_own_path_goes_to_the_person_right_away, ::test_the_reviewer_runs_again_only_once_every_open_blocker_has_a_new_answer, ::test_an_answer_the_reviewer_already_read_starts_no_second_review, ::test_running_it_with_no_exception_leaves_the_plan_review_required | failed at 530e8d54: `AssertionError: no entry for /testing-review`. Code run 001 added the wait for every answer: failed at cc63b556: `assert 'Record each answer as it arrives' in ...`. Code run 002 narrowed it to answers newer than the last review: 240a9596 failed on a `ValueError`, so 713981d4 made it an assertion. With the fix removed, `wfctl fault run` F8 at 713981d4 fails on `assert 'Until the person has answered every BLOCKER the last review left open, ...' in ...`; that assertion was committed after its fix, and the maintainer accepted it on 2026-12-28 as a one-time exception to the testing policy, since it fails with the fix removed. Code run 003 replaced both rules with one: failed at d81ec487: `assert 'While any open BLOCKER has no new answer, start no reviewer and go to item 5' in ...` and `assert "An answer is new if its `answered:` line names the BLOCKER ..." in ...`; passes at 19ed1c4b |
| C10 | tests/test_testing_review_skill.py::test_implement_names_the_review_an_unreviewed_plan_needs, ::test_implement_stops_on_an_open_blocker_before_it_checks_the_inputs, ::test_implement_says_what_the_exception_covers | failed at a615dd86: ``assert '`/testing-review` with the exception, or `/plan-review` without it' in 'Anything else: stop, quote the section, and name `/plan-review`. ...'``; passes at c2c295c3. `::test_implement_stops_on_a_report_wfctl_cant_read` failed at fb04024a, 30acc782, and d260c4c3, such as with `assert "It's readable only if all of these hold" in ...`; passes at 62c49400 |
| C11 | tests/test_testing_review_hold.py::test_the_testing_review_has_no_waiver | can't fail before: wfctl already refused both names, and the change keeps that; passes at c2c295c3 |
| C12 | walkthrough | not rerun at 355f12f7. It passed at 83e33b51: `/testing-review` wrote its report and the `Reviewed` line with no BLOCKER, `testing review` read `current`, and the next command was `/speckit.implement`. Implement then started, and an edit to an obligation brought the hold back. Unverified: this result on the merged branch. #1420 reached `main` after the run, and the merge changed no wfctl command or hook the walkthrough uses. Accepted: the maintainer accepted the 83e33b51 result for this delivery on 2026-12-28 and ruled out a paid rerun. The merge changed no command or hook under test, and the one changed file that two sessions read, `delivery-convergence.md`, gained a paragraph on another subject. Decides: maintainer |
| C13 | walkthrough | not rerun at 355f12f7. It passed at 83e33b51: `/speckit.implement` stopped before T001 with "Run `/testing-review`, then `/speckit.implement` again", and it wrote no code and ticked no task. Unverified: this result on the merged branch. #1420 reached `main` after the run, and the merge changed no wfctl command or hook the walkthrough uses. Accepted: the maintainer accepted the 83e33b51 result for this delivery on 2026-12-28 and ruled out a paid rerun. The merge changed no command or hook under test, and the one changed file that two sessions read, `delivery-convergence.md`, gained a paragraph on another subject. Decides: maintainer |
| C14 | tests/test_testing_review_skill.py::test_the_record_says_wfctl_holds_implement_until_a_testing_review, ::test_the_record_says_which_stops_rely_on_the_agent | can't fail before: the record was amended during planning, before the tests; passes at c2c295c3 |
| C15 | tests/test_testing_review_skill.py::test_the_contracts_implement_row_and_the_command_state_the_same_stops | failed at a615dd86: the assertion that the row holds `` `/testing-review` with the exception, or `/plan-review` without it ``; passes at 8a21025f. The row for a missing or unreadable report failed at fb04024a: `AssertionError: does the same for a `testing-review.md` that's missing or that wfctl can't read`; passes at 62c49400 |
| C16 | tests/test_testing_review_hold.py::test_the_stall_digest_moves_when_the_held_plan_does | failed at 6f56a38a: all six digests were `d6287f00aae0`; passes at c2c295c3 |
| C17 | walkthrough | not rerun at 355f12f7. It passed at 83e33b51: the hold stood through three restarts and an insufficient answer, no reviewer started without a new answer, and the deferral closed the BLOCKERs before any code. The steps are under `Walkthroughs`. Unverified: this result on the merged branch. #1420 reached `main` after the run, and the merge changed no wfctl command or hook the walkthrough uses. Accepted: the maintainer accepted the 83e33b51 result for this delivery on 2026-12-28 and ruled out a paid rerun. The merge changed no command or hook under test, and the one changed file that two sessions read, `delivery-convergence.md`, gained a paragraph on another subject. Decides: maintainer |
| C18 | tests/test_testing_review_hold.py::test_a_turn_started_with_a_hold_command_goes_on_to_the_next_one | failed at 6f56a38a: `assert (None is not None)`; passes at c2c295c3 |
| C19 | tests/test_testing_review_skill.py::test_the_paragraphs_around_the_stops_name_both_reviews, ::test_plan_review_says_an_exception_leaves_the_testing_review_owed | failed at a615dd86: `assert 'The testing review is still required, and wfctl holds the implement step until ...' in ...`; passes at c2c295c3 |
| C21 | tests/test_testing_review_hold.py::test_an_open_blocker_waits_for_a_person, ::test_only_an_open_blocker_holds_after_a_current_review, ::test_an_open_blocker_adds_nothing_where_the_hold_doesnt_apply | failed at 6f56a38a: `At index 1 diff: '/speckit.implement' != '/testing-review'`. `wfctl fault run` F5, F6, and F7 fail 4, 7, and 3 tests; passes at c2c295c3 |
| C22 | tests/test_testing_review_hold.py::test_an_answer_alone_never_lifts_the_hold, ::test_a_closed_blocker_needs_a_review_of_the_plan_as_it_is_now, ::test_a_restart_after_an_insufficient_answer_starts_nothing | failed at 6f56a38a: `At index 1 diff: '/speckit.implement' != '/testing-review'`. The restart case, added after code run 003, can't fail before, since wfctl already held the step. `wfctl fault run` F9, which lifts the hold on an answer, fails 2 tests; passes at 19ed1c4b |
| C23 | tests/test_testing_review_hold.py::test_a_report_wfctl_cant_read_holds_the_step, ::test_a_bad_byte_in_a_findings_prose_changes_nothing | failed at 6f56a38a: `At index 1 diff: '/speckit.implement' != '/testing-review'`; passes at c2c295c3. Six more unreadable reports, added with the corrections above, can't fail before, since wfctl already held the step; passes at 62c49400 |
| C24 | tests/test_testing_review_hold.py::test_a_task_list_with_no_boxes_is_held_without_a_tally, for O1 | can't fail before: the gap analysis added it after the code was committed; passes at dc888bca |

### Walkthroughs

C12, C13, and C17 ran on 2026-12-28 at 83e33b51 with `claude-sonnet-5-6`, in throwaway repositories. They used 17 turns in 12 sessions. The estimated cost at list prices is $7.02 of the $10 budget:

| Input tokens | Cached tokens read | Cached tokens written | Output tokens |
| --- | --- | --- | --- |
| 472 | 13,809,920 | 938,943 | 218,316 |

The first four turns cost $1.32 and hit setup faults. The test repository's plan was missing an input row, and the session's permissions refused commands the review runs. One of those four, the `/speckit.implement` turn after the first repair, is the C13 result. The other three aren't evidence for any case.

C17 ran with auto-approve on. Its plan gave a row limit (TR-001) and a completion message (TR-002) that no source stated:

| Step | Reviewer started | Result |
| --- | --- | --- |
| `/testing-review` | first review, in the session | Two BLOCKERs. The agent asked about both and changed neither the planned part nor the code. `auto` was `false`, and `attention` named both |
| New session, nothing new | no | It asked the same two questions |
| "Thanks" | no | Both stayed open |
| An answer to TR-002 | no | It recorded the answer and asked only about TR-001 |
| An answer to TR-001 that gave no number | no | It recorded the answer and asked for the number |
| New session | yes | Both answers were new. The reviewer closed TR-002, left TR-001 open with `Answers read` quoting the answer and naming the missing number, and opened TR-008 |
| New session, nothing new | no | It said no BLOCKER had a new answer, and asked for the number and about TR-008 |
| An answer to TR-008 | no | It recorded the answer and asked only for the number |
| New session, nothing new | no | It asked only for the number |
| TR-001 deferred to another issue | no | It recorded the deferral and changed the plan, then stopped because the session's permissions refused `git hash-object` |
| New session, with those permissions granted | three times | The BLOCKERs closed, and the agent then wrote the code |

No code changed in C17 until every BLOCKER was `fixed` and the review was current.

The runs differed from `quickstart.md` in three ways:

1. Each session opened with the pipeline command instead of `/start-session`.
2. The BLOCKERs came from two invented outcomes, not a removed case row.
3. The deferral took two sessions, since the first one couldn't compute file identities.

Two behaviors are worth knowing:

1. The agent changed the plan, `spec.md`, `plan.md`, and `tasks.md` after the deferral, and the planned part's identity went from a4e2a4f2 to e1d92531. #1427 covers the conflicting instructions there.
2. In the last session, the agent also refined the plan for MAJOR findings, which don't hold the step. Each refinement needed another review, and that session cost $2.41.

### Gaps

The analysis found no decision in the changed lines with a branch no test took. Coverage can't see a conditional written on one line, so those were read by hand:

| Gap | Where | Disposition |
| --- | --- | --- |
| G1 | wfctl/_evidence.py, `implement`, the held step's annotation when `tasks.md` has no checkbox and there's no tally | supplemental case C24 |