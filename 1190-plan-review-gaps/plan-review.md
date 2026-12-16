# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | cb1d3a71bde4feba21e811197ac87a795badf3bb | technical strategy |
| spec.md | 384e3d2008e6a8cc1c6c68b92f614c32eb573d5f | requirements |
| design.md | f7bd837206b549cee0cd4a88d53c00054ad3626b | design-record index |
| research.md | 8c2706778eddba11ff3827f7c65250feadaa754c | planning evidence |
| data-model.md | 2097c4c69370b4e582e89072737dc67b0aa5d28e | planning evidence |
| quickstart.md | 9e234a8494e9c6860d5de7b5d3c79d301d996ce6 | planning evidence |
| contracts/check-security-findings.md | e5406017bcc2a15e5d1813dcdd3b8a75c1fcf25a | contract |
| contracts/command-text.md | f16761ec8af7d296ec21fd390a600fdc163ac867 | contract |
| contracts/corrections-plan.md | 9de0b176c54ee5e18c60b759acc20ea7d83fc3b7 | contract |
| test-plan.md (planned part) | 872ab47b63e6ccc73e9c5805428d142e30a67ffa | test plan |
| testing-review.md | 6203a834a929730d16f6ba5ca7a31847eb5c4f9e | testing review |
| evidence/property-model/README.md | 2882b8793c67a6d6ccc4c3b920fee382271f6409 | model evidence, unchanged and not re-read |
| evidence/property-model/round-5/histories.py | 5fe07fd637374602701cafe2c6c9078f9e07fbff | model evidence, unchanged and not re-read |
| evidence/property-model/round-5/model.py | 1472c4252c8ae8e16f09d6b51dd4f4e0c5fabc60 | model evidence, unchanged and not re-read |
| evidence/property-model/round-5/regressions.py | 629d832b82a80aada61a64a89cbdd8f92471620e | model evidence, unchanged and not re-read |
| evidence/property-model/round-5/run.py | 68756012860fe6ceaa86c321d2ceda2cd8d4c930 | model evidence, unchanged and not re-read |
| evidence/property-model/round-5/test_props.py | 5e8edfdc319b5a7bc90eccb926d3fdd6790a6fa6 | model evidence, unchanged and not re-read |
| docs/architecture/plan-corrections-from-round-records.md | 04110ea406c8946c3e3dd2d3579f3ddf98d663ca | design record |
| docs/architecture/design/1190-plan-files-security-exception.md | e008d5e8b886ea3169826aedec211d7c00fc80b9 | design record, unchanged and not re-read |
| docs/architecture/design/1039-plan-repeats-counted-from-report.md | dc3e333147c7ef43e85247ca196d100f52d4ac20 | design record, unchanged and not re-read |
| docs/architecture/plan-edit-requires-new-review.md | f3de99cf11f873dde766ca89c014ceaa77b942b4 | design record, unchanged and not re-read |
| docs/architecture/security-findings-filing-opt-in.md | 53554bee95f033b36018fd58ea88b6cdbb56f215 | design record, unchanged and not re-read |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy, unchanged and not re-read |
| .specify/memory/constitution.md | absent | constitution |
| plan-review.plan.md | 1f58889e24037669c7f42c9b17c311d03b23735a | base of this re-review |

## Review scope

- **One targeted review,** as the maintainer set on 2026-12-16: the revised behavior and how it interacts with the existing requirements. Unchanged parts weren't reopened.
- Covered: `plan.md` against its copy; `spec.md` FR-010, FR-021, FR-025, and User Story 4's third scenario; `contracts/command-text.md`; `quickstart.md`; `test-plan.md` O13, O28, O41, O45 to O47, C45, C48, and C63 to C66; the acceptance line in `docs/architecture/plan-corrections-from-round-records.md`; PR-049; and TR-041 to TR-043.
- The contract was read against the shipped text in `wfctl/agents/commands/plan-review.md` and the recorder in `wfctl/evidence/_rounds.py`, looking for rules that contradict each other, a loop or dead end for an unattended run, and a step the recorder would refuse.
- Lenses: all four required lenses, applied to the covered parts only
- Conditional lenses: security and reliability did not apply, since the revisions change no rule about security details and no trust boundary
- **`testing-review.md` read an earlier planned part,** 5f486dd8dfdfb1183e65cab389815877b1f480ab. The test plan was edited afterward for TR-041 to TR-043, and no second testing review is planned, so this review judged those three from the current files. The test plan's `Assessment` still names the earlier planned part with the verdict `gaps`, and the waiver under `Open clarifications` says any other change to the planned part ends it. `/speckit.implement` compares that identity, so it stops until the maintainer extends the waiver or a testing review runs.
- Settled by the maintainer and not reviewed: MINOR findings stay with #1184, a lost round makes every count unknown, testing uses properties plus fixed cases, and `/speckit.implement` passes only BLOCKERs.
- `tasks.md` has no task for C63 to C66. Tasks are written from the plan, so that isn't a finding about the plan.
- Not checked: none of wfctl's tests was run, and the model wasn't run again. C65 and the recorder's refusals were traced through the code.
- Reviewers: one agent, which ran the lenses in sequence

## Summary

BLOCKER: 0
MAJOR: 2
MINOR: 4

No BLOCKER findings identified in this review. PR-049 is fixed. TR-041, TR-042, and TR-043 are recorded as PR-050, PR-051, and PR-052, and all three are fixed in the current files.

