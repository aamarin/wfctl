# How each failing test was sorted

Commit `affac8e1` gave each branch its own folder inside `WFCTL_STATE_DIR`. With no test changed, 643 tests in 58 files failed on it.

- Fixture changes: 643
- Regressions: 0

None of the 643 is one of the 353 tests in `default-layout-tests.txt`. None of the assertions in those 353 changed either. That was checked by comparing the assertions of every test function in `tests/` with the commit where the branch left `main`.

## Fixture changes

| File | Failed |
| --- | --- |
| `test_fault_run.py` | 70 |
| `test_tracker.py` | 59 |
| `test_review_agent_sign_off.py` | 48 |
| `test_arch_agent_accept.py` | 35 |
| `test_pipeline_commands.py` | 33 |
| `test_review_cli.py` | 26 |
| `test_hook_auto_continue.py` | 25 |
| `test_stale_handoff.py` | 23 |
| `test_hook_user_prompt.py` | 20 |
| `test_restart_hook_cli.py` | 19 |
| `test_archive_unsaved.py` | 18 |
| `test_worktree_remove.py` | 18 |
| `test_full_verify_pass.py` | 18 |
| `test_auto_approve_command.py` | 15 |
| `test_brief_records.py` | 14 |
| `test_verify.py` | 13 |
| `test_agent_session.py` | 13 |
| `test_report_block_holds_step.py` | 12 |
| `test_plan_review_cap.py` | 11 |
| `test_store_specs_pass.py` | 10 |
| `test_storyctl.py` | 10 |
| `test_end_reports_observations.py` | 10 |
| `test_verify_light_records.py` | 9 |
| `test_session_migration.py` | 8 |
| `test_session_stopped_not_finished.py` | 8 |
| `test_warnings_after_gate.py` | 8 |
| `test_install_history.py` | 8 |
| `test_config_review_cli.py` | 6 |
| `test_status_attention.py` | 6 |
| `test_report_verbs.py` | 5 |
| `test_tracker_records_issue_verbs.py` | 5 |
| `test_status_facts.py` | 4 |
| `test_measure_cli.py` | 4 |
| `test_remaining_commands.py` | 4 |
| `test_session_id_from_agent.py` | 4 |
| `test_no_regression_unwired.py` | 4 |
| `test_cli_status.py` | 4 |
| `test_plan_review_signoff.py` | 3 |
| `test_session_is_open.py` | 3 |
| `test_end_reports_which_summary.py` | 3 |
| `test_auto_approve_mode.py` | 3 |
| `test_change_cli.py` | 3 |
| `test_worktree_handoff.py` | 3 |
| `test_plan_review_continuation.py` | 2 |
| `test_session_start_route.py` | 2 |
| `test_pipeline_payload_snapshot.py` | 2 |
| `test_tracker_attach.py` | 1 |
| `test_status_payload_bytes.py` | 1 |
| `test_packaging.py` | 1 |
| `test_design_gate_drawing.py` | 1 |
| `test_issue_check.py` | 1 |
| `test_stall.py` | 1 |
| `test_pipeline_needs_person.py` | 1 |
| `test_spec_store.py` | 1 |
| `test_software_design_pass.py` | 1 |
| `test_handoff_records_work_in_flight.py` | 1 |
| `test_start_session_briefing.py` | 1 |
| `test_console_plaintext.py` | 1 |

The failures had four causes:

1. Most fixtures wrote state straight into the folder `WFCTL_STATE_DIR` names and read it back from there. They now use the branch's own folder.
2. Some tests took the parent of the state folder as the repository. They now call `repo_of`.
3. The tracker tests replaced every `subprocess.run` call. wfctl now asks git for the project's name when `WFCTL_STATE_DIR` is set, as it already did when it isn't, so the fake now leaves git alone.
4. A few tests expected the old behavior itself. Two in `test_worktree_handoff.py` expected `state-dir --branch` to refuse or to print the shared folder, which C15 reverses. The ones in `test_measure_cli.py` and `test_install_history.py` called `branch_events` with its old arguments.

## Checked as a possible regression

`test_a_missing_write_program_exits_the_cli_without_a_traceback` clears `PATH`, so git can't be found either. With `WFCTL_STATE_DIR` set, finding the state folder now needs git and raises an error without it. The default layout already ran the same git call, so the two setups now match. The test keeps git on its `PATH` and still checks the missing tracker program.

## The full suite afterwards

Two tests in `test_pipeline_sections.py` fail: `test_every_spec_this_pipeline_wrote_still_reads_done` and `test_no_artifact_the_pipeline_wrote_carries_the_placeholder`. Both read every spec in the shared spec folder, and both name `1175-security-findings-policy/plan.md`, which another session was still writing on 2026-12-15. Neither reads anything this branch changes. Everything else passes, and `uv run mypy` and `uv run ruff check` are clean.
