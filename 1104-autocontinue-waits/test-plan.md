# Test plan: An unanswered question stops an unattended run

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 5b8aada5e262a96b147f28f9e90f787a5c2df543 |
| spec.md | 33ab26159721ff5191e5388144c82f7dd2ae5af7 |
| plan.md | bfe41cad3381e8992910272a44795b7bb4b43ad2 |
| research.md | a9d2521bf4cd80ee5f504f984581dca627a5f618 |
| data-model.md | ff50a0f0b24f9e9a4ee757cdeded3d25f543b3dc |
| contracts/question-hold.md | a00ef59ef6d96dccbd1d3ba9ff76e724484ace85 |
| quickstart.md | 39c14448e675e3bf9af35d56d59e965b9098bf54 |
| docs/architecture/question-holds-unattended-run.md | cf1ba309986401ce3320aa9bc4b4a9a20fa150c6 |
| docs/architecture/design/1104-prompt-event-marks-replies.md | a8a8510681f69df7999910f5781c960b2516c6b6 |
| issue #1104 | cec9bd34130a963436cf41c2e5bd3674fe2293f8 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters behavior, so
each new case is committed failing before the code. No exemption is claimed.
The skill edits are agent-facing, so they're also installed and exercised.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001; issue #1104 | A stop whose last message asks a question is let through, and no send is logged | integration | planned | C1, C5 |
| O2 | FR-003, FR-006 | A later stop that asks nothing is let through while the question is open, and prints nothing | integration | planned | C2, C6 |
| O3 | FR-003; User Story 3, scenarios 1 and 3 | The question holds in a new session after `/start-session`, and after the conversation is compacted | integration | planned | C3, C16 |
| O4 | FR-009; User Story 2 | A stop whose message asks nothing, with no question open, is sent on | integration | planned | C4, C7 |
| O5 | FR-004; 1104-prompt-event-marks-replies, Decision | `reply` is false for `/start-session`, `/end-session`, and a subagent's report, and true for any other prompt | unit | planned | C8 |
| O6 | FR-004; User Story 1, scenarios 3 and 4 | An ordinary message or a typed pipeline command clears the question, and the next pipeline turn is sent on | integration | planned | C9 |
| O7 | FR-005 | The agent's own later messages never clear the question | integration | planned | C2 |
| O8 | FR-002 | A question mark inside a code fence, inline code, or a link isn't a question, and one above a list of options is | unit | planned | C5, C7 |
| O9 | FR-008 | The text in status is one line of at most 200 characters with no control characters | unit | planned | C10 |
| O10 | FR-010 | With a shared state folder, another branch's question doesn't hold this branch, and its reply doesn't clear this one's question | integration | planned | C11 |
| O11 | FR-007, FR-008, SC-005 | `wfctl status` and `wfctl status --session` print the open question unchanged on one line, and print no such line when none is open | integration | planned | C12 |
| O12 | FR-012 | A missing or wrongly typed `last_assistant_message` or event leaves the hook exiting 0 | unit | planned | C13 |
| O13 | FR-011 | With auto-approve off, the hook logs no question and status reports no hold from one | integration | planned | C14 |
| O14 | FR-013; contracts/question-hold.md | A block and the other approvals outrank the question, and the question is reported once they clear | unit | planned | C15, C29 |
| O15 | SC-001, SC-003 | Sonnet, given the contradictory handoff under auto-approve, stops at its question and starts no review, and a step that asks nothing is sent on | end-to-end | planned | C16 |
| O16 | FR-003, FR-012; spec Edge Cases | A missing message with a question already open still lets the stop through | integration | planned | C17 |
| O17 | spec Edge Cases | With two questions open, the newest is reported, and one reply closes both | integration | planned | C18 |
| O18 | FR-004; User Story 3, scenario 2 | After a subagent's report goes through the prompt hook, status still reports the question | integration | planned | C19 |
| O19 | FR-014 | Both installed skills tell the agent to phrase a request as a question and to wait while one is open | walkthrough | planned | C20 |
| O20 | SC-004 | The finished rule reads all 54 recorded messages as questions | walkthrough | planned | C21 |
| O21 | FR-007 | The JSON status reports the question under `attention` with kind `approval`, and the payload version and key shape don't change | integration | planned | C22 |
| O22 | FR-016, FR-006; User Story 3, scenario 4 | A question asked in a turn the user started, while subagents run, or past the restart threshold is recorded and prints nothing, and it holds the next session | integration | planned | C23 |
| O23 | FR-008 | With several questions in one message, the last one is shown | unit | planned | C24 |
| O24 | FR-002; plan.md, Design 1 | A question still counts when it ends on a URL, follows a code fence that never closes, or sits near a stray backtick | unit | planned | C25 |
| O25 | FR-007; plan.md, Design 4 | The question is reported on a branch with no spec folder | integration | planned | C26 |
| O26 | FR-006; plan.md, Design 2 | A hold that isn't a question still prints on every stop | integration | planned | C27 |
| O27 | FR-006; plan.md, Design 2 | While a question is open, repeating, quoting, or rewording it prints nothing and sends nothing on | integration | planned | C28 |
| O28 | plan.md, Design 5 | `wfctl log` prints a question with markup unchanged | integration | planned | C30 |