The two open MAJOR findings are PR-053, a reassessment the PR-029 family now owes, and PR-054, where a BLOCKER that waits on the maintainer and cites only the test plan starts another review instead of stopping. The four MINOR findings are places where the contract disagrees with the rest of the command or with the recorder.

The maintainer's three acceptance criteria:

1. **Every undecided finding gets a disposition before the next review: met.** The settling step covers every open BLOCKER and undecided MAJOR, whichever file it cites and whichever row chose the review. PR-054 is about what happens after a finding is settled.
2. **Agents can record authorized decisions and reassessments: met.** Section 3's list allows the `answered:` line, the `## Reassessment` section, and the round records, and the settling step follows that list. PR-056 is one description the contract leaves out of date.
3. **Correction measurements reflect the work performed: met.** Each fix is recorded before the next count, related fixes are made separately, and a refused recording stops further fixes of that rule. The recorder keeps the earlier decisions, so C65's 0, 1, 2 is what the code gives. PR-057 and PR-058 are about what the agent does when a recording is refused.

Two `Repeats` families changed in this review:

1. **PR-029 (text rule with no case)** has five fixed findings: PR-029, PR-040, PR-050, PR-051, and PR-052. `plan.md` has no `### PR-029` subsection, which PR-053 reports.
2. **PR-022 (planning files disagree)** has three: PR-022, PR-033, and PR-049. `plan.md` has its reassessment under `### PR-022`, with five answers and the choice to continue. PR-056 is a new open one.

The PR-004 and PR-003 families are unchanged, and `plan.md` still has both reassessments.

## Findings

### PR-001: A missing or unreadable scan file has no case (TR-001)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C43, `§ Obligations` O6, and families P2 and P10
  - `data-model.md § Rules` 5.3
- Finding: The earlier test plan had no case for a scan file that is missing, unreadable, or has a review time that can't be read.
- Why it matters: A missing scan file would have read as "no reviews ran", with a known count.
- Suggested response: Fixed by C43, and rule 5.3 now states the outcome.
- Corroborated by: testing review, confirmed against the cited files

### PR-002: Several changed instructions are never exercised live (TR-002)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C39 and C47
  - `plan.md § Live runs`, which now names C47
- Finding: The earlier walkthroughs never answered a question through `/speckit.tasks`, stopped on a `Waits on` line, named an escalation by its `E` ID, or read the short `answered:` line.
- Why it matters: Two obligations rested on text checks alone.
- Suggested response: Fixed by C47 and the wider C39. PR-028 covers a separate route with no live run.
- Corroborated by: testing review, confirmed against the cited files

### PR-003: No case checks the instruction to write the Round line (TR-003)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C37 and C44
  - `contracts/command-text.md`, rows "A defect that keeps coming back" and "What a security finding puts in the plan files"
- Finding: No case checked that `/plan-review` tells the agent to write the `Round` line in the ordinary and the security form.
- Why it matters: The count would never have restarted.
- Suggested response: Fixed by C44 and C37. PR-024 covers the line wfctl prints.
- Corroborated by: testing review, confirmed against the cited files

### PR-004: Unrelated and repeated reassessments have no case (TR-004)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C10
- Finding: The earlier cases used one reassessment of the named rule.
- Why it matters: Another rule's reassessment could have restarted this rule's count.
- Suggested response: Fixed by C10. PR-025 covers what it leaves out.
- Corroborated by: testing review, confirmed against the cited files

### PR-005: The command's output for an unknown count is untested (TR-005)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C45
- Finding: No case ran the command on an unknown count.
- Why it matters: The command could have printed 0 or exited 0.
- Suggested response: Fixed by C45, which checks exit 1 and that no known count is shown. PR-023 covers the rest of the output.
- Corroborated by: testing review, confirmed against the cited files

### PR-006: Dispositions that aren't corrections are untested (TR-006)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C5
- Finding: C5 covered only `applied` and `accepted`.
- Why it matters: A finding deferred twice could have read as corrected twice.
- Suggested response: Fixed by C5, which now covers every disposition #1182 records, and none.
- Corroborated by: testing review, confirmed against the cited files

### PR-007: An unrecorded first review is untested (TR-007)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C6
- Finding: No case put the unrecorded review before the first saved round.
- Why it matters: Plans already under review would have had a count that is too low.
- Suggested response: Fixed by C6.
- Corroborated by: testing review, confirmed against the cited files

### PR-008: A round recorded in the same minute as its review is untested (TR-008)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C6
  - `data-model.md § Rules` 7
- Finding: No case compared a heading written to the minute with a `recorded_at` in the same minute.
- Why it matters: A recorded review could have read as unrecorded.
- Suggested response: Fixed by C6 and rule 7.
- Corroborated by: testing review, confirmed against the cited files

### PR-009: A section the scan mode writes reads as an unrecorded review (TR-009)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `spec.md § FR-004` and `§ Edge Cases`
  - `data-model.md § Rules` 6
  - `research.md § R3`
  - `test-plan.md § Cases` C49
- Finding: A second scan section for a recorded review made the count unknown, and no case covered it.
- Why it matters: A recorded review would have made the count unknown, against FR-004.
- Suggested response: Fixed. Two sections with the same `Reviewed` line are one review, and C49 tests both a matching and a different line.
- Corroborated by: testing review, confirmed against the cited files

