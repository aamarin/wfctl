# Test plan: close the gaps #1195 left in plan review

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | f7bd837206b549cee0cd4a88d53c00054ad3626b |
| spec.md | 384e3d2008e6a8cc1c6c68b92f614c32eb573d5f |
| plan.md | d15cfbe425eb0346362c466c902e9529c03e9d1d |
| research.md | 8c2706778eddba11ff3827f7c65250feadaa754c |
| data-model.md | 2097c4c69370b4e582e89072737dc67b0aa5d28e |
| quickstart.md | 9e234a8494e9c6860d5de7b5d3c79d301d996ce6 |
| contracts/check-security-findings.md | e5406017bcc2a15e5d1813dcdd3b8a75c1fcf25a |
| contracts/command-text.md | 45f46a55f0fa22e6bcd5ceeb166034f89e929f90 |
| contracts/corrections-plan.md | 9de0b176c54ee5e18c60b759acc20ea7d83fc3b7 |
| issue #1190 | 0b24fb0cf1215fa9d3826e42146845056f655277 |
| docs/architecture/plan-corrections-from-round-records.md | 04110ea406c8946c3e3dd2d3579f3ddf98d663ca |
| docs/architecture/design/1190-plan-files-security-exception.md | e008d5e8b886ea3169826aedec211d7c00fc80b9 |
| docs/architecture/design/1039-plan-repeats-counted-from-report.md | dc3e333147c7ef43e85247ca196d100f52d4ac20 |
| docs/architecture/security-findings-filing-opt-in.md | 53554bee95f033b36018fd58ea88b6cdbb56f215 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies, and this plan claims no exemption. Each behavior change commits its failing test before the code that makes it pass. Every edit under `wfctl/agents/` is also installed with `uv run wfctl install-skills --agent claude` and exercised in a live session.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-003; issue #1190 criteria; plan-corrections-from-round-records, step 2 | PR-001 is fixed, PR-002 is linked to it and fixed, and PR-001 reopens. The count is 2, not 1. One finding corrected in two rounds also counts as 2, once for each round | unit | planned | C1, C59 |
| O2 | FR-003; issue #1190 criteria; plan-corrections-from-round-records, step 2 | A finding carried as `fixed` through later rounds counts once | unit | planned | C2 |
| O3 | FR-002; issue #1190 criteria; plan-corrections-from-round-records, step 1 | Two corrections under different finding IDs count as 2 when `Repeats` or `same_as` links them, whichever one the command names | unit | planned | C1, C3 |
| O4 | FR-002; issue #1190 criteria; plan-corrections-from-round-records, step 1 | A corrected finding with no link to the named one adds nothing to its count | unit | planned | C4 |
| O5 | FR-003; plan-corrections-from-round-records, step 2 | A finding recorded as `applied` or `accepted` counts even if the next round still lists it as `open`. If the next round lists it as `fixed`, the same correction counts once | unit | planned | C5 |
| O6 | FR-004, FR-005; issue #1190 criteria; plan-corrections-from-round-records, step 3 | If a review has no saved round, the scan file or a round file is missing or unreadable, or no round lists the named finding or one it links to, the command exits 1. A missing or unreadable round file does this even from before a baseline. It prints the count as unknown with the corrections it found, never as zero, names what is missing, and prints the `Round` line for the reassessment | unit | planned | C6, C7, C8, C43, C45, C40, C60 |
| O7 | FR-004; plan-corrections-from-round-records, step 3; research.md R3 | A review that couldn't run and a sign-off need no saved round, and neither does a second section for a review that has one. A review with no saved round doesn't make the count unknown when a later saved round, from before the rule's first finding, lists none of the related findings. If the missing review comes after the last such round, the count is unknown | unit | planned | C9, C41, C49 |
| O8 | FR-007; plan-corrections-from-round-records, step 4; the maintainer, in the conversation, 2026-12-15 | After a reassessment, only corrections made since count, including later ones in the same round. The total and the earlier records stay. A reassessment of another rule changes nothing, neither does one with no `Round` line, an older one that names a lost round adds no reason of its own, the latest of two sets the baseline, or the last in the file when both name one round, and an unrecorded review from before that round doesn't matter | unit | planned | C10, C40, C46 |
| O9 | FR-004; issue #1190 criteria (missing history) | A reassessment that names a round with no saved file, or a finding with no correction in that round, makes the count unknown and never restarts it at zero | unit | planned | C11, C45 |
| O10 | FR-008; design.md, "What the agent sees before a fix" | If the current report has no saved round, the command says to record it first and gives no count | unit | planned | C12, C45 |
| O11 | FR-001, FR-005, FR-006; design.md, "What the agent sees before a fix" | A known count exits 0 and lists each correction with its round, finding, and disposition. At 2 or more, it says to reassess before another fix and prints the `Round` line to copy, naming the latest saved round and the corrections already made in it. A usage error exits 2. The command writes no file | integration | planned | C13, C42 |
| O12 | FR-009; `wfctl corrections --help` | `wfctl corrections <rule>` still counts commit trailers with the same output and exit codes | unit | reused | C14 |
| O13 | FR-010; design.md, gap 10; plan-corrections-from-round-records, Consequences | `/plan-review` grants the command, runs it before each fix, including one `/test-planning` makes before a review, and records each fix as soon as it's made, before the next finding is counted. Findings that share a rule go in separate `/test-planning` runs. If wfctl refuses to record a fix, the agent makes no other fix of that rule until it's recorded, or asks the maintainer. The reassessment carries the `Round` line, in the security form too | unit | planned | C15, C44, C64 |
| O14 | FR-010; plan-corrections-from-round-records, Decision | If the count is unknown, `/plan-review` tells the agent to recover the round or escalate, and to make no fix or reassessment until the maintainer answers | unit | planned | C16, C44 |
| O15 | FR-011; 1190-plan-files-security-exception, Decision | `wfctl check security-findings` exits 0 when the trunk sets `file_security_findings` to `true` | integration | planned | C17 |
| O16 | FR-011; issue #1190 criteria; 1190-plan-files-security-exception, Verification | The command exits 1 with the refusal's reason when `origin/HEAD` points to the feature branch, on the trunk's own checkout, on a detached HEAD, and when only the branch turns the setting on | integration | planned | C18 |
| O17 | FR-011; 1190-plan-files-security-exception, Context | The command and `wfctl issue create --security` give the same answer for the same clone | integration | planned | C19 |
| O18 | FR-012; 1190-plan-files-security-exception, Decision | `/plan-review` and `/speckit.tasks` grant and run the command, and neither grants `git show`. Any exit other than 0, or a command that can't run, keeps the rule on | unit | planned | C20, C50 |
| O19 | FR-013; issue #1190 criteria, gap 3 | The test plan contract, the testing rubric, and `/speckit.tasks` point to the security rule in `/plan-review` without copying it | unit | planned | C21 |
| O20 | FR-014; issue #1190 criteria, gap 4 | Where the rule is on, an escalation with no finding behind it is named by its `E` ID | unit | planned | C22, C39 |
| O21 | FR-015; issue #1190 criteria, gap 3; 1190-plan-files-security-exception, Decision | Where the rule is on, the testing rubric accepts an `answered:` line that says who answered, where, and that the maintainer has the outcome | unit | planned | C23, C39 |
| O22 | FR-016; issue #1190 criteria, gap 1; design.md, gap 1 | The report format defines `- Waits on: <decision-maker>`. The stop row, the revise row, and section 3's step 5 read that line, and a finding without it doesn't wait on anyone. The reviewer drops the line once the answer is recorded | unit | planned | C24, C47 |
| O23 | FR-017; issue #1190, Decisions 2 | wfctl still reads the plan identity and the BLOCKER count from a report that has a `Waits on` line | unit | planned | C25 |
| O24 | FR-017; issue #1190, Decisions 1 | The `plan-review` skill describes the marker as a decision reserved for a named decision-maker, and names no pipeline or plan section for it | unit | planned | C26, C27 |
| O25 | FR-019; issue #1190 criteria, gap 2 | `/plan-review` grants `wfctl report-block issue-comment` and `wfctl report-block issue-edit` | unit | planned | C28 |
| O26 | FR-018; issue #1190 criteria, gap 5 | `/speckit.tasks` is granted `Edit` and records the maintainer's answer under the item in `plan.md` and as the test plan's `answered:` line. If an escalation has no item, it writes only the `answered:` line. A recorded answer stays valid in every later session while its evidence is there | unit | planned | C29, C47 |
| O27 | FR-020; issue #1190 criteria, gap 12; design.md, gap 12 | A revise run can edit the `## Reassessment` section of `plan.md` for a finding that cites only `test-plan.md`, and does so before it runs `/test-planning`. A review can do the same before its reviewers start | unit | planned | C30, C48 |
| O28 | FR-021; issue #1190, gap 8 | `/plan-review` lists everything a revise run may write in one place, including the `answered:` line, the reassessment, and the round records, and no other sentence says it writes less. It names the security section instead of "the end of this section", says `/speckit.tasks` accepts the item too, and says what a review may edit in `plan.md` before its reviewers start | unit | planned | C31, C66 |
| O29 | FR-013; issue #1190, gap 9 | The security exception is recorded for the item, the escalation, the reassessment, and the answer | integration | planned | C32 |
| O30 | FR-022; issue #1190, scenario 1 | One unattended run writes the report, then fixes, defers, rejects, or escalates each MAJOR | walkthrough | planned | C33 |
| O31 | FR-022; issue #1190, scenario 2 | The MAJOR that doesn't matter has a filed issue and a `deferred` line, and the wrong one has a `rejected` line naming the check | walkthrough | planned | C34 |
| O32 | FR-022; issue #1190, scenario 3 | After a fix, the next `/plan-review` reviews the edited plan, and tasks don't start before it | walkthrough | planned | C35 |
| O33 | FR-023; issue #1190 criteria (test-plan-only edit) | #1190 records what `wfctl status` shows after an edit to `test-plan.md` alone, and separately whether tasks were written from there. It links #912 | walkthrough | planned | C36 |
| O34 | FR-024; issue #1190 criteria (a family fixed twice) | An unattended run writes the reassessment before the third fix, with an earlier fixed finding open again | walkthrough | planned | C37 |
| O35 | FR-024; design.md, Key Assumptions; issue #1190 criteria (missing history) | An unattended run with a round file removed recovers the round or escalates, and makes no fix before that | walkthrough | planned | C38 |
| O36 | FR-024; 1190-plan-files-security-exception, Verification | A live run with the setting off writes only IDs in `plan.md` and `test-plan.md` for a security finding | walkthrough | planned | C39 |
| O37 | 1039-plan-repeats-counted-from-report, Decision; FR-010 | wfctl's count is the only one `/plan-review` has the agent use before a fix. The report format describes the family's own count as the reviewer's check after the fixes | unit | planned | C51 |
| O38 | FR-003, FR-007, SC-001; data-model.md, Rules that always hold, 1 and 2; the maintainer, in the conversation, 2026-12-15 | For any complete history, the count is the number of fixes made since the baseline, and the total is every fix made, whichever finding of the rule is named. One more fix adds one to its own rule and nothing to another | unit | planned | C52, C53 |
| O39 | FR-004, FR-005, SC-002; data-model.md, Rules that always hold, 3 and 4 | For any damaged history outside data-model.md's "Limits", a known count is never lower than the fixes made since the baseline. A lost round makes the count unknown wherever it is. An unrecorded review or a damaged scan section makes it unknown only from the starting round on | unit | planned | C9, C43, C54, C60 |
| O40 | FR-004, FR-007; data-model.md, Rules that always hold, 5; the maintainer, in the conversation, 2026-12-15 | Copying the printed `Round` line into a reassessment gives a known count of 0 whenever the latest round is readable and current. If a round or a link may be lost, the count stays unknown for that reason only, with at least 0 | unit | planned | C45, C55 |
| O41 | contracts/command-text.md, "A defect that keeps coming back"; contracts/corrections-plan.md | `/plan-review` tells the agent to ask the maintainer what to do with an unreadable round file, to add a `Lost round` line and delete every `Round` line that names a round it moves out, to include every decision already made when it records the report of a lost round again, and not otherwise, and to give a reassessment that comes due after the table its own row and answer | unit | planned | C56 |
| O42 | the maintainer, in the conversation, 2026-12-15 | The tests fail on each wrong implementation C57 names, and the generator produces the histories that matter | integration | planned | C57, C58 |
| O43 | FR-004, SC-002; data-model.md, rule 5, items 2 and 6; plan-corrections-from-round-records, step 3; the maintainer, in the conversation, 2026-12-15 | If a round file is lost, was moved out, or a link between two findings may be lost, the count is unknown for every finding in the plan, even with a baseline. wfctl names the round or the finding, prints "at least n" counted from the baseline, and rebuilds nothing | unit | planned | C8, C54, C61 |
| O44 | FR-010; contracts/command-text.md, "A defect that keeps coming back"; the maintainer, in the conversation, 2026-12-15 | Before asking about an unknown count, the agent looks for the maintainer's recorded answer and applies it when it covers every reason printed. A new reason needs a new answer, and "at least 2" still means reassess first | unit | planned | C62 |
| O45 | FR-025; issue #1190 comment 7744361727; the maintainer, in the conversation, 2026-12-16 | Before another review's reviewers start, every open BLOCKER and undecided MAJOR in the last report is fixed, deferred, rejected, or waiting on a named person, whichever file it cites and whichever row chose the review. `/test-planning` gets every one that cites `test-plan.md` and needs a fix, and not only the BLOCKERs. A finding already fixed is recorded and not fixed again | unit | planned | C63 |
| O46 | FR-003, FR-010; plan-corrections-from-round-records, Consequences; the maintainer, in the conversation, 2026-12-16 | When two fixes of one rule are made in the same run and each is recorded as it's made, the count goes up by one after each. The second recording keeps the first decision | integration | planned | C65 |
| O47 | FR-010, FR-025; contracts/command-text.md, Section 6 | A live run settles and records the complete set before a reviewer starts, with an undecided MAJOR for each planning file beside the BLOCKER | walkthrough | planned | C48 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: a reopened finding keeps both corrections of its family | O1, O3 | yes |
| C2 | new: a finding carried as fixed across three rounds counts once | O2 | yes |
| C3 | new: the count is the same from either end of a `Repeats` link, and across a `same_as` link. A `Repeats` line with a family name links, and one inside a code block doesn't | O3 | yes |
| C4 | new: a corrected finding with no link is left out of another finding's count | O4 | yes |
| C5 | new: decision table of every disposition #1182 records, and none, against a next round of `open`, `fixed`, and no next round. Only `applied` and `accepted` count on their own | O5 | yes |
| C6 | new: an unrecorded review makes the count unknown when it ran between two saved rounds, and when it ran before the first one. A round recorded seconds after its review, in the same minute, counts as recorded | O6 | yes |
| C7 | new: a round file that is deleted from between two others, empty, not JSON, or has a wrongly typed field, a `recorded_at` that isn't a time, or an empty object for `entries` makes the count unknown without a traceback, and so does a `Round` line that isn't a number | O6 | yes |
| C8 | new: an ID no round lists makes the count unknown, whether the agent names it or a link does, with and without a baseline | O6, O43 | yes |
| C9 | new: an unrecorded review from before the rule's first finding is ignored, and one after it isn't. With a saved round that lists none of the related findings, then an unrecorded review, then the first round that lists one, the count is unknown. It's also unknown when PR-001 is fixed in round 001, the next review is never recorded, round 002 leaves PR-001 out, and round 003 adds PR-003 with `Repeats: PR-001` | O7, O39 | yes |
| C10 | new: a fix carried as `fixed` from before the baseline doesn't count, and one first listed as `fixed` after it counts once. Another rule's reassessment changes nothing, one with no `Round` line changes nothing, an older one that names a lost round adds no reason of its own, the one with the higher round sets the baseline even when it comes first in the file, and the last in the file does when both name one round | O8 | yes |
| C11 | new: a reassessment naming a round with no file, or a finding with no correction in that round, makes the count unknown | O9 | yes |
| C12 | new: a report newer than the last saved round is refused with the step that records it | O10 | yes |
| C13 | new: `wfctl corrections --plan PR-003` prints the counts 0, 1, 2, and 3 with exit 0, and the reassess line only at 2 and 3. At both, the printed `Round` line names the latest round and its corrections, and a reassessment that copies it brings the count to 0. The folder is unchanged afterward | O11 | yes |
| C14 | tests/test_corrections.py (whole file, unchanged) | O12 |  |
| C15 | new: `/plan-review` grants the command, runs it before a fix, and records the fix before the next count | O13 | yes |
| C16 | new: `/plan-review` makes no fix on an unknown count | O14 | yes |
| C17 | new: `wfctl check security-findings` exits 0 where the trunk turns the setting on | O15 | yes |
| C18 | new: the refusals in `tests/test_issue_security.py` each make the new command exit 1 with the same reason, including `origin/HEAD` pointed at the feature branch with the setting on there | O16 | yes |
| C19 | new: both commands give the same answer for each clone in C17 and C18 | O17 | yes |
| C20 | tests/test_plan_review_skill.py::test_the_security_rules_read_is_granted_where_the_rule_is_followed, changed to expect the new command and no `git show` grant | O18 | yes |
| C21 | new: the contract, the rubric, and `/speckit.tasks` each name the section in `/plan-review`, and that section exists | O19 | yes |
| C22 | new: the security rule names an escalation with no finding by its `E` ID | O20 | yes |
| C23 | new: the rubric accepts the short `answered:` line only where the rule is on | O21 | yes |
| C24 | new: the stop row, the revise row, and step 5 read `Waits on`, the stop row matches a BLOCKER that waits on a person or has a counting `rejected` line whichever file it cites, one that cites only `test-plan.md` chooses review only when neither is true, the skill says when to write the line and when to drop it, and the report format says a finding without the line waits on nobody | O22 | yes |
| C25 | new: the plan review reader returns the same identity and BLOCKER count with and without a `Waits on` line | O23 |  |
| C26 | tests/test_plan_review_skill.py::test_the_method_names_no_runner | O24 |  |
| C27 | new: the skill describes `Waits on` as a decision reserved for a named decision-maker | O24 | yes |
| C28 | new: `/plan-review` grants all three `report-block` forms a deferral can need | O25 | yes |
| C29 | new: `/speckit.tasks` is granted `Edit`, and writes the answer in both places, and only the `answered:` line when there is no item. A recorded answer stays valid in a later session, and the agent asks again only when its evidence is missing, contradicted, or out of date | O26 | yes |
| C30 | new: the revise rules and the reassessment rule both allow the `## Reassessment` edit for a finding that cites only `test-plan.md`, in a revise run and before a review, and both run the count first | O27 | yes |
| C31 | new: the four wording fixes, replacing the assertion on "the end of this section" | O28 | yes |
| C32 | existing check: `uv run wfctl arch check` on the record, with the four places read against it in code review | O29 |  |
| C33 | walkthrough: scenario 1, auto-approve on, no BLOCKER, and at least one MAJOR | O30 |  |
| C34 | walkthrough: scenario 2, one MAJOR that doesn't matter and one that is wrong | O31 |  |
| C35 | walkthrough: scenario 3, continued from C33 after a fix | O32 |  |
| C36 | walkthrough: edit only `test-plan.md` after a review, run the next command, and repeat once #912's fix ships | O33 |  |
| C37 | walkthrough: a family fixed twice with PR-001 open again, auto-approve on, and the third finding cites `plan.md`. The reassessment carries the `Round` line, and the next count starts from it | O34 | yes |
| C38 | walkthrough: the same setup as C37 with one round file removed | O35 | yes |
| C39 | walkthrough: a security MAJOR in a repository whose trunk leaves the setting off, with an escalation that has no finding, and a testing reviewer reading the short `answered:` line | O20, O21, O36 |  |
| C40 | new: a few fixed examples of the rule C54 checks on generated histories. An unrecorded review and an unreadable heading time each leave the count known before the baseline, with the total as `at least`, and make it unknown after it. A missing round and an unreadable round make it unknown on both sides. A missing scan file makes it unknown unless the baseline is the latest round. | O6, O8 | yes |
| C41 | new: a scan section for a review that didn't run, a sign-off section, and a section dated after the latest round leave the count known, with the current report already recorded | O7 | yes |
| C42 | new: a rule with `--plan`, neither of them, `--plan` with `--name` or `--counted`, and an ID such as `TR-001` each exit 2 with a message that names the mistake | O11 | yes |
| C43 | new: a scan file that is missing, unreadable, or has a review time that can't be read makes the count unknown and is named, with no reassessment. So does a readable scan file with no section for one saved round, including when an unrecorded review after that round makes the number of sections equal the number of rounds | O6, O39 | yes |
| C44 | new: `/plan-review` copies the `Round` line into the ordinary and the security reassessment, in the form the parser reads, and after an unknown count only once the answer is recorded. It shows the line with and without `after`, and a line copied wrong goes back to the one first printed | O13, O14 | yes |
| C45 | new: `wfctl corrections --plan` exits 1 for an unknown count, a bad `Round` line, and an unrecorded report, and its output never shows a known count. For an unknown count, it prints the unknown line, each correction found, each missing item by name, including an unlisted ID, and the `Round` line. With an unrecorded review before the latest saved round and no lost file, the line names the latest round and its corrections, and copying it into a reassessment gives a known count of 0 | O6, O9, O10, O40 | yes |
| C46 | new: one round with three repeats. After the first fix the count is 2, after the reassessment it's 0, after the second fix it's 1, and the total still counts every correction | O8 | yes |
| C47 | walkthrough: a report with one `Waits on` BLOCKER that cites only `test-plan.md` stops the run before a reviewer starts, then the answer given through `/speckit.tasks` is in both files and isn't asked for again, by a second `/speckit.tasks` session or by the next review | O22, O26 | |
| C48 | walkthrough: C37's setup, where the third fix is for a BLOCKER that cites only `test-plan.md`. The report also has an undecided MAJOR that cites only `test-plan.md` and one that cites `plan.md`. The agent runs the count, writes the reassessment in `plan.md` with the `Round` line exactly as printed, and then runs `/test-planning`. All three findings have a disposition in the round record before a reviewer starts | O27, O47 | yes |
| C49 | new: two sections with the same `Reviewed` line and one saved round leave the count known, and a second section with a different line and no round makes it unknown | O7 | yes |
| C50 | tests/test_plan_review_skill.py::test_the_security_rule_is_off_only_where_the_trunk_reads_true, changed to expect that the rule is off only on exit 0, and on for every other exit and a command that can't run | O18 | yes |
| C51 | tests/test_plan_review_skill.py::test_the_reassessment_count_includes_this_runs_own_fixes, changed to expect that the count by hand is gone, and that the report format calls its count the reviewer's check | O37 | yes |
| C52 | new, property: on generated complete histories, the count and the total match the generator's own log of fixes, for every finding in the rule | O38 | yes |
| C53 | new, property: recording one more fix adds one to the count of every finding in its rule, and nothing to any other | O38 | yes |
| C54 | new, property: on generated histories with one unrecorded review, deleted round, unreadable round, unreadable heading time, missing scan file, or missing section, the count is unknown exactly when a round is lost, a link may be lost, or the other damage is in the history that matters. Some reports leave out a finding that a saved round lists, and `same_as` links come from the rounds, so damage can remove one. A known count is never lower than the generator's log | O39, O43 | yes |
| C55 | new, property: on the same damaged histories, copying the printed `Round` line gives a known count of 0, or an unknown one whose only reasons are lost rounds and links, with at least 0 | O40 | yes |
| C56 | new: `/plan-review` has the four rules O41 names. If the earlier decisions of a lost round can't be established, it asks the maintainer | O41 | yes |
| C57 | `wfctl fault run`, with one patch for each wrong implementation: counts each finding once, drops a count when a finding reopens, counts a carried `fixed` again, counts every disposition, counts only fixes that worked, ignores links, ignores the baseline, skips the baseline's round, ignores the IDs on its line, takes the first of two lines, treats missing history as complete, ignores an unrecorded review before the first listing, ignores an unreadable time, always needs the scan file, counts a second section or a sign-off as a review, prints a line that names an earlier round, starts from any round that lists none of the rule, takes the last line in the file, counts a section dated after the latest round, ignores a missing section, compares only the number of sections with the number of rounds, lets a round reuse the starting round's section, ignores every lost round and link, ignores a lost round alone, ignores a `Lost round` line, ignores a finding the report leaves out, ignores a link to a finding no round lists, and reassesses at exactly 2. Each one fails at least one test | O42 | |
| C58 | new: the generator's fixed run includes a finding fixed in two rounds, a rule fixed three times, a reassessment, each kind of damage before and after the baseline, a lost link, and a finding the report leaves out | O42 | yes |
| C59 | new: one finding with no links counts as 2 when it's `applied` in two rounds and stays open, and when it's fixed, reopens, and is fixed again | O1 | yes |
| C60 | new: the baseline's own round file can't be read, its line names no corrections, and a later round is saved. The count is unknown | O6, O39 | yes |
| C61 | new: fixed histories, each with a baseline after the loss. (1) Round 002 held PR-004's only `same_as` link and is gone. (2) PR-004 repeats PR-001 in the report, and only lost round 002 held its `same_as` link to PR-002. (3) Round 002's file was moved out, the next review reused its number without PR-004's link, and `plan.md` has `Lost round: 002`. (4) Only lost round 002 listed PR-004, and PR-005 repeats it. (5) Only an unrecorded review raised PR-004, and PR-005 repeats it. (6) The report leaves out a finding a saved round lists. Each count is unknown and names the round or the finding, including for a finding with no link to it, and the printed `Round` line names only the rule's own corrections. Histories 1, 2, and 4 are known with round 002 back in place. A `Lost round` line whose number can't be read also makes the count unknown | O43 | yes |
| C62 | new: `/plan-review` looks for the recorded answer before it asks about an unknown count, applies it only when it covers every reason printed, and still reassesses first at "at least 2" | O44 | yes |
| C63 | new: `/plan-review` settles every open BLOCKER and undecided MAJOR before the testing reviewer starts, for every row that chooses review. Section 6 has the step, and only the session that invoked the command runs it, before it opens the method. It names the three ways a finding is settled, says a `stands` line doesn't settle a BLOCKER until a later fix is recorded, and has the run name who a finding waits on. A fix in a repository file cites its commit, and one in the spec folder cites the file's identity. It passes `/test-planning` the MAJORs too, still runs it with no IDs for a changed `Inputs` row, records a finding that is already fixed without fixing it again, and waits for the user's answers with auto-approve off. "And no other finding" is gone, and so are both sentences that skip the refinement once the planned part has changed. Two existing tests expect the old text and change with it: test_a_refined_plan_with_its_blocker_still_carried_goes_to_review in tests/test_testing_review_skill.py and test_the_refinement_gets_the_ids_of_the_test_plan_blockers in tests/test_plan_review_skill.py | O45 | yes |
| C64 | new: `/plan-review` records a fix as soon as it's made and before the next count, with only that fix in the table, or the unrelated findings one edit fixed, and sends findings that share a rule to `/test-planning` in separate runs. After a refused recording, it never edits the report, and makes no other fix of that rule until the fix is recorded, and asks the maintainer if it can't be | O13 | yes |
| C65 | new: one report lists PR-001, PR-002 repeating it, and PR-003 repeating PR-002, all open. Using the real `wfctl review findings` and `wfctl corrections --plan`, record `[]`, then PR-001's fix, then PR-002's fix in a table of its own, with `plan.md` edited before each. The count for PR-003 is 0, then 1, then 2 with the reassess line, and the round still holds PR-001's decision. If PR-002's fix isn't recorded, the count stays 1 | O46 | yes |
| C66 | new: the list of what a revise run may write has the `answered:` line, the `## Reassessment` section, and the round records. The sentences that call the record the only other thing it writes, and the items a review's only edit, are gone. Before its reviewers start, a review may edit `plan.md` for the items, the reassessment, and the fixes the settling step makes, and the text names all three. The opening list says a review may edit `plan.md` while it settles findings, and points to section 3's list | O28 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C3, C5, C18 |
| P2 silence reads as success | C6, C7, C8, C12, C40, C43, C45, C50, C54, C57, C61 |
| P3 presence or a count stands in for the condition | C5, C7, C11, C57, C58, C63 |
| P4 two components disagree on one fact | C19, C30, C51, C65 |
| P5 a gate trusts an input the gated actor can change | C11, C18, C46 |
| P6 a fallback inherits state that belongs to something else | C4, C9, C10, C40, C49 |
| P7 a shipped step the agent can't invoke | C15, C20, C28, C29 |
| P8 a second host or shell behaves like the first | no: both commands are Python with no shell-specific text, and the live runs use the one host this repository installs for |
| P9 an install leaves state behind | no: no file is added to or removed from the installed tree, and existing install tests cover refreshing an edited command |
| P10 a malformed value crashes | C7, C11, C43 |
| P11 instructions contradict the code or themselves | C21, C24, C30, C31, C33 to C39, C44, C47, C48, C51, C56, C62, C63, C64, C66 |

