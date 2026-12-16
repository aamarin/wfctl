# Testing review: close the gaps #1195 left in plan review

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 5f486dd8dfdfb1183e65cab389815877b1f480ab | test plan |
| design.md | f7bd837206b549cee0cd4a88d53c00054ad3626b | design |
| spec.md | 384e3d2008e6a8cc1c6c68b92f614c32eb573d5f | requirements |
| plan.md | cb1d3a71bde4feba21e811197ac87a795badf3bb | implementation plan |
| research.md | 8c2706778eddba11ff3827f7c65250feadaa754c | research |
| data-model.md | 2097c4c69370b4e582e89072737dc67b0aa5d28e | data model |
| quickstart.md | 9e234a8494e9c6860d5de7b5d3c79d301d996ce6 | quickstart |
| contracts/check-security-findings.md | e5406017bcc2a15e5d1813dcdd3b8a75c1fcf25a | contract |
| contracts/command-text.md | 4fedbabe1ed8a66a8e373ede5be3fb33eb20e21a | contract |
| contracts/corrections-plan.md | 9de0b176c54ee5e18c60b759acc20ea7d83fc3b7 | contract |
| issue #1190 | 0b24fb0cf1215fa9d3826e42146845056f655277 | issue |
| docs/architecture/plan-corrections-from-round-records.md | 04110ea406c8946c3e3dd2d3579f3ddf98d663ca | design record |
| docs/architecture/design/1190-plan-files-security-exception.md | e008d5e8b886ea3169826aedec211d7c00fc80b9 | design record |
| docs/architecture/design/1039-plan-repeats-counted-from-report.md | dc3e333147c7ef43e85247ca196d100f52d4ac20 | design record |
| docs/architecture/security-findings-filing-opt-in.md | 53554bee95f033b36018fd58ea88b6cdbb56f215 | design record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of be61160d1689881074d5177947818aab1579b209
- Context: fresh
- Rubric: the cross-references over the whole plan, and every other part over the limited scope below. The plan claims no exemption, so Exemption claims had nothing to check
- Limited by: the maintainer, on 2026-12-16, who asked for one targeted review of the revised behavior and how it interacts with the existing requirements. Their waiver covers the unchanged parts
- Covered: spec.md FR-010, FR-020, FR-021, FR-025, and User Story 4's third scenario; plan.md "Part B", "Failure behavior", and the PR-022 reassessment; contracts/command-text.md; obligations O13, O28, O41, and O45 to O47; cases C45, C48, C56, and C63 to C66; the failure family rows that name them; and TR-037 to TR-040 against the current files
- Left out: every other obligation and case, and the `Implementation` section. TR-001 to TR-036 keep their earlier status and evidence, and no revision reopens one
- Also read: wfctl/agents/commands/plan-review.md and wfctl/evidence/_rounds.py at 855d903a, comment 7744361727 on #1190, and the existing tests that fix the `/plan-review` wording these revisions change
- Not checked: none of wfctl's tests was run, the model in evidence/property-model/ wasn't run again, and C65 was traced through the recorder's code and not executed

## Findings

### TR-001 · BLOCKER · fixed

- About: O6, C7, P2
- Evidence: test-plan.md § Cases had no case for a missing or unreadable `scans/plan-review.md`, the only evidence of a review nobody recorded.
- Why it matters: code that reads a missing scan as "no reviews ran" would print a known count.
- Response: fixed by C43, which covers a scan file that is missing, unreadable, or has a review time that can't be read. O6, P2, and P10 name it.

### TR-002 · BLOCKER · fixed

- About: O13, O19, O20, O21, O22, O26
- Evidence: test-plan.md § Cases C33 to C39 never had the maintainer answer through `/speckit.tasks`, stopped on a `Waits on` line, named an escalation by its `E` ID, or had a testing reviewer read the short `answered:` line.
- Why it matters: O22 and O26 would rest on text checks alone.
- Response: fixed by C47, which follows User Story 3's independent test, and by C39, which now covers the `E` ID and the short answer. TR-020 reports a separate route that has no live run.

### TR-003 · BLOCKER · fixed

- About: O8, O13, O34
- Evidence: test-plan.md § Cases didn't check that `/plan-review` tells the agent to write the `Round` line.
- Why it matters: the count would never restart after a reassessment.
- Response: fixed by C44, which checks the ordinary and the security form against the form the parser reads, and by C37, which checks the line and the next count. TR-016 reports the narrower gap, the line wfctl prints.

### TR-004 · MAJOR · fixed

