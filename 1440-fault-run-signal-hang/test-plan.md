# Test plan: A stop signal always ends a fault run and saves its results

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 203fe1b9ba54a1b07907774fac2c74778de50854 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| ../880-isolated-mutation-design/spec.md | f32063d2a1fe6e55b4a28e91438364328b7efddc |
| ../880-isolated-mutation-design/research.md | 24dba4caaf2007e5ee4e41a92b606c82c7f1bd1f |

## Policy

`docs/architecture/testing-policy.md` applies. The change fixes behavior, so it
commits the failing tests that reproduce the bug before the fix, and no
exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #1440, "How the hang happens" and "What's left" 2 and 3; #880 research R5 | When SIGINT, SIGTERM, or SIGHUP arrives right after Python takes its wait lock, wfctl stops the test command's process group, and the caller's handler gets the signal | integration | planned | C1, C13 |
| O2 | issue #1440, "What's left" 3; #880 FR-008 and research R5 item 2 | When SIGHUP arrives at that moment and stdout is closed, `wfctl fault run` exits 143 and both reserved faults have an `inconclusive` record. With SIGINT it exits 130 and saves the same records | integration | planned | C2, C3 |
| O3 | #880 research R5: wfctl clears the group from the lock when the command ends | A second signal at any step of the cleanup doesn't cut it short: the command is gone, and the end of the command is reported once | integration | planned | C4 |
| O4 | #880 research R5; issue #1440 | A signal stops a command that has no time limit | integration | planned | C5 |
| O5 | #880 research R5 item 2, since the batch's handlers have to be active between commands; the test C12 names | The caller's handlers for the three signals are back once the command's run ends, however it ends | integration | planned | C6, C7, C12 |
| O6 | #880 FR-007 | A command past its time limit is still stopped with its children and recorded as inconclusive | integration | reused | C8, C9 |
| O7 | #880 FR-008 and research R5 | An ordinary SIGTERM still stops a fault run and a probe, and records every reserved ID | integration | reused | C10, C11 |
| O8 | testing-policy.md, Rules | The tests that reproduce the bug fail before the fix | integration | planned | C1, C2, C4, C7, C14, C16 |
| O9 | #880 FR-008 and research R5 item 2 | A first signal that arrives while a finished or timed-out command is being cleaned up isn't lost: the cleanup completes, and the caller's handler gets the signal | integration | planned | C7, C14 |
| O10 | issue #1440, "What's left" 4 | Every other place where wfctl waits on a command is checked for the same hang, and the result goes to the maintainer | walkthrough | planned | C15 |
| O11 | #880 FR-008 and research R5 item 2; issue #1440, "What's left" 4 | When SIGHUP arrives during a `git` step of a fault run, and a second SIGHUP arrives right after Python takes that step's wait lock, `wfctl fault run` still exits 143 and records every reserved ID as `inconclusive` | integration | planned | C16 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: for each of the three signals, send it from inside the first successful `acquire` of the wait lock; the caller's exception comes out, the command is gone, and `on_end` ran once. A five-second alarm turns a hang into a failed assertion, and the test kills the command if it fails | O1, O8 | yes |
| C2 | new: run `wfctl fault run` in its own process with the same forced timing and stdout closed, on a batch of two, once with SIGHUP and once with SIGINT; it exits 143 and 130, and F1 and F2 have `inconclusive` records. The test kills both `wfctl` and the test command if it fails | O2, O8 | yes |
| C3 | tests/test_fault_run.py::TestUs2Interruption::test_sighup_with_stdout_closed_still_records_every_reserved_fault | O2 | |
| C4 | new: stop a command with one signal, and send a second one during the cleanup. The test runs three times, once for each step: the kill, the wait for the killed command, and `on_end`. The command is gone, and `on_end` ran to its end once. Same alarm and kill as C1 | O3, O8 | yes |
| C5 | new: a signal sent while a command with `timeout=None` runs stops it. Same alarm and kill as C1 | O4 | |
| C6 | new: the three handlers are the caller's again after a command that finishes, passes its limit, can't start, is stopped by a signal, or whose `on_end` raises. Same alarm and kill as C1 | O5 | |
| C7 | new: a signal sent after each handler change, both while wfctl installs its handlers and while it puts the caller's back, leaves all three handlers the caller's, and the caller gets the signal. Same alarm and kill as C1 | O5, O8, O9 | yes |
| C8 | tests/test_fault_run.py::TestUs2Interruption::test_a_fault_past_its_limit_is_stopped_with_its_child | O6 | |
| C9 | tests/test_fault_run.py::TestUs2Interruption::test_a_baseline_past_its_limit_makes_the_batch_inconclusive | O6 | |
| C10 | tests/test_fault_run.py::TestUs2Interruption::test_sigterm_stops_the_command_and_records_every_reserved_fault | O7 | |
| C11 | tests/test_fault_run.py::TestUs3Probes::test_a_probe_stopped_by_sigterm_is_inconclusive_and_cleaned_up | O7 | |
| C12 | tests/test_fault_run.py::TestCodeRabbitSecondRound::test_the_signal_handlers_come_back_when_the_log_cant_be_opened | O5 | |
| C13 | walkthrough: run the issue's random probe against the fixed `run_command`, six workers of 30,000 calls each, on Python 3.13 and again on 3.11, spread over the three signals; no worker hangs | O1 | |
| C14 | new: send the first signal during the cleanup of a command that finished, and of one that passed its limit; `on_end` ran once, and the caller's exception comes out. Same alarm and kill as C1 | O8, O9 | yes |
| C15 | review: read every place in `wfctl/` that waits on a command, including the `git` calls in `_fault_copy.py`, `_verify.py`, `_kept_heads.py`, and `session/_cleanup.py`, and force the same timing where a raising handler can reach it. The result goes in this case's row and to the maintainer | O10 | |
| C16 | new: run `wfctl fault run` on a batch of two, send SIGHUP while `git` applies the first patch, and send a second one from inside the first successful `acquire` of that `git` process's wait lock; it exits 143, and F1 and F2 have `inconclusive` records. Same alarm as C1. Running C15's check found this hang | O8, O11 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | no: nothing matches text |
| P2 silence reads as success | C14: a signal wfctl noted and never passed on would read as a normal finish. C1, C2, and C16: each asserts that the forced signal was sent, so a renamed CPython lock fails the test instead of passing it |
| P3 presence stands in for the condition | C2: reads each record's outcome and reason, not only that the file exists |
| P4 two components disagree | no: only `run_command` waits for the command |
| P5 gate trusts an input the actor can change | no: no gate changes |
| P6 fallback inherits another's state | C6 and C7: a leftover handler would belong to a run that has ended |
| P7 shipped step can't be invoked | no: no step changes |
| P8 second host behaves like the first | C13: Python 3.11 and 3.13 have separate `subprocess` code, and CI runs the suite on both |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: no input is read |
| P11 instructions contradict the code | no: no skill changes |