### PR-010: Valid forms of the Repeats line are untested (TR-010)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C3
- Finding: C3 didn't cover a link with a family name.
- Why it matters: A parser for the bare ID alone would have dropped every link in use.
- Suggested response: Fixed by C3, which also covers a `Repeats` line inside a code block.
- Corroborated by: testing review, confirmed against the cited files

### PR-011: Two cases can pass before the code exists (TR-011)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C18 and C42
- Finding: Both cases accepted the exit Typer already gives for a missing command or option.
- Why it matters: A missing command would have satisfied them.
- Suggested response: Fixed. C18 expects exit 1 and the reason, and C42 checks the message.
- Corroborated by: testing review, confirmed against the cited files

### PR-012: Only one reader of the Waits on line is covered (TR-012)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C24
  - `contracts/command-text.md`, row "Section 1, stop row and revise row, and section 3, step 5"
- Finding: The revise row and step 5 were in neither the cases nor the contract.
- Why it matters: One BLOCKER could have matched both rows or neither.
- Suggested response: Fixed in both files, including when the line is written and dropped.
- Corroborated by: testing review, confirmed against the cited files

### PR-013: The Edit grant for /speckit.tasks has no case (TR-013)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C29, and family P7
- Finding: No case checked that the command may edit the two files.
- Why it matters: An unattended run could have stopped at a permission prompt.
- Suggested response: Fixed by C29.
- Corroborated by: testing review, confirmed against the cited files

### PR-014: The completion criteria leave out required checks (TR-014)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Completion criteria` 5
- Finding: The criteria named only the cases and walkthroughs.
- Why it matters: The test plan could have read as complete with a failing check.
- Suggested response: Fixed by criterion 5.
- Corroborated by: testing review, confirmed against the cited files

### PR-015: A BLOCKER that cites only the test plan is fixed with no count or reassessment

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md § FR-010` and `§ FR-020`, which now name a fix made before a review starts
  - `contracts/command-text.md`, row "Section 4, item 6"
  - `test-plan.md § Cases` C15 and C30
- Finding: The plan added the count to the revise mode only, and such a BLOCKER is fixed in the review mode.
- Why it matters: A third fix could have gone ahead with no count.
- Suggested response: Fixed. The contract runs the count on that route and lets a review write the reassessment before its reviewers start.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-016: Nothing makes an unknown count known after the maintainer answers

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md § Clarifications` and `§ FR-004`
  - `contracts/command-text.md`, row "A defect that keeps coming back"
  - `data-model.md § Rules` 5.2, 5.3, and 5.6
- Finding: No text said to write the `Round` line after the answer, or whether a reassessment clears a link to an unlisted finding.
- Why it matters: The agent would have escalated the same finding again.
- Suggested response: Fixed. The reassessment is written only after the answer, and a baseline clears an unrecorded review. By the decision of 2026-12-15, it no longer clears a link to an unlisted finding. The agent reuses the earlier answer instead, so the same question still isn't asked twice. PR-030 and PR-031 covered two cases where that exit did not work, and both are fixed.
- Corroborated by: architecture and boundaries, adversarial implementation

### PR-017: Fixes from before a reassessment still count when they share its round

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `spec.md § FR-007`
  - `data-model.md § Rules` 4
  - `docs/architecture/plan-corrections-from-round-records.md § Decision`, step 4
  - `test-plan.md § Cases` C46
- Finding: A round was the smallest unit a restart could name, so the count stayed at 2.
- Why it matters: The command would have asked for a reassessment without end.
- Suggested response: Fixed. The baseline names the corrections already made in its round, and the amended record is accepted.
- Corroborated by: adversarial implementation

### PR-018: The reviewer's own family count is left behind when the count moves

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `plan.md § Part B`, step 2
  - `contracts/command-text.md`, rows for `report-format.md` and `SKILL.md`
  - `docs/architecture/design/1039-plan-repeats-counted-from-report.md § Decision`
- Finding: The plan moved the family's count to a command the skill can't name.
- Why it matters: The reviewer's check would have had a threshold and no count.
- Suggested response: Fixed. The reviewer's count stays as a check after the fixes, its limit is stated, and the accepted amendment says the same. PR-029 covers how that is verified.
- Corroborated by: architecture and boundaries, requirements and traceability

### PR-019: The code is written before the maintainer accepts the records behind it

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `plan.md § Records the maintainer accepts first`
  - the `status` and `Log` of the three records it lists
- Finding: The plan asked for acceptance after the work that depends on it.
- Why it matters: Finished work could have had to be redone.
- Suggested response: Fixed. Acceptance comes first, and all three records are `accepted`.
- Corroborated by: architecture and boundaries

### PR-020: Part A leaves /speckit.tasks pointing at a rule it can't follow

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `plan.md § Part A`, step 2, and `§ Part B`, step 3
  - `plan.md § Summary`: both parts ship in one PR
- Finding: Part A dropped a grant the rule still used until Part B.
- Why it matters: An unattended tasks run could have stopped at a permission prompt.
- Suggested response: Fixed. The old grant stays until Part B replaces it in both commands in one commit.
- Corroborated by: adversarial implementation

### PR-021: The plan doesn't say who settles the C36 condition, or when

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md § Live runs`
  - `test-plan.md § Completion criteria` 4
- Finding: Nothing said when to ask the maintainer about finishing without the second C36 run.
- Why it matters: The question would have held up a finished branch.
- Suggested response: Fixed. The branch waits by default, and the maintainer is asked before the live runs start.
- Corroborated by: verification and evidence

### PR-022: The plan counts 8 shipped text files and lists 7

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md § Technical Context`, Scale/Scope, and `§ Source Code`
- Finding: The count and the tree disagreed.
- Why it matters: Tasks made from the tree could have missed a file.
- Suggested response: Fixed. Both now give 7, and the contract lists the same 7.
- Corroborated by: requirements and traceability

