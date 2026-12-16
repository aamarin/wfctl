# Test plan: Session start prints an index of the records

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | b8920c0744a4480ade5300cf10b6ad04777295e2 |
| spec.md | a56d443a4d525dab2263baaafd9195bf8419892c |
| plan.md | ce9e658866686df8b279d3810f48a6e108c6425b |
| research.md | ef5448641071b883809c70fc267cfb2b5a8e0842 |
| data-model.md | f39f6f20d1f8b20486fe3e7916ca336d62c0f8bb |
| quickstart.md | 42478db3478c21636ea15295a15646810366e521 |
| contracts/arch-context-index.md | 9f9abd95580892b7ea072d333482f0722a76109a |
| issue #1078 | b76500b0ebf82c7c0e3cfcde6d62c74e02f0d1ad |
| docs/architecture/session-start-loads-record-index.md | 614790a091c35bac9baaeb5aa4179e8a6a648693 |
| docs/architecture/branch-contexts-select-records.md | 06dd5c4d9c75c78add625ea1a7ec738b5b37c17c |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters behavior, so
each new case commits a failing test before the code that makes it pass. No
exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-003, US1 scenario 1 | With `--index`, a record with no `governs` field prints its decision in full | integration | planned | C1 |
| O2 | FR-004, US1 scenario 2 | With `--index`, a record whose `governs` field names only listed contexts prints one entry with its slug, its contexts, and its title, and not its decision | integration | planned | C1 |
| O3 | FR-003, US1 scenario 3 | With `--index`, a record whose `governs` field names something off the domain page prints its decision in full | integration | planned | C2 |
| O4 | FR-002, US1 scenario 4, SC-002 | For the same branch, the set of slugs `--index` prints equals the set the default form prints, when the branch lists no contexts, lists contexts, lists an unknown context, and with `--all` | integration | planned | C3 |
| O5 | FR-008 | In a repo whose domain page has no name list, `--index` prints the same output as the default form | integration | planned | C4 |
| O6 | FR-006, edge cases, spec Clarifications | When the full group has no records, its lead line, as the spec's Clarifications give it, doesn't print; when the index group has no records, neither lead line prints | integration | planned | C5 |
| O7 | FR-004, edge cases | A record with no `# ` heading still prints an entry, with its slug and contexts | integration | planned | C6 |
| O8 | FR-009, US2 | The default form of `wfctl arch context` prints as before | integration | reused | C7 |
| O9 | FR-007 | With `--index`, the header, footer, and `Views` block are the default form's | integration | planned | C3 |
| O10 | FR-005 | The predicate that decides "binds every change" is the one `select` uses to keep a record on every branch | unit | planned | C8 |
| O11 | FR-010, US3 | `start-session` step 2 runs `wfctl arch context --index` and says what the two forms mean | unit | planned | C9 |
| O12 | SC-003, issue #1078 | Given the same task, an agent given the `--index` output names the records it needs as often as one given the default output | walkthrough | planned | C10 |
| O13 | SC-001, issue #1078 | `--index` output on this repo is measured before and after, for a branch with no `design.md` and one listing contexts | walkthrough | planned | C11 |
| O14 | FR-006 | The index lead line names `wfctl arch context` as the command that prints an entry's decision | integration | planned | C5 |
| O15 | FR-001, FR-002 | `--index` combines with `--all` and splits every accepted record the same way | integration | planned | C3 |
| O16 | FR-011 | `docs/reference.md` describes `--index` | walkthrough | planned | C12 |
| O17 | FR-010, testing-policy (a `wfctl/agents/` change runs `uv run wfctl install-skills` and exercises what changed) | After `uv run wfctl install-skills --agent claude`, the installed `start-session` step 2 runs `wfctl arch context --index`, the command runs in this worktree, and the step's text matches what the command prints | walkthrough | planned | C13 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: tests/test_remaining_commands.py, `--index` prints a record with no `governs` in full and a governed one as an entry | O1, O2 | yes |
| C2 | new: tests/test_remaining_commands.py, `--index` prints a record naming an unknown context in full | O3 | yes |
| C3 | new: tests/test_remaining_commands.py, parametrized over unlisted, listed, unknown, and `--all`: the slugs and the non-record lines `--index` prints match the default form | O4, O9, O15 | yes |
| C4 | new: tests/test_remaining_commands.py, `--index` without a name list prints the same output as the default form | O5 | yes |
| C5 | new: tests/test_remaining_commands.py, `--index` with only governed records prints no "binds every change" lead line, and with only ungoverned records prints neither lead line; the index lead line names `wfctl arch context` | O6, O14 | yes |
| C6 | new: tests/test_remaining_commands.py, `--index` lists a governed record with no title by its slug | O7 | yes |
| C7 | tests/test_remaining_commands.py::test_arch_context_lists_only_accepted_records and the other `test_arch_context_*` tests in that file, unchanged | O8 | |
| C8 | new: tests/test_contexts.py, the new predicate agrees with `select` on a record set covering each `governs` case | O10 | yes |
| C9 | new: tests/test_start_session_commands.py, step 2 names `wfctl arch context --index` | O11 | yes |
| C10 | walkthrough: fresh agents get two historical tasks with each output and name the records that apply; compare the names | O12 | |
| C11 | walkthrough: run both forms on this branch before and after `design.md` lists contexts; record characters and estimated tokens | O13 | |
| C12 | walkthrough: read the `arch context` section of `docs/reference.md` against `wfctl arch context --help` | O16 | |
| C13 | walkthrough: run `uv run wfctl install-skills --agent claude`, read step 2 of `.claude/skills/start-session/SKILL.md`, run the command it names, and check each line the step says about the output against what printed | O17 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C9 checks the command line in the skill. No other check here matches text |
| P2 silence reads as success | C3: a record missing from the index would show as a slug set mismatch rather than as a shorter, passing output |
| P3 a count stands in for the condition | C3 compares the slug sets, not the counts |
| P4 two components compute the same fact and disagree | C8: the predicate and `select` are checked against each other |
| P5 a gate trusts an input the gated actor can change | no: the change adds no gate |
| P6 a fallback inherits state | C4: the no-name-list fallback prints the default form |
| P7 a shipped step can't be invoked | C9, and the existing `allowed-tools` test already grants `wfctl arch context*`, which covers `--index` |
| P8 a second host behaves like the first | no: the output is plain text that every host reads the same way |
| P9 install leaves state behind | no: the change installs nothing new; the skill edit ships through the usual install |
| P10 a malformed value crashes | C6 covers a record with no title. A malformed `governs` field is already read by `split_list` |
| P11 instructions contradict the code | C9, and C13, the `install-skills` walkthrough of `start-session` |