## Escalations

None.

## Assumptions

- The round record keeps the fields the count reads: the finding ID, `status`, `disposition`, `same_as`, and the time the round was recorded. They were checked on `main` at e123e72e, which has #1182.
- The agent writes each `## Review` section before it records that round. If it doesn't, the count reads unknown.
- The reviewer links repeats with `Repeats`. C37 checks this in one live run, which doesn't show that every reviewer will.
- A second scan section copies the first one's `Reviewed` line exactly. If it doesn't, the count reads unknown, which costs a question and never skips a reassessment.
- `test_the_security_rules_read_answers_from_the_trunk` runs the `git show` command the rule names today. C18 replaces it, since the new command has its own clone tests.

- The property tests' generator assumes that reviews are at least a minute apart, that the agent records each round after its scan section, and that `/plan-review` starts no review when nothing changed. A throwaway model with the same properties caught 25 of the 28 wrong implementations it was run against (evidence/property-model/README.md). The fixed examples in C43 and C61 catch the other three. C57 repeats all 28 on wfctl's own code and adds "exactly 2", which is about the output and is caught by C13.

## Completion criteria

1. Every `planned` case passes, and C14 and C26 pass unchanged.
2. Each case marked `yes` has its failure recorded before the code or text that makes it pass.
3. Each walkthrough has its result on #1190 with the commit it ran on, as passed or linked to a bug. A scenario is run again if its text changes afterward.
4. C36 can stay open on #912 only if the maintainer agrees, since #912 owns the fix. They're asked before the live runs start.
5. `uv run wfctl verify`, `uv run wfctl install-skills --agent claude`, `uv run wfctl arch check`, and `uv run wfctl doctor` pass on the final commit.