### PR-023: No case checks what an unknown count prints (TR-015)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C45
  - `spec.md § FR-005`
- Finding: C45 checked only exit 1 and that no known count was shown.
- Why it matters: A command that exits 1 with no explanation would have passed.
- Suggested response: Fixed. C45 now checks the unknown line, each correction found, and each missing item by name.
- Corroborated by: testing review, confirmed against the cited files
- Repeats: PR-005 (command output)

### PR-024: No case checks the Round line wfctl prints (TR-016)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O6 and O11
  - `test-plan.md § Cases` C13 and C45
- Finding: No obligation or case checked the `Round` line that wfctl prints.
- Why it matters: A line naming the wrong round would have made the next count wrong or unknown.
- Suggested response: Fixed for a known count by C13, which copies the line into a reassessment and expects 0. PR-037 covered the rest, for an unknown count, and is fixed.
- Corroborated by: testing review, confirmed against the cited files
- Repeats: PR-003 (Round line)

### PR-025: Two reassessments of one round, and one with no Round line, have no case (TR-017)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O8 and `§ Cases` C10
- Finding: C10 left out two reassessments that name one round, and one with no `Round` line.
- Why it matters: A restart with no `Round` line would have let a third fix go ahead.
- Suggested response: Fixed. C10 covers both.
- Corroborated by: testing review, confirmed against the cited files
- Repeats: PR-004 (baseline cases)

### PR-026: No case shows a baseline clearing a dangling link or a bad earlier round (TR-018)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O6 and `§ Cases` C40
  - `data-model.md § Rules` 5.2 and 5.6
- Finding: C40 covered only an unrecorded review from before the baseline.
- Why it matters: The count could have stayed unknown after the maintainer answered.
- Suggested response: Fixed. C40 puts each of these gaps before and after the baseline, and rule 5 states the outcome. By the decision of 2026-12-15, a lost round or a dangling link now stays unknown after a baseline, and C8, C40, and C61 expect that. PR-035, PR-038, and PR-043 covered positions the table left out, and all three are fixed.
- Corroborated by: testing review, confirmed against the cited files
- Repeats: PR-004 (baseline cases)

### PR-027: No case checks that any exit other than 0 keeps the security rule on (TR-019)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O18 and `§ Cases` C50
  - `spec.md § FR-012`
- Finding: C20 checked only the grants.
- Why it matters: The text could have left out exit 2, and the agent could have written private details in a pushed file.
- Suggested response: Fixed. C50 changes the existing test to expect the rule off only on exit 0.
- Corroborated by: testing review, confirmed against the cited files; security and reliability

### PR-028: No live run covers a third fix that cites only the test plan (TR-020)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O27 and `§ Cases` C37 and C48
  - `plan.md § Live runs`
- Finding: O27 rested on a text check alone.
- Why it matters: An agent could have run `/test-planning` before the reassessment with every case passing.
- Suggested response: Fixed. C48 is a walkthrough of that route, and the plan runs it.
- Corroborated by: testing review, confirmed against the cited files
- Repeats: PR-002 (not exercised live)

### PR-029: The 1039 amendment has no obligation, and no case shows the manual count is gone (TR-021)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Inputs`, `§ Obligations` O37, and `§ Cases` C51
  - `plan.md § Part B`, step 3
  - `contracts/command-text.md`, row "A defect that keeps coming back"
- Finding: C15 checked that the command was there, not that the manual count was gone.
- Why it matters: `/plan-review` could have kept two counts that differ when a finding reopens.
- Suggested response: Fixed. The plan and the contract remove the manual count, and C51 checks it.
- Corroborated by: testing review, confirmed against the cited files

### PR-030: A reassessment doesn't clear a second scan section written after the latest round

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md § R3`
  - `data-model.md § Rules` 6
  - `test-plan.md § Cases` C49
- Finding: A second section was later than the baseline, so the reassessment did not clear it.
- Why it matters: The agent would have asked the maintainer again after they answered.
- Suggested response: Fixed. The second section no longer counts as another review, so nothing has to clear it.
- Corroborated by: single lens: adversarial implementation

### PR-031: An unreadable earlier round still stops the next round from being recorded

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `contracts/command-text.md`, row "A defect that keeps coming back"
- Finding: The baseline let the count past an unreadable round, and the recorder still refused.
- Why it matters: The agent could count but not record its next fix.
- Suggested response: Fixed. The agent asks the maintainer whether to move the file out of the folder. PR-040 covers the missing case, and PR-044 covers what happens when that file is the latest round.
- Corroborated by: single lens: dependency and feasibility

### PR-032: An attended run's table comes before the fixes the count needs

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/command-text.md`, row "A defect that keeps coming back"
- Finding: The contract did not say what happens when a reassessment comes due after the table.
- Why it matters: Two implementers could have written different text.
- Suggested response: Fixed. It gets its own row and answer before that fix. PR-040 covers the missing case.
- Corroborated by: single lens: adversarial implementation

### PR-033: The quickstart leaves out the new live case

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `quickstart.md`, step 5
  - `plan.md § Live runs`
