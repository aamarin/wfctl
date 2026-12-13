# Test plan: Delivery measurement as a tested wfctl command

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 64a33a1c5f79a1ce1eb8b8d5876021034e59841a |
| spec.md | b15a748e4464aec693306a606d3cf9e014200339 |
| measurement-contract.md | 4e40a61fd4a286b3c14d1926c16e71ceb094ff59 |
| issue #1143 | db5d4896221874c92667d60ce1d135f6424b0f87 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/measurement-evidence-kept-with-specs.md | 97e2865429261bd8c579c6a5a51719fd9c60eb18 |
| docs/architecture/design/1143-summary-derives-from-records.md | d3d2d4dd9e4bc957b7b0e1b77ae8a7330cbdeab8 |
| plan.md | 51543e9a27441cb0ff17ee5dac7eab3f572972fe |
| research.md | b037df1f75b4634beec8e9376dfd2645f952c563 |
| data-model.md | 1a41363f318e4381c105abafe65ba95e9c530d32 |
| quickstart.md | 354ec5d997d5240cd2d4a921b3945340d5b0e796 |
| contracts/cli.md | a4c362cc59960d5c13ce4c1e94c599beefe298ca |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters behavior and edits files under `wfctl/agents/`, so it claims no exemption. A failing test is committed before its code, and each changed skill or wrapper is exercised after `uv run wfctl install-skills`.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001 | `wfctl measure [branch]` defaults to the current branch and offers compact output, structured output, and recovery | integration | planned | C1 |
| O2 | FR-002, FR-003 | The three files are written to the branch's spec folder, and the report answers why, what was accomplished, and cost, in that order | integration | planned | C2 |
| O3 | FR-004, design record Decision | The summary rebuilt from the records alone has the same digest | unit | planned | C3 |
| O4 | FR-005, SC-004, data-model.md Records file | After collecting, deleting the logs, and collecting again, no record or total is lost. Collecting twice with the sources present adds no duplicate, and a run that completes between two collections replaces its earlier record | integration | planned | C4, C44, C45 |
| O5 | FR-006 | The summary reads only records, so records from a second reader give the same totals | unit | planned | C5 |
| O6 | FR-007, FR-008, SC-003 | Each value has a unit, source, availability, and attribution. A missing source gives an empty value with a reason, and a total with a gap is `partial` | unit | planned | C6, C7 |
| O7 | FR-009, SC-001 | Totals on the #1114 and #1115 fixtures match the current script's to the token | integration | planned | C8, C9 |
| O8 | FR-010 | Calls show their model, slots show the requested one, and a mismatch is listed only when both are known | unit | planned | C10 |
| O9 | FR-011 | The summary names the wfctl version, skill bundle hash, agent version, and trunk configuration, and a bundle that changed between collections is `partial` | unit | planned | C11 |
| O10 | FR-012 | Verify results, verdicts, sign-offs, and PR creation appear | integration | planned | C12 |
| O11 | FR-013, research.md R7 | Session start, session end, restart count, and outcome have values read from events, and the context split is `unavailable` with reason `not-attributable` | unit | planned | C13 |
| O12 | FR-014, FR-017 | Every review iteration is listed from the existing records, including an unfinished one and an interrupted plan review, and no new review record is written | integration | planned | C14, C15 |
| O13 | FR-015 | A run started with a reason saves it and the method versions, and a run without one reads `unavailable` | integration | planned | C16 |
| O14 | FR-016 | A plan review's scan section carries the reason, and the reader collects it | unit, walkthrough | planned | C17, C30 |
| O15 | FR-018, FR-019 | Nothing records who started a review, and no output labels an iteration, finding, or method as good or bad | unit | planned | C18 |
| O16 | FR-020, contracts/cli.md `wfctl measure` | On an unlabelled issue the three automatic commands collect nothing, and `wfctl measure` exits 0 and writes the three files with one `recovery` interval | integration | planned | C19 |
| O17 | FR-021 | With the label, review check, session end, and pre-open each add records | integration | planned | C20 |
| O18 | FR-022 | Collection makes no model call, commit, or push, and leaves gate results unchanged | integration | planned | C21 |
| O19 | FR-023 | A failed collection prints one warning, and the command's result is unchanged | integration | planned | C22 |
| O20 | FR-024, SC-005 | No message text, finding text, command line, path, credential, or relay reason reaches any file | integration | planned | C23 |
| O21 | measurement-contract.md, Availability and attribution | A reader refuses a schema number it doesn't know | unit | planned | C24 |
| O22 | User Story 4, measurement-contract.md Intervals | A recovered interval is marked as recovered, and a branch can hold several intervals | unit | planned | C25 |
| O23 | issue #1143 acceptance | The command works in a repository that isn't wfctl | integration | planned | C26 |
| O24 | SC-006 | Totals on one real session are compared with the current script's on the same logs, and differences are explained | walkthrough | planned | C27 |
| O25 | measurement-contract.md, Files | Logs that were never collected read as `unavailable`, not as 0 calls | unit | planned | C7 |
| O26 | testing policy | The changed skill and wrapper work on an installed tree, and `wfctl check config` passes | walkthrough | planned | C28, C30 |
| O27 | FR-025 | A run started with a count of findings earlier fixes caused shows it on the previous run, and without one it reads `unavailable`, never 0 | integration | planned | C31 |
| O28 | FR-023, E1 answered (maintainer, this session on 2026-12-12) | An unreadable tracker skips that collection with one warning | integration | planned | C22 |
| O29 | FR-005, E2 answered (maintainer, this session on 2026-12-12) | A damaged records line is kept, a warning prints, and totals read `partial` | unit | planned | C32 |
| O30 | FR-015, contracts/cli.md `wfctl review start`, E3 answered (maintainer, this session on 2026-12-12) | An unknown reason, a negative count, and a count that isn't a whole number are each refused with a non-zero exit, write no run folder, and leave the round count unchanged. An unknown reason names the allowed ones | unit | planned | C33 |
| O31 | research.md R2, `agent-facts-stay-per-context` | Every agent in the install's list has a reader entry | unit | planned | C34 |
| O32 | research.md R3, R4 | A reviewer's usage and requested model link to its slot from its report write and launch record, and a relayed report reads `unavailable` | unit | planned | C35 |
| O33 | research.md R5, contracts/cli.md | The GitHub backend prints label changes with times, and a backend without the verb warns and collects nothing automatically | integration | planned | C36 |
| O34 | research.md R6 | A branch claimed by an epic's folder writes to its own subfolder | unit | planned | C37 |
| O35 | FR-009, measurement-contract.md Time values | Agent time, review elapsed time, and waiting time each count what the contract lists and leave out what it lists | unit | planned | C38 |
| O36 | FR-009 | Tokens and agent time are broken down by role, stage, model, and review iteration, with compaction and measurement overhead each on its own row | unit | planned | C39 |
| O37 | spec.md User Story 1, measurement-contract.md Records | Prompts and compactions are counted, and a compaction with no recorded usage is counted with its tokens `unavailable` | unit | planned | C40 |
| O38 | FR-014, User Story 2, measurement-contract.md Review iterations | Each plan, testing, code, and security iteration shows what made it due, what changed, reviewers, tokens, time, findings by severity per report, corrections, and how it ended. A run that never completed has `unavailable` elapsed time, no claim is made about new or repeated findings, and a branch with no runs lists none | integration | planned | C41, C42, C43 |
| O39 | FR-001, measurement-contract.md Intervals | Only calls and events of the measured branch inside an interval are counted | integration | planned | C46 |
| O40 | FR-008, data-model.md Records file | An empty log reads `unavailable`, and a log with some unreadable lines reads `partial` | unit | planned | C7, C47 |
| O41 | contracts/cli.md `wfctl measure` | A second run by hand on an unlabelled branch counts calls made since the first | integration | planned | C48 |
| O42 | FR-020, FR-021, E4 answered (maintainer, this session on 2026-12-12) | After the label is removed the three automatic commands add nothing, earlier records stay, and a run by hand still works | integration | planned | C49 |
| O43 | FR-023, E5 answered (maintainer, this session on 2026-12-12) | A run by hand that can't read the label history exits 0, warns once, and uses the stored intervals, or one open `recovery` interval when there are none | integration | planned | C50 |
| O44 | E6 answered (maintainer, this session on 2026-12-12) | After `--recover` on an unlabelled branch, a run with no option counts the whole branch up to now, and no call twice | integration | planned | C51 |
| O45 | FR-008, plan.md Which calls belong to the branch | Lines with no `gitBranch` are not counted and make values `partial`, and a log folder with no line of the branch reads `unavailable` | unit | planned | C52 |
| O46 | spec.md User Story 2 scenario 1, plan.md Plan and testing review passes | Each plan and testing pass carries the method of its own time, and `unavailable` when no record is older than the pass | unit | planned | C53 |
| O47 | spec.md Edge Cases, FR-014, plan.md Plan and testing review passes | An interrupted pass is listed once as unrecorded with its own calls, and a pass collected before it finished is listed once after it. A finished testing review is listed once as recorded with no scan section, and a post-code testing reviewer isn't listed as a pass | integration | planned | C54, C55, C56, C57, C58, C59 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: the command's default branch, compact and structured output, and `--recover` | O1 | yes |
| C2 | new: the three files land in the spec folder, and the report's three answers are in order | O2 | yes |
| C3 | new: rebuild from records gives the same digest, twice | O3 | yes |
| C4 | new: a collection after the logs are removed keeps every record and total | O4 | yes |
| C5 | new: hand-written records under another agent name summarize the same way | O5 | yes |
| C6 | new: each value carries its four fields, and a total with a gap is partial | O6 | yes |
| C7 | new: never-collected, empty, and wholly unreadable logs give empty values with a reason, never 0 | O6, O25, O40 | yes |
| C8 | new: fixture transcripts shaped like #1114's match the script's totals | O7 | yes |
| C9 | new: fixture transcripts shaped like #1115's match the script's totals | O7 | yes |
| C10 | new: requested and observed models that match, differ, or have one unknown | O8 | yes |
| C11 | new: identity fields, and a bundle hash that changes between collections | O9 | yes |
| C12 | new: verify, verdict, sign-off, and PR events appear | O10 | yes |
| C13 | new: fixture events give session start, session end, restart count, and outcome their values, and the context split reads `not-attributable` | O11 | yes |
| C14 | new: completed, replaced, signed-off, and never-completed runs are all listed, and no review file changes | O12 | yes |
| C15 | new: an interrupted plan review shows as unrecorded and `inferred`, and an overwritten testing review as `partial` | O12 | yes |
| C16 | new: `review start` with and without a reason | O13 | yes |
| C17 | new: the reader takes the reason from a plan review scan section | O14 | yes |
| C18 | new: the command's flags and output hold no field for who asked and no quality label | O15 | yes |
| C19 | new: on an unlabelled issue the three commands write nothing, and `wfctl measure` exits 0 with three files and one `recovery` interval | O16 | yes |
| C20 | new: each of the three commands adds records for a labelled issue | O17 | yes |
| C21 | new: a collection with model, commit, and push calls trapped, and gate results compared | O18 | yes |
| C22 | new: an unreadable log, a tracker failure, and an unwritable folder each give one warning and the same exit code | O19 | yes |
| C23 | new: fixtures carrying each forbidden kind of content leave none of it in any file | O20 | yes |
| C24 | new: a summary with an unknown schema number is refused with a message | O21 | yes |
| C25 | new: a label removed and added again, plus a recovered range | O22 | yes |
| C26 | new: a run in a fixture repository with a different layout | O23 | yes |
| C27 | walkthrough: measure one real session and compare with the current script's totals | O24 | |
| C28 | walkthrough: `install-skills`, `doctor`, `check config`, then a review that passes a reason | O26 | |
| C30 | walkthrough: `/plan-review` writes the reason into its scan section | O14, O26 | |
| C31 | new: `review start` with and without the count, and a plan review scan line | O27 | yes |
| C32 | new: a damaged records line survives a collection, with a warning and partial totals | O29 | yes |
| C33 | new: an unknown reason, a negative count, and a non-number are each refused with a non-zero exit, no run folder, and the same round count, and the reason error names the allowed values | O30 | yes |
| C34 | new: an agent added without a reader entry fails | O31 | yes |
| C35 | new: fixture subagent logs with a report write, without one, and with no model named | O32 | yes |
| C36 | new: the label history verb, and a backend that lacks it | O33 | yes |
| C37 | new: two sub-issue branches of one epic keep separate files | O34 | yes |
| C38 | new: fixture turns, gaps, and a run with no completion give each time value by its definition | O35 | yes |
| C39 | new: fixture calls across roles, stages, models, and iterations, with a compaction and a measuring turn, give each breakdown and both separate rows | O36 | yes |
| C40 | new: prompts and compactions, one with no usage, are counted | O37 | yes |
| C41 | new: a plan, testing, code, and security iteration each carry every FR-014 field | O38 | yes |
| C42 | new: runs that are first, after new commits, after an unfinished run, and after a sign-off, ending completed, replaced, signed off, and never completed, read as such | O38 | yes |
| C43 | new: severity counts per report including a relayed one, no new or repeated claim, and an empty list for a branch with no runs | O38 | yes |
| C44 | new: a second collection with the sources present gives the same records and totals | O4 | yes |
| C45 | new: a run completes between two collections and its newer record replaces the older | O4 | yes |
| C46 | new: a second branch's events and its calls in the same log folder, one session file changing `gitBranch`, and calls before, between, after, and on interval boundaries, count only this branch's calls inside an interval | O39 | yes |
| C47 | new: a log with readable calls and unreadable lines gives `partial` values | O40 | yes |
| C48 | new: two runs by hand on an unlabelled branch with calls added between them, and the second counts them | O41 | yes |
| C49 | new: collect for a labelled issue, remove the label, add calls, run the three commands and then `wfctl measure` | O42 | yes |
| C50 | new: a run by hand with a failing tracker and with a backend that lacks the verb, each with and without stored `label` intervals | O43 | yes |
| C51 | new: `--recover` as the first run on an unlabelled branch, more calls, then a run with no option | O44 | yes |
| C52 | new: a log with some lines lacking `gitBranch`, and one with every line lacking it | O45 | yes |
| C53 | new: the bundle and the trunk's `wfctl.json` change between two passes, plus a pass older than every record | O46 | yes |
| C54 | new: an interrupted reviewer writes a report, a second run writes its report and the section, and both passes are listed with their own calls | O47 | yes |
| C55 | new: a collection between a report write and its section, and another after it, give one pass | O47 | yes |
| C56 | new: a reviewer subagent that read the skill file and wrote no report is listed as unrecorded | O47 | yes |
| C57 | new: on a branch with no plan review scan, a subagent and a session in place each write `testing-review.md` and then `test-plan.md`, and each is listed once as recorded, none as interrupted | O38, O47 | yes |
| C58 | new: a reviewer writes `testing-review.md` and never writes `test-plan.md`, and is listed once as unrecorded | O47 | yes |
| C59 | new: a post-code testing reviewer that read the skill file and wrote a run report is listed under its run slot only | O47 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C23: paths and credentials in quoted, relative, and home-shortened forms |
| P2 silence reads as success | C7, C22 |
| P3 presence stands in for the condition | C7: an empty log exists and still reads as unavailable. C47: a truncated log reads as partial |
| P4 two components disagree | C3, C8: the report and summary come from the same records, and match the script |
| P5 gate trusts an input the actor can change | no: collection gates nothing, and a reason an agent states is marked `stated` |
| P6 fallback inherits another's state | C46: another branch's logs and events aren't counted |
| P7 shipped step can't be invoked | C28, C30 |
| P8 second host behaves like the first | C5, C16: a host with no reader gets `unavailable`, and its review start still works |
| P9 install leaves state behind | C28 |
| P10 hand-edited value crashes | C22, C24: a malformed records line or summary gives a message, not a crash |
| P11 instructions contradict the code | C28, C30 |