## Escalations

None.

## Assumptions

- No source says how quickly a signal has to stop the command. The plan relies
  on C3's existing 15-second limit and sets no shorter one.
- The forced timing replaces a private CPython lock, `Popen._waitpid_lock`, in
  the tests only. Production code doesn't use it.
- The tests run on Linux. macOS uses the same `subprocess` code but isn't
  tested.

## Completion criteria

- C1, C2, C4, C7, C14, and C16 fail on the code before the fix and pass after it.
  A case that sends the signal at several points fails for at least one of them.
- C3, C5, C6, and C8 to C12 pass before and after the fix.
- C13 finishes with no hang on both Python versions after the fix.
- C15's result is recorded, and the maintainer has it.
- `wfctl verify` passes.

## Assessment

Verdict: gaps

- TR-009 (MAJOR) C16 sends its second signal from a lock call that Python never makes if the fix holds signals during a `git` step.
- TR-010 (MINOR) C16 doesn't kill `wfctl` and `git` if it fails.
- TR-011 (MINOR) The no-spec reason names one changed function, and O11 also covers the `git` steps.

Reviewed: test-plan.md (planned part) 9dc147b67478a5eaef8751052775d82ac5f838c3 on 2026-12-28T16:44Z

## Open clarifications

None.

## Implementation

