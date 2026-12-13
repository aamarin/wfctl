# Test plan: Local review overrides

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | a0808f753426d8b76c082aa1af1ae8abe8df88a4 |
| spec.md | 1f15fd45aa4c23aa6819616906b47b85ca48c0e1 |
| docs/architecture/local-review-overrides.md | 55db1f5116947c55bfc0c55d68e5572d970a031e |
| docs/architecture/reviewer-model-requested-and-observed.md | c4d55efa075b9c0c2fc6d651e3709f629f39c07b |
| docs/architecture/design/1154-override-applied-once.md | 3c7b02108202c4f40661e01de2f2687f7b2fecdb |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| issue #1154 | 2dc47141931b2bbc7ba6ff82a51128259cfda73e |
| plan.md | bdfc5a86c1af5c9eba318404e520627956ee6336 |
| research.md | 86fc0fdbefbb6fe50b4bf6742a86943ce675546e |
| data-model.md | 3dc562013336d688c275ecaff67dbc92b9ba7006 |
| quickstart.md | 65debdc0cc5afa3bbc30f2eb27b457d9a1cc47a7 |
| contracts/cli.md | 0197532c22014cf31554c7436bd9527dc755a693 |
| docs/architecture/agent-facts-stay-per-context.md | 58d81f68e00a8bc29d8b2edabb4eb9c85a2caf7c |

## Policy