- About: O8, C10, P6
- Evidence: test-plan.md § Cases C10 and C11 used one reassessment of the named rule.
- Why it matters: another rule's reassessment could restart this rule's count.
- Response: fixed by C10, where another rule's reassessment changes nothing and the later of two sets the baseline. TR-017 reports the narrower gap.

### TR-005 · MAJOR · fixed

- About: O6, O9, O10
- Evidence: test-plan.md § Cases ran the command only for known counts.
- Why it matters: the command could print 0 or exit 0 for an unknown count.
- Response: fixed by C45, which runs the command and checks exit 1 and that no known count is shown. TR-015 reports the narrower gap.

### TR-006 · MAJOR · fixed

- About: O5, C5
- Evidence: test-plan.md § Cases C5 covered only `applied` and `accepted`.
- Why it matters: a finding deferred in two rounds could read as corrected twice.
- Response: fixed by C5, which now covers every disposition #1182 records, and none, against each next status.

### TR-007 · MAJOR · fixed

- About: O6, C6, C9
- Evidence: test-plan.md § Cases C6 placed the unrecorded review only between two saved rounds.
- Why it matters: plans already under review when #1182 ships would get a count that's too low.
- Response: fixed by C6, which now covers an unrecorded review before the first saved round.

### TR-008 · MAJOR · fixed

- About: O6, C6
- Evidence: test-plan.md § Cases C6 had no round recorded in the same minute as its review.
- Why it matters: a recorded review could read as unrecorded.
- Response: fixed by C6, which now covers that round and expects it to count as recorded. data-model.md rule 6 states how times are compared.

### TR-009 · MAJOR · fixed

- About: O7, C41, § Assumptions
- Evidence: the earlier test-plan.md § Assumptions says "The scan mode can add a second section for one recorded review, which makes the count unknown", and C41 covers only a review that didn't run and a sign-off. spec.md FR-004 makes the count unknown for a review that "has no saved round", and this review has one. research.md R3 now records an "Accepted limit" and names #1228, but neither file names a person who accepted it. test-plan.md has no `accepted risk` row and no `answered:` line for TR-009.
- Why it matters: a recorded review makes the count unknown, against FR-004, and the plan has neither a case for it nor a person's acceptance. The failure is on the safe side, since it asks an extra question and never skips a reassessment.
- Response: fixed by C49 and O7, which expect a known count when two sections share one `Reviewed` line and one saved round. FR-004 now says a second section for a review that already has one isn't another review, and data-model.md rule 5.1 says how the two are matched.

### TR-010 · MAJOR · fixed

- About: O3, C3, P1
- Evidence: test-plan.md § Cases C3 tested only link direction and `same_as`.
- Why it matters: a parser that accepts only the bare ID would drop the link.
- Response: fixed by C3, which now covers a family name and a `Repeats` line inside a code block.

### TR-011 · MAJOR · fixed

- About: O11, O16, C18, C42
- Evidence: test-plan.md § Cases C18 and C42 could pass before the code existed, since Typer already exits 2.
- Why it matters: a missing command would satisfy both.
- Response: fixed by C18, which expects exit 1 and the refusal's reason, and by C42, which checks that the message names the mistake.

### TR-012 · MAJOR · fixed

- About: O22, C24
- Evidence: test-plan.md § Cases C24 covered the stop row and not the revise row or section 3's step 5.
- Why it matters: one BLOCKER could match both rows or neither.
- Response: fixed by C24, which now covers all three places and when the line is written and dropped.

### TR-013 · MAJOR · fixed

- About: O26, C29, P7
- Evidence: test-plan.md § Cases C29 didn't check the `Edit` grant.
- Why it matters: an unattended run could stop at a permission prompt.
- Response: fixed by C29, which now checks the grant. P7 names it.

### TR-014 · MINOR · fixed

- About: § Completion criteria
- Evidence: test-plan.md § Completion criteria named only the cases and walkthroughs.
- Why it matters: a reader could call the plan complete with a failing check.
- Response: fixed by criterion 5, which names `wfctl verify`, `install-skills`, `arch check`, and `doctor`.

### TR-015 · MAJOR · fixed

- About: O6, C45
- Evidence: the earlier test-plan.md § Obligations O6 says the command "prints the count as unknown with the corrections it found, never as zero, and names what is missing". § Cases C45 checks only that it "exits 1" and that "its output never shows a known count". C6 to C8 check the returned count. spec.md FR-005 requires the unknown line, the corrections found, and what is missing.
- Why it matters: a command that exits 1 with no explanation would pass. The agent reads only the command, so it couldn't tell which round to recover.
- Response: fixed by C45, which now checks the unknown line, each correction found, and each missing item by name, including an unlisted ID.

