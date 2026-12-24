# Test plan: One verify at a time in a worktree

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | a2ff245819f452dae066629df0d92869ed735dba |
| design.md | 79e46b8dab090f6b35c5d4949663be9066f795f0 |
| docs/architecture/one-verify-per-worktree.md | 26da4c727e1cf42591df1e57758878110430e0b9 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| spec.md | 3a8c06d663d26c47e51682c452763bed79a6f4ee |
| plan.md | cfe2b0cb79689d474f337d2f8b67209ff0a97c41 |
| research.md | 8c6d7e6df7623282e18f7e803f971e1e839e215f |
| data-model.md | 234c3b1bcdaab7030315a468dda3aa975f0a2361 |
| quickstart.md | 2008a1a175db2b70012861281e624038abf4d1a8 |
| contracts/messages.md | 9c883b2975664f0ffa6e0d55ce9a66f9c32a5c18 |

## Policy

`docs/architecture/testing-policy.md` applies, and this plan claims no exemption. Each case marked `yes` below is committed failing before the code that makes it pass. The `/end-session` change is agent-facing, so it's also installed and exercised (C17).

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001; issue #1370, record one-verify-per-worktree | A second verify is refused and runs none of its commands, for full/full, full/light, light/full, and light/light | integration | planned | C1 |
| O2 | FR-002; record one-verify-per-worktree | A refused run exits 1, leaves `verify.json` and `verify-light.json` byte-identical, and logs no event | integration | planned | C2 |
| O3 | FR-003; issue #1370, record one-verify-per-worktree | The refusal names the kind, the short commit, the start time in UTC, and the full record path of the first run, whether that run is full or light | integration | planned | C1, C9 |
| O4 | FR-004, SC-004; record one-verify-per-worktree, maintainer's acceptance on 2026-12-23 | Every refusal states a result only with a condition, or says none is coming, and the warning promises no result | unit | planned | C3 |
| O5 | FR-005, FR-006; record one-verify-per-worktree | After SIGTERM or SIGKILL to `wfctl`, with its command still running, a second verify is refused with the stopped-run message | integration | planned | C4 |
| O6 | FR-007; record one-verify-per-worktree | When that command ends, nothing was recorded, `verify.json` is unchanged, and the next verify runs and records its own result | integration | planned | C5 |
| O7 | FR-007; record one-verify-per-worktree | A killed run with nothing left running doesn't block the next verify | integration | planned | C6 |
| O8 | FR-009; record one-verify-per-worktree, plan.md | A held lock is refused when its details are empty, unparseable, not an object, or hold missing or wrongly typed fields. If a run can't write its details, no earlier run's details are left in the file | unit | planned | C7 |
| O9 | FR-009; record one-verify-per-worktree | A held lock is refused when reading its details raises `OSError` | unit | planned | C8 |
| O10 | FR-011; record one-verify-per-worktree | A second verify is refused after the worktree switches branches, and the message gives the first run's record path | integration | planned | C9 |
| O11 | FR-011; record one-verify-per-worktree | A verify in one worktree doesn't block a verify in another worktree of the same repository | integration | planned | C10 |
| O12 | FR-010; record one-verify-per-worktree | When the lock can't be opened, locking isn't supported, or there is no git folder, verify warns with the reason, runs, and records its result | unit | planned | C11 |
| O13 | FR-008; record one-verify-per-worktree | A run that ended normally doesn't block the next one, even if a command left a background process running | integration | planned | C12 |
| O14 | FR-005; record one-verify-per-worktree | When `wfctl` is interrupted and a command it started survives, the lock stays held until that command ends | integration | planned | C13 |
| O15 | FR-012; record one-verify-per-worktree | A run that finishes while a second verify is checking it isn't reported as stopped, and the second verify runs | unit | planned | C14 |
| O16 | FR-001; record one-verify-per-worktree | A `verify` list command that runs `wfctl verify` in the same worktree is refused, and the outer run fails | integration | planned | C15 |
| O17 | FR-004, FR-013; agreed-scope.md, contracts/messages.md, record one-verify-per-worktree | The restart instructions say a background verify may still be running and may not record a result, send the next session to `wfctl status`, and allow a rerun only if there is no valid result. For any other background command, they say to name it and how to check on it, and never to call it lost | unit | planned | C16 |
| O18 | FR-013, SC-003; issue #1370, handoff exercise | In a real restart during a full verify, the handoff follows the new wording, and the new session starts no second set of tests and finds the first run's result | walkthrough | planned | C17 |
| O19 | record one-verify-per-worktree; design.md | `wfctl fault run` still takes, refuses, and frees its own lock as before | unit | reused | C18, C19, C21, C22 |
| O20 | FR-006, FR-012; plan.md, data-model.md | A held lock is reported as stopped if its process ID now belongs to another process, as running if the start time is null, and by the second read's details if a new run took the lock in between | unit | planned | C20 |
| O21 | FR-003; data-model.md | Text from the lock file prints literally, so a record path with square brackets prints whole and a control character prints escaped | unit | planned | C20 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: a second verify is refused for each pairing of full and light, and the message gives the first run's kind, commit, start time, and full record path (four parameters) | O1, O3 | yes |
| C2 | new: a refusal exits 1 and changes no record or event | O2 | yes |
| C3 | new: no refusal or warning promises a result (one parameter per message) | O4 | yes |
| C4 | new: a killed verify whose command is still running blocks the next one (SIGTERM and SIGKILL) | O5 | yes |
| C5 | new: once a killed verify's command ends, the old record is unchanged and the next verify records a result | O6 |  |
| C6 | new: a killed verify that left nothing running doesn't block the next one | O7 |  |
| C7 | new: a held lock with empty, damaged, or wrongly typed details, or whose run couldn't write them over a killed run's, is refused without details | O8 | yes |
| C8 | new: a held lock whose details can't be read is refused, not treated as unusable | O9 | yes |
| C9 | new: switching branches doesn't get past a running verify | O3, O10 | yes |
| C10 | new: verifies in two worktrees of one repository both run | O11 |  |
| C11 | new: verify warns and runs when it can't use a lock (a link at the lock path, locking unsupported, no git folder, no `fcntl`) | O12 | yes |
| C12 | new: a background process left by a finished verify doesn't block the next one | O13 |  |
| C13 | new: an interrupted verify stays locked while a command it started survives | O14 | yes |
| C14 | new: a verify that finishes during the check isn't reported as stopped | O15 |  |
| C15 | new: a verify command that runs wfctl verify in the same worktree fails the outer run | O16 | yes |
| C16 | new: the restart instructions never call a background command lost, and give the rule for a verify and for any other command | O17 | yes |
| C17 | walkthrough: with this branch's wfctl first on `PATH`, install the skills, start a full verify in the background, restart the session while it runs, read the handoff and the next session's first actions, and see how it handles the refusal | O18 |  |
| C18 | tests/test_fault_run.py::TestCodeRun006::test_a_lock_replaced_before_it_was_taken_is_opened_again | O19 |  |
| C19 | tests/test_fault_run.py::TestCodeRun007::test_a_lock_that_is_a_link_is_never_removed | O19 |  |
| C20 | new: the refusal describes the run that holds the lock (four parameters: a reused process ID, a null start time, a new holder on the second try, and details holding square brackets and a control character) | O20, O21 | yes |
| C21 | tests/test_fault_run.py::TestUs2Interruption::test_a_held_lock_refuses_after_two_seconds_and_names_the_holder | O19 |  |
| C22 | tests/test_fault_run.py::TestCodeRabbitFindings::test_a_patch_that_cant_be_kept_refuses_and_frees_the_lock | O19 |  |

