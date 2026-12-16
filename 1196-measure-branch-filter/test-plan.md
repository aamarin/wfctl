# Test plan: Measure counts only its own branch's events in a shared state folder

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| issue #1196 | be5b0f28048c832b80e45186d14719df5efa79a1 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/install-history-in-event-log.md | c9528e65811a0c8f820773d22ceb790971e4105e |
| docs/architecture/measurement-evidence-kept-with-specs.md | 037e9d9c3dd05051c2aeb2ad6db915b5062178e9 |
| docs/architecture/domain/wfctl.md | fcb4c760eae52fb005b42cac9d3e88963498f8af |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters what
`wfctl measure` counts, so it commits failing tests that reproduce the bug
before the fix, and no exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #1196, criterion 1 | With two branches' events in one `WFCTL_STATE_DIR`, `wfctl measure` on one branch lists only its own installs and verify runs | integration | planned | C1 |
| O2 | issue #1196, criterion 1 | In a shared folder, measure still lists an install made by `install-skills` on the branch it ran on, since the event now names that branch | integration | planned | C2 |
| O3 | issue #1196, criterion 2 | One stated rule decides whether an event with no branch counts. The rule E1 holds leaves it out in a shared folder and counts it in a per-branch folder | unit | planned | C3, C4 |
| O4 | issue #1196, goal | In a shared folder, measure still counts the branch's own review starts, sign-offs, and restarts, so the rule in O3 doesn't drop new events | integration | planned | C5, C6, C7 |
| O5 | testing-policy.md, Rules | The tests reproducing the bug fail before the fix | unit | planned | C1, C2, C3, C5, C6 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: two branches log an install and a verify run to one folder, and `wfctl measure` lists only the measured branch's two | O1, O5 | yes |
| C2 | new: `install-skills` writes the branch on each layer's event, and the reader keeps that event in a shared folder | O2, O5 | yes |
| C3 | new: in a shared folder, an event with no branch, a null branch, or a numeric branch is left out, and the branch's own event is kept | O3, O5 | yes |
| C4 | new: in a per-branch folder, an event with no branch and one naming the branch's earlier name are both counted | O3 | |
| C5 | new: `review start`, `review sign-off`, the first group's sign-off, and the agent's sign-off each write the branch on their event | O4, O5 | yes |
| C6 | new: the restart hook passes its branch to the sender, and each send event names it, including the one written when the sender can't start | O4, O5 | yes |
| C7 | new: a send plan with no branch, from a hook that predates the field, still writes its event | O4 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | no: branch names are compared in full, as git gives them |
| P2 silence reads as success | C5, C6: if a writer names no branch, a shared folder's measurement drops its events with no warning |
| P3 presence stands in for the condition | C3: a `branch` key holding null or a number isn't a branch name |
| P4 two components disagree | C2: the writer and the reader each resolve the branch, and the test runs both |
| P5 gate trusts an input the actor can change | no: a measurement gates nothing |
| P6 fallback inherits another's state | C1, C3: the folder holds another branch's events, and measure counts none of them |
| P7 shipped step can't be invoked | no: no skill or command changes |
| P8 second host behaves like the first | no: no host-specific path changes |
| P9 install leaves state behind | C3, C4: events written before this change have no branch |
| P10 hand-edited value crashes | C3: a null or numeric branch is left out and raises nothing |
| P11 skill instructions contradict | no: no skill changes |

## Escalations

- E1  The issue leaves it to the maintainer whether an event with no branch
      counts. Decides: maintainer. Held: a shared folder leaves the event out,
      since nothing shows which branch wrote it, and a per-branch folder counts
      every event. The maintainer's handoff recommended this rule and asked for
      it in one named function with a test, without waiting for the decision.

## Assumptions

- A state folder is shared when `WFCTL_STATE_DIR` is set. `wfctl timings` uses
  the same test, through `state_dir_pinned`.
- The other events with no branch, such as `next`, `prompt`, and `mode`, don't
  change any figure in the summary, so their writers stay as they are.
- Run folders under `reviews/` in a shared state folder don't name a branch
  either. The issue covers events, so this change leaves run records alone.

## Completion criteria

Every planned case passes, C1, C2, C3, C5, and C6 failed before the fix, and
the PR body names E1 as waiting on the maintainer.

## Assessment

Verdict: gaps

- TR-001 (MAJOR) C1 starts from an empty folder, so records stored before the fix, which are never dropped, aren't shown. Decides: maintainer.
- TR-002 (MAJOR) No case shows an event's record id stays stable once `branch` is kept.
- TR-003 (MAJOR) No case shows `start`, `end`, `resume`, `sign-off`, and `pr-open` stay counted in a shared folder.
- TR-004 (MINOR) Review run folders in a shared folder still mix branches, and the plan doesn't carry that to the PR body. Decides: maintainer.
- TR-005 (MINOR) C3 fails before only because its function is new, and C1 is the reproduction.

Reviewed: test-plan.md (planned part) 8f8f3a8913d9410f78d57e4f39ce8c6649756103 on 2026-12-15T03:51Z

## Open clarifications

None.

## Implementation

Coverage: branch, `pytest --cov=wfctl --cov-branch` on the measure, install, review, restart, timings, and stall tests, read against the changed lines at 037e04f

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_measure_cli.py::test_a_shared_state_folder_counts_only_the_measured_branchs_installs_and_verifies | failed at fa15364: `AssertionError: assert ['own', 'other'] == ['own']`; passes at d0354f6b |
| C2 | tests/test_install_history.py::test_an_install_in_a_shared_folder_is_counted_on_the_branch_it_ran_on | failed at fa15364: `AssertionError: assert [None, None] == ['342-state-workflow', …]`; passes at d0354f6b |
| C3 | tests/test_measure_cli.py::test_a_shared_folder_leaves_out_an_event_that_names_no_branch | failed at fa15364 against a committed stub that kept every event: `AssertionError` on the extra event, for the absent, null, and number forms; C1 reproduces the bug without the stub (TR-005); passes at d0354f6b |
| C4 | tests/test_measure_cli.py::test_a_per_branch_folder_counts_every_event | can't fail before: shows behavior the change keeps; passes at d0354f6b |
| C5 | tests/test_review_cli.py::test_a_started_run_and_a_sign_off_name_their_branch_in_the_log, ::test_the_first_groups_sign_off_names_its_branch_in_the_log, and tests/test_review_agent_sign_off.py::test_the_agents_sign_off_names_its_branch_in_the_log | each failed at fa15364: `AssertionError: assert [None] == ['637-x']`; passes at 037e04f |
| C6 | tests/test_restart_hook_cli.py::test_the_branch_reaches_the_worker_and_the_send_the_hook_records_itself and tests/test_restart_send.py::test_each_send_names_the_branch_its_plan_gives | failed at fa15364: `AssertionError: assert [None] == ['371-x']`; passes at 037e04f |
| C7 | tests/test_restart_send.py::test_a_plan_with_no_branch_still_records_its_sends | can't fail before: shows behavior the change keeps; passes at 037e04f |
| C8 | tests/test_measure_cli.py::test_naming_the_branch_on_an_event_keeps_its_record_id, for O4 | can't fail before: the code never put the branch in the ID. Added for TR-002; passes at d0354f6b |
| C9 | tests/test_measure_cli.py::test_a_shared_state_folder_keeps_every_kind_of_event_the_summary_reads, for O4 | can't fail before: nothing was filtered. Added for TR-003; passes at d0354f6b |

### Gaps

The analysis ran and found no uncovered decision in the changed lines.