### TR-016 · MAJOR · fixed

- About: O11, O13, O14, C13, C44, C45
- Evidence: the earlier test-plan.md § Cases C13 checks "the reassess line only at 2", and C44 checks that `/plan-review` copies the `Round` line. No obligation or case says wfctl prints it. contracts/corrections-plan.md gives that line at a count of 2 or more and on an unknown count, "naming the latest saved round and the corrections already made in it". C37 shows it only in passing, for a known count.
- Why it matters: a printed line that names the wrong round or finding would make the next count unknown or ask for another reassessment. On an unknown count, the line could be missing with every case passing.
- Response: fixed by C13, which checks the round and corrections in the printed line at a count of 2 and copies it into a reassessment that brings the count to 0. C45 checks that the line is printed for an unknown count. TR-025 reports the narrower gap there.

### TR-017 · MAJOR · fixed

- About: O8, C10, § Assumptions
- Evidence: the earlier test-plan.md § Cases C10 says "the later of two sets the baseline", without two that name the same round. research.md R4 says wfctl uses "the last one in the file when two name the same round", since one run can make several fixes in a round. § Assumptions also says "A reassessment that names no round doesn't restart the count", and no case shows it.
- Why it matters: code that keeps the first of two would ask for a reassessment again right after one was written. Code that restarts on a reassessment with no `Round` line would let a third fix go ahead.
- Response: fixed by C10, which now covers a reassessment with no `Round` line and two that name the same round.

### TR-018 · MAJOR · fixed

- About: O6, O8, C8, C40
- Evidence: the earlier test-plan.md § Obligations O6 makes the count unknown if no round lists "one it links to", with no exception. spec.md FR-004 limits that to when "no reassessment has set a baseline since", and its Clarifications say "Only the named round and later ones have to be complete". § Cases C40 covers only an unrecorded review from before the baseline.
- Why it matters: code could keep the count unknown for a dangling link or an unreadable round file from before the baseline, and pass every case. The maintainer would answer, and the agent would ask again before the next fix.
- Response: fixed by O6 and C40, which put each gap before and after the baseline and check the `at least` total. TR-023 and TR-026 report two narrower gaps.

### TR-019 · MAJOR · fixed

- About: O18, C20, P2
- Evidence: the earlier test-plan.md § Obligations O18 says "Any exit other than 0, or a command that can't run, keeps the rule on", from spec.md FR-012. Its only case, C20, checks "the new command and no `git show` grant". `test_the_security_rule_is_off_only_where_the_trunk_reads_true` in tests/test_plan_review_skill.py asserts the old `git show` wording, and the plan doesn't list it as changed.
- Why it matters: the new text could say what to do on exit 1 and leave out exit 2, which an older wfctl returns. The agent could then write private details in a pushed file.
- Response: fixed by C50, which changes the existing test to expect the rule off only on exit 0, and on for every other exit and a command that can't run.

### TR-020 · MAJOR · fixed

- About: O27, C30
- Evidence: the earlier test-plan.md § Obligations O27 is at level `unit`, and its only case, C30, reads the text. § Policy says every edit under `wfctl/agents/` is "exercised in a live session". spec.md User Story 4's independent test is to "follow the rules for a third fix that cites only the test plan". § Cases C37 doesn't say which file its finding cites. This is MAJOR and not BLOCKER because C37 exercises the same reassessment rule live, and C30 covers this route's text.
- Why it matters: this route has its own order: the count, the reassessment in `plan.md`, then `/test-planning`, all before the reviewers start. An agent could run `/test-planning` first with every case passing.
- Response: fixed by C48, a walkthrough where the third fix is for a BLOCKER that cites only `test-plan.md`. C37 now says its finding cites `plan.md`.

### TR-021 · MAJOR · fixed

- About: § Inputs, § Obligations, C15, P4, P11
- Evidence: the earlier test-plan.md § Assumptions says the 1039 record "has no row under `Inputs`, since this branch amends it". This branch also amended plan-corrections-from-round-records, which has a row. The accepted 1039 amendment says the report's count "is only the reviewer's check afterward", and contracts/command-text.md changes report-format.md to say so. No obligation traces either. C15 checks that the new command is there, not that the manual count is gone.
- Why it matters: `/plan-review` could keep telling the agent to count `fixed` findings beside the new command. The two counts differ when a finding reopens, which is the defect gap 10 describes. C37 could show this only in passing.
- Response: fixed by the `Inputs` row, O37, and C51, which changes the existing test to expect that the count by hand is gone.