Coverage: branch, `uv run pytest --cov=wfctl.evidence --cov-branch --cov-report=term-missing tests/test_fault_run.py`, read against the changed lines

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_a_signal_right_after_python_takes_its_wait_lock_stops_the_command | failed at 0f46c162 for all three signals: `AssertionError: wfctl was still waiting for the command after 5 seconds`; passes at d193ae50 |
| C2 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_a_fault_run_stopped_at_that_moment_saves_every_result | failed at 0f46c162 for both signals: `AssertionError: wfctl hung after the signal`; passes at d193ae50 |
| C3 | tests/test_fault_run.py::TestUs2Interruption::test_sighup_with_stdout_closed_still_records_every_reserved_fault | reused, unchanged; passes at d193ae50 |
| C4 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_a_second_signal_doesnt_cut_the_cleanup_short | failed at 0f46c162 at all three steps: `assert 0 == 1` on the `on_end` count for the kill and `on_end`, and `assert not True` on the group for the wait; passes at d193ae50 |
| C5 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_a_signal_stops_a_command_with_no_time_limit | can't fail before: shows behavior the change keeps; passes at d193ae50 |
| C6 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_the_callers_handlers_come_back_however_the_run_ends | can't fail before: shows behavior the change keeps; passes at d193ae50 |
| C7 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_a_signal_between_two_handler_changes_leaves_no_handler_behind | failed at 0f46c162 after changes 1, 2, 4, and 5: `AssertionError` showing wfctl's own handler left in place of the caller's; passes at d193ae50 |
| C8 | tests/test_fault_run.py::TestUs2Interruption::test_a_fault_past_its_limit_is_stopped_with_its_child | reused, unchanged; passes at d193ae50 |
| C9 | tests/test_fault_run.py::TestUs2Interruption::test_a_baseline_past_its_limit_makes_the_batch_inconclusive | reused, unchanged; passes at d193ae50 |
| C10 | tests/test_fault_run.py::TestUs2Interruption::test_sigterm_stops_the_command_and_records_every_reserved_fault | reused, unchanged; passes at d193ae50 |
| C11 | tests/test_fault_run.py::TestUs3Probes::test_a_probe_stopped_by_sigterm_is_inconclusive_and_cleaned_up | reused, unchanged; passes at d193ae50 |
| C12 | tests/test_fault_run.py::TestCodeRabbitSecondRound::test_the_signal_handlers_come_back_when_the_log_cant_be_opened | reused, unchanged; passes at d193ae50 |
| C13 | walkthrough: the random probe | ran at c5121f79: 24 workers of 30,000 calls each, twelve on Python 3.13.18 and twelve on 3.11.18, four for each signal on each version, with no hang and a slowest stop of 0.725 seconds. The script sends its signal only on the first `on_start` call, since `run_command` now calls it twice. It also passed at e140048d and 84fcb693. On the code before the fix (d553589b), the same probe hung in all six workers, three on each version, after 64 to 1,319 calls |
| C14 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_a_first_signal_during_the_cleanup_reaches_the_caller | failed at 0f46c162 for the finished command: `assert 0 == 1` on the `on_end` count. The command past its limit passed before, so it shows behavior the change keeps; passes at d193ae50 |
| C15 | review: every place in `wfctl/` that waits on a command | read at d193ae50: only `_faults.py` installs a handler that raises. `_fault_copy._git` hung when a second signal arrived while Python stopped git, and C16 covers the fix. `_verify._run_command` and `_kept_heads._git` install no handler, and Ctrl-C at the same moment didn't hang either one on Python 3.13 or 3.11 when their waits were copied into a script. `session/_cleanup.py` waits with a limit and starts no second wait |
| C16 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_a_second_signal_while_git_is_being_stopped_saves_every_result | failed at 0f46c162: `AssertionError('wfctl was still waiting for the command after 5 seconds')`. dea50afc rewrote how it sends the signals, since wfctl no longer reads git through a pipe, and that version fails the same way on d553589b; passes at 84fcb693. The second signal is sent the first time Python takes the lock after the first signal, by `acquire` or by `with` (TR-009) |
| C17 | removed at 3cc17382 with the function it tested. C20 and C22 cover a second signal now | not applicable |
| C18 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_a_command_run_outside_the_main_thread_still_finishes, for O5 | can't fail before: the code it tests was already committed; passes at d193ae50 |