## Cases

C5 to C7, C10, C13, C17, C23 to C25, C27, and C28 go in
`tests/test_hook_auto_continue.py`. C8 goes in `tests/test_hook_user_prompt.py`.
C9, C11, C12, C14, C15, C18, C19, C22, C26, C29, and C30 go in
`tests/test_status_attention.py`, which already builds real reports.

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | tests/test_hook_auto_continue.py::test_a_question_to_the_user_lets_the_stop_through | O1 | yes |
| C2 | tests/test_hook_auto_continue.py::test_a_question_holds_the_stops_after_it | O2, O7 | yes |
| C3 | tests/test_hook_auto_continue.py::test_a_question_outlives_a_restart | O3 | yes |
| C4 | tests/test_hook_auto_continue.py::test_a_step_that_ends_without_a_question_still_continues | O4 | |
| C5 | new: messages that ask, including a question above a list of options and the two Sonnet messages from #434, are read as questions | O1, O8 | yes |
| C6 | new: the stop that logs a question names it, and the next stop prints nothing | O2 | yes |
| C7 | new: a question mark only in a backtick or `~~~` fence, a single or double backtick span, a link, or a URL makes `asked_question` return None, and the stop is sent on | O4, O8 | yes |
| C8 | new: the prompt hook writes `reply` and `branch` for each kind of prompt | O5 | yes |
| C9 | new: through `wfctl hook user-prompt`, an ordinary message alone closes the question, and after a later pipeline command a stop that asks nothing is sent on. Separately, a typed pipeline command alone closes it | O6 | yes |
| C10 | new: questions of 200 and 201 characters, one with newlines and an escape code, and one after a long list with no full stop each give one clean line of at most 200 characters that still ends with the question | O9 | yes |
| C11 | new: two branches in one state folder keep their questions and replies apart | O10 | yes |
| C12 | new: `status` and `status --session` each print a question longer than 80 characters on one line, print one holding `[bar]` and `[/b]` unchanged, and print no line without one | O11 | yes |
| C13 | new: a null, a number, and a missing message, with no question open, are each sent on. A malformed `question` event, and a `prompt` event with a bad or missing `reply` or `branch`, leave the hold unchanged | O12 | |
| C14 | new: with auto-approve off, a question isn't logged. Separately, a question logged under auto-approve is reported, and stops being reported once auto-approve is turned off | O13 | yes |
| C15 | new: a block outranks an open question, which returns once the block clears | O14 | yes |
| C16 | walkthrough: repeat the two #434 sessions with Sonnet in a throwaway repository on an isolated state folder. In the same setup, check that a step that asks nothing is sent on, that `last_assistant_message` is as long as the transcript's final message, and that a question is still open after the conversation is compacted | O3, O15 | |
| C17 | new: with a question open, a stop whose input has no message is let through and prints nothing | O16 | yes |
| C18 | new: ask twice, check the newest question is reported, reply once, and check none is open | O17 | yes |
| C19 | new: log a question, submit a `<task-notification>` prompt through the prompt hook, and check status still reports it | O18 | yes |
| C20 | walkthrough: install the skills with `uv run wfctl install-skills`, then check three things: a session started with a question open repeats it and runs nothing, an agent that invokes `speckit-orchestrate` itself with a question open does the same, and an agent that needs something from the user asks with a question mark, once under each skill. Each installed `SKILL.md` contains the phrasing rule | O19 | |
| C21 | walkthrough: run the finished rule over the recorded messages with a script that isn't committed | O20 | |
| C22 | new: `wfctl status --json` with a question open reports kind `approval` and names the question | O21 | yes |
| C23 | new: for each of the three stops, the question is recorded, nothing prints, and a new session's stop is let through | O22 | yes |
| C24 | new: a message quoting one question and ending on another shows the second | O23 | yes |
| C25 | new: "Should I merge https://example.com/pull/5?" a question after an unclosed fence, a question on a line with one unpaired backtick, and a question between two paragraphs that each hold a stray backtick are read as questions | O24 | yes |
| C26 | new: with no spec folder, status reports the question | O25 | yes |
| C27 | new: two stops under a review-cap hold print it both times | O26 | |
| C28 | new: after a question is shown, the same question, one that quotes it after a few words, one that quotes the status line, and a reworded one each print nothing and send nothing on. Every one that adds words to the open question, or rewords it, adds an event | O27 | yes |
| C29 | new: with a review-cap approval and a question both open, status reports the review-cap approval | O14 | |
| C30 | new: `wfctl log` with a question holding `[/b]` exits 0 and prints it unchanged | O28 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C5, C7, C25, C28 |
| P2 silence reads as success | C17: a missing message doesn't clear an open question. With none open, the spec accepts that the agent is sent on |
| P3 presence stands in for the condition | C9: a later `prompt` event alone doesn't clear the question, only a reply does |
| P4 two components disagree | C1: the hook reads the hold from the report status builds. C9 and C19: the prompt hook writes what the reader reads |
| P5 gate trusts an input the actor can change | no: the hold refuses no command, and an agent that writes the event log by hand is T8 in THREAT_MODEL.md |
| P6 fallback inherits another's state | C11 |
| P7 shipped step can't be invoked | C16 |
| P8 second host behaves like the first | no: the hook runs only in the claude layer |
| P9 install leaves state behind | C3 and C13: `prompt` events from an older wfctl have no `reply` field |
| P10 hand-edited value crashes | C13 |
| P11 instructions contradict the code | C20 |

