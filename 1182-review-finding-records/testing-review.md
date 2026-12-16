# Testing review: Review rounds record their findings

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | e4054f37a478d4ebb275cf79fe1d38e9efec8cc9 | test plan |
| design.md | fb2218b0a4c3766cb6e2188b90b312b1f88479a8 | design |
| spec.md | adb1511408d3e386cc83c5979a411b639b8cd1fe | requirements |
| plan.md | 8530a935599ccec2cafe87c796a2a101af279409 | implementation plan |
| research.md | bbe596a6279d2c9d571a9c9dab426d070a6a83d1 | research |
| data-model.md | 5faf2afbe45b216b2cf1de9cd778b7ae5d71fa1d | data model |
| quickstart.md | d0da706a6daee112cdc2cde469eebf2aa5df4151 | walkthrough |
| contracts/round-records.md | 429964464bf963536eba867167b27a551d9ef0ea | contract |
| issue #1182 | 6e83ae24399f34f21b48e073c6d76852c0251120 | issue |
| docs/architecture/finding-records-beside-reports.md | bfa1aa83df44ba69853f61570b8b6918e81b8784 | accepted record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/design/1182-round-records-follow-report.md | 437c95b544dca7a4c14c29945017ee9e42a4617a | design record, proposed |
| docs/architecture/design/1182-undecided-findings-readiness-line.md | bbc2562f29d8e09eb2381a735f30de947cbcc01e | design record, proposed |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of dc2441d07c1ae597af7fe7cfc2fa6af637ac0427
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · BLOCKER · fixed

- About: O2, O11, C4, C17, C18
- Evidence: test-plan.md § Obligations cites FR-012 only in O2, whose outcome covers `escalated` alone, and FR-010 only in O11, whose outcome is the accepted `doc` fix. spec.md FR-010 says `applied` and `accepted` "MUST name either a commit on the branch or evidence of kind `doc`", and FR-012 says the other disposition rules "MUST apply unchanged". C7 runs those rules through the group form only.
- Why it matters: a recorder that stores PR-001 as `applied` with `code` evidence and no commit, or `deferred` with no issue, passes every case. The record would then count a fix nobody can trace.
- Response: Fixed. O22 now covers FR-010 and FR-012. C33 refuses an `applied` with neither a commit nor `doc`, a commit off the branch, and a `deferred` with no issue, and C34 stores a fix that names a commit on the branch.

### TR-002 · BLOCKER · fixed

- About: O11, O12, C17, C18, C19
- Evidence: test-plan.md § Cases C17 and C19 use a plan edit, and no case records a fix to `test-plan.md`. spec.md FR-011 says "`test-plan.md` is identified by its planned part, as the testing review identifies it", and research.md R5 says the whole file's hash "always differs from the one reviewed", since the reviewer writes `Assessment` afterwards.
- Why it matters: code that hashes the whole file passes every case. It then accepts an unchanged test plan as a fix, and refuses the identity the testing review skill tells the agent to compute.
- Response: Fixed. O23 states the planned-part rule for both reviews. C35 stores the identity after an edit above `Assessment` and refuses it when only `Assessment` changed, and C36 refuses an unchanged test plan in a plan review round.

### TR-003 · BLOCKER · fixed

- About: O15, P10, C24, C27
- Evidence: test-plan.md § Failure families P10 names C24 and C27, which cover measurement and status. spec.md § Edge Cases says a round file that no longer parses "makes recording refuse", and that none of the three readers crash.
- Why it matters: recording has to read the latest round to choose the number, keep decisions, and link repeats. Code that crashes there, or treats the damaged file as absent and overwrites it with the decisions lost, passes every case.
- Response: Fixed. O24 and C37 refuse recording over an empty, truncated, and wrongly typed round file by name, with the file unchanged. P10 lists C37.

### TR-004 · MAJOR · fixed

- About: O6, C9, C10, C11
- Evidence: test-plan.md § Obligations O6 expects "refused with its line, and nothing is written" at level `unit`. plan.md gives the refusal to `read_findings` and the write to `record_round`. C8 checks that no file is written, but only for a bad table. spec.md FR-005 says "A refusal writes nothing". contracts/round-records.md says the command exits 1 with one `✗` line per problem.
- Why it matters: a unit test of the reader passes while the recorder writes a partial round, or the command prints a traceback.
- Response: Fixed. O25 and C38 run the command at integration level on an unreadable and a missing report, and check the exit code, the lines, and that no file is left.