### TR-022 · BLOCKER · fixed

- About: O1, O5, C1, C5
- Evidence: at the third review, spec.md FR-003 says "A finding MUST count once for each round where it's open" and was corrected. test-plan.md § Obligations and § Cases never correct the same finding in two rounds. C1 counts 2 from two different IDs. C2 carries one fix. C5 pairs one round's disposition with the next round's status. C13 and C46 don't say that an ID repeats.
- Why it matters: code that counts each finding ID once passes every case. If PR-001 is `applied` in rounds 001 and 002 and is still open in round 003, that code prints 1, and the third fix goes ahead with no reassessment. plan-corrections-from-round-records rejected counting only fixes that work for this reason, since "an agent could make three failed corrections with no reassessment". This is a gap in the tests. The design and data-model.md rule 2 are right.
- Response: fixed by C59, where one finding with no links counts as 2 when it's `applied` in two rounds and stays open, and when it's fixed, reopens, and is fixed again. O1 says "once for each round". C52 catches the same wrong code on generated histories.

### TR-023 · MAJOR · fixed

- About: O6, O9, C11, C40
- Evidence: at the third review, test-plan.md § Cases C40 puts an unreadable round before and after the baseline, and C11 covers a baseline round with no file. No case has the baseline's own round file present and unreadable. data-model.md rule 5.2 says "the first round that matters is the baseline's own", and spec.md FR-004 exempts only a round file "from before that round".
- Why it matters: code that skips unreadable files up to and including the baseline passes every case. It would then give a known count that leaves out the later corrections in that round. This is a boundary missing from the tests, not a design problem.
- Response: fixed by C60, where the baseline's own round file can't be read and its line names no corrections. C54 also catches code that skips that round. TR-032 reports a separate case, where a later review reuses the round's number.

### TR-024 · MAJOR · fixed

- About: O7, C6, C9
- Evidence: at the third review, test-plan.md § Obligations O7 ignores an unrecorded review only when "a later saved round" lists none of the related findings. § Cases C9 covers an unrecorded review "from before the rule's first finding" and one after it. Neither C6 nor C9 has a saved round that lists none of them, then the unrecorded review, then the first round that lists one.
- Why it matters: in that order, the unrecorded review could be where the finding was first raised and fixed, so the count is unknown. Code that accepts any saved round without the findings, instead of a later one, gives a known count that can be too low, and passes every case. This is a gap in the tests. The rule itself is right.
- Response: fixed by C9, which now has that order and expects an unknown count. C54 generates it too.

### TR-025 · MAJOR · fixed

- About: O6, C38, C44, C45
- Evidence: at the third review, test-plan.md § Cases C45 checks that an unknown count prints a `Round` line "which the parser reads back", and not which round or corrections it names. C13 checks both, but only for a count of 2. contracts/corrections-plan.md says the line names "the latest saved round and the corrections already made in it". C38 ends when the agent recovers the round or escalates.
- Why it matters: a line that names the round before the gap can be parsed, so C45 passes. After the maintainer answers and the agent copies it, the gap is still after the baseline, the count stays unknown, and the maintainer is asked again. This is a gap in the tests, not a design problem.
- Response: fixed by C45, which puts the gap before the latest saved round, checks the round and corrections the line names, and copies it to get a known count of 0. C55 checks the same on generated histories.

### TR-026 · MAJOR · fixed

- About: O6, O8, C40, C43
- Evidence: at the third review, test-plan.md § Cases C40 says it covers "each reason in data-model.md rule 5.1 to 5.3" and lists four. Rule 5.1 has another: a missing or unreadable scan file, or a `## Review` time that can't be read. C43 covers it with no baseline. The sources also differ for a bad time before the baseline. Rule 5.1 makes the count unknown with no exception, while spec.md § Clarifications says "Only the named round and later ones have to be complete".
- Why it matters: one bad heading from before the baseline could keep the count unknown after the maintainer answers, so the agent asks again before each fix. `/plan-review` never edits an earlier section, so nothing clears it. This is a gap in the tests and a missing exception in data-model.md rule 5.1. The baseline design is right, and the failure never skips a reassessment.
- Response: fixed by data-model.md rule 5.3, which now ignores an unreadable time from before the starting round, and by C40, which covers one before and after the baseline and a missing scan file with a baseline.

### TR-027 · MAJOR · fixed