## Escalations

- E1  No input says what a collection does for a labelled issue when the tracker can't be read and earlier records show it was enrolled. Decides: maintainer. Held: it warns and collects nothing.
- E2  No input says what a collection does with a records line it can't parse, though it must not drop records. Decides: maintainer. Held: it keeps the line, warns, and reports totals as `partial`.
- E3  No input says whether `review start` refuses an unknown reason or records it as `unavailable`. Decides: maintainer. Held: it refuses and names the allowed values.
- E4  The sources disagreed on collecting after the `measure` label is removed. Decides: maintainer. Held: nothing is collected automatically.
- E5  No input said what a run by hand does when the label history can't be read. Decides: maintainer. Held: it measures with a warning.
- E6  No input said what a run with no option covers after `--recover`. Decides: maintainer. Held: the whole branch up to now.

## Assumptions

- The #1114 and #1115 logs are gone, so their fixtures are built to the script's record shapes. C8 and C9 show that the command and the script agree, not that either matches the original sessions.
- Reviewer calls can be linked to their review slot from the launch description.
- No case needs #1159. Its values are tested as `unavailable`.
- The agent chose two outcomes under auto-approve, with no person asked: a run by hand on an unlabelled issue measures the branch up to now as a `recovery` interval, and a partly readable log reads `partial`. `contracts/cli.md` and `data-model.md` state them, and the maintainer checks them at the PR.