- Finding: The quickstart left out C47.
- Why it matters: Someone following it would have skipped a live run.
- Suggested response: Fixed. Both now list C33 to C39, C47, and C48.
- Corroborated by: single lens: requirements and traceability
- Repeats: PR-022 (planning files disagree)

### PR-034: No case corrects the same finding in two rounds (TR-022)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O1, and `§ Cases` C52 and C59
  - `data-model.md § Rules` 2
- Finding: No case corrected one finding in two rounds.
- Why it matters: Code that counts each ID once would have let a third fix go ahead with no reassessment.
- Suggested response: Fixed by C59, which corrects one unlinked finding in two rounds, both while it stays open and after it reopens, and expects 2. C52 checks the same on generated histories.
- Corroborated by: testing review, confirmed against the cited files; adversarial implementation

### PR-035: No case has the baseline's own round file unreadable (TR-023)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C54 and C60
  - `data-model.md § Rules` 5.2
- Finding: No case had the baseline's own file present and unreadable.
- Why it matters: Code that skips that file would have left out later corrections in the round.
- Suggested response: Fixed by C60, where the baseline's own file can't be read and the count is unknown.
- Corroborated by: testing review, confirmed against the cited files
- Repeats: PR-026 (baseline cases)

### PR-036: No case has an unrecorded review just before the first round that lists the finding (TR-024)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O7 and `§ Cases` C9
  - `data-model.md § Rules` 5.1
- Finding: No case had a saved round without the related findings, then the unrecorded review, then the first round that lists one.
- Why it matters: A fix made in the unrecorded review would have gone uncounted.
- Suggested response: Fixed by C9, which now has that order and expects an unknown count. O7 says it too.
- Corroborated by: testing review, confirmed against the cited files
- Repeats: PR-007 (position of an unrecorded review)

### PR-037: No case checks which round the Round line names for an unknown count (TR-025)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O40, and `§ Cases` C45 and C55
  - `plan.md § Reassessment`, PR-003
- Finding: C45 checked that the line could be parsed, not which round and corrections it names.
- Why it matters: A line that names the wrong round would have kept the count unknown, and the maintainer would have been asked again.
- Suggested response: Fixed by C45, which checks the round and corrections the line names and then copies it. C55 does the same on generated histories. PR-049 covered C45's wording about the gap, and is fixed.
- Corroborated by: testing review, confirmed against the cited files
- Repeats: PR-024 (Round line)

### PR-038: A scan heading with a bad time is missing from the baseline table, and the sources disagree on it (TR-026)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `data-model.md § Rules` 5, 5.1, and 5.3
  - `test-plan.md § Cases` C40, C43, and C54
  - `plan.md § Reassessment`, PR-004
- Finding: C40 left out a scan file or heading time that can't be read, and rule 5 and the spec gave different answers for a bad time before the baseline.
- Why it matters: One bad heading could have kept the count unknown after the answer.
- Suggested response: Fixed. Rule 5 states once which history matters, and 5.3 says when an unreadable time is ignored. C40 and C43 cover both scan problems, and the reassessment no longer says that a table covers every reason.
- Corroborated by: testing review, confirmed against the cited files; adversarial implementation
- Repeats: PR-026 (baseline cases)

### PR-039: No case has a count above 2 (TR-027)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C13 and C57
- Finding: C13 checked 0, 1, and 2 only.
- Why it matters: Code that compares with exactly 2 would have printed no instruction at 3.
- Suggested response: Fixed by C13, which checks 3 and expects the reassess line and the `Round` line at 2 and at 3. C57 has the wrong implementation that compares with exactly 2.
- Corroborated by: testing review, confirmed against the cited files

### PR-040: Two new rules in the command contract have no obligation or case (TR-028)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O41 and `§ Cases` C56
  - `contracts/command-text.md`, row "A defect that keeps coming back"
- Finding: Nothing checked the rule about an unreadable round file, or the rule about a reassessment that comes due after the table.
- Why it matters: The shipped text could have left out both rules.
- Suggested response: Fixed by O41 and C56, which check both rules.
- Corroborated by: testing review, confirmed against the cited files
- Repeats: PR-029 (text rule with no obligation)

### PR-041: C7 does not name the two malformed values the round reader accepts (TR-029)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C7
  - `data-model.md § Rules` 5.2
- Finding: C7 said "a wrongly typed field" without saying which.
- Why it matters: A test could have missed a traceback or a hidden review.
- Suggested response: Fixed by C7, which names both values, and rule 5.2, which says such a file can't be read.
- Corroborated by: testing review, confirmed against the cited files

### PR-042: C46 says the total lists corrections, and the contract prints a number (TR-030)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C46
- Finding: C46 said the total lists every correction, and the contract prints a number.
- Why it matters: A test could have expected output the contract doesn't give.
- Suggested response: Fixed by C46, which says the total still counts every correction.
- Corroborated by: testing review, confirmed against the cited files

### PR-043: An older reassessment that names a lost round can keep the count unknown

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `data-model.md § Rules` 5.5
  - `test-plan.md § Obligations` O8 and `§ Cases` C10
- Finding: Rule 5.4 at that time didn't say whether an older `Round` line that names a lost round still makes the count unknown.
- Why it matters: The agent could have asked again before every fix.
- Suggested response: Fixed by rule 5.5, which says an older line that names a lost round adds no reason of its own, and by C10. The lost round itself still makes the count unknown, by the decision of 2026-12-15.
- Corroborated by: single lens: adversarial implementation
- Repeats: PR-026 (baseline cases)