## Escalations

None.

## Assumptions

- The title is the first `# ` heading of the record's body outside a fence, as in every record on `main` today.
- `test_allowed_tools_keeps_what_the_skill_still_runs` continues to pass, since `wfctl arch context*` covers the new option.

## Completion criteria

Every `planned` case passes, each case marked `yes` was seen failing before its code, the walkthroughs C10 - C13 ran and their results are recorded under `Implementation`, and the full `wfctl verify` passes.

## Assessment

Verdict: gaps

- TR-002 (MAJOR) Order of entries within each group has no obligation or case.
- TR-003 (MAJOR) O2 and C1 don't pin the entry's exact shape.
- TR-004 (MAJOR) The "no accepted records" edge case has no case for `--index`.
- TR-005 (MAJOR) A mixed or empty `governs` field has no case.
- TR-006 (MAJOR) O13 states no threshold from SC-001.
- TR-007 (MINOR) P1 says no other check matches text, but C5 and C1 do.
- TR-008 (MINOR) A `# ` line inside a fence has no case.
- TR-009 (MAJOR) plan.md's escaping of record values and one-line lead line have no obligation or case.

Reviewed: test-plan.md (planned part) 37cea87d4e45796370b65b41411dbb039fe32b46 on 2026-12-13T20:26Z

## Open clarifications

None.

## Implementation