### TR-005 · MAJOR · fixed

- About: O10, C16
- Evidence: test-plan.md § Obligations O10 refuses "a loop, a self link, and a link on a repeated ID", and accepts only a link "to an earlier ID". spec.md FR-009 says `same_as` "MUST name another finding ID of the same review, in this round or an earlier one".
- Why it matters: a link to an ID no round has, or to the other review's finding, could be stored dangling, and a duplicate inside one round could be refused, with every case passing.
- Response: Fixed. O10 and C16 now store a link within one round, and refuse an unknown ID and the other review's ID. TR-022 covers the narrower gap this left.

### TR-006 · MAJOR · fixed

- About: O9, C14, C15
- Evidence: test-plan.md § Cases C14 repeats a MAJOR "over two rounds" and C15 uses rounds 1 and 2. spec.md FR-008 says the entry "MUST link to the latest such entry".
- Why it matters: with two rounds, the first earlier entry and the latest are the same one, so code that always links to round 1 passes.
- Response: Fixed. C14 now repeats the MAJOR over three rounds and checks the link to the latest earlier round each time.

### TR-007 · MAJOR · fixed

- About: O14, C22
- Evidence: test-plan.md § Obligations has no row for the spec.md edge case "A round whose report changed after it was recorded still counts in measurement". C22 counts two recorded rounds without saying that the second overwrote the first one's report. The reader FR-014 reuses gives the opposite answer for code review, as `test_a_report_changed_after_recording_reads_partial` in the file C32 names asserts `partial` and `report-changed`.
- Why it matters: every round but the last has an overwritten report, so reusing the rule unchanged makes earlier rounds read as partial. C22 catches that only if its fixture overwrites the report and it checks availability.
- Response: Fixed. O14 cites the edge case, and C22 counts round 1 after its report is overwritten.

### TR-008 · MAJOR · fixed

- About: O14, O15, C22, C23
- Evidence: test-plan.md § Cases C22 has "two recorded rounds" and C23 has passes "with no round file". spec.md User Story 4's Independent Test is "a branch with one recorded round and one unrecorded round". research.md R4 matches by time because "One unrecorded round would shift every later one".
- Why it matters: code that matches by position passes both cases, then gives round 2's counts to an unrecorded first pass and reads the recorded pass as unavailable.
- Response: Fixed. O26 and C39 give an unrecorded pass followed by a recorded one their own readings. TR-020 covers a damaged round file beside a readable one.

### TR-009 · MAJOR · fixed

- About: O17, C26, C27
- Evidence: test-plan.md § Cases C27 covers "no round file or an unreadable one". spec.md FR-017 says "A report with no matching round file counts every open MAJOR as undecided", and plan.md matches by the report's hash.
- Why it matters: code that reads the latest round without comparing its hash passes, and reads `met` from round 1's decisions after round 2's report replaced it. That is the carried-finding gap the issue exists to show.
- Response: Fixed. C27 now reads unmet for a round file that belongs to an earlier report where the MAJOR was decided, and P6 lists it.

### TR-010 · MAJOR · fixed

- About: O13, P5, C20
- Evidence: test-plan.md § Failure families P5 says "C20: the opt-in is read from the trunk", but C20 only contrasts a trunk that has not opted in with one that has. finding-records-beside-reports.md § Must keep catching lists a branch that turns `file_security_findings` on for itself (W9) and a trunk wfctl cannot read (W10), and spec.md FR-013 applies that rule to rounds.
- Why it matters: a report form that reads the branch's `wfctl.json`, or opens up when the trunk read fails, passes C20 and stores details in a folder that is pushed.
- Response: Fixed. C20 now withholds when the branch opts itself in and when the trunk can't be read, and P5 says so.

### TR-011 · MAJOR · fixed