| C19 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_a_signal_while_python_frees_a_process_still_stops_the_run, for the agreed goal that a signal stops the run whatever its timing | failed at b8b869de for all three processes: `AssertionError` on the recorded outcomes for the first two, which showed the run went on testing, and `assert 0 == 143` on the exit code for the last; passes at 4035cf98 |
| C20 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_a_signal_at_any_line_around_the_batch_leaves_nothing_behind, for O2 and the agreed goal | failed at 1512d857 for both endings: `assert ['F1.patch'] == []`, a reserved fault with no record; passes at 3cc17382. daa2f2f4 sends SIGINT as well as SIGHUP, and the test then fails when the handlers are put back unguarded |
| C21 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_a_signal_while_git_starts_leaves_no_git_running, for O11 | failed at 1512d857: `AssertionError: wfctl never waited for the git it started`; passes at 3cc17382 |
| C22 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_a_second_signal_ends_a_git_cleanup_that_never_ends, for O11 | failed at 1512d857: `AssertionError('wfctl was still waiting for the command after 5 seconds')`; passes at 3cc17382 |
| C23 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_a_large_patch_reaches_a_git_that_starts_slowly, for O11 | failed at dea50afc on Python 3.11.18, the version it breaks: `AssertionError('wfctl was still waiting for the command after 5 seconds')`; passes at 84fcb693 |
| C24 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_a_git_step_a_signal_stopped_is_never_read_as_git_failing, for O11 | failed at dea50afc for both steps: `['invalid', 'inconclusive']` for the apply check, and a reason that names git instead of the signal for `ls-files`; passes at 84fcb693 |
| C25 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_ctrl_c_before_any_fault_is_reserved_reserves_none, for O2 | failed at dea50afc: `assert 1 == 130` with a `CalledProcessError`; passes at 84fcb693 |
| C26 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_ctrl_c_while_waiting_for_another_run_reserves_nothing, for O2 | when the other run goes on: failed at daa2f2f4 under the test's earlier name with `assert 1 == 130`, and passes at 0353e168. When the other run ends in time: failed at 64af9c85 because F1 was reserved and recorded, and passes at e140048d |
| C27 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_a_stalled_ps_doesnt_hold_up_a_stop, for O1, O2, and O4 | failed at da60c230 for both signals: `AssertionError: a stalled ps held up the stop`; passes at 48ff7eed. c9ef6ce1 gives `ps` 60 seconds, so only the signal can end it, and the test then fails when `ps` ignores the signal |
| C28 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_a_ps_that_never_answers_doesnt_stop_the_run, for O6 | failed at da60c230: `AssertionError('wfctl was still waiting for the command after 5 seconds')`; passes at 48ff7eed |
| C29 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_ctrl_c_while_ps_checks_a_killed_runs_command_leaves_the_cleanup_to_the_next_run, for O2 | failed at da60c230 with the same error as C28; passes at 48ff7eed |
| C30 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_a_signal_can_stop_every_program_a_fault_run_starts, for O10 | failed at da60c230, naming `ps` twice and `uname` once; passes at 48ff7eed |
| C31 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_a_signal_the_caller_ignores_doesnt_cut_ps_short, for O5 | can't fail before: shows behavior the change keeps; passes at 48ff7eed |
| C32 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_a_ps_that_never_answers_isnt_read_as_an_exited_command, for the safe handling of an unknown start time | failed at 6cadcc9b: the warning said `its leader has exited`; passes at a92df65b |
| C33 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_a_signal_just_before_ps_starts_still_ends_it, for O1 | failed at 796b9e96: `wfctl was still waiting for the command after 5 seconds`; passes at 8acf0910 |
| C34 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_a_run_killed_while_ps_is_stalled_leaves_its_command_to_the_next_run, for the safe handling of an unknown start time | failed at 796b9e96, since the next run printed no warning; passes at 72488f21 |
| C35 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_ctrl_c_during_the_lock_wait_isnt_held_up_by_a_stuck_git, for O1 and O2 | failed at 873f6c33 with the same error as C33; passes at c5121f79 |
| C36 | tests/test_fault_run.py::TestSignalAtTheWrongMoment::test_ctrl_c_during_the_lock_wait_isnt_held_up_by_a_stalled_ps, for O1 and O2 | failed at 873f6c33 with the same error as C33; passes at c5121f79 |

At 0353e168, all 187 tests in `tests/test_fault_run.py` pass on Python 3.13.18 and
3.11.18, so every case above that has a test passes there too. Random checks of
48,000 batch runs, half with one signal and half with up to three, split over
both versions, lost no signal and left no process or handler behind. They ran at
84fcb693, before the last fix, which changes only the exit code of a run that ends
before any fault is reserved. Python 3.12
wasn't run. It has the same pipe behavior as 3.11, which C23 covers there.

### Gaps

| Decision | Choice |
| --- | --- |
| `_signals_held`: the command runs outside the main thread | supplemental case C18 |
| `_guarded` and `stop`: a signal while the batch isn't running | supplemental case C20 |
| `run_git`: a signal while git starts or runs, and a large patch | cases C16, C21, C22, and C23 |
| `_signals_held`: the caller's handler returned | supplemental case C24 |
| `_start`: a signal before any ID is reserved | supplemental cases C25 and C26 |
| `stop_if_signalled`: the signal's exception was dropped | supplemental case C19 |

The refactor pass after d423da0c changed nothing. 3cc17382 removed two functions,
`_stopping` and `_ignore_signals`, because the handler now raises only while the
batch runs.