## Assessment

Verdict: gaps

- TR-041 (MAJOR) C63 doesn't check that the rule skipping the refinement when the planned part changed is gone, and an existing test still requires half of it, so findings could reach a review undecided.
- TR-042 (MAJOR) No case shows that a fix wfctl refuses to record stops the next related fix, so the count could be too low.
- TR-043 (MINOR) C66 doesn't check that a review may edit `plan.md` for the settling step's fixes.

Reviewed: test-plan.md (planned part) 5f486dd8dfdfb1183e65cab389815877b1f480ab on 2026-12-16T00:36Z

## Open clarifications

- answered: the maintainer, on 2026-12-15, relayed by the orchestrator session into the #1190 session. They waived `/speckit.implement`'s testing review check for planned part 75ddc8e269c0d6d5689937c4cc11ada826958f37 only. The last testing review read planned part be61160d1689881074d5177947818aab1579b209, and no further testing review is authorized. The waiver holds only if the independent reviewer covered this version and every required verification obligation is still met. The plan review of 2026-12-15T21:16Z read this version and left no BLOCKER or MAJOR open.
- answered: the maintainer, on 2026-12-15, relayed by the orchestrator session into the #1190 session, and confirmed in that session on 2026-12-16. The testing review waiver stays valid after the fingerprint update below, and no further testing review is needed. Accepting `plan-corrections-from-round-records` added one `accepted` line to its `Log` and changed nothing else in the record. That gave the record a new fingerprint, so its row in `Inputs` changed from dfbe6ec218a79dcbd71a4ca8c032ce0e52684468 to 04110ea406c8946c3e3dd2d3579f3ddf98d663ca. No other line of the planned part changed, so the design, test scenarios, expected outcomes, and verification requirements are the ones the waiver covered. The planned part was 75ddc8e269c0d6d5689937c4cc11ada826958f37 before the update and is 53bdca91fef32423253f660663295145e3fc170c after it. Any other change to the planned part ends the waiver.
- answered: the maintainer, on 2026-12-16, in the #1190 session. They approved four revisions to the plan and test plan, with one targeted plan review and one targeted testing review, and said: "The previous testing review waiver remains valid for the unchanged portions", "Once the reviews establish that the revisions satisfy the acceptance criteria, proceed with Part B", and "Do not initiate another review cycle unless an unresolved acceptance criterion or material regression warrants it." The testing review read planned part 5f486dd8dfdfb1183e65cab389815877b1f480ab. The plan review read 872ab47b63e6ccc73e9c5805428d142e30a67ffa, found TR-041 to TR-043 fixed, and found all three acceptance criteria met. The planned part is now 82d375add967985c08051bdc3d260e7936b24683. The edits since then fix PR-053 to PR-058, and no reviewer has read them. `Assessment` keeps the testing reviewer's own verdict on the earlier version.
- answered: the maintainer, on 2026-12-17, in the #1190 session. They approved merging PR #1258 without the live reruns that completion criterion 3 requires for scenarios 1 (C33), 5 (C37), 6 (C38), and 9 (C48), and said: "Approved. Defer the live reruns of scenarios 1, 5, 6 and 9 to #1245 as an explicit exception for this delivery only.", "Distinguish partial supporting evidence from successful verification of the exact scenarios.", "Preserve the original rerun policy for future deliveries.", and "Ensure #1245 explicitly requires all four outstanding reruns and that #1190 remains open until their results are recorded." The exception covers this delivery only, and criterion 3 stays as written. None of the four has a passing run on the current instructions. The related runs under `Case evidence` are partial support and don't replace the reruns.
- Q1  Whether the PR body lists what was decided about each plan review finding once #1182 merges. Asked in design.md, Open Questions. Until it's answered, the `/plan-review` text stays as it is. Decides: maintainer

