# Test plan: The next session says when the handoff wasn't refreshed

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | c64689af2450e2b174764e6e62ff114d33e9fc6a |
| spec.md | 015df6c3cf1dfa07411f12d650fbde953b5dfdfe |
| plan.md | e704ffd359882c9d9b1084dae3f2512e308ec686 |
| research.md | d669df811f3387242c736cef799337d87886d67a |
| data-model.md | 4428eea3273f9531bd5d8f7b11d48ed5558b4fd3 |
| quickstart.md | f5438f2b0c03736bfe5e1b8a59517a2b22c3f98f |
| contracts/cli.md | bbcb2513a244b2f5f64ed6c5ff9307592216a9a5 |
| docs/architecture/design/354-end-records-the-handoff-hash.md | 809beb017d12a17df6f83ca33075d45d93b53a0b |
| issue #354 | 258af5ee25e74704aa24212018bbfdb6e82fb1e9 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. This change alters behavior, so
every case marked `yes` under `Fails before` is committed failing before the
code that makes it pass. A case with that cell blank shows a quiet state, or
behavior the change keeps, so it passes on the code before the change and
can't fail first. C22 calls `stale_handoff_since`, which doesn't exist before
the change, so its failure there would be a missing name rather than evidence
about the behavior, and its cell is blank for that reason. C29 and C31 are
blank because they show behavior the review fixes keep: C29 calls
`handoff_digest`, which the change adds, and C31 passes on the code before the
fix and fails on a digest that cuts at the first heading whenever the file
ends in a note. The change passes the five `wfctl verify` commands and the
six checks `main` requires. No exemption is claimed.