- About: SC-005, § Assumptions, § Completion criteria
- Evidence: test-plan.md § Assumptions says the stored reports "represent the formats reviewers write", and no obligation, case, or completion criterion cites SC-005. spec.md SC-005 says "The command reads at least 87 of the 88 stored reports", apart from four with a wrong MINOR count.
- Why it matters: C1, C3, and C9 to C11 use written fixtures, so a reader that refuses a form real reviewers use passes them, and those rounds could not be recorded.
- Response: Fixed. O27 and C40 run the shipped reader over every stored report and record each refusal.

### TR-012 · MAJOR · fixed

- About: O19, C30
- Evidence: test-plan.md § Cases C30 follows the installed `/plan-review` "through one round". plan.md § Instructions also adds recording dispositions after a revise run, citing the plan's new identity, and edits `design-passes/SKILL.md` for the no-spec route. testing-policy.md says a change under `wfctl/agents/` "exercises what changed".
- Why it matters: C29 shows only that the named options are accepted. An agent could skip the step that records decisions, or be unable to follow it on the no-spec route, and both cases pass.
- Response: Fixed. C30 now follows one revise run and the design passes' testing review step, and C29 checks both recording points.

### TR-013 · MINOR · fixed

- About: O14, O17, C22, C26
- Evidence: test-plan.md § Cases C22 counts "by status" and C26 uses an open MAJOR. spec.md § Clarifications says a `fixed` finding with no disposition "counts as fixed" and only open findings count as undecided.
- Why it matters: a fixture without one would not show the clarified answer.
- Response: Fixed. C22 and C26 now each name a `fixed` finding that isn't counted or named as undecided.

### TR-014 · MINOR · fixed

- About: O12, P1, C18
- Evidence: test-plan.md § Cases C18 refuses "a path outside the spec folder", and P1 lists only C9 and C11. The `ref` is text the command parses as `<file> <identity>`.
- Why it matters: a test of one form could miss the others.
- Response: Fixed. C18 names `../`, an absolute path, a symlink, and a ref with no identity, and P1 lists C18.

### TR-015 · MINOR · fixed

- About: O14, C22
- Evidence: test-plan.md § Cases C22 does not name the key the counts appear under. design.md says a custom group may be named `testing-review`, so the key is the report's file name, and data-model.md gives `testing-review.md`.
- Why it matters: the reason for that key would be shown only if the test happens to assert it.
- Response: Fixed. C22 now counts a custom group named `testing-review` apart from the rounds.

### TR-016 · MINOR · fixed

- About: O15, O21, C23, C32
- Evidence: test-plan.md § Cases gives C23 no `Fails before` mark and reuses the whole of `tests/test_findings_measure.py` in C32. `test_a_plan_pass_has_no_run_folder_to_read` there asserts the reason `no-run-folder`, while plan.md and contracts/round-records.md change it to `not-recorded`.
- Why it matters: that test fails once the contract is met, and C23 fails before the code if it asserts the new reason.
- Response: Fixed. C23 expects `not-recorded` and is marked `yes`, and C32 names the one existing test that changes.

### TR-017 · MINOR · fixed

- About: § Completion criteria, C32
- Evidence: test-plan.md § Completion criteria names the `planned` cases and C30 only. O21 is `reused`. spec.md § Validation Strategy lists `uv run wfctl verify` and `uv run wfctl doctor`, and testing-policy.md requires the five verify commands.
- Why it matters: a reader cannot tell from the plan that those have to pass.
- Response: Fixed. § Completion criteria now names C7, C32, `uv run wfctl verify`, and `uv run wfctl doctor`.

### TR-018 · MINOR · fixed

- About: § Escalations, O7, C12
- Evidence: test-plan.md § Escalations says "None." The issue says "The maintainer decides the record file's name and location", and scans/clarify.md defers it. spec.md FR-006 states the proposed path, so the cases have a source until then.
- Why it matters: if the maintainer picks another place, C12 and the walkthrough check the wrong path, and the plan does not say so.
- Response: Fixed. E1 lists the question, names the maintainer, and says which path the plan uses until then.

### TR-019 · MAJOR · fixed

