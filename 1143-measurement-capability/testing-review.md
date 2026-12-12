# Testing review: Delivery measurement as a tested wfctl command

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 4fb303800e3d95e7ade040ec806f4e9cc0b2568f | test plan |
| design.md | 64a33a1c5f79a1ce1eb8b8d5876021034e59841a | design |
| spec.md | 2045ef5f195d23763f1b6ca45a90f92d75ab2a18 | requirements |
| measurement-contract.md | 4e40a61fd4a286b3c14d1926c16e71ceb094ff59 | contract |
| issue #1143 | db5d4896221874c92667d60ce1d135f6424b0f87 | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/measurement-evidence-kept-with-specs.md | 97e2865429261bd8c579c6a5a51719fd9c60eb18 | proposed record |
| docs/architecture/design/1143-summary-derives-from-records.md | d3d2d4dd9e4bc957b7b0e1b77ae8a7330cbdeab8 | design record |
| plan.md | c52ae6fc9157a0eba8b5cc541e1d3f780dcb1043 | plan |
| research.md | cb40cafa7f374b751c5771adca17250b51771b93 | research |
| data-model.md | ee071630db03ca2f45a35300d4b215acb88289a0 | data model |
| quickstart.md | 354ec5d997d5240cd2d4a921b3945340d5b0e796 | validation steps |
| contracts/cli.md | 669dfd831e44a741d6025e986d1e2e65398170df | command contract |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 3732bccccefbabe148c8d1f985a42964e19b353b
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · BLOCKER · fixed

- About: O16, C19
- Evidence: test-plan.md § Obligations O16 said a manual run collects for an unlabelled issue, and contracts/cli.md said it prints "not enrolled".
- Why it matters: the two sources gave opposite results for the same run.
- Response: Fixed. contracts/cli.md now says a branch with no enrolled interval gets one `recovery` interval, and that a run by hand collects with or without the label. O16 and C19 state exit 0, three files, and that interval. test-plan.md § Assumptions says the agent chose this outcome under auto-approve. A narrower gap, the second run, is TR-022.
- Decides: maintainer

### TR-002 · BLOCKER · fixed

- About: O7, FR-009, User Story 1
- Evidence: test-plan.md had no obligation or case for the time values, the breakdowns, prompts, compactions, or the overhead rows.
- Why it matters: token totals alone passed.
- Response: Fixed by O35, O36, and O37 with C38, C39, and C40. The comparison with the script's summary is TR-023.

### TR-003 · BLOCKER · fixed

- About: O12, C14, FR-014, User Story 2
- Evidence: test-plan.md § Cases C14 checked only that review runs were listed.
- Why it matters: a list of bare run numbers passed.
- Response: Fixed by O38 with C41, C42, and C43. The values that still have no assertion are TR-024.

### TR-004 · BLOCKER · fixed

- About: O4, C4, FR-005
- Evidence: test-plan.md had no case that collected twice with the sources present.
- Why it matters: duplicated records and doubled totals passed.
- Response: Fixed by C44 and C45 under O4.

### TR-005 · BLOCKER · fixed

- About: O22, P6, C25, C26
- Evidence: test-plan.md § Failure families P6 cited cases that had no second branch and no call outside an interval.
- Why it matters: a reader that counts every call passed.
- Response: Fixed by O39 with C46, which P6 now cites.

### TR-006 · BLOCKER · fixed

- About: O11, C13, FR-013
- Evidence: test-plan.md § Cases C13 accepted "present or `unavailable` with a reason".
- Why it matters: a summary that reports every value `unavailable` passed.
- Response: Fixed. O11 and C13 require values from fixture events for session start, session end, restart count, and outcome, and `not-attributable` for the context split.

### TR-007 · BLOCKER · fixed

- About: O27, O30, C31, C33
- Evidence: test-plan.md had no case for a refused value writing no run, or for a negative count.
- Why it matters: a refused start could use a review round.
- Response: Fixed. O30 and C33 require exit 1, no run folder, and an unchanged round count for each refused value. The exit code for a non-number is TR-025.

### TR-008 · MAJOR · open