## Completion criteria

Every planned case passes under `wfctl verify`, the walkthroughs have run, and each escalation is answered or deferred to an issue.

## Assessment

Verdict: gaps

- TR-008 (MAJOR) C3 rebuilds while the other sources are still there.
- TR-010 (MAJOR) No case shows an observed zero reading as 0.
- TR-011 (MAJOR) Malformed scan lines, run.json fields, records, and label history have no case.
- TR-012 (MAJOR) No case reads a review run written before the new fields.
- TR-013 (MAJOR) No case measures on an agent with no reader.
- TR-014 (MAJOR) C21 doesn't put the spec folder inside the working tree.
- TR-015 (MAJOR) The limits the summary must state about itself have no obligation.
- TR-016 (MAJOR) Outside reviewers, ambiguous slot links, and model changes within a session have no case.
- TR-017 (MAJOR) The manual run's exit 1, bad recovery ranges, and compact line content have no case.
- TR-018 (MAJOR) The walkthroughs don't exercise the from-fixes instructions.
- TR-019 (MAJOR) C2 checks the report's order, not the content SC-002 requires.
- TR-020 (MINOR) C22 doesn't name O28.
- TR-021 (MINOR) The launch description assumption contradicts research R3.
- TR-023 (MAJOR) The script comparison covers totals, not the breakdowns.
- TR-024 (MAJOR) Plan review due values, what changed, and corrections have no asserted value.
- TR-032 (MAJOR) No case covers which log folders the reader reads.
- TR-034 (MAJOR) No case keeps a damaged log's partial values after the log is deleted.
- TR-036 (MAJOR) No case has two completed passes or a report write in its section's minute.
- TR-038 (MAJOR) The branch filter has no case for prompts, waits, or compactions.
- TR-039 (MAJOR) C49 doesn't say what the run by hand counts after the label is removed.
- TR-040 (MAJOR) C51 has no call before the recovered range.
- TR-041 (MAJOR) No case overlaps a label interval with a recovered range.
- TR-042 (MAJOR) No case has one writer write a testing report more than once.
- TR-043 (MAJOR) No case collects between a testing pass's two writes.
- TR-044 (MAJOR) No case shows an in-place pass's tokens reading `unavailable` instead of 0.
- TR-045 (MAJOR) No case has an interrupted post-code reviewer that wrote no report.
- TR-046 (MINOR) O38 doesn't list C57, which says it shows O38.

