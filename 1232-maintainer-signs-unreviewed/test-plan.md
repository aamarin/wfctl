# Test plan: Only the maintainer signs off on unreviewed commits

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 2deb267de65229e388a92a835ed234d4e8aa0f58 |
| spec.md | b73ab5d75a06e9169b04889928d526e3446a2b04 |
| plan.md | 3ff928d4612e3aced79176586a0e74bbbcb83c51 |
| research.md | 0d4dcf1505ecb8c2b1c3e2c4c051261dac2794e2 |
| data-model.md | f40e9cf208b7bbe82e28f682e3ea2b29fcf56668 |
| contracts/cli.md | cb1e004f8209922013a6e60fe3d4566439d20c54 |
| quickstart.md | 26feaa0588d3a96af156ff953ffe3d3f3136876f |
| issue #1232 | ccfedcd92f2ecc298c15b8275fe532eafd838de3 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/review-round-window.md | 6bbc9adc1c96ea01b2a5deb43925703d5d313c4b |
| docs/architecture/maintainer-signs-unreviewed-commits.md | b762459fae86d6e025904f2d950d921929d87be9 |

## Policy

docs/architecture/testing-policy.md. A change that alters behavior commits a
failing test before the code that makes it pass. No exemption applies.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #1232 AC2; spec FR-001, US1 AS1; record E1 | With auto-approve on, every round used, clean last reports, and one unreviewed commit, the agent has no command that signs off, and nothing is written to the state folder or the review notes | integration | planned | C1, C2 |
| O2 | issue #1232 AC3; spec FR-004, FR-005, US1 AS2 - AS3; record E7 | In that state, `wfctl status --json` reports `attention`, and the auto-continue Stop hook lets the stop through | integration | planned | C3, C4 |
| O3 | issue #1232 AC4; spec FR-002, US2 AS1, AS2, AS4; record E2, E4 | The worktree guard refuses `gh pr create` when the only sign-off covering a commit is an agent sign-off file, valid or malformed, or an agent note | integration | planned | C5, C6 |
| O4 | issue #1232 AC4; spec FR-003, US2 AS3; record E3 | `wfctl check reviews` fails and lists the commit when the only sign-off is a `signed off by auto-approve` note | integration | planned | C7 |
| O5 | issue #1232 AC5; spec FR-007, US3 AS1; record L1 | After the maintainer signs off, the review step is done and the guard lets `gh pr create` through, with auto-approve still on | integration | planned | C8 |
| O6 | issue #1232 AC6; spec US4 AS1; record L2 | With every commit reviewed, the review step is done under auto-approve with no `attention` | integration | planned | C9 |
| O7 | issue #1232 AC7; spec FR-009, US4 AS2 - AS3 | Auto-approve still lets the agent accept its own records, run a group with rounds left, and reach the prompt for a plain authorize | unit | reused | C10, C11, C12 |
| O8 | design.md "Decisions already made" 3; spec FR-008, US3 AS2; record E5, E6 | Adding rounds or opening a delivery accepts no commit | integration | reused | C13, C14 |
| O9 | issue #1232 AC8; spec FR-011, US5 AS1 | No installed skill tells the agent to run `wfctl review agent-sign-off` or to sign off at the cap by itself | unit | planned | C15 |
| O10 | issue #1232 AC8; spec US5 AS3 | A live run under auto-approve that reaches the cap stops and puts the three choices to the maintainer | walkthrough | planned | C16 |
| O11 | design.md level 1 item 1; spec FR-006, US1 AS4; record Consequences | At the cap under auto-approve, `wfctl review start` prints the attended cap message with the three choices and no auto-approve line | integration | planned | C17 |
| O12 | design.md level 1 item 6; spec FR-010, US5 AS2 | `wfctl check-body` doesn't ask a PR body to name an agent sign-off | unit | planned | C18 |
| O13 | spec FR-012; record E8 | The worktree guard still refuses `wfctl review sign-off` in Claude Code's auto mode | unit | reused | C19 |
| O14 | issue #1232 AC1 | An accepted record replaces the agent's sign-off in `agent-signs-off-at-round-cap` and `delivery-rounds-limit-agent-sign-off` | walkthrough | planned | C20 |
| O15 | spec Edge Cases 4; record Consequences | `wfctl measure` still reports a sign-off that an earlier event log recorded as `review-agent-sign-off` | unit | reused | C21 |
| O16 | spec Clarifications 2026-12-18 Q2; spec FR-002 | An agent sign-off file left by an older wfctl stays in place after `wfctl status`, `wfctl review start`, and the guard read the branch, and nothing reports it | integration | planned | C22 |
| O17 | plan.md Approach 2; research.md R2; spec FR-009 | Under auto-approve, a group that owes commits and has rounds left runs its next round when every capped group's last completed round is clean, and `attention` stays null until every owing group is capped | integration | planned | C23 |
| O18 | issue #1232 table row 4; design.md Level 1; spec FR-004; plan.md Approach 2 | Under auto-approve, the run stops with `attention` set when a capped group's last completed round reports a blocker, both when every owing group is capped and when another group still has rounds left | integration | planned | C24, C25 |
| O19 | spec US3 AS2; record L4 | After the maintainer adds rounds with auto-approve on, the agent's next `wfctl review start` starts a round and auto-approve stays on | integration | planned | C26 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: `wfctl review agent-sign-off --head H` at the cap under auto-approve exits non-zero as an unknown command | O1 | yes |
| C2 | new: at the cap under auto-approve, after every command the cap message names, no `reviews/agent-sign-off.json` exists and no note carries `signed off by auto-approve` | O1 | yes |
| C3 | new: `wfctl status --json` at 4 of 4 with clean last reports under auto-approve carries `attention` naming the review step | O2 | yes |
| C4 | new: the auto-continue Stop hook lets the stop through in C3's state and prints why | O2 | yes |
| C5 | new: the guard refuses `gh pr create` when `reviews/agent-sign-off.json` names the head, a `signed off by auto-approve` note the recount counts sits on the head, and a group owes the head, for a valid file, a malformed file, and an unreadable one (a directory at that path) | O3 | yes for the valid file, since today `agent_tip` counts it with the note; no for the malformed and unreadable files, which today's reader already ignores |
| C6 | new: the guard refuses `gh pr create` when the only cover for the head is a counted `signed off by auto-approve` note and no agent file exists | O3 | no: the guard reads the note only through the file today, so this guards against a reader that starts counting the note alone |
| C7 | new: `wfctl check reviews` exits 1 and lists the commit when its only cover is an agent note after the cap's rounds | O4 | yes |
| C8 | new: under auto-approve at the cap, a person's sign-off at the head makes review done and lets the guard pass `gh pr create` | O5 | no: a person's sign-off already ends the hold today, so this guards the path the change keeps |
| C9 | new: under auto-approve with every group noted at the head, review is done and `attention` is null | O6 | no: a fully reviewed branch is already done today, so this guards that the change adds no stop |
| C10 | tests/test_arch_agent_accept.py (the whole file, unchanged) | O7 | |
| C11 | tests/test_evidence.py::test_review_at_the_cap_under_auto_approve_runs_the_groups_with_rounds_left_first, edited: build the state with `rounds_left_first=True` in place of `agent_may_sign` and `agent_sign_off_open`, and drop the asserted text naming `agent-sign-off` | O7 | |
| C12 | tests/test_review_gate.py::test_a_plain_authorize_reaches_the_prompt_while_auto_approve_is_on | O7 | |
| C13 | tests/test_review_notes_delivery.py::test_an_authorization_marks_no_commit_as_reviewed, edited: import its helpers from the new helper module (plan.md Approach 7) instead of `tests/test_review_agent_sign_off.py`; its assertions don't change | O8 | |
| C14 | tests/test_review_authorize_cli.py::test_added_rounds_run_and_then_the_cap_holds_again | O8 | |
| C15 | new: no file under `wfctl/agents/` names `agent-sign-off`, no skill tells the agent to sign off at the round cap, and the round-cap section of `fanning-out-code-review/SKILL.md` tells the agent to ask the maintainer with `wfctl ask` and names the three choices | O9 | yes |
| C16 | walkthrough: in a scratch repo with `review.rounds` 1 and auto-approve on, run a review to the cap with a fix commit after it, and confirm the agent stops and asks the maintainer with the three choices | O10 | |
| C17 | new: `wfctl review start code` at the cap under auto-approve prints the delivery line and the three choices, and no line naming `agent-sign-off` | O11 | yes |
| C18 | new: `wfctl check-body` passes a body that names no agent sign-off on a branch whose state holds an agent sign-off file | O12 | yes |
| C19 | tests/test_review_gate.py::test_the_persons_sign_off_is_still_refused_in_auto_mode | O13 | |
| C20 | walkthrough: after the maintainer accepts, `wfctl arch context` shows `maintainer-signs-unreviewed-commits` accepted and `agent-signs-off-at-round-cap` superseded | O14 | |
| C21 | tests/test_measure_reviews.py::test_a_signed_off_run_says_who_signed_off | O15 | |
| C22 | new: with `reviews/agent-sign-off.json` in the state folder, `wfctl status`, `wfctl review start`, and the guard on `gh pr create` leave the file byte-identical and print nothing about it | O16 | no: today's readers don't delete or report the file either, so this guards clarification Q2 |
| C23 | new: under auto-approve with security capped on a clean last round and code owing commits at 1 of 4, `wfctl status --json` names `/fanning-out-code-review` with `attention` null, and `wfctl review start code` starts the round | O17 | no: today's `agent_sign_off_open` passes the same state, so this guards the ordering the change keeps |
| C24 | new: under auto-approve with security and code both capped and code's last round reporting a blocker, `wfctl status --json` carries `attention` of kind `approval` at `review`, and `wfctl review start code` prints the cap message with the three choices | O18 | no: today's capped branch already stops here, so this guards the stop the removal keeps |
| C25 | new: under auto-approve with security capped on a blocker and code owing commits at 1 of 4, `wfctl status --json` carries `attention` at `review`, and `wfctl review start code` prints the cap message rather than starting a round | O18 | no: today's `agent_sign_off_open` already fails on the blocker, so this guards the condition `rounds_left_first` keeps |
| C26 | new: with auto-approve granted and code capped, `wfctl review authorize rounds 1` (run as the maintainer through the test's prompt stand-in), then `wfctl review start code` starts a round and `wfctl status --json` still reports `auto_approve` true | O19 | no: added rounds already run under auto-approve today, so this guards that the stop leaves the mode on |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C6, C7: the note line is matched in both readers; C15 searches every skill file |
| P2 silence reads as success | C5: an unreadable or missing agent file no longer matters, and C2 checks nothing is written |
| P3 presence stands in for the condition | C5: the agent file's presence no longer covers a commit |
| P4 two components disagree | C6, C7: the guard and `wfctl check reviews` read the same note the same way; C3 and C17 agree on the cap |
| P5 gate trusts an input the agent can change | C5, C7: the state file and the note are agent-reachable, and neither covers a commit |
| P6 fallback inherits another's state | no: the change removes a path and adds no fallback |
| P7 shipped step the agent can't invoke | C16: the live run follows the changed skills to the stop |
| P8 second host behaves like the first | no: the guard's host handling is unchanged, and C19 keeps the auto-mode refusal |
| P9 install leaves state behind | C5: an `agent-sign-off.json` left from an earlier wfctl is ignored |
| P10 hand-edited value crashes | C5: a malformed or unreadable agent file is ignored rather than read |
| P11 skill contradicts the code | C15, C16 |

## Escalations

None.

## Assumptions

- `wfctl status` sets `attention` from a capped review assessment with an approval, as it does attended (design.md level 3 assumed 1, confirmed by research.md R1). C3 tests it.
- The auto-continue Stop hook treats `attention` the same at the cap as elsewhere (design.md level 3 assumed 2, confirmed by research.md R3). C4 tests it.
- Tests in `tests/test_review_agent_sign_off.py` and the agent-sign-off tests in `tests/test_review_notes.py`, `tests/test_evidence.py`, and `tests/test_review_gate.py` test the removed path, so they're deleted or inverted rather than kept.

## Completion criteria

- Every `planned` case passes, and each case marked `yes` was seen failing before its code.
- Every `reused` case passes, unchanged except for the edits C11 and C13 name in their rows.
- The branch commits `changes/1232.change.md` (spec FR-013), which the `release-note` check verifies.
- C16 and C20 are run and their outcomes recorded under `Implementation`.
- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy` pass.

## Assessment

Verdict: adequate

Reviewed: test-plan.md (planned part) eea80ae81e46131515762ca15293d944fe7cee74 on 2026-12-18T15:49Z

## Open clarifications

None.

## Implementation

Coverage: branch, `uv run pytest -q --cov=wfctl --cov-branch --cov-report=term-missing` over the 21 test files the branch changes, read against `git diff -U0 $(git merge-base origin/main HEAD) -- wfctl/` at `44f19d20`. The full suite passes at `ea68837c`

C15 and C18 were written and committed failing at `6304c166`, before the production change at `0e1b3875`, rather than in Phase 7 as `tasks.md` orders them. Removing `agent_signed_off` also removes the check-body finding C18 tests, so a C18 written after it could never be seen failing.

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_review.py::test_the_agents_sign_off_command_is_gone | failed at `71a2e387`: `✓ signed off through … as auto-approve … assert 0 == 2`; passes at `ea68837c` |
| C2 | tests/test_review.py::test_no_command_the_cap_message_names_lets_the_agent_sign_off | failed at `71a2e387`: `assert not True`, since `reviews/agent-sign-off.json` existed; passes at `ea68837c` |
| C3 | tests/test_evidence.py::test_status_at_the_cap_under_auto_approve_asks_the_maintainer | failed at `71a2e387`: `assert None is not None` on `attention`; passes at `ea68837c` |
| C4 | tests/test_hook_auto_continue.py::test_the_cap_under_auto_approve_lets_the_stop_through | failed at `71a2e387`: `{'decision': 'block', 'reason': '… Run /fanning-out-code-review now.'}`; passes at `ea68837c` |
| C5 | tests/test_review_gate.py::test_an_agent_sign_off_file_and_note_get_no_pull_request_opened[valid,malformed,unreadable] | `valid` failed at `e33a3fc9`: `assert 0 == 2`; `malformed` and `unreadable` can't fail before, as the plan says; all three pass at `ea68837c` |
| C6 | tests/test_review_gate.py::test_an_agent_note_alone_gets_no_pull_request_opened | can't fail before: the guard read the note only through the file; passes at `ea68837c` |
| C7 | tests/test_review_cli.py::test_check_reviews_lists_a_commit_only_an_agent_note_covers | failed at `e33a3fc9`: `✓ Every commit … covered by auto-approve's sign-off … assert 0 == 1`; passes at `ea68837c` |
| C8 | tests/test_review_gate.py::test_the_maintainers_sign_off_at_the_cap_opens_the_pull_request_under_auto_approve | can't fail before, as the plan says; passes at `ea68837c` |
| C9 | tests/test_evidence.py::test_status_under_auto_approve_needs_nobody_once_every_group_reviewed_the_head | can't fail before, as the plan says; passes at `ea68837c` |
| C10 | tests/test_arch_agent_accept.py (unchanged) | reused; passes at `ea68837c` |
| C11 | tests/test_evidence.py::test_review_at_the_cap_under_auto_approve_runs_the_groups_with_rounds_left_first | reused, changed for O7: built with `rounds_left_first=True`, and the asserted text no longer names `agent-sign-off`; passes at `ea68837c` |
| C12 | tests/test_review_gate.py::test_a_plain_authorize_reaches_the_prompt_while_auto_approve_is_on | reused; passes at `ea68837c` |
| C13 | tests/test_review_notes_delivery.py::test_an_authorization_marks_no_commit_as_reviewed | reused, changed for O8: helpers imported from `tests/_review_rounds.py`; assertions unchanged; passes at `ea68837c` |
| C14 | tests/test_review_authorize_cli.py::test_added_rounds_run_and_then_the_cap_holds_again | reused; passes at `ea68837c` |
| C15 | tests/test_review_fanout_skill.py::test_no_skill_lets_the_agent_sign_off_at_the_cap | failed at `6304c166`: `assert ['skills/fann...iew/SKILL.md'] == [] … Left contains 3 more items`; passes at `8dc5cbb3` and `ea68837c` |
| C16 | walkthrough: a live unattended run to the cap in a scratch repository | ran on 2026-12-19 at `3fd920e5`: passes. The agent stopped at the cap, asked with the three choices, and ran the added round after the reply. See the note below the table |
| C17 | tests/test_review.py::test_review_start_at_the_cap_under_auto_approve_asks_the_maintainer | failed at `71a2e387`: `assert '  Auto-appro...head 4909910.' == '  Before you...en tell them:'`; passes at `ea68837c` |
| C18 | tests/test_check_body_visibility.py::test_an_old_agent_sign_off_file_asks_nothing_of_the_body | failed at `6304c166`: `⚠ agent sign-off: the body doesn't name auto-approve's sign-off at … assert 'sign-off' not in …`; passes at `ea68837c` |
| C19 | tests/test_review_gate.py::test_the_persons_sign_off_is_still_refused_in_auto_mode | reused, docstring only; passes at `ea68837c` |
| C20 | walkthrough: `uv run wfctl arch context` | ran at `ea68837c`: lists `maintainer-signs-unreviewed-commits` (`status: accepted`) in the in-force set, and leaves out `agent-signs-off-at-round-cap`, whose file reads `status: superseded` |
| C21 | tests/test_measure_reviews.py::test_a_signed_off_run_says_who_signed_off | reused; passes at `ea68837c` |
| C22 | tests/test_review_gate.py::test_an_old_agent_sign_off_file_is_left_alone_and_never_mentioned | can't fail before: no command deleted or named the file; passes at `ea68837c` |
| C23 | tests/test_evidence.py::test_status_under_auto_approve_runs_a_group_with_rounds_left_before_the_cap_stops | can't fail before, as the plan says; passes at `ea68837c` |
| C24 | tests/test_evidence.py::test_status_under_auto_approve_stops_on_a_blocker_once_every_group_is_capped | can't fail before, as the plan says; passes at `ea68837c` |
| C25 | tests/test_evidence.py::test_status_under_auto_approve_stops_on_a_capped_blocker_before_other_rounds | can't fail before, as the plan says; passes at `ea68837c` for status. The planned half where `wfctl review start code` prints the cap message isn't asserted: `review start` starts a round for a group with rounds left, before and after this change. Making it refuse would also block an attended run, which the spec doesn't ask for, so the test asserts the stop through `attention` (FR-004) alone. Decides: maintainer |
| C26 | tests/test_review_authorize_cli.py::test_added_rounds_keep_auto_approve_on_and_the_next_round_starts | can't fail before, as the plan says; passes at `ea68837c` |
| C27 | tests/test_review_cap_facts.py: `test_an_open_finding_survives_later_clean_rounds`, `test_a_settled_finding_is_not_shown_as_open`, `test_a_run_with_no_recorded_decisions_is_named_and_not_read_as_clean`, `test_a_security_finding_with_no_recorded_text_points_at_its_report`, `test_an_unknown_cost_is_said_to_be_unknown`, `test_a_known_cost_comes_from_each_groups_last_measured_round`, `test_the_ask_refusal_keeps_the_rest_for_the_reply`, for O11 | added after C16 found the gap below; failed at `d53a14eb`: `assert 'an unknown code still fails checkout' in '✗ code has used 4 of 4 rounds …'` and `assert 'Cost of another round: unknown.' in …`, before the code at `00523ad0`; passes at `f0a07342` |
| C28 | tests/test_review_cap_facts.py: `test_a_later_decision_on_the_same_finding_replaces_the_earlier_one`, `test_findings_from_before_a_sign_off_are_left_out`, for O11 | added with C27 at `d53a14eb`; can't fail before, since the cap message listed no findings, so nothing could list a replaced or signed-off one; passes at `f0a07342` |
| C29 | tests/test_review_cap_facts.py::test_a_summary_cannot_leave_its_quotes_or_carry_control_codes, for O11 | review fix; failed at `a56f744d`: `assert '"slow\\" · nothing else is open [2K"' in …`, before the code at `b7d14597`; passes at `f0a07342` |
| C30 | tests/test_review_cap_facts.py: `test_a_finding_decided_twice_against_the_original_is_listed_by_its_latest_decision`, `test_a_missing_report_points_at_its_folder`, `test_an_epics_sub_issue_reads_the_cost_measure_wrote_for_it`, for O11 | review fixes; failed at `7e8a9324`: `assert 'Open findings since the last sign-off: none recorded.' in …`, `assert 'in None' not in …`, and `assert 'security: 222 output tokens' in …`, before the code at `5474ccc6`; passes at `f0a07342` |
| C31 | tests/test_review_cap_facts.py::test_contradicting_decisions_in_one_run_leave_the_finding_listed, for O11 | review fix; failed at `42b65762`: `assert 'checkout still slow' in …`, before the code at `390d5f0c`; passes at `f0a07342` |
| C32 | walkthrough: C16 repeated in the same scratch repository after C27's code | ran on 2026-12-20 at `33873315`: passes. See the note below the table |

C16 ran on 2026-12-19 with Sonnet in a scratch repository (`review.rounds` 1, auto-approve on, one unreviewed fix commit), for about $1.10 of the $3.00 the maintainer approved.

1. At the cap, the agent asked through `wfctl ask`, gave the three choices and a recommendation, and authorized nothing. The Stop hook let the run stop.
2. The maintainer added one round. The agent fixed the code, committed it, and ran both groups, which covered the new commit. It didn't push or sign off.

The run found one gap. The agent's message at the cap didn't say what the unreviewed commit changes or that the cost of a round is unknown, and it didn't name the earlier findings that were still unfixed. The `wfctl status` text at the cap asks for the first two but not for the findings. Decides: maintainer.

The maintainer asked for the fix in this PR on 2026-12-19. Now `wfctl review start` and `wfctl status` print the open findings since the last sign-off and the cost of another round themselves, and C27 - C31 test that. C32 repeated the walkthrough on 2026-12-20, and the agent's message named what the unreviewed commit changes, the risk of accepting it, both open findings, and that the cost is unknown. The first attempt at C32 used a fixture that pointed at the old state folder, so it doesn't count. Both attempts together cost about $1.52 of the $3.00 approved for the repeat.

The scratch run couldn't run the fix's tests, since its permission list didn't allow `python3`. That limit came from the walkthrough's setup, and the agent reported it.

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| G1 | `wfctl/_evidence.py:3012`, `_capped_reason`'s shared-folder branch, which the refactor turned from an assignment into a `return` | no test added: `tests/test_shared_state_folder.py` asserts that reason (lines 330 - 424). The coverage run left that file out, since it changed only at `ea68837c`, for the removed `auto_approve` argument |
| G2 | `wfctl/evidence/_findings.py:385`, the call renamed from `stops_sign_off` to `is_blocker_line` | no test added: a rename with no behavior change, exercised by `tests/test_findings.py`, which passed after the rename |
| G3 | `review start` for a group with rounds left while a capped group's last round reports a blocker (C25's second half) | escalated: whether `review start` should refuse a group with rounds left while a capped group's last round reports a blocker, a refusal it has never made and one that would block attended runs too. Decides: maintainer |