- About: O11, C13
- Evidence: at the third review, test-plan.md § Cases C13 checks the counts 0, 1, and 2, with "the reassess line only at 2". spec.md FR-006 and O11 say "At 2 or more". No case has a known count above 2.
- Why it matters: code that compares with exactly 2 passes, and prints no instruction at 3. A plan can reach 3 before its first count, such as when one round records three fixes. This is a missing boundary in the tests, not a design problem.
- Response: fixed by C13, which now checks a count of 3 and expects the reassess line and the `Round` line at both 2 and 3.

### TR-028 · MAJOR · fixed

- About: O13, O14, C15, C16, C44
- Evidence: at the third review, contracts/command-text.md, row "A defect that keeps coming back", gained two rules that no obligation or case in test-plan.md § Obligations and § Cases names. The agent asks the maintainer whether to move a round file that can't be read or restored, "since #1182's recorder refuses to save another round while it's there". With auto-approve off, a reassessment that comes due after the user answered the table "gets its own row and answer before that fix".
- Why it matters: the shipped text could leave out both rules with every case passing. Without the first, the maintainer answers and the agent still can't record its next fix, so the next count stops again. Without the second, the agent could apply a reassessment the user never saw. This is a gap in the tests, not a design problem.
- Response: fixed by O41 and C56, which check both rules and a third one, that recording a report again includes the decisions already made.

### TR-029 · MINOR · fixed

- About: O6, C7
- Evidence: at the third review, test-plan.md § Cases C7 covers a round file with "a wrongly typed field" and doesn't say which. plan.md Part B step 1 lets the reader in `_rounds.py` decide whether a file is valid. At PR #1225's head, f36547e5, that reader accepts any text as `recorded_at` and an empty object as `entries`.
- Why it matters: a test that picks a field the reader already refuses would miss both. A bad time could cause a traceback. An empty object reads as a round that lists nothing, which can hide an unrecorded review. This is a gap in the tests, not a design problem.
- Response: fixed by C7, which names both values, and by data-model.md rule 5.2, which says neither file can be read.

### TR-030 · MINOR · fixed

- About: O8, C46
- Evidence: at the third review, test-plan.md § Cases C46 says "the total still lists every correction". data-model.md defines `total` as a number, and contracts/corrections-plan.md lists only the corrections since the reassessment.
- Why it matters: a test written from C46's wording could expect output the contract doesn't give. This is wording in the test plan, not a design problem.
- Response: fixed by C46, which now says the total still counts every correction.

### TR-031 · MAJOR · fixed

- About: O7, O39, C9, C54, FR-004, data-model.md rule 5.1
- Evidence: at the fourth review, the sources disagree on which round starts the history. data-model.md rule 5.1 uses "the latest readable round that lists none of the family", and the first part of spec.md FR-004 says the same. plan-corrections-from-round-records says only "a review from before the rule's first finding doesn't matter", spec.md § Edge Cases says "a later saved round from before the rule's first finding", and test-plan.md § Obligations O7 agrees with those two. The rules differ when a report leaves out a finding that an earlier one listed. test-plan.md § Cases C54 can't show this, because the generator lists every finding in every later round. Its expected starting round is the last whole round before the first listing, so it checks the record's rule and not data-model.md's.
- Why it matters: PR-001 is `applied` in round 001 and again in a second review that nobody recorded. The next report leaves PR-001 out, and the one after adds PR-003 with `Repeats: PR-001`. The model prints a known count of 1, and the rule was corrected twice. That breaks SC-002, and code written from rule 5.1 passes every case. With PR-001 still listed, the count is unknown. The skill tells the reviewer to carry every finding forward, but PR #1225's recorder accepts a report that doesn't, and report-format.md plans for "a link to an ID that isn't in the report".
- Response: fixed by data-model.md rule 5.1 and FR-004, which now take the latest readable round that comes before the first one listing any of the rule, and by C9, which has this history. C54's generator now leaves a listed finding out of some reports, and C57 has the wrong implementation. In the copied model, the history reads unknown and names the unrecorded review.

### TR-032 · MAJOR · fixed