- About: O3, C3
- Evidence: test-plan.md § Cases C3 says "rebuild from records gives the same digest, twice". spec.md FR-004 says "rebuildable from the records alone", and the design record rejected reading review, event, and git data at summary time.
- Why it matters: a summary that reads `run.json`, the event log, or git at summary time gives the same digest while those are still there.
- Response: C3 rebuilds from a copy of the records file after removing the logs, the state folder, the review records, and the branch.

### TR-009 · BLOCKER · fixed

- About: P3, C7, O6
- Evidence: test-plan.md § Cases C7 had no empty or truncated log, and no source said what a partly readable log reads as.
- Why it matters: an empty log could read as a measured 0.
- Response: Fixed. C7 covers empty and wholly unreadable logs, data-model.md § Records file says a partly readable log reads `partial`, and O40 with C47 shows it. test-plan.md § Assumptions says the agent chose this outcome under auto-approve.
- Decides: maintainer

### TR-010 · MAJOR · open

- About: O6, O27, C6, C31
- Evidence: test-plan.md § Cases tests gaps (C6, C7, and C31's "with and without the count") and never an observed zero. Issue #1143 says "Zero is observed", and to "Mark each value as measured, estimated, unavailable, or zero".
- Why it matters: code that treats 0 as missing, such as `value or None`, reports a stated count of 0 as `unavailable`, and every case passes.
- Response: add `--from-fixes 0` and one other observed zero, such as a delivery with no compaction, and assert value 0 and not `unavailable`.

### TR-011 · MAJOR · open

- About: P10, C22, C24, C32
- Evidence: test-plan.md § Failure families P10 says "C22, C24: a malformed records line or summary gives a message, not a crash". C22 covers an unreadable log, a tracker failure, and an unwritable folder, and C24 covers an unknown schema number. data-model.md says a plan review line with a value that isn't allowed "reads `unavailable`", and no case shows it.
- Why it matters: a hand-edited scan line (`- From fixes: two`), a wrongly typed field in `run.json` or in a records line that parses as JSON, or label history output in another shape can crash a collection or be summed as 0.
- Response: cite C32 for the damaged records line, and add a case for bad scan lines, bad `run.json` fields, a records line missing `kind` or `id`, and bad `label-events` output.

### TR-012 · MAJOR · open

- About: O13, C16
- Evidence: test-plan.md § Cases C16 is "`review start` with and without a reason". data-model.md says "A run written before this has none of them, and each reads `unavailable`." No case reads a `run.json` without `reason`, `from_fixes`, and `method`.
- Why it matters: branches reviewed before this change hold such runs, and measuring one can crash.
- Response: add a fixture run in the current shape and assert that the three read `unavailable`.

### TR-013 · MAJOR · open

- About: P8
- Evidence: test-plan.md § Failure families P8 says "C5, C16: a host with no reader gets `unavailable`, and its review start still works". C5 summarizes hand-written records under another agent name, and C16 doesn't say which host it runs as. research.md R2 gives every other agent an entry with no reader.
- Why it matters: no case runs `wfctl measure` or an automatic collection on an agent with no reader, so it can crash or report 0.
- Response: add a case that measures as an agent with no reader and asserts that usage values are `unavailable` with a reason and the review records are still listed.

### TR-014 · MAJOR · open

- About: O18, C21, FR-022
- Evidence: test-plan.md § Cases C21 traps model, commit, and push calls and compares gate results, without saying where the spec folder is. spec.md FR-022 says collection "MUST NOT change any gate". The default spec folder is inside the working tree.
- Why it matters: files written at pre-open or at review check into a tracked or unignored spec folder change the tree that `verify` and pre-open read, and a fixture with the spec folder outside the repository never shows it.
- Response: C21 runs with the spec folder inside the fixture repository and asserts that the verify and pre-open results don't change.

### TR-015 · MAJOR · open

- About: Requirement coverage
- Evidence: test-plan.md § Obligations has no row for what the summary must say about its own limits. measurement-evidence-kept-with-specs.md says a repository whose spec folder isn't in its own Git repository "has no earlier versions, and the summary says so". measurement-contract.md § Validation says sessions outside the branch's worktree aren't collected "and the summary says so", and CI results, outside reviewers' usage, and money are "listed as `unavailable`".
- Why it matters: the summary can present partial data as complete, which issue #1143 rules out.
- Response: add an obligation and a case that assert each stated limit appears.

### TR-016 · MAJOR · open

- About: O8, O32, C10, C35
- Evidence: test-plan.md § Cases C35 covers "a report write, without one, and with no model named", and C10 covers requested against observed. measurement-contract.md § Models also requires "each change of observed model within a session, with its time", and `unavailable` for "an outside reviewer, or when the link is ambiguous".
- Why it matters: a slot can be given another subagent's tokens and model, and a mid-session model change can go unlisted.
- Response: add to C35 an outside reviewer and two subagents that write the same report, and to C10 a session whose model changes.

### TR-017 · MAJOR · open

- About: O1, C1
- Evidence: test-plan.md § Cases C1 is "default branch, compact and structured output, and `--recover`". contracts/cli.md also says exit 1 "with a message when they couldn't be" written, gives the compact lines' content, and takes `--recover START END` as ISO 8601 UTC. C22 shows that a failed automatic collection leaves the exit code unchanged, which is a different rule.
- Why it matters: a manual run that writes nothing can exit 0, and a bad or reversed recovery range can be accepted.
- Response: add cases for the manual run's exit 1 and for a malformed and a reversed range, and assert the compact lines' counts and unavailable list.

### TR-018 · MAJOR · open

- About: O26, C28, C30
- Evidence: test-plan.md § Cases C28 is "a review that passes a reason" and C30 is "`/plan-review` writes the reason into its scan section". plan.md changes `plan-review.md` to write "Reason and From fixes lines" and `fanning-out-code-review` to pass "`--reason` and `--from-fixes`". testing-policy.md asks the author to exercise what changed under `wfctl/agents/`.
- Why it matters: the from-fixes half of both instruction changes ships without being exercised.
- Response: C28 and C30 also check the from-fixes count in `run.json` and in the scan section, on a second run.

### TR-019 · MAJOR · open

- About: O2, C2, SC-002
- Evidence: test-plan.md § Cases C2 says "the report's three answers are in order". spec.md SC-002 says a reader "can answer why each review ran, what it reported, and what it cost from the measurement files alone", and FR-002 says the report is generated from the summary. No obligation traces SC-002.
- Why it matters: a report with the three headings and empty tables passes.
- Response: C2 asserts that the report shows each fixture run's reason, finding counts, tokens, and time, marks unavailable values, and renders from the summary alone.

### TR-020 · MINOR · open

- About: O28, C22
- Evidence: test-plan.md § Obligations O28 lists C22, and § Cases C22's `Shows` cell names only O19.
- Why it matters: a later edit to C22 can drop the tracker case unnoticed.
- Response: add O28 to C22's `Shows`.

### TR-021 · MINOR · open

- About: Assumptions
- Evidence: test-plan.md § Assumptions says reviewer calls "can be linked to their review slot from the launch description". research.md R3 links them by the report the subagent writes, and rejected "parsing the launch description".
- Why it matters: it points the implementer at the rejected method.
- Response: restate the assumption from R3.

### TR-022 · BLOCKER · fixed

- About: O16, C19, C44
- Evidence: test-plan.md § Obligations O16 expects one `recovery` interval from a manual run on an unlabelled issue, and § Cases C19 runs it once. contracts/cli.md says a run with no option collects "the current branch's enrolled intervals", and "A branch with no enrolled interval gets one `recovery` interval covering its evidence up to now". data-model.md stores an interval as an `enrollment` record with source `label` or `recovery`, identified by source and start. No source says whether the interval the first run stored counts as enrolled on the second run, or what a plain run covers after `--recover`.
- Why it matters: a command that keeps the first run's end passes C19 and C44, and every later `wfctl measure` on an unlabelled branch reports the totals as of the first run.
- Response: Fixed. contracts/cli.md now says the interval a run by hand creates is open (`end` null), so every later run by hand reads up to its own cutoff. O41 and C48 add calls between two runs by hand and require the second to count them. The narrower gap, a plain run after `--recover`, is TR-026.
- Decides: maintainer

### TR-023 · MAJOR · open

- About: O7, O36, C8, C9
- Evidence: test-plan.md § Cases C8 and C9 say fixtures "match the script's totals", and C39 uses new fixtures with no comparison to the script. Issue #1143 asks for "the same summaries as `1062-measure.py` version 2 for #1114's and #1115's branches". spec.md SC-001 names totals.
- Why it matters: a command that assigns calls to other roles or stages than the script gives the same totals, so the earlier baselines can't be compared by stage.
- Response: C8 and C9 also compare the breakdowns by role, stage, and model that the script's summary prints.

### TR-024 · MAJOR · open

- About: O38, C41, C42
- Evidence: test-plan.md § Cases C41 says each iteration kind "carry every FR-014 field", and C42 lists the due values "first, after new commits, after an unfinished run, and after a sign-off". measurement-contract.md § Review iterations gives a plan review "First, changed input, or unchanged", takes what changed from input IDs or from "Commits between the two heads", and counts corrections from "Commits before the next run".
- Why it matters: fields that are present but empty or `unavailable` pass C41, and no case shows a plan review due to a changed or unchanged input.
- Response: C41 asserts the values of what changed, corrections, and reviewers from the fixture, and C42 adds the changed-input and unchanged plan review passes.

### TR-025 · BLOCKER · fixed

- About: O30, C33
- Evidence: test-plan.md § Obligations O30 says "a count that isn't a number each exit 1". contracts/cli.md says only "A negative number exits 1" for `--from-fixes`, and the E3 answer in § Open clarifications is about refusing and naming allowed values. No source gives the exit code for a count that isn't a number. The earlier response to TR-007 asked for this outcome, which no source stated.
- Why it matters: C33 pins an exit code nobody decided, and an ordinary typed option that rejects the value with a usage error would fail it.
- Response: Fixed. contracts/cli.md now says a `--from-fixes` value that isn't a whole number is refused with a non-zero exit, and O30 and C33 require only a non-zero exit.
- Decides: maintainer

### TR-026 · BLOCKER · open

- About: O1, O41, C48, FR-001
- Evidence: test-plan.md § Obligations O41 says "A second run by hand on an unlabelled branch counts calls made since the first", and § Cases C48 uses two runs with no option. contracts/cli.md gives the open interval only to "A branch with no enrolled interval". measurement-contract.md § Records stores a `--recover` range as an `enrollment` record, while spec.md User Story 4 calls a recovered range one "that wasn't enrolled". No source says which applies when `--recover` is the first run on an unlabelled branch.
- Why it matters: a command that treats the recovered range as enrolled passes C48, and every later plain run reads only that closed range.
- Response: state what a plain run covers after `--recover`, and add a case that recovers a range, does more work, runs `wfctl measure`, and asserts the intervals and totals.
- Decides: maintainer

### TR-027 · BLOCKER · open

- About: O39, C46, P6
- Evidence: test-plan.md § Cases C46 uses "a second branch's logs and events" and doesn't say they share a log folder with the measured branch's. research.md R9 says "a directory can hold several branches' sessions over time" and rejects taking every call in the folder. plan.md § Which calls belong to the branch filters on each line's `gitBranch`.
- Why it matters: a reader that counts every call in the branch's folder passes C46 when the other branch's logs sit in another folder, and records are never dropped.
- Response: C46 puts both branches' lines in one log folder, including one session file that changes `gitBranch`, and asserts that only the measured branch's calls are counted.

### TR-028 · BLOCKER · open

- About: O6, O40, FR-008, SC-003
- Evidence: test-plan.md § Obligations and § Cases have no row for a log line without a `gitBranch`. plan.md § Which calls belong to the branch says such a line inside an interval "isn't counted, and the values it could have added to read `partial`". research.md R9 says older versions' logs aren't checked for the key.
- Why it matters: a reader that drops those lines and reports the rest as `measured`, or reports 0 when no line has the key, passes every case.
- Response: add a case with some lines, and then all lines, lacking `gitBranch`, and assert `partial` and then `unavailable`, never 0.

### TR-029 · BLOCKER · open

- About: O13, O38, C41, User Story 2 scenario 1
- Evidence: test-plan.md § Obligations O13 covers the method saved by `review start`, and O38 lists no method for an iteration. plan.md § Plan and testing review passes reads a pass's method from the latest `install` or `extraction` record before it and the trunk's last commit before it, marked `inferred`, or `unavailable`. spec.md User Story 2 asks for "the method versions in use when it started".
- Why it matters: a command that stamps every earlier plan or testing pass with today's versions passes every case.
- Response: add an obligation and a case that change the installed bundle and the trunk's `wfctl.json` between two passes, assert each pass's own values, and assert `unavailable` for a pass older than every record.

### TR-030 · BLOCKER · open

- About: O16, O17, O22, C19, C25
- Evidence: test-plan.md § Obligations O16 says "On an unlabelled issue the three automatic commands collect nothing", and no case collects after the label is removed. spec.md User Story 3 scenario 2 and FR-021 agree with O16. contracts/cli.md § Automatic collection says the three commands collect when the issue "has had the `measure` label".
- Why it matters: the two readings give opposite results once a user removes the label to opt out, and both pass C19, C20, and C25.
- Response: state whether collection continues after removal, and add a case that removes the label and runs the three commands.
- Decides: maintainer

### TR-031 · BLOCKER · open

- About: O1, O28, O33, C36
- Evidence: test-plan.md § Obligations O33 says a backend without the verb "warns and collects nothing automatically", and no obligation or case runs `wfctl measure` by hand when the label history can't be read. contracts/cli.md gives a run by hand the enrolled intervals, or a new open `recovery` interval when there are none, and doesn't say which applies when they can't be read. research.md R5 says only that `--recover` still works.
- Why it matters: a command can exit without measuring in a repository with no `label-events`, or add a permanent `recovery` interval over a labelled branch during a tracker outage, and every case passes.
- Response: state the outcome, and add a case for a plain run with a failing tracker and one with a backend that lacks the verb.
- Decides: maintainer

### TR-032 · MAJOR · open

- About: O39, C46, plan.md log folder lookup
- Evidence: test-plan.md § Cases has no case for where the reader looks. plan.md § Which calls belong to the branch says it reads the branch's worktree folder and the main checkout's, and for a branch with no worktree looks at a sibling path and marks what it finds `inferred`.
- Why it matters: a reader that looks only in the current directory's folder misses the main checkout's sessions and a removed worktree's, and reports a lower total.
- Response: add a case with calls in both folders, and one with the worktree removed that asserts `inferred`.

### TR-033 · MAJOR · open

- About: O38, C15, C30, C41
- Evidence: test-plan.md § Cases C41 gives "a plan, testing, code, and security iteration", one of each. plan.md § Plan and testing review passes links a reviewer to the first scan section stamped at or after its report write, and research.md R10 says that link isn't verified on these two files. The scan's headings are stamped to the minute.
- Why it matters: a link that gives every plan reviewer to one pass passes C41, and a write in the same minute as its section can fall to the next pass or read as interrupted.
- Response: add two plan passes with their own reviewers, one write in the section's minute, and assert each pass's tokens. C30 also checks that the real reviewer's write was linked.

### TR-034 · MAJOR · open

- About: O4, O40, C4, C47
- Evidence: test-plan.md § Cases C47 collects a damaged log once, and C4 removes logs that were whole. data-model.md § Records file makes values from a partly readable log `partial`, spec.md SC-004 says a later collection changes no total, and no record kind in data-model.md describes a log that was read.
- Why it matters: after the damaged log is deleted, the next collection can report the same total as `measured`.
- Response: C47 deletes the damaged log, collects again, and rebuilds from the records, asserting the value is still `partial`.

## Disagreements

design.md § Key Assumptions also names the launch description as the link. I read research.md R3 as the later decision, since the plan's O32 and C35 follow it.

contracts/cli.md and data-model.md state outcomes the agent chose under auto-approve, including the open `recovery` interval. I counted them as sources, since the plan lists both files as inputs and says the maintainer checks them at the PR. No person has confirmed them yet.

C46 counts calls "on interval boundaries", and no source says which side of a boundary a call falls on. I read it as following the script's rule, which O7 holds the command to.

contracts/cli.md says an unknown reason exits 1, and C33 requires only a non-zero exit. I didn't count it as a gap, since C33 still shows the refusal FR-015 asks for.

plan-review.md carries the gaps behind TR-030 and TR-031 at MINOR and MAJOR (PR-041, PR-039). They're BLOCKER here because the testing rubric grades an outcome that sources contradict or don't state that way.