`docs/architecture/testing-policy.md`. No exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001 | A read shows every group, writes nothing, and asks for no approval | integration | planned | C1, C2 |
| O2 | FR-002 | `--show-origin` names branch, clone, or `wfctl.json` for each value | unit | planned | C3 |
| O3 | FR-003 | Model, agent, and count change only the named group; short and long forms match | integration | planned | C4 |
| O4 | FR-004, spec US1 | A default write reaches every worktree of the clone, and no other clone | end-to-end | planned | C5 |
| O5 | FR-005 | Branch wins over clone, which wins over `wfctl.json` | unit | planned | C3 |
| O6 | FR-006 | The agent is inferred from the model; a count on a mixed group without `-a` is refused and names the agents | unit | planned | C6 |
| O7 | FR-007 | `--unset` removes what the command names at its scope, and with no group clears that scope | integration | planned | C7 |
| O8 | FR-008 | `--rounds` and a Codex model are refused, naming the trunk setting | integration | planned | C8 |
| O9 | FR-009 | `config review`, `review groups`, and `review start` name the same reviewers | integration | planned | C9 |
| O10 | FR-010, record local-review-overrides | A start that uses an override prints a `⚠` line and stores it in the run record; one without prints neither | integration | planned | C10 |
| O11 | FR-011 | The run record and start output name each reviewer's requested model | integration | planned | C10 |
| O12 | FR-011 | A reviewer is started with the requested model | walkthrough | planned | C11 |
| O13 | FR-012, record threat model E1-E5 | A write is refused in auto mode, behind `env` or `uv run`, with stacked short flags, from Bob Shell, and from Codex | unit | planned | C12, C13 |
| O14 | FR-012 | A plain write in default, accept-edits, or plan mode asks the user, and is refused in any other mode or with none | unit | planned | C12 |
| O15 | record L1, L2 | A read, and text that only names the command, go through with no prompt | unit | planned | C14 |
| O16 | FR-013, record T1 | A shell command writing the override file is refused, from the main checkout too | unit | planned | C15 |
| O17 | FR-014 | CI and the guard require the same groups with an override as without | integration | planned | C16 |
| O18 | FR-015 | `--help` lists each option, its default, scopes, and refused settings | integration | planned | C17 |
| O19 | FR-016 | The reference documents the command and how to restore the panel | walkthrough | planned | C18 |
| O20 | spec edge 1 | A write with no group is refused and lists the groups | integration | planned | C19 |
| O21 | spec edge 2 | `-l` with `-b` is refused | unit | planned | C19 |
| O22 | spec edges 3, 4 | A group can't reach zero reviewers or pass the count limit | unit | planned | C20, C27 |
| O23 | spec edges 5, 6 | An unknown group, agent, or model, or an agent with no trunk command, is refused and nothing is written | integration | planned | C21 |
| O24 | spec edges 7, 8 | An unreadable override file, or one naming a missing group, stops `review start` with no run written, and the command it names removes a stale entry | integration | planned | C22, C28 |
| O25 | spec edge 10 | A later override change leaves an earlier run record unchanged | integration | planned | C10 |
| O26 | SC-004 | With no override file, the panel and output match the current behavior | integration | reused | C23 |
| O27 | FR-017; E2 answered (maintainer, clarify session 2026-12-12) | With completion installed, Tab completes the group name of `wfctl config review` | integration | planned | C24 |
| O28 | spec edge 11 | A write adding an agent the group doesn't have, with no `-c`, is refused and asks for a count, whether `-a` or `-m` names the agent; nothing is written | integration | planned | C25 |
| O29 | record agent-facts-stay-per-context | The reviewer-model table has an entry for every agent `install-skills` knows | unit | planned | C26 |
| O30 | FR-012, spec edge 14 | A write is refused under Claude Code without the guard hook and from a shell with no terminal, works from a plain terminal, and writes nothing when refused | integration | planned | C29 |
| O31 | spec edge 13 | A model-only override for an agent the group lacks stops `review start` and names the removal command | integration | planned | C30 |
| O32 | spec edge 12 | `-b` on a detached HEAD, `-a` with nothing to change, and `-u` with `-m` or `-c` are refused and write nothing | integration | planned | C31 |
| O33 | FR-010, SC-003, contracts `wfctl review start` | A start under a count, dropped-agent, or added-agent override prints its `⚠` line with the removal command, and stores it in the run record | integration | planned | C32 |
| O34 | contracts write output | A write prints what changed and the command that undoes it, and says so when a branch override hides a value written for the clone | integration | planned | C33 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: `config review` lists every group and its reviewers | O1 | yes |
| C2 | new: a read leaves the override file absent and prompts nothing | O1 | yes |
| C3 | new: decision table over branch, clone, and committed values, with origins | O2, O5 | yes |
| C4 | new: set model, agent, and count with long and short flags | O3 | yes |
| C5 | new: main checkout, two linked worktrees, and an unrelated clone: set, override on a branch, unset both | O4 | yes |
| C6 | new: agent inference, and count on a mixed group | O6 | yes |
| C7 | new: unset by group, by scope, and with no group | O7 | yes |
| C8 | new: rounds and Codex model refused | O8 | yes |
| C9 | new: the three commands print the same roster under an override | O9 | yes |
| C10 | new: warning and requested model in output and run record, unchanged after a later override | O10, O11, O25 | yes |
| C11 | walkthrough: set a Sonnet override, run a real review, check each helper's model in its log | O12 | |
| C12 | new: guard decision over mode and spelling: ask in default, accept-edits, and plan mode; refuse every other mode, a missing mode, and every other form | O13, O14 | yes |
| C13 | new: the command refuses a write under Codex and Bob Shell markers | O13 | yes |
| C14 | new: reads and quoted mentions pass the guard | O15 | |
| C15 | new: redirect, `tee`, `cp`, `rm`, `sed -i`, and `mv` on the override file, with a quoted target, an absolute path from a linked worktree, and `cd .git` then `wfctl/config.json`, plus writes that name only the folder: `rm -rf .git/wfctl`, `mv .git/wfctl /tmp/x`, and `cp -r /tmp/seed/. .git/wfctl/` | O16 | yes |
| C16 | new: required groups unchanged with an override present | O17 | |
| C17 | new: help text lists options, scopes, and refusals | O18 | yes |
| C18 | walkthrough: follow the documented restore steps | O19 | |
| C19 | new: missing group, and `-l -b` together | O20, O21 | yes |
| C20 | new: counts 0, 1, the limit, and one past it | O22 | yes |
| C21 | new: unknown group, agent, model, and an agent with no trunk command; file unchanged | O23 | yes |
| C22 | new: empty, malformed, wrong-typed, and stale override files | O24 | yes |
| C23 | tests/test_review_cli.py, existing tests run unchanged | O26 | |
| C24 | new: completion for the group argument offers the configured group names | O27 | yes |
| C25 | new: `-a codex` on a Claude group, `-a claude` and `-m sonnet` on a Codex group, each without `-c`; file unchanged | O28 | yes |
| C26 | new: every install agent has a reviewer-model entry | O29 | yes |
| C27 | new: a stored override that now gives 0, and then 21, reviewers stops `review start` with no run written | O22 | yes |
| C28 | new: a stale override stops `review start`, running the command it names clears the entry, and the start then works | O24 | yes |
| C29 | new: a write with no guard hook, with no terminal, and from a plain terminal | O30 | yes |
| C30 | new: a model-only override for an absent agent stops `review start` | O31 | yes |
| C31 | new: detached HEAD with `-b`, `-a` alone, and `-u` with `-m` or `-c`; file unchanged | O32 | yes |
| C32 | new: a lowered count, a dropped agent, and an added agent, each checking the line and the run record | O33 | yes |
| C33 | new: write output for a clone and a branch write, and a clone write hidden by a branch override | O34 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C12, C14, C15 |
| P2 silence reads as success | C22 |
| P3 presence stands in for a condition | C22: an empty file |
| P4 two components disagree | C9 |
| P5 gate trusts what the gated actor can change | C12, C15. An edit through a file tool is accepted by the record (T2), and C10 shows it |
| P6 fallback inherits the wrong state | C22: no fallback to the committed panel. C5: another clone |
| P7 a shipped step can't be invoked | C11, C18 |
| P8 second host behaves like the first | C13 |
| P9 install leaves state behind | no: the override file is not installed by wfctl |
| P10 wrong value crashes | C22 |
| P11 instructions contradict the code | C18 |