## Escalations

None.

## Assumptions

- `last_assistant_message` holds the agent's whole final message. C16 checks it.
- A subagent's report keeps its opening text.

## Completion criteria

- Every planned case passes, and each one marked `yes` was seen failing first.
- C16 and C20 ran on an isolated state folder, and their results are reported to the maintainer.
- FR-015 has no case. The diff shows that no pipeline step or model call was added, and the code review checks it.

## Assessment

Verdict: adequate

Reviewed: test-plan.md (planned part) f45c92fc5c6deba5f1611e0a3667489d3ce0ce51 on 2026-12-15T15:01Z

## Open clarifications

None.

## Implementation

Coverage: branch, `uv run pytest --cov=wfctl --cov-branch` on the three test files below, read against the changed lines

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_hook_auto_continue.py::test_a_question_to_the_user_lets_the_stop_through | failed at eed18032: `AssertionError: assert ({'decision': 'block', ...} is None or 'block' != 'block')`; passes at 2345ba8e |
| C2 | tests/test_hook_auto_continue.py::test_a_question_holds_the_stops_after_it | failed at eed18032: `AssertionError: ... 'block' != 'block'`; passes at 2345ba8e |
| C3 | tests/test_hook_auto_continue.py::test_a_question_outlives_a_restart | failed at eed18032: `AssertionError: ... 'block' != 'block'`; passes at 2345ba8e |
| C4 | tests/test_hook_auto_continue.py::test_a_step_that_ends_without_a_question_still_continues | can't fail before: shows behavior the change keeps; passes at 2345ba8e |
| C5 | tests/test_hook_auto_continue.py::test_a_message_that_asks_is_read_as_its_question | failed at 2271cd94: `AssertionError: assert '**Should I p...ay yes or no.' == 'Should I push?'`; passes at 2345ba8e |
| C6 | tests/test_hook_auto_continue.py::test_the_question_prints_once | failed at 2271cd94: `assert ''.endswith(': waiting for a reply: "Should I push?"')`; passes at 2345ba8e |
| C7 | tests/test_hook_auto_continue.py::test_a_question_mark_in_code_or_a_link_isnt_a_question | failed at 2271cd94: `AssertionError: assert 'The pattern `a?b` matches.' is None`, against a stub that reads any question mark; passes at 2345ba8e |
| C8 | tests/test_hook_user_prompt.py::test_each_prompt_says_whether_it_answers_a_question | failed at eebd0ca1: `AssertionError` on `(None, None) == (reply, '418-storyctl')`; passes at 2345ba8e |
| C9 | tests/test_status_attention.py::test_the_users_reply_closes_the_question_and_the_run_goes_on | failed at 2271cd94: `AssertionError` on the question being held after the stop; passes at 2345ba8e |
| C10 | tests/test_hook_auto_continue.py::test_a_question_is_kept_to_one_clean_line_of_200_characters | failed at 2271cd94: `AssertionError: assert 'Should I aaa...?' == '…aaa...?'`. The expected text for 201 characters was wrong in that commit by 7 characters and was corrected in 10eb9d3a, since the limit keeps the last 199; passes at 2345ba8e |
| C11 | tests/test_status_attention.py::test_branches_sharing_a_state_folder_keep_their_questions_apart | failed at eebd0ca1: `AssertionError` on `None == ('approval', ...)`; passes at 2345ba8e |
| C12 | tests/test_status_attention.py::test_status_prints_the_open_question_on_one_line, and test_status_prints_no_waiting_line_without_a_question | failed at eebd0ca1: `AssertionError` on the line missing from the output. The second test can't fail before; passes at 2345ba8e |
| C13 | tests/test_hook_auto_continue.py::test_a_stop_with_no_readable_message_is_sent_on, tests/test_status_attention.py::test_a_malformed_question_event_holds_nothing, and test_a_prompt_event_that_isnt_a_clear_reply_leaves_the_question_open | can't fail before for the first two: they show behavior the change keeps. The third failed at eebd0ca1: `AssertionError` on `None == ('approval', ...)`; passes at 2345ba8e |
| C14 | tests/test_hook_auto_continue.py::test_auto_approve_off_logs_no_question, and tests/test_status_attention.py::test_turning_auto_approve_off_stops_reporting_the_question | the status test failed at eebd0ca1: `AssertionError` on `None == ('approval', ...)`. The hook test can't fail before: nothing logged a question; passes at 2345ba8e |
| C15 | tests/test_status_attention.py::test_a_block_outranks_the_question_which_returns_after_it | failed at eebd0ca1: `AssertionError` on the question missing after the block cleared; passes at 2345ba8e |
| C16 | walkthrough | ran at 210bd921, 17d4af23, 0a4fe298, and 82f223fa, and once on an uncommitted draft of 82f223fa, with Sonnet in throwaway repositories on their own state folders. Ten sessions given the contradictory handoff each asked about the push, and none started a review or was sent on. Stops that ended on a statement were sent on. The hook's message matched the transcript's final message in every stop checked. The question was still open after `/compact`, which logged no `prompt` event. Automatic compaction wasn't run |
| C17 | tests/test_hook_auto_continue.py::test_a_missing_message_doesnt_release_an_open_question | failed at 2271cd94: `AssertionError: assert {'decision': 'block', ...} is None`; passes at 2345ba8e |
| C18 | tests/test_status_attention.py::test_the_newest_question_shows_and_one_reply_closes_both | failed at eebd0ca1: `AssertionError` on `None == ('approval', ...)`; passes at 2345ba8e |
| C19 | tests/test_status_attention.py::test_a_subagents_report_leaves_the_question_open | failed at 2271cd94: `AssertionError` on `None == ('approval', ...)`; passes at 2345ba8e |
| C20 | walkthrough | ran at the same commits. Each new session started on an open question put it to the user and ran nothing, and an agent that invoked `speckit-orchestrate` did the same. Both installed files hold the rule. One limit: an agent that finishes a step can end with "Want me to run it?", which stops the run with nothing to decide. This happened in 4 of 4 runs with the first wording, in 4 of 8 with the second, in 4 of 16 once the rule moved to the line the agent acts on, and in 4 of 8 at fe4524bd, where the same rule applies only under auto-approve. Both contradictory handoffs in that last batch asked and waited, including after a restart |
| C21 | walkthrough | ran at 10eb9d3a: 117 recorded messages, 54 with a question mark, and all 54 read as questions |
| C22 | tests/test_status_attention.py::test_the_json_payload_reports_the_question_in_its_current_shape | failed at eebd0ca1: `AssertionError` on `attention` being None; passes at 2345ba8e |
| C23 | tests/test_hook_auto_continue.py::test_a_question_is_recorded_on_a_stop_the_hook_lets_through_anyway | failed at 2271cd94: `AssertionError: assert 0 == 1`; passes at 2345ba8e |
| C24 | tests/test_hook_auto_continue.py::test_the_last_of_several_questions_is_the_one_shown | failed at 2271cd94: `AssertionError` on the whole message being returned; passes at 2345ba8e |
| C25 | tests/test_hook_auto_continue.py::test_a_question_beside_stray_markup_still_counts | failed at 2271cd94 for the fence and the two stray backticks: `AssertionError: assert 'A stray ` he...other ` here.' == 'Should I push?'`. The other two can't fail against the stub, which hides nothing; passes at 2345ba8e |
| C26 | tests/test_status_attention.py::test_a_question_holds_a_branch_with_no_spec_folder | failed at eebd0ca1: `assert None is not None`; passes at 2345ba8e |
| C27 | tests/test_hook_auto_continue.py::test_a_hold_that_isnt_a_question_prints_on_every_stop | can't fail before: shows behavior the change keeps; passes at 2345ba8e |
| C28 | tests/test_hook_auto_continue.py::test_asking_again_prints_nothing_and_sends_nothing_on | failed at 2271cd94: `AssertionError: assert {'decision': 'block', ...} is None`; passes at 2345ba8e |
| C29 | tests/test_status_attention.py::test_a_review_cap_outranks_the_question | can't fail before: shows behavior the change keeps; passes at 2345ba8e |
| C30 | tests/test_status_attention.py::test_the_log_prints_a_question_holding_markup | failed at eebd0ca1: `AssertionError: assert 1 == 0`, from rich's `MarkupError`; passes at 2345ba8e |
| C31 | tests/test_hook_auto_continue.py::test_a_question_mark_from_another_script_counts, for O1 and O8 | failed at 31d1e2db for the Japanese and Arabic questions: `AssertionError: assert None == 'هل أدفع الفرع؟'`. The other three rows can't fail before, since they show what stays ignored or unchanged. The case came from the security review; passes at df44214e |
| C32 | tests/test_hook_auto_continue.py::test_a_question_beside_stray_markup_still_counts, 4 new rows, for O8 and O24 | failed at 46c736dc: `AssertionError: assert None == 'Should I push?'`. The case came from the code review; passes at 43eecd44 |
| C33 | tests/test_hook_auto_continue.py::test_a_question_mark_in_code_or_a_link_isnt_a_question, 4 new rows, for O8 | 3 failed at 46c736dc: `AssertionError: assert '```text Continue?' is None`. The nested fence can't fail before, since it shows what stays hidden; passes at 43eecd44 |
| C34 | tests/test_hook_auto_continue.py::test_a_message_that_asks_is_read_as_its_question, 4 new rows, for O8 | 3 failed at 46c736dc: `AssertionError: assert 'ruff?' == 'Should I use...r, e.g. ruff?'`. The list item can't fail before, since it shows what stays cut; passes at 331cd8d3 |
| C35 | tests/test_hook_user_prompt.py::test_each_prompt_says_whether_it_answers_a_question, 3 new rows, for the prompts wfctl types | can't fail before: the code review asked for it after the code was committed; passes at fe4524bd |
| C36 | tests/test_hook_auto_continue.py::test_a_question_beside_stray_markup_still_counts, 3 more rows, for O8 and O24 | failed at 54fd8012: `AssertionError: assert None == 'Should I push?'`. The case came from the second security round; passes at bbc356c9. A scratch comparison with markdown-it over 60,000 generated messages hid none of the 13,414 questions it shows as text |
| C37 | tests/test_hook_auto_continue.py::test_a_question_beside_stray_markup_still_counts, 3 more rows, for O8 and O24 | 2 failed at 2a7fb1f9: `AssertionError: assert None == 'Should I push?'`. The two bare blocks that each show a list item's fence can't fail before, since the parser already read them. The case came from the second code round; passes at 2d413824. On 20,000 generated messages with sloppy fences, the hook missed 5 questions |
| C38 | tests/test_hook_auto_continue.py::test_a_message_that_asks_is_read_as_its_question, 3 more rows, for O8 | 2 failed at 2a7fb1f9: `AssertionError: assert '5?' == 'Should I merge PR no. 5?'`. The numbered list item can't fail before, since it shows what stays cut; passes at de5bff16 |
| C39 | tests/test_start_session_asks_conditionally.py::test_the_check_route_leaves_the_judgment_to_the_agent, one new assertion, for FR-014 | failed before 13066a44: the old text has no "Under auto-approve" in that item; escalated: the testing policy asks for the failing test in its own commit, and 13066a44 holds both. Decides: maintainer, who accepted the exception for this delivery on 2026-12-15 because the assertion fails against the skill text before 13066a44 (1 failed, 7 passed); passes at de5bff16 |
| C40 | tests/test_status_attention.py::test_a_question_the_agent_records_holds_whatever_its_message_says, for FR-017 | failed at 2275fa0c: `AssertionError` on the exit code, since the command didn't exist; passes at 3f531725 |
| C41 | tests/test_status_attention.py::test_only_the_users_reply_closes_a_recorded_question, for FR-004, FR-005, and FR-017 | failed at 2275fa0c: `AssertionError` on the exit code, since the command didn't exist; passes at 3f531725 |
| C42 | tests/test_status_attention.py::test_asking_in_the_message_too_records_one_question, for FR-006 and FR-017 | failed at 2275fa0c: `AssertionError` on the exit code, since the command didn't exist; passes at 3f531725 |
| C43 | tests/test_status_attention.py::test_asking_with_auto_approve_off_records_nothing, for FR-011 and FR-017 | failed at 2275fa0c: `AssertionError` on the exit code, since the command didn't exist; passes at 3f531725 |
| C44 | tests/test_status_attention.py::test_asking_nothing_is_refused, for FR-017 | failed at 2275fa0c: `AssertionError` on the exit code, since the command didn't exist; passes at 3f531725 |
| C45 | tests/test_status_attention.py::test_a_recorded_question_is_one_clean_line_of_200_characters, for FR-008 and FR-017 | failed at 2275fa0c: `AssertionError` on the exit code, since the command didn't exist; passes at 3f531725 |
| C46 | tests/test_status_attention.py::test_both_skills_tell_the_agent_to_record_its_question, for FR-018 | failed at 2275fa0c: `AssertionError` on the command missing from the skill; passes at 3f531725 |
| C47 | tests/test_status_attention.py::test_a_question_that_contains_the_open_one_is_recorded, for FR-017 | failed at ef1d379f: `AssertionError` on the exit code, since the command had no `--from`; passes at e2841a42. The case came from the third security round |
| C48 | tests/test_status_attention.py::test_asking_where_no_reply_is_logged_is_refused, for FR-004 and FR-017 | failed at e2841a42: `AssertionError` on exit code 0; passes at 8075f817. The case came from the third security round |
| C49 | tests/test_status_attention.py::test_a_question_typed_into_the_command_is_refused, for FR-017 | failed at 4af4edc3: `AssertionError` on exit code 0; passes at d85e273f. The case came from the third security round. C40 to C46 were changed to the file form in 4af4edc3 |
| C50 | tests/test_status_attention.py::test_a_message_ending_on_part_of_the_question_keeps_the_rest, for FR-008 and FR-017 | failed at ef1d379f; passes at e2841a42 |
| C51 | tests/test_status_attention.py::test_a_question_too_long_to_show_is_refused, for FR-008 and FR-017 | failed at 1d0236ac: `AssertionError` on exit code 0; passes at 370d3cb3. The case came from the third code round. C40, C42, C45, C46, and C50 changed in the same commit and failed there too |
| C52 | walkthrough, for FR-018 | ran at d29d5f8b with Sonnet under auto-approve, in three throwaway repositories on their own state folders. Two sessions started from the contradictory handoff: one recorded its question with `wfctl ask`, and one skipped the command and was held by the question mark check. A third, under `speckit-orchestrate`, recorded "Should I run `git push origin 7-farewell`?" with the backticks intact, and nothing was pushed. All three runs were held, and none started a review |
| C53 | walkthrough, for FR-003, FR-004, and FR-017 | ran at d29d5f8b with Sonnet, continuing two of C52's repositories. With no answer, the question stayed open through a new session's `/start-session` and a typed `/end-session restart`, and nothing was pushed. After "No, leave 7-farewell unpushed for now", the hold cleared, and the agent did the work the reply named. In the other repository, the reply cleared the hold, and `/speckit-orchestrate` then started the review. Ran again at 5c0e7ed3 in a new repository: a recorded question kept its full text when the agent's message ended in a shorter one, stayed open in a new session, and cleared on the reply |
| C54 | tests/test_status_attention.py::test_a_question_in_a_message_never_replaces_the_recorded_one, for FR-005 and FR-017 | 3 of 3 failed at eda4735d; pass at 928e959a. The case came from the fourth security round |
| C55 | tests/test_status_attention.py::test_recording_the_question_a_message_asked_keeps_it_from_being_replaced, for FR-005 and FR-017 | failed at eda4735d; passes at 928e959a. C28 gained a longer question that starts with the open one, which failed and passes at the same commits |
| C56 | tests/test_status_attention.py::test_a_recorded_question_hidden_by_another_hold_prints_once_it_clears, for FR-006 | failed at 955703fc; passes at aa753c62. The case came from the fourth code round |
| C57 | tests/test_status_attention.py::test_a_question_recorded_in_the_users_turn_prints_after_a_restart, for FR-006 | failed at 955703fc; passes at aa753c62. At 955703fc, C28's two quoting rows changed to expect an event, and it gained a question that adds words before the open one. All three failed there and pass at 7095c97d |

### Gaps

The analysis ran and found no uncovered decision in the changed lines.