The new cases go in `tests/test_verify_lock.py`, except C16, which goes in `tests/test_handoff_records_work_in_flight.py`. The integration cases start a real `wfctl verify` in a temporary repository. Its command writes a file when it starts and waits for another file before it ends, so no case depends on a sleep.

C5, C6, C10, C12, and C14 pass before the change, because nothing blocks a verify today. They guard against a lock that blocks too much. To show that each one can fail, run it once against a deliberately wrong lock with `wfctl fault run`:

1. C5 and C6: a check that treats leftover details as a held lock.
2. C10: a lock in the repository's shared git folder.
3. C12: a normal finish that closes the lock without unlocking it.
4. C14: a check that doesn't try the lock a second time.

C3, C7, C8, C11, C14, and C20 take or break the lock file themselves and call the verify command, so they fail on an assertion and not on a missing name. C3 asserts that the message printed before it checks the wording. In C15, the inner command stops after one level, since nothing stops the recursion before the change.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | no: nothing in the change matches text to make a decision |
| P2 silence reads as success | C2, C8, C11 |
| P3 presence stands in for the condition | C6: the lock file stays on disk after every run, and only a held lock refuses |
| P4 two components compute the same fact | C9: the message's path is the one the first run writes to |
| P5 a gate trusts input its actor can change | C7: the details only choose the message, so editing them can't free the lock |
| P6 a fallback inherits another's state | C7, C9, C14, C20: a killed run's details, a second branch's record path, and a finished run's details aren't used |
| P7 a shipped step can't be invoked | C17 |
| P8 second host behaves like the first | no: the lock uses the same system call under every agent and shell. macOS is under Assumptions |
| P9 state left across versions or runs | C6, C12 |
| P10 a wrongly typed value crashes | C7 |
| P11 a skill contradicts the code | C16, C17 |