| Case | Evidence |
| --- | --- |
| C1 | `test_arch_context_index_prints_a_governed_record_as_one_entry`. Failed at beca7710 because `--index` was an unknown option, and was committed before its code. Passes at 918134ad. It also pins the exact entry shape (TR-003). |
| C2 | The same test, with the `typo` record naming `sesion-continuity`. Failed at beca7710, and passes at 918134ad. |
| C3 | `test_arch_context_index_prints_the_records_the_default_form_prints`, parametrized over `no-design`, `listed`, `unknown-context`, and `all`. It compares the slug sequence, so it also checks the order of entries within each group (TR-002), and it compares the header and footer. Failed at beca7710, and passes at 918134ad. |
| C4 | `test_arch_context_index_without_a_name_list_prints_the_default_form`. Failed at beca7710, and passes at 918134ad. |
| C5 | `test_arch_context_index_prints_a_lead_line_only_over_a_group_it_names` and `test_arch_context_index_prints_both_lead_lines_over_both_groups`. The second runs at `COLUMNS=200` and checks that the index lead line prints as one line (TR-009). Failed at beca7710, and passes at 918134ad. |
| C6 | `test_arch_context_index_lists_a_record_with_no_title_and_prints_brackets_literally`, which also checks that a bracketed title is escaped (TR-009). `test_arch_context_index_with_no_accepted_records_prints_the_empty_text` covers an empty arch root (TR-004). Failed at beca7710, and passes at 918134ad. |
| C7 | The existing `test_arch_context_*` tests pass unchanged at 918134ad. On this repo, `wfctl arch context` and `wfctl arch context --all` print byte-identical output before and after the change, checked with `cmp`. |
| C8 | `test_binds_every_change_is_true_only_where_select_keeps_a_record_on_every_branch` and `test_binds_every_change_holds_for_every_record_without_a_name_list`. They cover no `governs` field, a listed one, an unlisted one, an unknown one, and a mixed known and unknown field (TR-005). Failed at 99cb074a with `AttributeError: ... no attribute 'binds_every_change'`, a missing name rather than an assertion. That's the expected failure for a new function, and the test was committed before its code. Passes at bff85e5a. |
| C9 | `test_step_two_loads_the_record_index`. Failed at 88b1b577 on the assertion that step 2 names `wfctl arch context --index`. Passes at 82643510. |
| C10 | Four fresh Sonnet agents got two tasks, each with one form. Task A was the auto-continue Stop hook (#1009), and task B was a `--dry-run` option for `install-skills`. Both index agents named each task's central records: `stop-hook-continues-autonomous-run`, `autonomous-run-stop-condition`, `pipeline-state-is-one-payload`, and `approval-mode-is-stored-intent` for A, and `install-modes`, `layer-model`, `settings-edit-asks-first`, and `agent-facts-stay-per-context` for B. Both index agents ran `wfctl arch context --all` to read the decisions, as the lead line tells them to, and one also read a record file. The full-form agents ran no command. Each form missed some records. The index agents missed `settings-edit-asks-first` in task A, and the `design-method` process records that the pipeline steps load themselves. Index agent B also missed `no-hardcoded-agent` and `deletion-follows-recorded-files`, which print in full in both forms, so those misses come from agent variance and not from the index. |
| C11 | Measured on this branch, with 73 accepted records. For the record entries only, from the header to the footer: with no `design.md` (`--all`), 28,904 → 14,089 chars (about 7,200 → 3,500 tokens); with two contexts listed, 16,095 → 10,608 chars. For the whole output: 29,982 → 15,163 and 16,962 → 11,473 chars. Both forms print the same 73 and 44 slugs. |
| C12 | At a0a55470, `docs/reference.md` describes `--index` with an example entry, and the command table names it. I read it against `wfctl arch context --help`. The help text said the lead lines print when there are no index entries, which was wrong, and the same commit corrects it. |
| C13 | After `uv run wfctl install-skills --prune --yes --agent claude`, step 2 of `.claude/skills/start-session/SKILL.md` names `wfctl arch context --index`. Running it printed the full group under "Every record that binds every change prints in full:", then the index lead line naming `wfctl arch context`, then one entry per record with its contexts and title. Each line the step says about the output matches. |

### Review fixes

The code review found steps that never reloaded the decisions after the session start began loading the index. Each fix committed its failing test first: 7c25c5bc before 3edff822 (implement, and the `--index --all` lead line), 0a2d1a95 before 05ef669e (plan), and bd4f2150 before 61153759 (the reload moved into `reading-design-records`, with the grant on tasks). The exception is `test_a_restarted_implement_run_reads_the_records_before_it_goes_on`, which failed before 2a3f3603 and passes at cd68825c. Escalated: 2a3f3603 changed `wfctl/agents/` before its test, and the testing policy grants no exemption for a late case. Decides: maintainer.

### Gap analysis

I ran branch coverage over the four changed test files and compared it with the diff from `origin/main`. Every changed line in `wfctl/arch/_contexts.py`, `wfctl/arch/_records.py`, and `wfctl/cli.py` runs. The one partial branch is `cli.py` 2629 → 2648 in `_print_decision`, for a record with no decision text. That code moved unchanged out of `arch_context_cmd` and had the same gap before the move, so the gap isn't new. C11's measurement settles TR-006. C5 and the fenced-heading test in `tests/test_arch_records.py` (07a06fe3, passing at 6e7c049a) settle TR-007 and TR-008.

C11 meets SC-001, which asks for about 14,000 characters or fewer. The 14,089 measured here includes the two lead lines and this branch's own record, which `main` doesn't have yet.

### Refactor pass

The pass covered the branch's diff under `wfctl/`, and every candidate was skipped:

1. `binds_every_change` runs twice per record, once in each of the two comprehensions that split the selection. A single loop with two appends would read worse, and the cost is negligible at 73 records.
2. The tests repeat the two lead-line strings, because they pin the exact text.

No move was made.
