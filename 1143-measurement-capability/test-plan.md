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
| O24 | SC-006 | Totals on one real session are compared with the agent's own, and differences are explained | walkthrough | planned | C27 |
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
| C27 | walkthrough: measure one real session and compare with the agent's totals | O24 | |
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

Pending: implementation hasn't started.