- About: O9, O39, O41, C11, C54, C56, C60
- Evidence: at the fourth review, the `Round` line names its round only by number, and a number can be reused. contracts/command-text.md has the agent ask "whether to move it out of the folder" when a round file can't be read, so that another round can be saved. PR #1225's recorder then gives the next round the highest remaining number plus one. test-plan.md § Cases C54 deletes or damages a round after the history is built and never reuses its number. C11 and C60 cover a baseline round with no file and one that can't be read, and C56 checks only that the agent asks before moving the file.
- Why it matters: PR-001 is corrected in rounds 001 and 002. The reassessment says `- Round: 003`, and PR-001 is then `applied` in round 003. That file becomes unreadable, the maintainer agrees to move it, and review 4 is saved as a new 003. The model prints a known count of 0, and one correction was made since the baseline. The baseline now points to a different review, and the lost one looks like it came before it. data-model.md "Rules that always hold", 4, says this count is unknown. A third fix after the reassessment can then go ahead uncounted.
- Response: fixed for the history above by contracts/command-text.md, which has the agent delete every `Round` line that names a moved round in the same step, and by O41 and C56, which check that text. In the copied model, the count reads unknown with the line deleted. TR-038 reports a narrower gap, where the moved file held a link. TR-040 covers a file that goes missing without anyone moving it.

### TR-033 · MAJOR · fixed

- About: O3, O39, C3, C40, C54, FR-002, data-model.md rules 4 and 5
- Evidence: at the fourth review, data-model.md rule 5 says nothing before the starting round can make the count unknown, and rule 4 says a lost earlier round "can only cost an extra reassessment". `same_as` links come from the round records (research.md R1). At PR #1225's head, the recorder takes a `same_as` to another ID only in the first round that lists the finding. Later rounds link the finding to its own earlier entry. So losing that one round loses the link. test-plan.md § Cases C54 can't show this, because the model keeps `links` apart from the rounds, and damage never removes one.
- Why it matters: round 002 adds PR-004 with `same_as` PR-001, and the reassessment under PR-004 names round 003. Round 002 is then lost. PR-001 is corrected in round 004 and PR-004 in round 005. Without the link, the model prints a known count of 1 for PR-004, and the rule was corrected twice since the baseline. With round 002 in place, it prints 2. That breaks SC-002 and FR-002. This is the rarest of the three undercounts, since it needs `same_as` to be the only link. A `Repeats` line in the report survives the loss.
- Response: fixed for the history above by data-model.md rule 5.6, FR-004, and the amended record, which make the count unknown for every finding, and by C54 and C61. In the copied model, the history reads unknown, and it reads a known 2 with round 002 in place. TR-037 reports a narrower gap, where the finding also has a `Repeats` line.

### TR-034 · MAJOR · fixed

- About: O6, O39, C43, C54, C57
- Evidence: at the fourth review, data-model.md rule 5.3 says "every round after the starting round has its own section in `scans/plan-review.md`". test-plan.md § Cases has no readable scan file that lacks a saved round's section. C43 covers a scan file that is missing, unreadable, or has a bad time, and C54's five kinds of damage don't include a missing section. Two wrong implementations passed all 5 properties: one that drops this check, and one that compares only the number of sections with the number of rounds.
- Why it matters: if the scan file is rewritten with only its newest sections, the sections of unrecorded reviews are gone too. Code without this check prints a known count from a file that can't show which reviews ran, which FR-004 makes unknown. spec.md § Edge Cases already describes a missing scan section, so the state can occur.
- Response: fixed by C43, which has a missing section with and without an unrecorded review, by C54's sixth kind of damage, and by both wrong implementations in C57. The properties still miss the one that compares totals, and C43 is what catches it.

### TR-035 · MINOR · fixed

- About: O8, C10
- Evidence: at the fourth review, test-plan.md § Cases C10 says "the later of two sets the baseline", which can mean the later round or the later place in the file. research.md R4 means the highest round. An implementation that always takes the last line in the file passed all 5 properties, because the generator writes the lines in round order.
- Why it matters: if an older reassessment sits lower in `plan.md`, that code uses the older baseline and asks for a reassessment that was already written. It never skips one.
- Response: fixed by C10, where the line with the higher round comes first in the file. C57 has the wrong implementation.

### TR-036 · MINOR · fixed

- About: O7, C41, C49
- Evidence: at the fourth review, data-model.md rule 5.3 ignores a section dated after the latest round, and no case in test-plan.md § Cases says so. An implementation that counts such a section as an unrecorded review passed all 5 properties.
- Why it matters: that code asks the maintainer an extra question. It never skips a reassessment.
- Response: fixed by C41, which has a section dated after the latest round, with the current report recorded. C57 has the wrong implementation.

### TR-037 · MAJOR · fixed