- About: O12, O23, C17, C18, C35, C36
- Evidence: test-plan.md § Cases C17, C18, C35, and C36 each have a reviewed identity to compare with, and neither O12 nor O23 states the other outcome. spec.md FR-011 says "If no row names the file, wfctl checks only that the identity is current."
- Why it matters: a plan review can run with no `testing-review.md`, and a fix can edit a spec folder file the report doesn't list. Code that crashes or refuses there passes every case, and the fix can't be recorded.
- Response: Fixed. O29 states the outcome, and C43 stores a current identity for a file the report doesn't list and refuses a stale one.

### TR-020 · MAJOR · fixed

- About: O15, O26, C24, C39
- Evidence: test-plan.md § Cases C24 reads a damaged file and C39 mixes an unrecorded pass with a recorded one, but neither has both files in one window. plan.md § Measurement item 3 gives a damaged file its modification time and says "a readable round in the same window wins over it", and research.md R4 relies on that to limit a wrong match.
- Why it matters: a damaged round 001 can have a later modification time than round 002, such as after a copy or a checkout. Code that takes the latest file then reads the recorded pass as unavailable, and every case still passes.
- Response: Fixed. O30 states the outcome, and C44 puts a damaged file in a recorded pass's window and checks that the pass reads the recorded round. TR-025 covers the order of the two files' times, which C44 leaves open.

### TR-021 · MAJOR · fixed

- About: O28, C41
- Evidence: test-plan.md § Obligations O28 and C41 cover only a finding "undecided in round 1 and decided in round 2". spec.md FR-020 says a finding counts "as undecided or fixed by its latest recorded round", and contracts/round-records.md says `fixed` and `undecided` "count each ID once".
- Why it matters: reports carry every fixed finding forward, so code that adds up `fixed` over the rounds grows the total each round and passes. So does code that treats a finding decided in any round as decided, though round 2 left it undecided.
- Response: Fixed. O28 now covers `undecided` and `fixed` in both directions. C45 counts a finding decided in round 1 and undecided in round 2 as undecided, and one carried `fixed` through two rounds once.

### TR-022 · MINOR · fixed

- About: O10, C16
- Evidence: test-plan.md § Obligations O10 says "the earlier round wins when both have it", but C16 links only "to an earlier one and to one in the same round". spec.md FR-009 says "When both have the ID, the link names the latest earlier round."
- Why it matters: a re-review carries findings forward, so both rounds usually have the ID. A fixture where only one has it would not show which entry the link names.
- Response: Fixed. C16 now links to the earlier round when both rounds have the ID.

### TR-023 · MINOR · fixed

- About: O17, C26, C27
- Evidence: test-plan.md § Cases C26 reads the line "while the pass reads done", and C27 names no pass state. spec.md FR-017 covers the current report "including while the plan review pass is done", and the readiness design record says the line "shows the same answer while the pass is `done` and before".
- Why it matters: code that still reads the step state, and gives `n/a` until the pass is done, could pass.
- Response: Fixed. C27 now checks that the unmet reading is the same before the pass is done.

### TR-024 · MINOR · fixed

- About: O23, P4, C35
- Evidence: test-plan.md § Failure families P4 lists only C2 and C26. spec.md FR-011 has wfctl compare its own planned part with the row in `testing-review.md`, which the reviewer computes with the shell command in `testing-review/SKILL.md`.
- Why it matters: a test that takes the expected identity from wfctl's own function can't show that the two agree.
- Response: Fixed. C35 now compares the identity with the one the testing review skill's command prints, and P4 lists C35.

### TR-025 · MINOR · open

- About: O30, C44
- Evidence: test-plan.md § Cases C44 has a damaged file "modified inside a recorded pass's window" and gives no order between the two files. plan.md § Measurement item 3 gives each pass "the latest round recorded at or after it", gives a damaged file its modification time, and says "a readable round in the same window wins over it".
- Why it matters: if the fixture's damaged file is the earlier of the two, code that only takes the latest file passes, and the rule O30 states isn't shown.
- Response: say that the damaged file's modification time is later than the readable round's `recorded_at`.

## Disagreements

- test-plan.md C43 shows FR-011's "no row names the file" with a file the report doesn't list, and not with `testing-review.md` missing altogether. That isn't a finding, since `/plan-review` runs the testing review first, so the file exists by the time a plan review round is recorded.