## Escalations

- E1  No input says what `-b` does on a detached HEAD. Decides: maintainer. Held: refused. Spec edge 12 now states it, as the agent's choice under auto-approve, and O32 tests it.
- E2  The issue marks shell completion as "should", and the spec drops it. Decides: maintainer. Held: not built.
- E3  No input says what a write with `-a` alone does, or `-u` with `-m` or `-c`. Decides: maintainer. Held: refused. Spec edge 12 now states it, as the agent's choice under auto-approve, and O32 tests it.

## Assumptions

- Claude Code accepts a model name when the coordinating agent starts a helper.
- The guard's permission mode values are the ones it already reads for spec root pushes.

## Completion criteria

Every `planned` case passes, both walkthroughs are run, and E1 and E2 are answered.

## Assessment

Verdict: gaps

- TR-007 (MAJOR) The guard cases name no write spellings or chained forms.
- TR-008 (MAJOR) The guard is tested at unit level only, so the hook's early exits go untested.
- TR-010 (MAJOR) C6, C8, C19, and C20 don't assert that nothing was written.
- TR-011 (MAJOR) No case runs `--show-origin` or a one-group read through the command.
- TR-012 (MAJOR) Precedence per field and per agent across scopes isn't tested.
- TR-013 (MAJOR) `--unset -a` has no case.
- TR-014 (MAJOR) No case drops one agent from a mixed group with `-c 0`.
- TR-015 (MAJOR) No case adds an agent successfully, with its command from the trunk.
- TR-016 (MAJOR) An unreadable file is tested on `review start` only.
- TR-017 (MAJOR) `relay` isn't tested against the overridden panel.
- TR-018 (MINOR) C14 lacks a read of the override file.
- TR-019 (MINOR) C2 doesn't check that a read leaves an existing file unchanged.
- TR-020 (MINOR) Completion criteria omit E3 and the validation checks.
- TR-021 (MINOR) C23 names a file and not a test.
- TR-022 (MINOR) C24 omits the default groups.
- TR-023 (MINOR) C17 doesn't assert why a setting is refused.
- TR-026 (MAJOR) No case refuses `-l` or `-b` alone.
- TR-027 (MAJOR) No case covers a coordinator that can't set a reviewer's model.
- TR-028 (MINOR) E2 still holds completion as not built, though O27 plans it.
- TR-029 (MAJOR) No case checks the `⚠` line or its removal command for a branch override.

Reviewed: test-plan.md (planned part) 1d8fddbbb0a7a4f71a0394d35883c664d4b79f25 on 2026-12-12T13:19Z

## Open clarifications

- E2 answered: maintainer: Tab completes the group name of `wfctl config review` (Andre, clarify session 2026-12-12)

## Implementation

### Case evidence