### PR-044: A lost latest round reads as one not recorded yet, and recording it again drops its decisions

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `contracts/command-text.md`, row "A defect that keeps coming back"
  - `contracts/corrections-plan.md § Output`, the last example
  - `test-plan.md § Obligations` O41 and `§ Cases` C56
- Finding: Nothing said to include the decisions already made when a report is recorded again.
- Why it matters: Fixes already made in the run would have dropped out of the count.
- Suggested response: Fixed. Both contracts say to include every decision already made, and to ask the maintainer if those can't be established. C56 checks that text.
- Corroborated by: single lens: adversarial implementation
- Repeats: PR-031 (lost round and the recorder)

### PR-045: A lost link is missed when the finding also has a Repeats line (TR-037)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `data-model.md § Rules` 5.2
  - `spec.md § FR-004`
  - `docs/architecture/plan-corrections-from-round-records.md § Decision`, step 3
  - `test-plan.md § Obligations` O43 and `§ Cases` C61, history 2
- Finding: The data model ignored a lost round when the finding had a `Repeats` line, and the spec and the record didn't.
- Why it matters: A known count could have been too low, and a third fix could have gone ahead.
- Suggested response: Fixed. Any lost round now makes every count unknown, whatever links a finding has. The spec, the record, the data model, and the contract all say so. C61 keeps the history, and the model reads it as unknown.
- Corroborated by: testing review, checked against the current files and by running the model
- Repeats: PR-043 (what a baseline clears)

### PR-046: Moving a round file out can drop the only link it held (TR-038)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/command-text.md`, row "A defect that keeps coming back"
  - `data-model.md § Rules` 5.2
  - `test-plan.md § Obligations` O41 and O43, and `§ Cases` C56, C57, and C61, history 3
- Finding: The step that moves an unreadable file out said nothing about a link the file held, so the count became known again after the next reassessment.
- Why it matters: Following the contract's own steps could have given a count that is too low.
- Suggested response: Fixed. The agent adds a `Lost round` line in the same step, and the count stays unknown while that line is there. C56 checks the text, C61 keeps the history, and C57 has code that ignores the line.
- Corroborated by: testing review, checked against the current files and by running the model
- Repeats: PR-043 (what a baseline clears)

### PR-047: The lost-link example names a correction outside the rule (TR-039)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/corrections-plan.md § Output`, the lost round example
  - `data-model.md § Rules` 5.5
  - `test-plan.md § Cases` C61
- Finding: The example's `Round` line named PR-005, which was no longer linked to PR-001, and no file said which corrections the line names.
- Why it matters: A test written from the example and code written from the model would have disagreed.
- Suggested response: Fixed. The contract and rule 5.5 say the line names only corrections of the named finding's own rule, the example now reads `- Round: 003`, and C61 checks it.
- Corroborated by: testing review, confirmed against the current files
- Repeats: PR-037 (Round line)

### PR-048: Four histories the files can't show are missing from the limits (TR-040)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `data-model.md § Limits` and `§ Rules that always hold`, 3
  - `spec.md § SC-002`
  - `test-plan.md § Obligations` O39 and `§ Cases` C43
- Finding: The data model listed one history where a known count can be too low, and there were four more. C43 didn't say where its unrecorded review falls.
- Why it matters: A reader would have taken the rule as covering all of them, and one reading of C43 couldn't have passed.
- Suggested response: Fixed. "Limits" lists all five, rule 3, SC-002, and O39 point to it, and C43 puts the unrecorded review after the round with no section.
- Corroborated by: testing review, confirmed against the current files

### PR-049: Three places still describe what a lost round did before the redesign

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `quickstart.md`, step 2: "Every other finding's count is unknown too, whichever round is missing"
  - `plan.md § Reassessment`, PR-003, item 4: a known 0, "unless a round or a link may be lost"
  - `test-plan.md § Cases` C45: "With an unrecorded review before the latest saved round and no lost file"
- Finding: The quickstart, the PR-003 reassessment, and C45 described a lost round the way the rules did before the redesign.
- Why it matters: Someone following the quickstart would have read correct behavior as a bug.
- Suggested response: Fixed. All three now agree with `spec.md § FR-004` and `data-model.md § Rules` 5.2.
- Corroborated by: single lens: deterministic checks
- Repeats: PR-033 (planning files disagree)

### PR-050: No case checks that the rule skipping a second refinement is gone (TR-041)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/command-text.md`, row "Section 4, a new step before the reviewers start": "Both sentences of item 6 that skip the refinement once the planned part has changed go"
  - `test-plan.md § Cases` C63, which checks that both are gone and names the two existing tests that change
- Finding: TR-041 found that text could add the settling step and keep the skip rule, and still pass C63 and an existing test.
- Why it matters: After one edit to the planned part, the other findings that cite `test-plan.md` would have reached the reviewers with no disposition.
- Suggested response: Fixed in both files. The existing test guards against every new session refining the plan again. The settling step still prevents that, since a finding recorded as `applied` is settled and isn't passed to `/test-planning`.
- Corroborated by: testing review, confirmed against the current files
- Repeats: PR-040 (text rule with no case)

### PR-051: Nothing says or tests what the agent does after a refused recording (TR-042)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/command-text.md`, row "Record each round's findings": "If it still refuses, make no other fix of that rule, since the count would leave this one out, and ask the maintainer"
  - `test-plan.md § Obligations` O13 and `§ Cases` C64
  - `plan.md § Failure behavior`, second item