- About: O39, O43, C54, C61, FR-004, data-model.md rule 5.6
- Evidence: at the fifth review, the sources disagree on the first sign of a lost link. spec.md FR-004 says "a finding's first entry was in a round that can't be read", and the amended record says "A link may be lost with a round that can't be read". data-model.md rule 5.6 limits that to a finding that "has no `Repeats` line". PR #1225's recorder doesn't connect the two fields, so one finding can have a `Repeats` link to PR-001 in the report and a `same_as` link to PR-002 in its first round. test-plan.md § Cases C54 can't show this, because the generator gives each finding one link or the other. Its expected result also leaves out a finding with a `Repeats` line. C61 covers a finding whose only link is `same_as`.
- Why it matters: round 002 adds PR-004 with `Repeats: PR-001` and `same_as` PR-002, the reassessments name round 003, and round 002 is then lost. PR-001 is corrected in round 004 and PR-002 in round 005. The model prints a known count of 1 for each, and the rule was corrected twice. With round 002 in place, it prints 2. That breaks SC-002 and FR-004, and code written from rule 5.6 passes every case. It's MAJOR, like TR-033, because it needs a lost round and a finding with both links.
- Response: fixed. data-model.md rule 5.2, spec.md FR-004, and the accepted record now make any lost round unknown for every finding, whatever links it has. O43 says the same, and C61's history 2 is this one. C57 has the code that ignores a lost round.

### TR-038 · MAJOR · fixed

- About: O41, O43, C54, C56, C61, contracts/command-text.md, data-model.md rule 5.6
- Evidence: at the fifth review, when the maintainer agrees to move an unreadable round file, contracts/command-text.md has the agent delete each `- Round:` line that names the round, "because the recorder can give its number to the next round". It says nothing about a `same_as` link the file held. PR #1225's recorder looks for a finding's earlier entry only in the files it has. If the moved file was the only one that listed PR-004, the next round records PR-004 as new, with no `same_as` unless the agent gives it again. None of rule 5.6's three signs shows that. test-plan.md § Cases C56 checks only the text about the `Round` lines. C54's generator never moves a file, and it assumes that the next round is given an unsaved link again.
- Why it matters: round 002 adds PR-004 with `same_as` PR-001, and its file becomes unreadable. The maintainer agrees to move it, and review 3 is saved as a new 002 without the link. The count is unknown until the maintainer answers and the agent writes the reassessments for round 002. PR-001 is then corrected in round 003 and PR-004 in round 004. The model prints a known count of 1 for each, and the rule was corrected twice. The amended record says the count stays unknown after the maintainer answers when evidence it needs is missing. This history follows the contract's own steps.
- Response: fixed. contracts/command-text.md has the agent add a `Lost round` line in the same step that moves the file, and rule 5.2 keeps the count unknown while that line is there. C56 checks the text, C61's history 3 is this one, and C57 has the code that ignores the line.

### TR-039 · MINOR · fixed

- About: O43, C45, C61, contracts/corrections-plan.md
- Evidence: at the fifth review, the lost-link example for PR-001 ends "the reassessment carries: - Round: 003, after PR-005". In that example, PR-005 is no longer linked to PR-001. No source says whether the line names corrections of the rule or every correction in the round. test-plan.md § Cases C45 says the line names "the latest round and its corrections", and C61 doesn't check the line. The model names only the rule's own corrections, so it prints `- Round: 003` for this history. If the example's line is copied, the model adds a second reason, "baseline names a finding with no correction".
- Why it matters: a test written from the example and code written from the model disagree. If the parser accepts only the rule's own corrections, the example's line gives a reason that isn't a lost link, which "Rules that always hold", 5, rules out.
- Response: fixed. contracts/corrections-plan.md and rule 5.5 say the line names only corrections of the named finding's own rule, the example now reads `- Round: 003`, and C61 checks it.

### TR-040 · MINOR · fixed

- About: O39, C43, C54, data-model.md "Rules that always hold", 3 and 4, and "A limit"
- Evidence: at the fifth review, test-plan.md § Obligations O39 and data-model.md say a known count is never lower than the fixes made, for any damaged history. "A limit" gives one exception, a finding no link names. The generator can't produce four others, and the model gives a known count that's too low for each:
  1. An unrecorded review raises and fixes PR-001, the next report leaves it out, and a later one lists it again. The record's rule ignores that review.
  2. The baseline's round file goes missing without anyone noticing, and the next review reuses its number. The agent deletes a `Round` line only when it moves a file.
  3. A review is unrecorded, and the section for the next saved round is also missing. That round is then matched to the unrecorded review's section.
  4. The current report still lists PR-002 but has lost its `Repeats` line.