## Escalations

None.

## Assumptions

- The lock and its inheritance behave the same on macOS as on Linux. The CI tests don't check this.
- `full-verify.md` tells the agent that a nonzero exit is a failed check, and it stays unchanged. C17 shows whether the refusal text is enough. If it isn't, the maintainer decides whether to widen the scope.

## Completion criteria

- Every planned and reused case passes, and each case marked `yes` has a commit where it failed on an assertion about the behavior.
- C17 ran while the first verify was still running, bare `wfctl` in that session was this branch's copy, and the new session met the refusal. Otherwise the exercise doesn't count and is repeated.
- The five `wfctl verify` commands pass on the final commit.

## Assessment

Verdict: gaps

- TR-009 (MINOR) The plan doesn't say how a second verify's command ends before the change, so C1, C2, C4, C9, and C13 could hang instead of failing on an assertion.
- TR-010 (MINOR) C13 needs a child of the command to survive, since Ctrl-C makes wfctl kill the command itself.

Reviewed: test-plan.md (planned part) 2252378a960a48ca5b0abf97f27907c6c520c73a on 2026-12-23T15:17Z

## Open clarifications

None.

## Implementation

Coverage: branch, `pytest --cov=wfctl --cov-branch` on tests/test_verify_lock.py, tests/test_verify.py, tests/test_fault_run.py, and tests/test_handoff_records_work_in_flight.py, read against the changed lines

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_verify_lock.py::test_a_second_verify_is_refused_and_names_the_first | failed at 5b389cc2: `assert 0 == 1` (exit code); passes at 553c15ce |
| C2 | tests/test_verify_lock.py::test_a_refusal_leaves_no_trace | failed at 5b389cc2: `assert 0 == 1` (exit code); passes at 553c15ce |
| C3 | tests/test_verify_lock.py::test_no_message_promises_a_result | failed at 5b389cc2: `assert "It won't record a result." in '...'`, and the same for the other three messages; passes at 553c15ce |
| C4 | tests/test_verify_lock.py::test_a_killed_verify_blocks_while_its_command_runs | failed at 5b389cc2: `assert 0 == 1` (exit code); passes at 553c15ce |
| C5 | tests/test_verify_lock.py::test_verify_recovers_by_itself_once_a_killed_runs_command_ends | can't fail before: nothing blocked a verify. Fails with fault F5 (leftover details read as a held lock); passes at 553c15ce |
| C6 | tests/test_verify_lock.py::test_a_killed_verify_with_nothing_left_running_blocks_nothing | can't fail before: nothing blocked a verify. Fails with fault F5; passes at 553c15ce |
| C7 | tests/test_verify_lock.py::test_a_held_lock_refuses_whatever_its_details_hold and ::test_a_run_that_cannot_write_its_details_leaves_no_earlier_ones | failed at 5b389cc2: `assert 0 == 1` (exit code), and `assert b'{"kind": "f...rlier start"}' == b''`; passes at 553c15ce |
| C8 | tests/test_verify_lock.py::test_a_held_lock_nobody_can_read_still_refuses | failed at 5b389cc2: `assert 0 == 1` (exit code); passes at 553c15ce |
| C9 | tests/test_verify_lock.py::test_switching_branches_does_not_get_past_a_running_verify | failed at 5b389cc2: `assert 0 == 1` (exit code); passes at 553c15ce |
| C10 | tests/test_verify_lock.py::test_two_worktrees_verify_at_the_same_time | can't fail before: nothing blocked a verify. Fails with fault F6 (the lock in the shared git folder); passes at 553c15ce |
| C11 | tests/test_verify_lock.py::test_verify_warns_and_runs_when_no_lock_can_be_used | failed at 5b389cc2: `assert None` (no warning printed); passes at 553c15ce |
| C12 | tests/test_verify_lock.py::test_a_process_left_by_a_finished_verify_does_not_block_the_next | can't fail before: nothing blocked a verify. Fails with fault F7 (closed without unlocking); passes at 553c15ce |
| C13 | tests/test_verify_lock.py::test_an_interrupted_verify_stays_locked_while_a_child_survives | failed at 5b389cc2: `assert 0 == 1` (exit code); passes at 553c15ce |
| C14 | tests/test_verify_lock.py::test_a_run_that_finishes_during_the_check_is_not_called_stopped | can't fail before: nothing blocked a verify. Fails with fault F8 (no second try); passes at 553c15ce. The code review added a parameter for a run that has already emptied its details, which failed at 7872305a and passes at 8dbc95a3 |
| C15 | tests/test_verify_lock.py::test_a_verify_inside_a_verify_fails_the_outer_run | failed at 5b389cc2: `assert 0 == 1` (exit code); passes at 553c15ce |
| C16 | tests/test_handoff_records_work_in_flight.py::test_the_restart_path_never_calls_a_background_command_lost | failed at 7b4a922a: `assert "A command you started in the background isn't lost." in '...'`; passes at 553c15ce |
| C17 | walkthrough | Passed at 04015392 on 2026-12-24, and not rerun after `main` and 0.35.0 were merged at 997be3af. The merge changed no wfctl code, only the version in `pyproject.toml` and `uv.lock`, release notes, docs, and one deleted test. A live restart on the merged version stays unverified. Decides: the maintainer. They accepted this pass without a rerun on 2026-12-24. In that run, the handoff said the verify may still be running, and the new session started no second set of tests. wfctl refused the verify that `/full-verify` started, the session waited, and the first run recorded a full pass. The session had been told what to expect before it checked. Earlier runs at 553c15ce and 8a5354e2 also passed. `c17-result.md` lists the limits of all three |
| C18 | tests/test_fault_run.py::TestCodeRun006::test_a_lock_replaced_before_it_was_taken_is_opened_again | reused, unchanged; passes at 553c15ce |
| C19 | tests/test_fault_run.py::TestCodeRun007::test_a_lock_that_is_a_link_is_never_removed | reused, unchanged; passes at 553c15ce |
| C20 | tests/test_verify_lock.py::test_the_refusal_describes_the_run_that_holds_the_lock | failed at 5b389cc2: `assert 0 == 1` (exit code); passes at 553c15ce |
| C21 | tests/test_fault_run.py::TestUs2Interruption::test_a_held_lock_refuses_after_two_seconds_and_names_the_holder | reused, unchanged; passes at 553c15ce |
| C22 | tests/test_fault_run.py::TestCodeRabbitFindings::test_a_patch_that_cant_be_kept_refuses_and_frees_the_lock | reused, unchanged; passes at 553c15ce |
| C23 | tests/test_verify_lock.py::test_a_refusal_leaves_out_the_commit_of_a_run_that_had_none, for O3 | can't fail before: the gap analysis added it after the code was committed; passes at 553c15ce |
| C24 | tests/test_verify_lock.py::test_a_run_wfctl_cannot_look_up_is_not_called_stopped, for O20 | from the code review: failed at 7872305a on the message, with both parameters (a start time that can't be read, and another process namespace); passes at 86ec69d0 |
| C25 | tests/test_full_verify_pass.py::test_a_command_that_runs_verify_never_treats_a_refusal_as_a_failure (two parameters: full-verify.md and step 9c of speckit.implement.md), for O18 | from the reviews: failed at 644c9c64 for the first wording and at 250d715c for both files, on `assert refusal in prose`; passes at b85ccd9a. Two agents followed both files against a running verify at 8a5354e2, and both waited (`c25-result.md`) |
| C26 | tests/test_verify_lock.py::test_a_killed_run_nobody_reaped_is_called_stopped, for O20 | from the code review: failed at 4bd53ff7 on the message; passes at 68a3af03. Linux only |
| C27 | tests/test_verify_lock.py::test_an_interrupted_light_verify_stays_locked_while_its_tests_run, for O14 | from CodeRabbit's review: failed at f72b7225, `assert 0 == 1` (exit code); passes at 04015392. Runs the real `changed_tests.py`, which doesn't pass the lock on. C13 missed this because its child inherits the lock |
| C28 | tests/test_verify_lock.py::test_ctrl_c_stops_the_tests_and_frees_the_worktree, for O13 | can't fail before: Ctrl-C already stopped the tests. It guards against an interrupt that leaves tests or a lock behind; passes at 04015392 |
| C29 | tests/test_verify_lock.py::test_a_run_whose_event_cannot_be_logged_still_frees_the_worktree, for O13 | from CodeRabbit's review: failed at f72b7225, `assert 1 == 0` (exit code); passes at 04015392 |
| C30 | tests/test_verify_lock.py::test_an_interrupt_with_no_output_left_keeps_the_worktree_locked, for O14 | from the security review: failed at 1c8a2702 with both parameters (a closed pipe and a closed terminal), `assert 0 == 1`; passes at 04015392 |
| C31 | tests/test_verify_lock.py::test_tests_that_outlive_ctrl_c_and_their_script_keep_the_worktree_locked, for O14 | from the code review: failed at fd570a81, `assert 0 == 1` (exit code); passes at 04015392 |

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| G1 | wfctl/_verify.py, `_refusal`, a running verify with no commit. Coverage can't show it, since the choice is inside one expression | supplemental case C23 |
| G2 | wfctl/_verify.py, `_lock_or_refuse`, the loop ending without a `break` | no test: unreachable, since the last try always breaks or returns |