Unless a case says otherwise, each integration case builds its log through
the CLI in a temporary state folder: `wfctl start`, then the handoff written
or left as the case says, then `wfctl end`, then `wfctl start` again. So the
log holds a `start` event, the `end` event under test, and a second `start`.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-003, FR-004; US1 scenario 1; issue #354 | After `end` keeps an existing handoff and nothing changes it, `wfctl start` prints the stale line naming the stop's timestamp | integration | planned | C1, C9 |
| O2 | FR-003; US1 scenario 2 | After `end` keeps a handoff and the file is edited, `wfctl start` prints no stale line | integration | planned | C2, C9 |
| O3 | FR-002; US1 scenario 3 | After `end` keeps a handoff and the restart's amend appends its section, `wfctl start` still prints the stale line | integration | planned | C3, C17 |
| O4 | FR-005; US2 scenario 2 | After `end` writes the scaffold and nobody fills it, `wfctl start` prints no stale line, and the In Flight warning still prints | integration | planned | C4 |
| O5 | FR-005; US2 scenario 1 | With no `end` event on the branch, `wfctl start` prints no stale line over an existing handoff | integration | planned | C5, C22 |
| O6 | FR-005; US2 scenario 3 | An `end` event whose `summary_sha256` is missing or not a string, or whose `summary_written` is missing or not a bool, produces no stale line and no crash | unit | planned | C6, C20 |
| O7 | FR-005; US2 scenario 4 | A missing or unreadable handoff produces no stale line, and `start` exits 0 | integration | planned | C7, C23 |
| O8 | FR-006; US1 scenario 4 | A second `wfctl start` over the same stale handoff prints the line again | integration | planned | C8 |
| O9 | FR-001 | The `end` event carries `summary_sha256` and `summary_written`, and `summary_written` is true only when `end` created the file | unit | planned | C10 |
| O10 | FR-007; US3 scenario 1 | `end` over an unreadable handoff still records the stop and exits 0, with no hash on the event | integration | planned | C11 |
| O11 | FR-009 | Only the branch's last `end` event is compared: a later stop on this branch replaces an earlier one, and a stop on another branch is skipped | unit | planned | C12, C16, C19 |
| O12 | issue handoff, Done; spec Validation Strategy | `wfctl end` run for real, once with the handoff refreshed afterward and once without, gives the matching `wfctl start` output, and `/start-session` reports the stale line | walkthrough | planned | C13 |
| O13 | FR-008; US3 scenario 2 | `wfctl end`'s printed output is unchanged, including the `⚠ kept` line | integration | planned | C14, C21 |
| O14 | spec.md § Clarifications, Session 2026-12-13 | `wfctl status --session` over a stale handoff prints no stale-handoff warning | integration | planned | C15 |
| O15 | FR-004; contracts/cli.md | The stale line reads exactly as `contracts/cli.md` gives it, names no author, and prints after the In Flight line when both print | integration | planned | C18 |
| O16 | FR-008 | The restart's amend still appends its section as before | integration | reused | C24 |
| O17 | FR-005; US2 scenario 5 | A kept handoff that's empty or only whitespace produces no stale line | integration | planned | C25 |
| O18 | FR-005; US2 scenario 6 | A second `end` over a scaffold whose `Next Session TODO` is still the placeholder produces no stale line, and the In Flight warning still prints | integration | planned | C26 |
| O19 | design record, Decision (amended 2026-12-13) | Only the restart notes at the end of the handoff leave the hash: a refresh appended below a note an earlier session left prints no stale line, and several notes appended in a row still count as no change, including a new note appended below an old note and a refresh | integration | planned | C28, C29, C31 |
| O20 | FR-004; contracts/cli.md | A stop timestamp edited by hand to hold markup or a newline prints on the one stale line, with markup as literal text, and `start` exits 0 | integration | planned | C27, C30 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: `end` over an existing filled handoff, then `start`, prints the stale line with the stop's timestamp | O1 | yes |
| C2 | new: `end` over an existing handoff, edit the file, then `start`, prints no stale line | O2 | |
| C3 | new: `end` over an existing handoff, append a `notify-action` event to the log after the `end` line, run `amend_summary_for_late_events`, check the file now carries the restart's section, then `start` prints the stale line | O3 | yes |
| C4 | new: `end` with no handoff, then `start`, prints the In Flight warning and no stale line | O4 | |
| C5 | new: a handoff and a `start` event but no `end` event, then `start`, prints no stale line | O5 | |
| C6 | new: an `end` line written by hand with no `summary_sha256` reads as unknown, and `start` prints no stale line | O6 | |
| C7 | new: `start` with the handoff deleted after `end` exits 0 and prints no stale line | O7 | |
| C8 | new: two `start` runs over a stale handoff both print the line | O8 | yes |
| C9 | new: `handoff_digest` gives equal digests for equal text, different digests for changed text, and the same digest after the restart's section is appended | O1, O2 | yes |
| C10 | new: `end` records `summary_written` true with no file and false over an existing one, and `summary_sha256` equals `handoff_digest` of the file | O9 | yes |
| C11 | new: `end` over a handoff with invalid UTF-8 exits 0, appends the `end` event, and leaves `summary_sha256` off | O10 | yes |
| C12 | new: a later `end` line for another branch in the same log doesn't replace this branch's last stop | O11 | yes |
| C13 | walkthrough: on this branch, `wfctl end --continued`, leave the handoff, `/start-session` reports the stale line; then `wfctl end --continued`, refresh the handoff as step 4 does, `wfctl start` prints no stale line | O12 | |
| C14 | tests/test_session_stopped_not_finished.py::test_a_handoff_already_on_disk_is_kept_under_either_kind and ::test_the_two_closing_lines_agree_on_everything_after_the_dash | O13 | |
| C15 | new: `wfctl status --session` over a stale handoff doesn't print the stale-handoff line | O14 | |
| C16 | new: `last_stop` and `last_stop_event` pick the same line from one log holding a torn last line, another branch's stop, and a stop with no `branch` key | O11 | yes |
| C17 | new: the restart's amend and `handoff_digest` use one heading constant, and a near-miss heading (`## Recorded after this summary`) counts as a change | O3 | yes |
| C18 | new: a kept handoff with a filled `Next Session TODO` and an unfilled In Flight section, then `start`, prints the In Flight line and then the stale line exactly as in `contracts/cli.md`, with no "wrote" or "written by" in it | O15 | yes |
| C19 | new: stop with the handoff kept, refresh it, stop again, `start` prints no stale line; then stop a third time without a change, and `start` prints the line with the third stop's timestamp | O11 | yes |
| C20 | new: `end` lines written by hand with `summary_sha256` as a number, and with `summary_written` missing and as the string `"false"`, produce no stale line and no crash | O6 | |
| C21 | new: the full output of `end` over a kept handoff is the closing line, the `Summary:` line, and the `⚠ kept` line, with nothing else | O13 | |
| C22 | new: a handoff with no `events.jsonl` at all: `stale_handoff_since` returns `None` | O5 | |
| C23 | new: `start` over a kept handoff rewritten with invalid UTF-8 after `end` exits 0 and prints no stale line | O7 | |
| C24 | tests/test_restart_hook_cli.py::test_a_push_recorded_after_the_handoff_is_folded_in_before_the_clear | O16 | |
| C25 | new: `end` over an empty handoff, and over one holding only newlines, then `start`, prints no stale line | O17 | |
| C26 | new: `end` writes the scaffold, a second `end` keeps it unfilled, then `start` prints the In Flight line and no stale line | O18 | |
| C27 | new: an `end` line written by hand with `ts` holding `[/bold]`, then `start`, exits 0 and prints the timestamp as written | O20 | yes |
| C28 | new: `end` over a handoff ending in a restart note, `start` prints the stale line; append a `## Session 2` section below the note, then `start` prints no stale line | O19 | yes |
| C29 | new: `handoff_digest` gives the same digest for the handoff alone, with one restart note, and with two notes in a row | O19 | |
| C30 | new: an `end` line written by hand with `ts` holding a newline, then `start`, prints the whole timestamp on the one stale line | O20 | yes |
| C31 | new: `end` over a handoff holding an old restart note with a refresh below it, then the restart's amend appends a new note, then `start` prints the stale line | O19 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C3, C9, C17: the restart's heading has to be stripped exactly, the amend's trailing-newline rewrite gives the same digest, and a near-miss heading still counts as a change; C28, C29, C31: only the notes at the end are stripped, however many there are |
| P2 silence reads as success | C1, C18 show the warning fires; C6, C7, C20, C22, C23 show a missing or malformed input stays quiet rather than reading as fresh-and-fine through a crash |
| P3 presence stands in for the condition | C1, C2: the check compares content, not that a file exists |
| P4 two components compute the same fact and disagree | C9, C10, C16: `end` and `start` hash through one helper, and `last_stop` and the new reader pick the same stop |
| P5 gate trusts an input the actor can change | no: the warning isn't a gate, and the agent writing the handoff can always change the file |
| P6 fallback inherits state that belongs to something else | C12: an `end` from another branch in the same log isn't used |
| P7 shipped step can't be invoked | C13: start-session reaches the line through `wfctl start`, run the way the skill runs it |
| P8 second host behaves like the first | no: the check reads files and the event log, with nothing host-specific |
| P9 install leaves state behind | C6: an `end` event from an older wfctl has no hash and is read as unknown |
| P10 hand-edited value crashes code | C20, C23: a hash or flag of the wrong type, and a handoff with invalid UTF-8, don't crash `start`; C11 does the same for `end`; C27, C30: a timestamp with markup or a newline in it prints on the one stale line, with markup as literal text |
| P11 skill instructions contradict the code | C13: no skill changes, and the walkthrough runs `/start-session` and checks its step 7 reports the new `⚠` line |