Reviewed: test-plan.md (planned part) c494654432fc4364072b22ad6607bf8e3fc060cd on 2026-12-12T18:16Z

## Open clarifications

- E1 answered: maintainer: warn and skip that collection (this session, 2026-12-12)
- E2 answered: maintainer: keep the line, warn, and report totals as partial (this session, 2026-12-12)
- E3 answered: maintainer: refuse and name the allowed values (this session, 2026-12-12)
- E4 answered: maintainer: removing the label stops automatic collection (this session, 2026-12-12)
- E5 answered: maintainer: a run by hand still measures, with a warning (this session, 2026-12-12)
- E6 answered: maintainer: a run with no option covers the whole branch up to now (this session, 2026-12-12)

## Implementation

Coverage: branch, `uv run pytest --cov=wfctl --cov-branch` on `tests/test_measure_*.py` and `tests/test_tracker.py`, read against `git diff -U0` of `wfctl/` from where the branch left `main`

Each failure below was replayed at the commit it names: that commit was exported with `git archive` and its tests were run there. A row marked "error" failed on a missing key, file, name, or option instead of an assertion about the behavior. The test-planning guide doesn't count that as evidence. So each such row, and each test that never failed before its code, names a fault: a patch that breaks the behavior the test checks. The `wfctl fault run` command applied it in a copy of the commit named and ran the tests there, and the test failed. `wfctl fault list` lists every fault this branch ran. Every test passes at 38e7d2be.

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_measure_cli.py::test_measure_defaults_to_the_current_branch_and_prints_compact_lines, ::test_json_prints_the_summary, ::test_recover_measures_only_the_range_and_marks_it_recovered, ::test_a_bad_range_is_refused_and_writes_nothing | failed at 94839395: `AssertionError: assert 'measured 7-measured (1 interval, open)' in ''`; the JSON test failed at 94839395 with an error, `JSONDecodeError: Expecting value`; the two `--recover` tests failed at 23175fb7 with an error, the usage message for an option that didn't exist yet; faults at 5400b00d fail the error tests: F25 prints only the values for `--json`, F26 ignores `--recover`, and F27 exits 0 on a bad range; the no-time-zone parameter can't fail before: the gap analysis added it at 63b5f0d8; passes at 38e7d2be |
| C2 | tests/test_measure_cli.py::test_the_report_answers_why_what_and_cost_in_that_order | failed at 94839395: `assert False`; passes at 38e7d2be |
| C3 | tests/test_measure_summary.py::test_the_summary_rebuilds_from_the_records_file_alone | failed at d584dde8 with an error, `KeyError: 'values'`; fault F15 at 5400b00d drops the last record from the records file, and the test fails; passes at 38e7d2be |
| C4 | tests/test_measure_records.py::test_a_collection_after_the_logs_are_gone_keeps_every_record | failed at ecd521c8: `AssertionError: assert [] == [('call', 'm1'), ('call', 'm2')]`; passes at 38e7d2be |
| C5 | tests/test_measure_summary.py::test_another_agents_records_are_summarized_the_same_way | failed at d584dde8 with an error, `KeyError: 'values'`; fault F16 at 5400b00d counts only Claude's source, and the test fails; passes at 38e7d2be |
| C6 | tests/test_measure_records.py::test_each_value_carries_unit_source_availability_and_attribution, ::test_a_total_with_a_gap_is_partial, ::test_a_total_of_nothing_measured_is_unavailable, ::test_an_observed_zero_is_measured | failed at ecd521c8: `AssertionError: assert {} == {'value': 3, ...}`; the other three failed at ecd521c8 with an error, `KeyError: 'value'`; faults at 5400b00d fail each error test: F3 drops a value's attribution, F4 leaves a total with a gap measured, F5 sums nothing to 0, and F6 reads an observed 0 as missing; passes at 38e7d2be |
| C7 | tests/test_measure_claude.py::test_logs_that_could_not_be_read_are_not_zero_usage, parameters never-collected, empty, all-unreadable | failed at 5bfaa9d7: `AssertionError: assert ('measured', None) == ('unavailable', 'no-log-of-branch')`; passes at 38e7d2be |
| C8 | tests/test_measure_claude.py::test_totals_match_the_script_on_the_same_logs[1114] | failed at 5bfaa9d7: `assert (0, 0, 0, 0, 0) == (3, 16, 22, 133, 51)`; passes at 38e7d2be |
| C9 | tests/test_measure_claude.py::test_totals_match_the_script_on_the_same_logs[1115] | failed at 5bfaa9d7: `assert (0, 0, 0, 0, 0) == (4, 5, 804, 46, 107)`; passes at 38e7d2be |
| C10 | tests/test_measure_claude.py::test_a_call_carries_its_model_and_the_one_requested | failed at 5bfaa9d7 with an error, `KeyError: 'r1'`; fault F1 at 5400b00d drops the requested model, and the test fails; the mismatch listing is C65; passes at 38e7d2be |
| C11 | tests/test_measure_summary.py::test_the_summary_names_the_method_and_marks_a_changed_bundle | failed at d584dde8 with an error, `KeyError: 'identity'`; fault F17 at 5400b00d never marks the bundle changed, and the test fails; passes at 38e7d2be |
| C12 | tests/test_measure_summary.py::test_the_outcome_lists_what_wfctl_recorded | failed at d584dde8 with an error, `KeyError: 'outcome'`; fault F18 at 5400b00d attributes every sign-off to a person, and the test fails; the test hands the summary a PR record, and C67 covers how the tracker's answer becomes one; passes at 38e7d2be |
| C13 | tests/test_measure_summary.py::test_session_start_end_and_restarts_have_values_and_context_is_unavailable | failed at d584dde8 with an error, `KeyError: 'values'`; fault F19 at 5400b00d takes the session's last event as its start, and the test fails; passes at 38e7d2be |
| C14 | tests/test_measure_reviews.py::test_every_run_is_listed_with_what_made_it_due_and_how_it_ended | failed at d947237c with an error, `KeyError: 'code 1'`; fault F11 at 5400b00d swaps what made two runs due, and the test fails; passes at 38e7d2be |
| C15 | tests/test_measure_reviews.py::test_an_interrupted_plan_review_is_listed_beside_the_one_that_finished | the plan half failed at d947237c: `AssertionError: assert [] == [('plan', 'a1', False), ('plan', 'a2', True)]`; passes at 38e7d2be. The testing half, an overwritten testing review read as `partial`, is not written: no test covers it, and no code marks it. Decides: maintainer, whether to build it or drop it from C15 |
| C16 | tests/test_measure_reviews.py::test_a_run_saves_why_it_was_started_and_the_method_it_ran_with, ::test_a_run_started_without_them_records_neither | failed at 14d434fe with an error, `KeyError: 'reason'`; the run without a reason passed at 14d434fe, since a run with nothing saved was already the old behavior; faults at 5400b00d fail both tests: F9 doesn't save the reason, and F10 saves an answer the run never got; passes at 38e7d2be |
| C17 | tests/test_measure_reviews.py::test_a_plan_scan_section_gives_its_reason_and_count | failed at d947237c with an error, `KeyError: 'ts'`; fault F13 at 5400b00d keeps any reason line in a scan section, and the test fails; passes at 38e7d2be |
| C18 | tests/test_measure_reviews.py::test_findings_are_counted_by_severity_for_each_report | one assertion checks that a review entry has no `new`, `repeated`, `quality`, or `asked_by` field. No test checks the command's flags or the compact lines for such a field. Not fully written. Decides: maintainer; passes at 38e7d2be |
| C19 | tests/test_measure_cli.py::test_an_unlabelled_branch_measured_by_hand_gets_a_recovery_interval, tests/test_measure_collect.py::test_nothing_is_collected_for_an_issue_that_never_had_the_label | the run by hand failed at 94839395 with an error, `FileNotFoundError` for a file not yet written; the three automatic commands passed at bb6cadb7, since collecting nothing was already the old behavior; faults fail both tests: F28 at 5400b00d opens no interval for a run by hand, and F32 at 538a044e collects without the label; passes at 38e7d2be |
| C20 | tests/test_measure_collect.py::test_each_command_collects_for_a_labelled_issue_and_says_nothing | failed at bb6cadb7: `AssertionError: assert set() == {'m1'}`, for each of review check, end, and pre-open; passes at 38e7d2be |
| C21 | tests/test_measure_collect.py::test_a_collection_commits_and_pushes_nothing_and_calls_no_model | failed at bb6cadb7 with an error, `AttributeError: module 'wfctl.evidence' has no attribute 'collect_if_enrolled'`; fault F33 at 538a044e runs `git commit --dry-run` during a collection, and the test fails; passes at 38e7d2be |
| C22 | tests/test_measure_collect.py::test_an_unreadable_label_history_skips_the_collection_with_one_warning, ::test_a_collection_that_cannot_write_warns_once | failed at bb6cadb7: an `AssertionError` showing the command's output with no warning, for each command; passes at 38e7d2be |
| C23 | tests/test_measure_cli.py::test_no_file_holds_a_message_a_command_or_a_path, tests/test_measure_summary.py::test_no_record_holds_a_command_or_a_reason_someone_typed | the CLI test failed at 94839395 with an error, `FileNotFoundError`; the summary test passed at d584dde8, since an empty summary holds no text; faults at 5400b00d fail both tests: F24 stores the command on a call, and F23 keeps an event's reason; passes at 38e7d2be |
| C24 | tests/test_measure_records.py::test_a_summary_with_an_unknown_schema_is_refused, ::test_a_records_file_of_a_newer_format_is_left_alone, tests/test_measure_cli.py::test_a_newer_records_file_is_refused_and_left_alone | failed at ecd521c8: `Failed: DID NOT RAISE UnknownFormat`, for both records tests; the CLI test failed at 94839395: `AssertionError`; passes at 38e7d2be |
| C25 | tests/test_measure_cli.py::test_recover_measures_only_the_range_and_marks_it_recovered, tests/test_measure_summary.py::test_a_call_inside_a_label_and_a_recovered_interval_counts_once_under_label | the CLI test failed at 23175fb7 with an error, the usage message for `--recover`; the summary test failed at 23175fb7 with an error, `KeyError: 'calls'`; faults at 5400b00d fail both tests: F26 ignores `--recover`, and F22 credits a call to the recovered interval before the label; passes at 38e7d2be |
| C26 | tests/test_measure_cli.py::test_an_unlabelled_branch_measured_by_hand_gets_a_recovery_interval | failed at 94839395 with an error, `FileNotFoundError`; fault F28 at 5400b00d opens no interval for a run by hand, and the test fails; passes at 38e7d2be |
| C27 | walkthrough at 1a43766f: `wfctl measure --recover` over this session, written to a scratch spec folder | The first run, at 64629d9e, counted all 42 of the session's calls as measuring and none as delivery. A background command's notice didn't start a turn, so the whole session was one turn, and that turn ran `wfctl measure`. C60 pins it, and 1a43766f fixed it: 28 calls and 7,084 output tokens moved to delivery. The turn that runs the measurement still counts as measuring, including any delivery work in it, as the rule says. On a subscription, Claude Code reports no totals to compare with, as the maintainer checked on 2026-12-12, so on 2026-12-13 the maintainer changed SC-006 to compare with the current script. At 5400b00d, `wfctl measure --recover` and the script read the same 24 hours of this branch's sessions and agreed on every total: 1,859 calls, 3,790 input, 8,560,289 cache write, 266,160,544 cache read, and 1,458,342 output tokens, and 2 compactions. They split the calls differently between delivery and measuring, 1,519 and 340 against 1,611 and 248. The command counts every call in a turn that runs a measurement as measuring, and it starts a turn at each background task notice, as the reader's docstring and C60 say. |
| C28 | walkthrough at 64629d9e | `uv run wfctl install-skills` for the base, claude, and codex layers, then `uv run wfctl doctor` reported all three current, and `uv run wfctl check config` passed. The review started with `--reason` and `--from-fixes` is still to run, at the review step |
| C30 | walkthrough | Not yet run. It needs one more `/plan-review` pass on this branch, which adds a section to its scan, and that section is what shows the `Reason` line |
| C31 | tests/test_measure_reviews.py::test_a_run_saves_why_it_was_started_and_the_method_it_ran_with, ::test_a_plan_scan_section_gives_its_reason_and_count | failed at 14d434fe with an error, `KeyError: 'reason'`, and at d947237c with an error, `KeyError: 'ts'`; faults at 5400b00d fail both tests: F9 doesn't save the reason, and F13 keeps any reason line in a scan section; passes at 38e7d2be |
| C32 | tests/test_measure_records.py::test_a_damaged_line_is_kept_and_reported | failed at ecd521c8: `AssertionError: assert [] == [('call', 'm1'), ('call', 'm2')]`; reused, changed for O29 at 63b5f0d8: it now also asserts that the totals read `partial`, which it didn't check before; passes at 38e7d2be |
| C33 | tests/test_measure_reviews.py::test_a_refused_value_writes_no_run_and_uses_no_round | failed at 14d434fe: `assert 0 != 0`, for an unknown reason and a negative count; the not-a-number parameter passed at 14d434fe, because the command-line parser already refused it; fault F38 at 538a044e lets `--from-fixes` take text and refuses only a leading minus, and the not-a-number parameter fails; passes at 38e7d2be |
| C34 | tests/test_measure_records.py::test_every_installable_agent_has_a_reader_entry | failed at ecd521c8: `AssertionError: assert set() == {'bob', 'claude', 'codex', 'copilot'}`; passes at 38e7d2be |
| C35 | tests/test_measure_reviews.py::test_a_reviewers_usage_links_to_its_slot_by_the_report_it_wrote | failed at d947237c: `AssertionError: assert [(None, None, ...)] == [('code', 2, 'c1'), ...]`; passes at 38e7d2be |
| C36 | tests/test_measure_collect.py::test_label_events_prints_each_change_to_the_named_label_with_its_time, ::test_label_events_fails_when_the_timeline_cannot_be_read, ::test_the_github_backend_declares_label_events, ::test_a_label_events_template_without_the_label_is_a_finding, and the no-verb parameters of ::test_an_unreadable_label_history_skips_the_collection_with_one_warning | failed at 7dbc4cdb: `assert False`, for the template finding; the print test failed with `assert 127 == 0`, a script that didn't exist yet; the backend test failed with an error, `KeyError: 'label-events'`; the failure test passed at 7dbc4cdb, since a missing script also fails; the no-verb parameters failed at bb6cadb7 with an `AssertionError`; faults at 538a044e fail the error tests and the one with no failure: F34 prints any label, F35 exits 0 when the timeline can't be read, and F36 drops the label from the verb; passes at 38e7d2be |
| C37 | tests/test_measure_cli.py::test_a_branch_an_epics_folder_claims_writes_to_its_own_subfolder | failed at 94839395: `AssertionError: assert False`; passes at 38e7d2be |
| C38 | tests/test_measure_summary.py::test_the_three_time_values_count_what_the_contract_lists | failed at d584dde8 with an error, `KeyError: 'values'`; fault F20 at 5400b00d counts an unfinished run as 0 seconds, and the test fails; passes at 38e7d2be |
| C39 | tests/test_measure_summary.py::test_tokens_break_down_with_compaction_and_measuring_apart, tests/test_measure_claude.py::test_only_a_turn_that_runs_a_measurement_is_overhead | the summary test failed at d584dde8 with an error, `KeyError: 'breakdowns'`; the reader test failed at 5bfaa9d7: `assert [] == [True, True]`; fault F21 at 5400b00d counts the measuring calls in the tables too, and the summary test fails; passes at 38e7d2be |
| C40 | tests/test_measure_claude.py::test_prompts_and_compactions_are_counted | failed at 5bfaa9d7: `assert [] == [(1, None), (2, 120.0)]`; passes at 38e7d2be |
| C41 | tests/test_measure_reviews.py::test_findings_are_counted_by_severity_for_each_report, ::test_a_plan_pass_counts_the_findings_its_section_left_open | the first failed at d947237c with an error, `ValueError: not enough values to unpack`; the second failed at 5fe746ed: `AssertionError: assert {} == {'blocker': 2, 'major': 5, 'minor': 0}`, and be1687d6 made it pass; fault F14 at 5400b00d counts only the first report's findings, and the first test fails; passes at 38e7d2be |
| C42 | tests/test_measure_reviews.py::test_every_run_is_listed_with_what_made_it_due_and_how_it_ended, ::test_a_signed_off_run_says_who_signed_off, ::test_a_plan_pass_after_an_interrupted_one_was_due_to_it | the first two failed at d947237c with an error, `KeyError: 'code 1'`; the third failed at 0b5ef4fc: `At index 2 diff: 'unavailable' != 'last run unfinished'`, and aeb1f582 made it pass; faults at 5400b00d fail the error tests: F11 swaps what made two runs due, and F12 attributes every sign-off to a person; passes at 38e7d2be |
| C43 | tests/test_measure_reviews.py::test_findings_are_counted_by_severity_for_each_report, ::test_a_plan_pass_counts_the_findings_its_section_left_open | as C41; passes at 38e7d2be |
| C44 | tests/test_measure_records.py::test_a_second_collection_adds_no_duplicate | failed at ecd521c8 with an error, `FileNotFoundError`; fault F7 at 5400b00d adds a new record on every read, and the test fails; passes at 38e7d2be |
| C45 | tests/test_measure_records.py::test_a_newer_read_replaces_the_earlier_record | failed at ecd521c8 with an error, `KeyError: ('review-run', 'code/1')`; fault F8 at 5400b00d blanks the earlier record's fields on a newer read, and the test fails; passes at 38e7d2be |
| C46 | tests/test_measure_claude.py::test_only_this_branchs_calls_are_read, ::test_a_time_counts_only_inside_an_interval | failed at 5bfaa9d7: `AssertionError: assert [] == ['mine']` and `assert [0, 1, 2, 3, 4, 5, ...] == [2, 3, 4, 8, 9]`; passes at 38e7d2be |
| C47 | tests/test_measure_claude.py::test_logs_that_could_not_be_read_are_not_zero_usage[some-unreadable], ::test_a_gap_stays_after_the_damaged_log_is_deleted | failed at 5bfaa9d7: `AssertionError: assert ('measured', None) == ('partial', 'unreadable-lines')`, for both; passes at 38e7d2be |
| C48 | tests/test_measure_cli.py::test_a_second_run_by_hand_counts_the_calls_made_since | failed at 94839395 with an error, `FileNotFoundError`; fault F29 at 5400b00d, which opens an interval of its own for each run by hand, survived, since both runs finished in the same second. 538a044e runs the second run an hour later, and F31 at 538a044e fails the test; passes at 38e7d2be |
| C49 | tests/test_measure_collect.py::test_removing_the_label_stops_collection_and_keeps_what_was_collected | failed at bb6cadb7 with an error, `FileNotFoundError`; fault F37 at 538a044e keeps collecting after the label is removed, and the test fails; passes at 38e7d2be |
| C50 | tests/test_measure_collect.py::test_a_run_by_hand_measures_without_the_label_history | failed at bb6cadb7: `assert 0 == 1`, for each of the four parameters; passes at 38e7d2be |
| C51 | tests/test_measure_cli.py::test_a_plain_run_after_recover_counts_the_whole_branch_once | failed at 23175fb7 with an error, the usage message for `--recover`; fault F30 at 5400b00d ends the open interval when a recovery runs, and the test fails; passes at 38e7d2be |
| C52 | tests/test_measure_claude.py::test_logs_that_could_not_be_read_are_not_zero_usage, parameters some-lines-without-branch and no-line-names-a-branch | failed at 5bfaa9d7: `AssertionError: assert ('measured', None) == ('partial', 'lines-without-branch')` and `== ('unavailable', 'no-log-of-branch')`; passes at 38e7d2be |
| C53 | tests/test_measure_reviews.py::test_each_pass_carries_the_method_of_its_own_time | failed at d947237c: `AssertionError: assert [] == [(None, None), ..., ('2.0', 'bbb')]`; passes at 38e7d2be |
| C54 | tests/test_measure_reviews.py::test_an_interrupted_plan_review_is_listed_beside_the_one_that_finished | as the plan half of C15; passes at 38e7d2be |
| C55 | tests/test_measure_reviews.py::test_a_pass_collected_before_it_finished_is_listed_once_after | failed at d947237c: `AssertionError: assert [] == [(True, 'satisfied')]`; passes at 38e7d2be |
| C56 | tests/test_measure_reviews.py::test_a_reviewer_that_wrote_no_report_is_listed_as_unrecorded | failed at d947237c: `AssertionError: assert [] == [('plan', 'a1', False)]`, and the same for testing; passes at 38e7d2be |
| C57 | tests/test_measure_reviews.py::test_a_testing_review_is_recorded_once_it_rewrote_the_assessment | failed at d947237c: `AssertionError: assert [] == [('testing', 'a1', True), ...]`; passes at 38e7d2be |
| C58 | tests/test_measure_reviews.py::test_a_testing_review_is_recorded_once_it_rewrote_the_assessment | as C57; passes at 38e7d2be |
| C59 | tests/test_measure_reviews.py::test_a_post_code_testing_reviewer_is_counted_under_its_run_only | passed at d947237c, the commit meant to show it failing, since the stub listed no pass at all; fault F40 at 538a044e drops the rule that keeps a reviewer who wrote into a run's folder out of the passes, and the test fails; passes at 38e7d2be |
| C60 | tests/test_measure_claude.py::test_a_background_task_notice_starts_a_turn_of_its_own, for O36 | found by the C27 walkthrough; failed at 93e56a7e: `assert [True, True] == [False, True]`, and 1a43766f made it pass; passes at 38e7d2be |
| C61 | tests/test_measure_claude.py::test_log_folders_are_the_branchs_worktree_and_the_main_checkout, for O23 | failed at 5bfaa9d7: `AssertionError: assert [] == [(PosixPath('...repo'), False)]`; written with the reader and given no case ID then; passes at 38e7d2be |
| C62 | tests/test_measure_claude.py::test_only_a_record_someone_sent_starts_a_turn, for O35 and O37 | can't fail before: the gap analysis added it at 3b521d3d, after the code; passes at 38e7d2be |
| C63 | tests/test_measure_claude.py::test_a_forked_sessions_copy_of_a_call_keeps_the_earliest, for O7 | can't fail before: the gap analysis added it at 3b521d3d; passes at 38e7d2be |
| C64 | tests/test_measure_claude.py::test_an_install_and_a_subagents_final_context_are_recorded, for O9 and O11 | can't fail before: the gap analysis added it at 3b521d3d; passes at 38e7d2be |
| C65 | tests/test_measure_summary.py::test_a_reviewer_on_another_model_than_the_one_asked_for_is_listed, for O8 | can't fail before: the gap analysis added it at 3b521d3d; passes at 38e7d2be |
| C66 | tests/test_measure_summary.py::test_after_a_review_starts_a_write_is_correction_and_a_read_is_review, for O36 | can't fail before: the gap analysis added it at 3b521d3d; passes at 38e7d2be |
| C67 | tests/test_measure_summary.py::test_the_open_pr_is_kept_by_number_alone, for O10 and O20 | can't fail before: the gap analysis added it at 3b521d3d; passes at 38e7d2be |
| C68 | tests/test_measure_reviews.py::test_a_plan_section_with_no_logged_write_is_a_recorded_pass, for O4 and O47 | can't fail before: the gap analysis added it at 63b5f0d8; passes at 38e7d2be |

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| G1 | wfctl/evidence/_measure/_claude.py `_sender`, each kind of user record | supplemental case C62 |
| G2 | wfctl/evidence/_measure/_claude.py:211, a forked session's earlier copy read second | supplemental case C63 |
| G3 | wfctl/evidence/_measure/_claude.py `_notices`, the install and final-context notices | supplemental case C64 |
| G4 | wfctl/evidence/_measure/_summary.py `_mismatches`, a slot on another model | supplemental case C65 |
| G5 | wfctl/evidence/_measure/_summary.py:169, the correction stage | supplemental case C66 |
| G6 | wfctl/evidence/_measure/_sources.py `pr_records`, the tracker's answer | supplemental case C67 |
| G7 | wfctl/evidence/_measure/_sources.py:208, a section with no write; :244, an install's version; _render.py:82 and :88, unavailable cells | supplemental case C68 |
| G8 | wfctl/evidence/_measure/_enrollment.py:69, a recovery time with no time zone | supplemental parameter of C1 |
| G9 | wfctl/evidence/_measure/_records.py:50, damaged records make totals partial | C32's test changed for O29 |
| G10 | wfctl/evidence/_measure/_claude.py:99, a subagent with no readable `.meta.json` | no test: the subagent is read with no description, the same as one whose description says nothing |
| G11 | wfctl/evidence/_measure/_claude.py:116, :120, :135, :247, :253, a line that isn't an object, has no timestamp, has no usage, or isn't a compaction | no test: each is skipped, and C7 and C47 already show that skipped lines are counted and make totals partial where they're unreadable |
| G12 | wfctl/evidence/_measure/_claude.py:147, a user record that starts no turn, read through a log | no test beyond C62, which checks the same decision on each kind of record |
| G13 | wfctl/evidence/_measure/_claude.py:174, a call with no message ID | no test: Claude Code gives every API response an ID, and the fallback keeps the call under its record's ID rather than dropping it |
| G14 | wfctl/evidence/_measure/_claude.py:256, a compaction record taken while the session was on another branch | escalated: no test, and C46 states the rule only for calls. Decides: maintainer, whether a compaction needs its own case |
| G15 | wfctl/evidence/_measure/_enrollment.py:44, a branch whose name has no issue key | no test: `wfctl start` refuses such a worktree, and the history reads empty |
| G16 | wfctl/evidence/_measure/_enrollment.py:80, an `unlabeled` line with no `labeled` before it | no test: GitHub's timeline never prints one, and the line is ignored |
| G17 | wfctl/evidence/_measure/_records.py:38, :73, :81, the plural warning, an empty file, and a blank line | no test: wording and blank input, with no figure at stake |
| G18 | wfctl/evidence/_measure/_records.py:122, `read_summary` returning a summary it accepts | no test: nothing in wfctl reads a summary back yet, and C24 tests the refusal it exists for |
| G19 | wfctl/evidence/_measure/_sources.py:29, :111, :114, an event or `run.json` that's malformed | no test: each is skipped. A hand-edited source is P10's family, and C22 and C24 cover it for the label history and the records file |
| G20 | wfctl/evidence/_measure/_sources.py:50 and :57, commits read from `origin/` when the local branch is gone, or from neither | escalated: no test, and no case states what a branch deleted locally reads. Decides: maintainer |
| G21 | wfctl/evidence/_measure/_sources.py:187, two passes of the same kind by one writer | no test: the second gets its timestamp added to its ID, so neither replaces the other |
| G22 | wfctl/evidence/_measure/_sources.py:258 - 261, `trunk_config_at` reading git | no test: C53 passes the lookup in, and the git call has the same shape as the one `extraction_record` makes |
| G23 | wfctl/evidence/_measure/_summary.py:117, :223, :246, a call with neither turn nor subagent, a call in no interval, and a repeated bundle hash | no test: none changes a figure. C46 shows that calls outside every interval aren't counted |