The test-only commits are `cc5812f4` (overrides), `ad25a5b3` (command), and `66b15da1` (guard). No failure line was recorded when they were made, and the host refused both a replay and a read of the earlier session logs. Rows marked `no line` were committed before their code. escalated: is a test-first commit enough evidence without the failure line? Decides: maintainer.

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_config_review_cli.py::test_a_read_lists_every_group_and_writes_nothing, ::test_a_read_of_one_group_shows_only_that_group | at ad25a5b3, no line; passes at 10cc93cd |
| C2 | tests/test_config_review_cli.py::test_a_read_lists_every_group_and_writes_nothing | at ad25a5b3, no line; passes at 10cc93cd |
| C3 | tests/test_overrides.py::test_branch_beats_clone_beats_committed_for_each_field, ::test_two_agents_at_different_scopes_both_apply | at cc5812f4, no line; passes at 10cc93cd |
| C4 | tests/test_config_review_cli.py::test_a_write_says_what_changed_and_how_to_undo_it | at ad25a5b3, no line; passes at 10cc93cd |
| C5 | tests/test_config_review_cli.py::test_a_default_write_reaches_every_worktree_and_no_other_clone | at ad25a5b3, no line; passes at 10cc93cd |
| C6 | tests/test_config_review_cli.py::test_a_count_on_a_mixed_group_needs_an_agent | at ad25a5b3, no line; passes at 10cc93cd |
| C7 | tests/test_config_review_cli.py::test_unset_removes_only_the_group_at_its_scope, ::test_unset_with_an_agent_removes_that_agent_only, ::test_unset_with_no_group_clears_the_scope | at ad25a5b3, no line; passes at 10cc93cd |
| C8 | tests/test_config_review_cli.py::test_a_refused_write_names_the_fix_and_changes_nothing | at ad25a5b3, no line; passes at 10cc93cd |
| C9 | tests/test_config_review_cli.py::test_review_groups_and_relay_use_the_applied_panel | at ad25a5b3, no line; passes at 10cc93cd |
| C10 | tests/test_config_review_cli.py::test_start_runs_the_applied_panel_and_records_it, ::test_start_without_an_override_prints_and_records_neither | at ad25a5b3, no line; 1aa4772c narrowed the no-override assertion from "override" to " override)", since the test's temp path holds the word; passes at 10cc93cd |
| C11 | walkthrough | pending: not run yet |
| C12 | tests/test_config_review_guard.py::test_a_plain_write_asks_the_user, ::test_a_write_is_refused_where_nobody_would_be_asked, ::test_every_other_form_of_a_write_is_refused | at 66b15da1, no line; changed for O14 in c825baf2, where a quoted word and `--show-origin -c 1` moved from refused to asks; passes at 10cc93cd |
| C13 | tests/test_config_review_cli.py::test_codex_and_bob_shell_cannot_write | at ad25a5b3, no line; passes at 10cc93cd |
| C14 | tests/test_config_review_guard.py::test_a_read_or_a_mention_runs_with_no_prompt, ::test_a_read_of_the_override_file_runs | can't fail before, since the guard already let reads through; passes at 10cc93cd |
| C15 | tests/test_config_review_guard.py::test_a_shell_write_to_the_override_file_is_refused, ::test_an_absolute_path_to_the_file_is_refused | at 66b15da1, no line; passes at 10cc93cd |
| C16 | tests/test_config_review_cli.py::test_an_override_does_not_change_which_groups_are_required | can't fail before, since the required groups don't change; passes at 10cc93cd |
| C17 | tests/test_config_review_cli.py::test_help_names_every_option_and_what_is_refused | at ad25a5b3, no line; passes at 10cc93cd |
| C18 | walkthrough | pending: not run yet |
| C19 | tests/test_config_review_cli.py::test_a_refused_write_names_the_fix_and_changes_nothing | at ad25a5b3, no line; passes at 10cc93cd |
| C20 | tests/test_overrides.py::test_a_stored_override_must_leave_between_1_and_20_reviewers | at cc5812f4, no line; passes at 10cc93cd |
| C21 | tests/test_config_review_cli.py::test_a_refused_write_names_the_fix_and_changes_nothing, ::test_a_command_only_the_branch_declares_is_refused | at ad25a5b3, no line; passes at 10cc93cd |
| C22 | tests/test_overrides.py::test_a_file_wfctl_cannot_read_raises_and_names_the_path, tests/test_config_review_cli.py::test_an_unreadable_file_stops_every_command_and_names_it | at cc5812f4 and ad25a5b3, no line; passes at 10cc93cd |
| C23 | tests/test_review_cli.py | reused, unchanged; passes at cc8326fa |
| C24 | tests/test_config_review_cli.py::test_tab_completes_the_group_name | at ad25a5b3, no line; 1aa4772c switched to typer's completion class, same assertion; passes at 10cc93cd |
| C25 | tests/test_config_review_cli.py::test_a_new_agent_needs_a_count | at ad25a5b3, no line; passes at 10cc93cd |
| C26 | tests/test_overrides.py::test_every_installable_agent_has_a_reviewer_model_entry | at cc5812f4, no line; passes at 10cc93cd |
| C27 | tests/test_config_review_cli.py::test_a_stored_count_that_no_longer_fits_stops_the_start | at ad25a5b3, no line; passes at 10cc93cd |
| C28 | tests/test_config_review_cli.py::test_the_command_a_stale_entry_names_removes_it | at ad25a5b3, no line; passes at 10cc93cd |
| C29 | tests/test_config_review_cli.py::test_a_shell_with_no_terminal_cannot_write, ::test_claude_code_writes_with_the_guard_and_not_without_it | at ad25a5b3, no line; passes at 10cc93cd |
| C30 | tests/test_overrides.py::test_a_model_only_override_for_an_absent_agent_is_a_problem | at cc5812f4, no line; passes at 10cc93cd |
| C31 | tests/test_config_review_cli.py::test_a_write_on_a_detached_head_cant_be_for_the_branch, ::test_a_refused_write_names_the_fix_and_changes_nothing | at ad25a5b3, no line; passes at 10cc93cd |
| C32 | tests/test_config_review_cli.py::test_start_says_each_kind_of_override | at ad25a5b3, no line; passes at 10cc93cd |
| C33 | tests/test_config_review_cli.py::test_a_write_says_what_changed_and_how_to_undo_it, ::test_a_write_hidden_by_a_branch_override_says_so | at ad25a5b3, no line; passes at 10cc93cd |
| C34 | tests/test_overrides.py::test_a_misshapen_scope_says_what_is_wrong_with_it, ::test_a_file_that_is_not_text_cannot_be_read, ::test_outside_a_repository_there_is_no_override_file | supplemental for O24; can't fail before, added after the code; passes at 10cc93cd |
| C35 | tests/test_config_review_cli.py::test_an_unset_that_names_nothing_usable_is_refused, ::test_unsetting_what_was_never_set_says_so, ::test_unsetting_an_agent_with_no_override_leaves_the_others | supplemental for O7; can't fail before, added after the code; passes at 10cc93cd |
| C36 | tests/test_config_review_cli.py::test_reading_an_unknown_group_lists_the_groups, ::test_a_read_shows_the_panel_and_then_what_is_wrong_with_it, ::test_tab_offers_the_default_groups_when_the_config_is_broken | supplemental for O1, O24, O27; can't fail before, added after the code; passes at 10cc93cd |
| C37 | tests/test_config_review_guard.py::test_a_write_in_a_command_the_guard_cant_parse_is_refused, ::test_a_heredoc_that_writes_another_file_runs, ::test_a_guard_that_fails_to_read_a_command_refuses_it | supplemental for O13, O15, O16; can't fail before, added after the code; passes at 10cc93cd |

### Gaps

Branch coverage of the changed lines, from `tests/test_overrides.py`, `test_config_review_cli.py`, `test_config_review_guard.py`, `test_review_cli.py`, and `test_guard_entry.py`.

| Gap | Choice |
| --- | --- |
| `_overrides.py`: misshapen, unreadable, and no-repository cases | C34 |
| `_overrides.py`: unsets that name nothing | C35 |
| `cli.py`: unknown group and problems on a read, completion with a broken config | C36 |
| `_review_gate.py` and `guard/_hook.py`: heredoc, unparsable, deeply nested, and failing reads | C37 |
| `_prompted.py` lines 89 and 99: a Codex marker in `claude_code_shell` and `bob_host` | no test added: the change only renamed `_codex_shell` to `codex_shell` |

Refactor pass: no moves. The diff had no candidate worth a structural change.