## Escalations

None.

## Assumptions

- Start-session's step 7 reports every `⚠` line `wfctl start` prints, as it
  does for the In Flight warning. C13 checks this.
- The restart's amend is the only writer that appends after `end`, which
  `plan.md` § Assumptions checked records.

## Completion criteria

Every `planned` case passes, each case marked `yes` was seen failing before its
code, C13 ran on this branch, and `wfctl verify` passes.

## Assessment

Verdict: adequate

Reviewed: test-plan.md (planned part) 83e1e9771e8ccd209cc8a5fd6ea16f3f86517f22 on 2026-12-13T21:05Z

## Open clarifications

None.

## Implementation

Coverage: branch, `uv run pytest -q --cov=wfctl --cov-branch --cov-report=term-missing tests/test_stale_handoff.py tests/test_session_stopped_not_finished.py tests/test_restart_hook_cli.py`, read against `git diff -U0 $(git merge-base origin/main HEAD) -- wfctl/`

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_stale_handoff.py::test_start_warns_when_the_kept_handoff_was_not_touched | failed at e9e7156: `assert "⚠ the handoff hasn't changed since the last stop at …" in 'ℹ Already initialized …'`; passes at 079e68e |
| C2 | tests/test_stale_handoff.py::test_start_says_nothing_once_the_handoff_was_rewritten | can't fail before: a quiet state, no line printed before the change; passes at 079e68e |
| C3 | tests/test_stale_handoff.py::test_the_restarts_note_is_not_a_refresh | no failure about the behavior at e9e7156: `AttributeError: module 'wfctl.session._session' has no attribute 'RESTART_NOTE_HEADING'`, since the test reads the new constant; escalated: the failing commit shows a missing name, not the warning's absence. Decides: maintainer; passes at 079e68e |
| C4 | tests/test_stale_handoff.py::test_a_scaffold_nobody_filled_is_left_to_the_in_flight_line | can't fail before: a quiet state; passes at 079e68e |
| C5 | tests/test_stale_handoff.py::test_no_stop_on_the_branch_means_no_warning | can't fail before: a quiet state; passes at 079e68e |
| C6 | tests/test_stale_handoff.py::test_a_stop_from_an_older_wfctl_reads_as_unknown | can't fail before: a quiet state; passes at 079e68e |
| C7 | tests/test_stale_handoff.py::test_a_deleted_handoff_means_no_warning | can't fail before: a quiet state; passes at 079e68e |
| C8 | tests/test_stale_handoff.py::test_the_warning_repeats_on_every_start | failed at e9e7156: `assert "⚠ the handoff hasn't changed …" in 'ℹ Already initialized …'`; passes at 079e68e |
| C9 | tests/test_stale_handoff.py::test_the_digest_ignores_the_section_the_restart_appends | no failure about the behavior at e9e7156: `AttributeError: … no attribute 'RESTART_NOTE_HEADING'`, since `handoff_digest` is new; escalated: a new function can't fail on an assertion before it exists. Decides: maintainer; passes at 079e68e |
| C10 | tests/test_stale_handoff.py::test_end_records_whether_it_wrote_the_handoff_and_its_digest | failed at e9e7156: `KeyError: 'summary_written'`, the event lacking the field; passes at 079e68e |
| C11 | tests/test_stale_handoff.py::test_an_unreadable_handoff_records_the_stop_without_a_digest | failed at e9e7156: `KeyError: 'summary_written'`. T007 and T013 landed together in 079e68e, so the guard was never seen missing on its own; passes at 079e68e |
| C12 | tests/test_stale_handoff.py::test_another_branchs_later_stop_is_not_this_branchs | no failure about the behavior at e9e7156: `AttributeError: … no attribute 'stale_handoff_since'`; escalated: the reader is new. Decides: maintainer; passes at 079e68e |
| C13 | walkthrough | ran at 079e68e: `uv run wfctl end --continued` over the worktree handoff, then `uv run wfctl start` printed `⚠ the handoff hasn't changed since the last stop at 2026-12-13T20:41:23Z, so it may be from before that session.`; then `uv run wfctl end --continued`, the handoff rewritten as step 4 does, and `uv run wfctl start` printed only `✓ Session started`. `/start-session` itself wasn't run: its step 1 calls the bare `wfctl`, which is the installed 0.32.0 build without this change. Its step 7 reports every `⚠` line `wfctl start` prints, so the line reaches the report once the tool is reinstalled. Decides: maintainer |
| C14 | tests/test_session_stopped_not_finished.py::test_a_handoff_already_on_disk_is_kept_under_either_kind and ::test_the_two_closing_lines_agree_on_everything_after_the_dash | reused, unchanged; passes at 079e68e |
| C15 | tests/test_stale_handoff.py::test_status_session_does_not_repeat_the_warning | can't fail before: a quiet state; passes at 079e68e |
| C16 | tests/test_stale_handoff.py::test_the_last_stop_reader_agrees_with_last_stop | no failure about the behavior at e9e7156: `AttributeError: module 'wfctl.evidence' has no attribute 'last_stop_event'`; escalated: the reader is new. Decides: maintainer; passes at 079e68e |
| C17 | tests/test_stale_handoff.py::test_the_amend_and_the_digest_share_one_heading | failed at e9e7156: `assert 'RESTART_NOTE_HEADING' in 'def amend_summary_for_late_events(…'`; passes at 079e68e |
| C18 | tests/test_stale_handoff.py::test_the_line_reads_as_the_contract_and_follows_the_in_flight_line | failed at e9e7156: `assert "⚠ the handoff hasn't changed …" in '  ⚠ the last handoff left its in-flight section unfilled …'`; passes at 079e68e |
| C19 | tests/test_stale_handoff.py::test_only_the_last_stop_on_the_branch_counts | failed before 079e68e: `assert "the handoff hasn't changed since the last stop at" in 'ℹ Already initialized …'`, replayed with the test from 079e68e over the code at e9e7156. The test was corrected after its failing commit, since the second stop records the refreshed file; passes at 079e68e |
| C20 | tests/test_stale_handoff.py::test_malformed_stop_fields_read_as_unknown | can't fail before: a quiet state; passes at 079e68e |
| C21 | tests/test_stale_handoff.py::test_ends_output_over_a_kept_handoff_is_unchanged | can't fail before: shows behavior the change keeps; passes at 079e68e |
| C22 | tests/test_stale_handoff.py::test_no_event_log_at_all_means_no_warning | can't fail before: the function is new, as the Policy says; passes at 079e68e |
| C23 | tests/test_stale_handoff.py::test_an_unreadable_handoff_means_no_warning | can't fail before: a quiet state; passes at 079e68e |
| C24 | tests/test_restart_hook_cli.py::test_a_push_recorded_after_the_handoff_is_folded_in_before_the_clear | reused, unchanged; passes at 079e68e |
| C25 | tests/test_stale_handoff.py::test_an_empty_handoff_means_no_warning | can't fail before: a quiet state; passes at 079e68e |
| C26 | tests/test_stale_handoff.py::test_a_second_stop_over_an_unfilled_scaffold_stays_quiet | can't fail before: a quiet state; passes at 079e68e |
| C27 | tests/test_stale_handoff.py::test_a_timestamp_carrying_markup_prints_as_written | failed at afe0981: `MarkupError("closing tag '[/bold]' at position 71 doesn't match any open tag")`, exit 1; passes at 5b7b207 |
| C28 | tests/test_stale_handoff.py::test_a_refresh_written_below_an_old_restart_note_counts | failed at f49acca: `assert "the handoff hasn't changed since the last stop at" not in '  ⚠ the handoff hasn't changed …'`; passes at 3a97a6c |
| C29 | tests/test_stale_handoff.py::test_the_restarts_note_is_ignored_after_several_amends | can't fail before: shows behavior the fix keeps; passes at f49acca and 3a97a6c |
| C31 | tests/test_stale_handoff.py::test_a_new_restart_note_below_an_old_one_and_a_refresh_is_no_refresh | can't fail before: guards the fix at 3a97a6c against a digest that cuts at the first heading whenever the file ends in a note, which makes `_handoff_body` give different bodies before and after the amend, checked by hand; passes at 44f374a |
| C30 | tests/test_stale_handoff.py::test_a_timestamp_with_a_line_break_stays_on_one_line | failed at f49acca: `assert 'forged' in "  ⚠ the handoff hasn't changed since the last stop at 2026"`; passes at 3a97a6c |

### Gaps

The analysis ran and found no uncovered decision in the changed lines.