- Finding: TR-042 found the rule only in `plan.md`, with no obligation, case, or contract text.
- Why it matters: The agent could have read a count that left a fix out, and made a third fix with no reassessment.
- Suggested response: Fixed in the contract, O13, and C64. PR-057 covers one of the remedies the new contract text offers.
- Corroborated by: testing review, confirmed against the current files
- Repeats: PR-040 (text rule with no case)

### PR-052: C66 leaves out one of the three edits a review may make (TR-043)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C66: "for the items, the reassessment, and the fixes the settling step makes, and the text names all three"
  - `contracts/command-text.md`, row "A decision only the maintainer makes", step 1
- Finding: TR-043 found that C66 checked only that the old sentence was gone.
- Why it matters: Text that left out the fixes would have passed, and would have contradicted the settling step.
- Suggested response: Fixed by C66.
- Corroborated by: testing review, confirmed against the current files
- Repeats: PR-040 (text rule with no case)

### PR-053: The PR-029 family has no reassessment

- Priority: MAJOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - `plan.md § Reassessment` has `### PR-004`, `### PR-003`, `### Lost rounds`, and `### PR-022`, and no `### PR-029`
  - PR-029 and PR-040, both fixed: a rule in the command contract had no case that would fail without it
  - PR-050, PR-051, and PR-052, now fixed: the same gap in C63, C64, and C66, the cases written for this revision
- Finding: Five findings of one kind are fixed, and the plan has no reassessment for them. Each fix added the missing check for the rule a reviewer named. Nothing compares every rule in `contracts/command-text.md` with the cases.
- Why it matters: The method requires this subsection once three findings in a family are fixed. Most of Part B is command text, and a text case is the only automated check on it, so the next rule added to the contract can ship with no check in the same way.
- Suggested response: Add `### PR-029` with the five answers and a choice. For the verification answer, consider checking each rule in the contract's rows against a case once, and adding the cases that are missing.
- Corroborated by: single reviewer, from the `Repeats` links. The links for PR-050 to PR-052 are this review's judgment.

### PR-054: A BLOCKER that waits on the maintainer and cites only the test plan starts another review

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md § User Story 3`, scenario 1: if the only open BLOCKER has a `Waits on` line, `/plan-review` "names the finding and stops without revising the plan"
  - `wfctl/agents/commands/plan-review.md § 1`: the stop row needs every open BLOCKER that cites `test-plan.md` to cite `plan.md` too, and another row sends one that cites `test-plan.md` and not `plan.md` to review
  - `contracts/command-text.md`, row "Section 1, stop row and revise row, and section 3, step 5", which changes how a waiting BLOCKER is recognized and not that condition
  - `contracts/command-text.md`, row "Section 4, a new step before the reviewers start": a finding that waits on a person, or has a counting `rejected` line, is settled, so the reviewers start
- Finding: An open BLOCKER about a maintainer escalation can be carried from the testing review, so it cites only `test-plan.md`. With its `Waits on` line, the stop row can't match. Section 1 chooses review, the settling step finds it settled, and both reviewers start with nothing changed. The next run does the same. A rejected BLOCKER that cites only `test-plan.md` takes the same path.
- Why it matters: An unattended run repeats the testing review and the plan review until the cap of 3 turns auto-approve off. The maintainer gets the question only after those rounds are spent, and the spec's scenario isn't met. C47 doesn't say which file its BLOCKER cites, so it can pass without showing this.
- Suggested response: Let the stop row match a BLOCKER that waits on a person, or has a counting `rejected` line, whichever file it cites. Keep review for a changed input or a testing review that's owed. Have C24 check that condition, and have C47's BLOCKER cite only `test-plan.md`.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-055: The settling step sits in a section the plan reviewer is told to follow

- Priority: MINOR
- Category: Boundary / Ownership Concern
- Status: open
- Evidence:
  - `contracts/command-text.md`, row "Section 4, a new step before the reviewers start", which doesn't say which session runs the step
  - `wfctl/agents/commands/plan-review.md § 6`, step 2: "Give it sections 2, 4, and 5 of this file"
  - `wfctl/agents/commands/plan-review.md § 4`, item 6, which does say "in the session that invoked this command"
- Finding: The plan reviewer gets section 4 as its instructions. The new step there says to fix, defer, or reject findings, and the contract doesn't limit it to the session that invoked the command.
- Why it matters: A reviewer that follows it would edit the plan it's about to judge. The method's read-only rule and the words "before the testing reviewer starts" make that unlikely.
- Suggested response: Put the step in section 6, beside the rule to record decisions before the reviewers start, or say that only the invoking session runs it.
- Corroborated by: single lens: architecture and boundaries

### PR-056: The opening list still says a review adds only maintainer items to the plan

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `contracts/command-text.md`, row "`commands/plan-review.md`, opening list": "A review also adds "Open for the maintainer" items to `plan.md`"
  - the same file, row "A decision only the maintainer makes", step 1: the items, the reassessment, and the fixes the settling step makes
  - `wfctl/agents/commands/plan-review.md`, opening list, item 1: a review "writes three things"
- Finding: The row for the opening list wasn't updated when the settling step was added. The command would open by describing one kind of edit to `plan.md`, and later allow three.
- Why it matters: FR-021 asks for one place that lists what a run may write. C66 checks the later sentence and not the opening list, so the mismatch would ship.
- Suggested response: Have the opening list name the settling step and point to section 3's list, and have C66 check it.
- Corroborated by: single lens: deterministic checks
- Repeats: PR-049 (planning files disagree)

### PR-057: After a refused recording, the contract has the agent edit the report

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `contracts/command-text.md`, row "Record each round's findings": "correct the table or the report's format and record it again"
  - `wfctl/agents/commands/plan-review.md § 3`, step 3: "Leave the report, the plan copy, the scan file" as they are, and `§ Record each round's findings`: "Have the reviewer correct the format"
  - `wfctl/evidence/_rounds.py`, `_record`: a report whose digest changed starts a new round, with none of the earlier round's decisions
  - `wfctl/_plan_review.py`, `review_count`: each new report hash counts as a review toward the cap