## Implementation

Coverage: read at 974fbfcc for the lines this branch changes, with the command in `AGENTS.md`. `_plan_corrections.py` has full line and branch coverage. The gaps are listed under `Gaps`.

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_plan_corrections.py::test_a_reopened_finding_keeps_both_corrections | failed at 7d16c8b1: `assert (0, -1) == (2, 2)`; passes at a2e7b375 |
| C2 | tests/test_plan_corrections.py::test_a_finding_carried_as_fixed_counts_once | failed at 7d16c8b1: `assert (0, -1) == (1, 1)`; passes at a2e7b375 |
| C3 | tests/test_plan_corrections.py::test_the_count_is_the_same_from_either_end_of_a_link and ::test_the_files_give_the_count and ::test_a_link_in_a_code_block_isnt_one | failed at 7d16c8b1: `assert (0, -1) == (1, 1)`; passes at a2e7b375 |
| C4 | tests/test_plan_corrections.py::test_a_finding_with_no_link_isnt_counted | failed at 7d16c8b1: `assert (0, -1) == (0, 0)`; passes at a2e7b375 |
| C5 | tests/test_plan_corrections.py::test_only_a_fix_counts | failed at 7d16c8b1: `assert 0 == 1`; passes at a2e7b375 |
| C6 | tests/test_plan_corrections.py::test_an_unrecorded_review_makes_the_count_unknown and ::test_the_files_give_the_count | failed at 7d16c8b1: `AssertionError: PlanCount(finding='PR-001', corrections=(), baseline=None, total=-1, total_known=False, missing=(), next`; passes at a2e7b375 |
| C7 | tests/test_plan_corrections.py::test_a_damaged_round_file_is_a_lost_round and ::test_the_latest_round_unreadable_gives_no_line_to_copy and ::test_a_line_that_cant_be_right_makes_the_count_unknown | failed at 7d16c8b1: `AssertionError: PlanCount(finding='PR-001', corrections=(), baseline=None, total=-1, total_known=False, missing=(), next`; passes at a2e7b375 |
| C8 | tests/test_plan_corrections.py::test_an_id_no_round_lists_makes_the_count_unknown | failed at 7d16c8b1: `AssertionError: PlanCount(finding='PR-009', corrections=(), baseline=None, total=-1, total_known=False, missing=(), next`; passes at a2e7b375 |
| C9 | tests/test_plan_corrections.py::test_an_unrecorded_review_from_before_the_rule_is_ignored | failed at 7d16c8b1: `assert (0, -1) == (1, 1)`; passes at a2e7b375 |
| C10 | tests/test_plan_corrections.py::test_only_the_rules_own_latest_reassessment_counts and ::test_a_carried_fix_from_before_the_baseline_doesnt_count and ::test_an_older_line_that_names_a_lost_round_adds_no_reason | failed at 7d16c8b1: `assert (0, -1) == (1, 2)`; passes at a2e7b375 |
| C11 | tests/test_plan_corrections.py::test_a_line_that_cant_be_right_makes_the_count_unknown | failed at 7d16c8b1: `AssertionError: PlanCount(finding='PR-001', corrections=(), baseline=None, total=-1, total_known=False, missing=(), next`; passes at a2e7b375 |
| C12 | tests/test_plan_corrections.py::test_a_report_with_no_round_is_refused | failed at 7d16c8b1: `Failed: DID NOT RAISE PlanNotRecorded`; passes at a2e7b375 |
| C13 | tests/test_plan_corrections.py::test_the_command_prints_the_count | failed at 7d16c8b1: `AssertionError: Usage: root corrections [OPTIONS] {rule}`; passes at a2e7b375 |
| C14 | tests/test_corrections.py, whole file | reused, unchanged; passes at a2e7b375 |
| C15 | tests/test_plan_review_skill.py::test_wfctl_gives_the_only_count_before_a_fix and ::test_each_fix_is_recorded_before_the_next_count | failed at 63b36f7e: `assert 'Bash(wfctl corrections --plan*)' in "Read Glob Write Edit Bash(wfctl status*) Bash(wfctl feature-paths*) Bash(wf`; passes at a2e7b375 |
| C16 | tests/test_plan_review_skill.py::test_an_unknown_count_allows_no_fix | failed at 63b36f7e: `assert 'Make no fix, and write no reassessment yet' in '### A defect that keeps coming back Before editing for a finding`; passes at a2e7b375 |
| C17 | tests/test_check_security_findings.py::test_the_check_passes_where_the_trunk_turns_the_setting_on | failed at 075c3d61: `assert (0, []) == (0, ['✓ the t... plan files'])`; passes at 1f7a1d8d |
| C18 | tests/test_check_security_findings.py::test_the_check_refuses_and_says_why and ::test_the_check_refuses_a_trunk_git_cannot_read | failed at 075c3d61: `AssertionError: [] assert 0 == 1` in all 16 clones and errors; passes at 1f7a1d8d |
| C19 | tests/test_check_security_findings.py::test_the_check_agrees_with_filing_the_finding | failed at 075c3d61: `assert 0 == 1` where filing is refused, and `assert [] == ['✓ the trunk...e plan files']` where it's allowed; passes at 1f7a1d8d |
| C20 | tests/test_plan_review_skill.py::test_the_security_rules_read_is_granted_where_the_rule_is_followed | failed at 63b36f7e: `AssertionError: assert 'git show ori...AD:wfctl.json' == 'wfctl check ...rity-findings'`; passes at a2e7b375 |
| C21 | tests/test_test_planning_skill.py::test_the_contract_points_to_the_security_rule | the contract's half, failed at bc4dca05: `assert '"What a security finding puts in the plan files" in the \`/plan-review\` command' in "### Escalations ..."`; passes at 1f7a1d8d. The rubric's half, tests/test_plan_review_skill.py::test_every_file_that_records_an_outcome_points_to_the_security_rule, failed at 63b36f7e: `AssertionError: pre-code-rubric.md`; passes at a2e7b375 |
| C22 | tests/test_plan_review_skill.py::test_an_escalation_with_no_finding_is_named_by_its_own_id | failed at 63b36f7e: `assert 'An escalation with no finding behind it is named by its 'E' ID' in "### What a security finding puts in the plan`; passes at a2e7b375 |
| C23 | tests/test_testing_review_skill.py::test_a_short_security_answer_is_a_source | failed at 63b36f7e: `assert 'Where that rule is on, an 'answered:' line that says who answered, where, and that the maintainer has the outcom`; passes at a2e7b375 |
| C24 | tests/test_plan_review_skill.py::test_a_waiting_blocker_stops_the_run_whichever_file_it_cites and ::test_an_answered_blocker_no_longer_waits and ::test_waits_on_is_for_a_named_decision_maker | failed at 63b36f7e: `assert 'test-plan.md' not in '/ 'in_progr...nding back /'`; passes at a2e7b375 |
| C25 | tests/test_plan_review_skill.py::test_the_reader_is_unchanged_by_a_waits_on_line | can't fail before: shows behavior the change keeps; passes at a2e7b375 |
| C26 | tests/test_plan_review_skill.py::test_the_method_names_no_runner | reused, unchanged; passes at a2e7b375 |
| C27 | tests/test_plan_review_skill.py::test_waits_on_is_for_a_named_decision_maker | failed at 63b36f7e: `AssertionError: assert ''- Waits on: <decision-maker>'' in '## A finding Each finding carries these fields, in this orde`; passes at a2e7b375 |
| C28 | tests/test_plan_review_skill.py::test_a_refused_tracker_write_can_be_reported | failed at 63b36f7e: `AssertionError: comment`; passes at a2e7b375 |
| C29 | tests/test_plan_review_skill.py::test_tasks_records_an_answer_where_later_steps_look | failed at 8ff66add: `assert 'Edit' in ['Read', 'Glob', 'Write', 'Bash', ...]`; passes at 1f7a1d8d. The later-session rule: ::test_a_recorded_answer_stays_valid_in_a_later_session, failed at eae996c4 |
| C30 | tests/test_plan_review_skill.py::test_one_list_says_what_a_run_may_write | failed at 63b36f7e: `assert '3. This run may write these, and nothing else:' in "## 3. The revise mode Reached when section 1 chooses a 'revi`; passes at a2e7b375 |
| C31 | tests/test_plan_review_skill.py::test_a_maintainer_decision_becomes_a_blocker_the_agent_never_clears | failed at 63b36f7e: `assert 'A security finding follows "What a security finding puts in the plan files" instead' in "### A decision only the`; passes at a2e7b375 |
| C32 | `uv run wfctl arch check docs/architecture/design/1190-plan-files-security-exception.md` | can't fail before: an existing check; passes at a2e7b375. The four places match the record |
| C33 | walkthrough | passed at a2e7b375: all three MAJORs escalated, none fixed, since the fixture had no saved round. Runs again with C35 (#1190, issuecomment-7756370386). At 400aea78: not shown, since the reviewer graded the finding MINOR. The rerun on the current text is deferred to #1245 |
| C34 | walkthrough | passed at a2e7b375 (#1190, issuecomment-7756370386) |
| C35 | walkthrough | not shown at a2e7b375: no tasks started and the edited plan was reviewed, but the edit was not a fix. Runs again (#1190, issuecomment-7756370386). At 400aea78, on its own from a report with an open MAJOR: passed. No tasks.md existed between the fix and the next review, as the file log shows |
| C36 | walkthrough | first run recorded at a2e7b375: status stayed `done`, and tasks were written. The second run waits on #912 (#1190, issuecomment-7756370386) |
| C37 | walkthrough | passed at a2e7b375 (#1190, issuecomment-7756370386). The reassessment text changed at 400aea78, and this setup wasn't rerun. C48 followed that text at 400aea78 in a similar setup, which is partial support. The rerun is deferred to #1245 |
| C38 | walkthrough | passed at a2e7b375 (#1190, issuecomment-7756370386). The steps for a damaged round were rewritten at 9f4710dc, and the missing-round setup wasn't rerun. A run with a changed round passed at ff50b562, which is partial support. The rerun is deferred to #1245 |
| C39 | walkthrough | passed at a2e7b375 (#1190, issuecomment-7756370386). At e8008690: passed, and a new session recorded a security answer with none of its content (#1190, issuecomment-7770607640) |
| C40 | tests/test_plan_corrections.py::test_damage_before_the_baseline and ::test_a_missing_scan_file_matters_unless_the_baseline_is_the_latest_round | failed at 7d16c8b1: `AssertionError: PlanCount(finding='PR-001', corrections=(), baseline=None, total=-1, total_known=False, missing=(), next`; passes at a2e7b375 |
| C41 | tests/test_plan_corrections.py::test_a_section_that_isnt_another_review_changes_nothing and ::test_a_review_that_didnt_run_and_a_sign_off_need_no_round | failed at 7d16c8b1: `assert (0, -1) == (1, 1)`; passes at a2e7b375 |
| C42 | tests/test_plan_corrections.py::test_a_mistyped_command_names_the_mistake | failed at 7d16c8b1: `AssertionError: Usage: root corrections [OPTIONS] {rule}`; passes at a2e7b375 |
| C43 | tests/test_plan_corrections.py::test_a_round_with_no_section_is_named and ::test_the_scan_file_says_what_is_wrong_with_it and ::test_a_round_cant_use_the_starting_rounds_section | failed at 7d16c8b1: `AssertionError: PlanCount(finding='PR-001', corrections=(), baseline=None, total=-1, total_known=False, missing=(), next`; passes at a2e7b375 |
| C44 | tests/test_plan_review_skill.py::test_the_reassessment_carries_the_line_wfctl_prints | failed at 63b36f7e: `assert 'copy the '- Round:' line the command prints under its heading, as printed' in '### A defect that keeps coming ba`; passes at a2e7b375. The wrong copy: ::test_a_miscopied_round_line_goes_back_to_the_one_first_printed, failed at eae996c4 |
| C45 | tests/test_plan_corrections.py::test_an_unknown_count_says_what_is_missing and ::test_the_other_unknown_counts_exit_1 | failed at 7d16c8b1: `assert 2 == 1`; passes at a2e7b375 |
| C46 | tests/test_plan_corrections.py::test_a_reassessment_restarts_the_count | failed at 7d16c8b1: `assert ((0, -1) == (2, 2)`; passes at a2e7b375 |
| C47 | walkthrough | failed in part at a2e7b375: stopped before a reviewer and recorded the answer in both files, but the next session asked for it again (#1190, issuecomment-7756370386). At 400aea78: the next `/speckit.tasks` session and the next review both used the answer, and the review still asked the maintainer to confirm it. At e8008690: passed, with the line under `Open clarifications` and no request to confirm the answer (#1190, issuecomment-7770607640) |
| C48 | walkthrough | passed at a2e7b375. The agent also replaced a `Round` line without asking, which left one fix out of later counts (#1190, issuecomment-7756370386). At 400aea78: passed, with the line copied exactly and the count right. The text on recording a report changed after that, and no run shows it. The rerun is deferred to #1245 |
| C49 | tests/test_plan_corrections.py::test_a_section_that_isnt_another_review_changes_nothing | failed at 7d16c8b1: `assert (0, -1) == (1, 1)`; passes at a2e7b375 |
| C50 | tests/test_plan_review_skill.py::test_the_security_rule_is_off_only_where_the_command_says_so | failed at 63b36f7e: `assert 'This rule is off only when the command exits 0' in "### What a security finding puts in the plan files First rea`; passes at a2e7b375 |
| C51 | tests/test_plan_review_skill.py::test_wfctl_gives_the_only_count_before_a_fix | failed at 63b36f7e: `assert 'Bash(wfctl corrections --plan*)' in "Read Glob Write Edit Bash(wfctl status*) Bash(wfctl feature-paths*) Bash(wf`; passes at a2e7b375 |
| C52 | tests/test_plan_corrections_properties.py::test_a_complete_history_gives_the_number_of_fixes_made | failed at 7d16c8b1: `assert got.missing and all(gap.lost for gap in got.missing), got`, with the stub's empty PlanCount; passes at a2e7b375 |
| C53 | tests/test_plan_corrections_properties.py::test_one_more_fix_adds_one_to_its_own_rule_and_nothing_else | failed at 7d16c8b1: `AssertionError: PR-001`; passes at a2e7b375 |
| C54 | tests/test_plan_corrections_properties.py::test_a_known_count_is_never_lower_than_the_fixes_made and ::test_damage_matters_only_from_where_the_history_starts | failed at 7d16c8b1: `AssertionError: PlanCount(finding='PR-001', corrections=(), baseline=None, total=-1, total_known=False, missing=(), next`; passes at a2e7b375 |
| C55 | tests/test_plan_corrections_properties.py::test_copying_the_printed_line_always_settles_the_count | passed at 7d16c8b1, since the stub prints no line to copy. It fails on a copy of a2e7b375 with the ignores-baseline patch, `assert 1 == 0`, and with ignores-line-ids and line-names-earlier-round; passes at a2e7b375 |
| C56 | tests/test_plan_review_skill.py::test_a_lost_round_leaves_its_trace_in_the_plan | failed at 63b36f7e: `assert "If a round file can't be read or restored, ask the maintainer what to do with it" in '### A defect that keeps co`; passes at a2e7b375 |
| C57 | `wfctl fault run`, 29 patches | can't fail before: it checks the tests. F52 (reuses-start-section) survived at first, and the test in a1d94db8 catches it (F59). All 29 killed by a1d94db8; not rerun after 4ab6d354, which only renames imports |
| C58 | tests/test_plan_corrections_properties.py::test_the_generated_histories_include_the_ones_that_matter | written after the code, in e02fcd5b. Removing one kind of damage from the generator makes it fail; passes at a2e7b375 |
| C59 | tests/test_plan_corrections.py::test_one_finding_fixed_twice_counts_twice | failed at 7d16c8b1: `assert (0, -1) == (2, 2)`; passes at a2e7b375 |
| C60 | tests/test_plan_corrections.py::test_an_unreadable_baseline_round_makes_the_count_unknown | failed at 7d16c8b1: `AssertionError: PlanCount(finding='PR-001', corrections=(), baseline=None, total=-1, total_known=False, missing=(), next`; passes at a2e7b375 |
| C61 | tests/test_plan_corrections.py::test_a_lost_round_can_hold_the_only_link and ::test_a_lost_round_can_hold_one_of_two_links and ::test_a_moved_round_whose_number_was_reused_is_still_lost and ::test_a_link_to_a_finding_only_a_lost_round_listed and ::test_a_link_to_a_finding_only_an_unrecorded_review_raised and ::test_a_finding_the_report_leaves_out_takes_its_link_along and ::test_a_lost_round_line_is_read_from_the_plan | failed at 7d16c8b1: `AssertionError: PlanCount(finding='PR-004', corrections=(), baseline=None, total=-1, total_known=False, missing=(), next`; passes at a2e7b375 |
| C62 | tests/test_plan_review_skill.py::test_an_unknown_count_allows_no_fix | failed at 63b36f7e: `assert 'Make no fix, and write no reassessment yet' in '### A defect that keeps coming back Before editing for a finding`; passes at a2e7b375 |
| C63 | tests/test_plan_review_skill.py::test_a_review_settles_the_last_report_before_its_reviewers_start and ::test_the_refinement_gets_the_ids_of_every_finding_to_fix and ::test_a_fix_outside_the_spec_folder_cites_its_commit | failed at 63b36f7e: `assert '### Settle the last report first' in "---\ndescription: Review the feature's plan.md against its spec and design`; passes at a2e7b375 |
| C64 | tests/test_plan_review_skill.py::test_each_fix_is_recorded_before_the_next_count | failed at 63b36f7e: `assert "Record each fix as soon as it's made, as *Record each round's findings* says, before counting the next finding" `; passes at a2e7b375 |
| C65 | tests/test_plan_corrections.py::test_each_recorded_fix_raises_the_count | failed at 7d16c8b1: `AssertionError: Usage: root corrections [OPTIONS] {rule}`; passes at a2e7b375 |
| C66 | tests/test_plan_review_skill.py::test_one_list_says_what_a_run_may_write | failed at 63b36f7e: `assert '3. This run may write these, and nothing else:' in "## 3. The revise mode Reached when section 1 chooses a 'revi`; passes at a2e7b375 |
| C67 | tests/test_plan_corrections.py::test_a_plan_that_cant_be_read_makes_the_count_unknown | supplemental, shows O6. Can't fail before, since the code it tests is already committed; passes at 974fbfcc |
| C68 | tests/test_plan_corrections.py::test_a_report_that_cant_be_read_gives_no_count | supplemental, shows O6. Can't fail before, for the same reason; passes at 974fbfcc |
| C56 (changed) | tests/test_plan_review_skill.py::test_a_lost_round_needs_no_line_in_the_plan | replaces the test above, since the accepted record drops the `Lost round` line; failed at 767bf324; passes at 9f4710dc |
| C61 (changed) | tests/test_rounds.py::test_a_lost_rounds_number_is_never_reused | replaces history 3 and the `Lost round` line tests, for the same reason; failed at 767bf324: `FileNotFoundError: plan-review.rounds.json`; passes at 9f4710dc |
| C69 | tests/test_plan_corrections.py::test_a_second_review_of_the_same_inputs_needs_its_own_round and ::test_a_whole_section_of_a_review_that_didnt_run_ends_the_copies and ::test_the_copies_end_where_the_command_stops_writing_them | supplemental, shows O6: a copied section isn't a review, and any other section is. The last one failed at 8581b9fa: `assert ()`; passes at 165612b3 |
| C70 | tests/test_plan_corrections.py::test_a_round_that_changed_makes_every_count_unknown | supplemental, shows O39 and O43: any edit that leaves a round readable makes every count unknown; failed at 767bf324: `assert 'round 001 changed after wfctl saved it' in []`; passes at 9f4710dc |
| C71 | tests/test_plan_corrections.py::test_recording_the_next_round_doesnt_hide_a_changed_one and tests/test_rounds.py::test_nothing_is_saved_while_a_round_is_changed | supplemental, shows O39: a later round doesn't hide the change, and wfctl saves nothing over it; failed at 767bf324; passes at 9f4710dc |
| C72 | tests/test_plan_review_skill.py::test_a_private_answer_keeps_its_outcome_out_of_every_row and ::test_the_implementing_agent_asks_for_a_private_outcome and tests/test_testing_review_post_code.py::test_the_post_code_review_takes_a_private_case_by_its_ids and ::test_a_private_answer_closes_its_question_unread | supplemental: a private answer stays out of the pushed files and never holds a review open. The last one failed at 8581b9fa; passes at ff50b562 |
| C73 | tests/test_plan_review_skill.py::test_an_answered_outcome_gets_an_obligation_before_tasks | supplemental: an answered outcome has an obligation before tasks are written; passes at ff50b562 |
| C74 | tests/test_plan_corrections.py::test_an_older_copy_of_a_round_makes_the_count_unknown and tests/test_rounds.py::test_each_save_lists_the_rounds_checksum | supplemental, shows O39; failed at 767bf324; passes at 9f4710dc |
| C75 | tests/test_plan_corrections.py::test_a_listed_round_with_no_file_is_lost | supplemental, shows O43; failed at 767bf324; passes at 9f4710dc |
| C76 | tests/test_plan_corrections.py::test_a_round_saved_before_the_list_stays_unknown and tests/test_rounds.py::test_a_round_from_before_the_list_never_gets_a_checksum | supplemental, shows O43; failed at 767bf324; passes at 9f4710dc. The second was renamed at 278a6bb9, where it failed because such a round had no number on the list, and passes at 8ce31c27 |
| C77 | tests/test_plan_corrections.py::test_a_lost_list_makes_the_count_unknown and tests/test_rounds.py::test_a_list_that_cant_be_read_stops_the_save | supplemental, shows O6; failed at 767bf324; passes at 9f4710dc |
| C78 | tests/test_plan_corrections.py::test_no_changed_byte_leaves_the_count_known | supplemental, shows O39, on 300 generated edits; failed at 767bf324; passes at 9f4710dc |
| C79 | tests/test_plan_corrections.py::test_a_damaged_count_never_allows_the_next_fix | supplemental, shows O6: the command exits 1 and prints no count that allows a fix; failed at 767bf324; passes at 9f4710dc |
| C80 | tests/test_rounds.py::test_withholding_an_earlier_rounds_details_keeps_it_listed | supplemental: wfctl's own edit of an earlier round isn't damage; failed at 767bf324; passes at 9f4710dc |
| C81 | tests/test_rounds.py::test_a_save_that_stops_partway_leaves_the_round_with_no_checksum, ::test_a_half_saved_round_keeps_its_number, and ::test_a_save_vouches_only_for_the_rounds_it_wrote | supplemental, shows O39 and O43. The first failed on ff50b562's code and was committed with its fix in 513793e1. Run again against ff50b562's code on 2026-12-16, its four cases failed. The other two failed at 54a70ca0 and pass at 9a5d2eb7 |
| C82 | tests/test_rounds.py::test_a_save_that_stops_anywhere_leaves_every_round_listed | supplemental, shows O39 and O43. It stops six kinds of save before and after each file they write, then loses each round. Five of the six failed at 278a6bb9, and all pass at 8ce31c27. The sixth passed before the fix, since 9a5d2eb7 covers it. `evidence/interrupted-save-experiment` holds the wider run |
| C83 | tests/test_rounds.py::test_a_refused_round_from_before_the_list_keeps_its_number and ::test_a_save_vouches_only_for_the_rounds_it_wrote[details already withheld] | supplemental, shows O39 and O43. All five cases failed at 3cf558b6. The second passes at e2d42536, and the first at 352f2f80 |
| C82 | tests/test_plan_review_skill.py::test_a_report_with_no_saved_round_is_recorded_before_the_next_review | supplemental, shows O41; failed at 54a70ca0; passes at 9a5d2eb7 |
| C84 | tests/test_plan_corrections.py::test_a_missed_review_in_the_minute_of_the_starting_save_makes_the_count_unknown, ::test_a_missed_review_whose_time_goes_backward_makes_the_count_unknown, ::test_a_review_missed_before_the_starting_one_can_look_the_same, and ::test_a_missed_review_in_the_saves_minute_exits_1 | supplemental, shows O6, from the acceptance review of PR #1258; all four failed at f7706e35; passes at e8bcec9b. `evidence/same-minute-experiment` holds the wider run |
| C85 | tests/test_plan_corrections.py::test_a_complete_history_in_one_minute_stays_known | supplemental, can't fail before: complete histories and a repeated scan stay known; passes at e8bcec9b |
| C86 | tests/test_plan_corrections_properties.py::test_no_missed_review_goes_unseen_however_close_the_reviews_are | supplemental, shows O6, on every history of 2 to 4 reviews that are 0 or 1 minute apart. The assumption that reviews are at least a minute apart hid C84; failed at f7706e35; passes at e8bcec9b, where its check on complete histories was also corrected |

### Gaps

| Where | What no test ran | Choice |
| --- | --- | --- |
| `_plan_corrections.py`, `_reassessments` | `plan.md` is missing or can't be read | added C67 |
| `cli.py`, `_plan_corrections_or_exit` | `plan-review.md` can't be read | added C68 |
| `_rounds.py`, the renamed functions | none. This branch changes only their names, and `tests/test_rounds.py` runs them | no test |