- Why it matters: a reader would take the rule as covering these, and the files can't show any of them. The third also affects C43, which has an unrecorded review that "makes the number of sections equal the number of rounds" and doesn't say where it falls. If the test puts it just before the round with no section, the count is known under rule 5.3, and the test can't pass.
- Response: fixed. data-model.md § Limits lists all five histories, and "Rules that always hold", 3, SC-002, and O39 point to it. C43 puts the unrecorded review after the round with no section.

### TR-041 · MAJOR · open

- About: O45, C63, C48
- Evidence: contracts/command-text.md, row "Section 4, a new step before the reviewers start", says the step "replaces the rule that skips the refinement when the planned part changed". test-plan.md § Cases C63 checks only that "And no other finding" is gone, and doesn't name this rule. wfctl/agents/commands/plan-review.md section 4, item 6, still says "A planned part that no longer matches means the refinement already ran and only its review is owed, so don't refine it again". `test_a_refined_plan_with_its_blocker_still_carried_goes_to_review` in tests/test_testing_review_skill.py requires the other half, "and the planned part still matches", and the plan doesn't list that test as changed. C48's setup doesn't say that the planned part has changed.
- Why it matters: text that adds the settling step and keeps the skip rule passes C63 and the existing test. Any edit to the planned part triggers the rule, including the `Inputs` row that a `plan.md` fix updates. An agent that fixed one finding and then restarted would be told not to refine again, so the other findings that cite `test-plan.md` would reach the reviewers with no disposition. FR-025 rules that out.
- Response: have C63 check that the skip rule is gone, in both its sentences, and that a changed planned part doesn't end the settling. List the existing test above as changed, along with `test_the_refinement_gets_the_ids_of_the_test_plan_blockers` in tests/test_plan_review_skill.py, which requires "no other finding".

### TR-042 · MAJOR · open

- About: O13, O46, C64, C65
- Evidence: plan.md § Failure behavior says "A fix that wfctl refuses to record stops the next related fix, since the count would be too low". No row of test-plan.md § Obligations or § Cases gives that outcome, and contracts/command-text.md doesn't state it either. O13 and C64 say only that a fix is recorded before the next count. C65 shows that the count stays at 1 when the second fix isn't recorded, and not what the agent does then. The recorder in wfctl/evidence/_rounds.py refuses a fix in several cases, such as an earlier round file it can't read or a report with no identity row for the edited file.
- Why it matters: text that tells the agent to record each fix and says nothing about a refusal passes every case. After a refusal, the agent could run the next count, read a known 1 where the rule was corrected twice, and make the third fix with no reassessment.
- Response: add the outcome to O13, and have C64 check that `/plan-review` makes no related fix until a refused one is recorded. Add the rule to the row "Record each round's findings" in contracts/command-text.md, so the text and the test have one source.

### TR-043 · MINOR · open

- About: O28, C31, C66
- Evidence: test-plan.md § Obligations O28 says `/plan-review` "says what a review may edit in `plan.md` before its reviewers start". contracts/command-text.md, row "A decision only the maintainer makes", step 1, gives three things: the items, the reassessment, and "the fixes the settling step makes". § Cases C66 checks only that the old sentence about the items is gone, and C31 covers the gap 8 wording, which is about the items.
- Why it matters: text that allows the items and the reassessment and leaves out the fixes passes C66. It would contradict the settling step for a MAJOR that cites `plan.md`. This is MINOR because C48 has that MAJOR in a live run, so the contradiction would likely show there.
- Response: have C66 check that the sentence names all three.

## Disagreements

- contracts/command-text.md says to check each finding before fixing it, and to record one that an earlier run already fixed. It doesn't say to record all of those before the first count, and a related one recorded late would make that count too low. This isn't a finding, since section 3, step 2, already has the agent check every finding before editing, and the settling step follows it.
- O41 says earlier decisions are listed again only for a lost round. contracts/corrections-plan.md prints "with every decision already made on it" for any report with no saved round, including one that was never recorded. This isn't a finding, since a first recording has no stored decisions to repeat.
- tasks.md has no task for C63 to C66 yet. This isn't a finding about the test plan, since tasks are written from it.
- #1228 says the maintainer decides how to recognize a second scan section, and research.md R3 already chooses comparing the `Reviewed` lines. This isn't a finding, since FR-004 states the outcome C49 checks.
- § Completion criteria 4 leaves one question for the maintainer, and § Escalations says "None." This isn't a finding, since the criterion names who decides and when they're asked.