- Finding: Two rules in the command keep the agent from editing the report, and the new one tells it to. A refusal partway through a run can tempt it to. For example, a report from before #1182 has no `test-plan.md (planned part)` row, so wfctl refuses a test plan fix.
- Why it matters: Adding that row would start a second round with no scan section and no earlier decisions, so the count would read unknown. It would also use one round of the review cap. The count stays on the safe side, so this is MINOR.
- Suggested response: Drop "or the report's format" from this rule, and leave a format problem to the existing sentence about the reviewer. For a missing identity row, cite the commit that fixed the finding, as the recorder's message says, or ask the maintainer.
- Corroborated by: single lens: adversarial implementation

### PR-058: A finding fixed in a design record can't be recorded the way the contract says

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: open
- Evidence:
  - `contracts/command-text.md`, row "Section 4, a new step before the reviewers start": "If a changed input or an earlier run already fixed it, record that file and its identity"
  - `wfctl/agents/commands/plan-review.md § 1`: a BLOCKER whose cause is in "`spec.md` or a design record is fixed there"
  - `wfctl/evidence/_rounds.py`, `_document_problems`: the file has to be in the spec folder, or the recording is refused
- Finding: A design record is in the repository and not in the spec folder, so wfctl refuses its identity as evidence. The contract gives no other form.
- Why it matters: A person accepts a corrected record and runs `/plan-review` again. The agent can't record the fix as told, so it may stop and ask the maintainer about a finding that's already fixed.
- Suggested response: Say that a fix in a repository file cites the commit that made it, and that only a file in the spec folder cites an identity.
- Corroborated by: single lens: dependency and feasibility

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | Part B step 1 | covered |
| FR-002 | Part B step 1, data-model.md rule 1 | covered |
| FR-003 | data-model.md rules 2 and 3 | covered, C52 and C59 |
| FR-004 | data-model.md rule 5 | covered |
| FR-005 | contracts/corrections-plan.md | covered |
| FR-006 | contracts/corrections-plan.md | covered |
| FR-007 | data-model.md rule 4, research.md R4 | covered |
| FR-008 | contracts/corrections-plan.md | covered |
| FR-009 | contracts/corrections-plan.md | covered |
| FR-010 | Part B step 3, contracts/command-text.md | covered, C56, C62, C64, and C65. PR-057 on a refused recording |
| FR-011 | Part A step 1 | covered |
| FR-012 | Part B step 3 | covered |
| FR-013 | Part A step 3, Part B steps 3 and 4 | covered |
| FR-014 | Part B step 3 | covered |
| FR-015 | Part B step 4 | covered |
| FR-016 | Part B steps 2 and 3 | PR-054 |
| FR-017 | Technical Context, Part B step 2 | covered |
| FR-018 | Part A step 2 | covered |
| FR-019 | Part B step 3 | covered |
| FR-020 | Part B step 3 | covered |
| FR-021 | Part B step 3 | covered, PR-056 on the opening list |
| FR-025 | Part B step 3, contracts/command-text.md | covered, C63 and C48. PR-055 and PR-058 |
| FR-022 | Live runs | covered |
| FR-023 | Live runs | covered |
| FR-024 | Live runs | covered |
| SC-001 | Part B steps 1 and 3 | covered |
| SC-002 | Failure behavior | covered, with the exceptions under data-model.md § Limits |
| SC-003 | Part A step 1 | covered |
| SC-004 | Part A step 2 | covered |
| SC-005 | Live runs | covered |

## Assumptions challenged

- #1182 left the round fields the count reads as they were. Verified for this review: `wfctl/evidence/_rounds.py` writes `recorded_at`, `reports`, `finding`, `status`, `disposition`, and `same_as`, as `data-model.md` says.
- Recording one fix at a time keeps the earlier decisions. Verified in the recorder, which starts from the round's stored entries when the report hasn't changed.
- A fix that `/speckit.implement` makes without a count is still counted. The settling step records it in the next `/plan-review` run, and the maintainer settled that this command doesn't change.
- A `rejected` line stops counting when a later fix edits `plan.md`. The settling step's definition needs a counting line when the reviewers start, so the agent has to check the finding again. This isn't a finding, since section 3's rules already say so.
- The reviewer links repeats with `Repeats`. Explicit in the spec, and checked by live runs.

## Reviewer disagreement

- None between reviewers. PR-053 depends on this review linking PR-050 to PR-052 to the PR-029 family. The testing review gives no links, so it neither supports nor disputes that.

## Strengths worth preserving

- The settling step defines when a finding is settled from stored evidence, so a restarted session reaches the same answer.
- C65 uses the real recorder and the real count together, so it would catch the two disagreeing.
- C48 puts one finding for each planning file in a single live run, which is the case the earlier rule missed.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
