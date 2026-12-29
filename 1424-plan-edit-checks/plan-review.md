# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 7275c3edfd315dfadd50ac48247b1d1cefe46e03 | technical strategy |
| spec.md | 8a5255c7c2b17c6b3ed30d26439ddea54cdba684 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 17e2aed4f209a0be8e9d2db0d9f10e95b4138707 | design-record index |
| docs/architecture/design/1424-one-list-of-plan-edits.md | f0586216e104a26b62c131d02d4cc207fbf8f6c6 | design record |
| docs/architecture/design/1424-scenario-9-reads-saved-files.md | 5ad09605fa9e53ef2931dc5c10918c8d9a4e10ac | design record |
| docs/architecture/design/1245-checks-read-saved-attempts.md | 2c08b65919ca56553c416b58ee8b14c859e1bdbb | design record |
| research.md | b46d675f67ba3715f5abadf7d6991c26f082ccf5 | planning evidence |
| data-model.md | 5c1715691a1df14d537852f41e6525e7fcdfef76 | planning evidence |
| quickstart.md | 0a96c32090f70b77d34bfef94c5cdb91d5408e60 | validation commands |
| test-plan.md (planned part) | dd2c323998fd1157a7ff219fdcd4636f3e8e2981 | test plan |
| testing-review.md | a19cae1dd8331b4241fb077e19138c9b25f7df3c | testing review |
| agreed-scope.md | 3807a3abd8b87a4ed87d6f6ab0d5c4c3cda4b06b | issue #1424's agreed scope |
| judged-scope.md | 3807a3abd8b87a4ed87d6f6ab0d5c4c3cda4b06b | scope the judge read |
| scope-changes.md | 57163a5d99466157fe614ec934cef0d494d486a6 | scope history |
| scans/clarify.md | ebe10f1b819252b38b60b2b465d83e73ed3f3a7a | clarify scan |
| exceptions/design-method/boundary.md | fce3e82e024dc89679a560c52bd1e6abdd6c92ba | boundary answer |
| /home/pfms/wfctl-specs/1245-live-scenarios/contracts/checks.md | 2537d8c4cc5fa213a975419a04e79995291c7f40 | #1245's contract |
| plan-review.plan.md | 04814ef0f9758aa3023189188242245e74e6fa1e | base of this re-review |

## Review scope

- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification, scope and simplicity
- Conditional lenses: security and reliability did not apply, since the checks
  only read saved files and add no permission, secret, or write
- Changed since the earlier report: `plan.md`, `spec.md`, `research.md`,
  `test-plan.md`, `testing-review.md`, and
  `1424-scenario-9-reads-saved-files.md`. Each one was read in full, and the
  whole plan was reviewed against them
- Existing code inspected: `live_scenarios/_attempt.py`, `_runner.py`,
  `fixtures/_repository.py`, and `scenarios/` (`s05.py`, `s07.py`, `s09.py`,
  `_records.py`, `_tasks.py`), with `tests/test_live_scenarios_checks.py`,
  `tests/live_scenarios_support.py`, the examples for scenario 9, and what
  `wfctl corrections --plan` prints
- Experiments, all offline and in a scratch copy: the prototype of R1 to R7 with
  the changed `session` helper and R2's rule for several counts, and a prototype
  of R11 on five made-up attempts. We ran the existing checks tests and #1396's
  two probe scripts on the first one, and `wfctl corrections` in scenario 5's
  own starting repository
- #1396's two test files: the same tests pass and fail on the prototype as on the
  current code. The ones that start a session can't run in a scratch copy, so
  they still have to run on the PR's commit
- `wfctl scope check`: 16 of 16 agreed criteria have an obligation
- Reviewers: the lenses above, run in sequence by one agent, after the testing
  reviewer

## Summary

BLOCKER: 0
MAJOR: 1
MINOR: 2

No BLOCKER findings identified in this review. All 32 earlier findings are fixed. Two open findings come from the testing review, and one is new.

The first PR has only a MINOR finding, about how the test plan marks one case. The second PR has a gap in its cases for scenario 9, and a rule that can be read in two ways.

## Findings

### PR-001: The test with two commands is either random or proves nothing (TR-001)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C13: the watcher's looks are held until both commands have run
  - `research.md §R10`: requires one edit with the note
- Finding: TR-001. Affects the first PR. The two texts gave the test different results, and neither one showed O14 every time.
- Why it matters: The test could fail at random, or pass without ever showing the note.
- Suggested response: Fixed by C13 and R10, which now ask for the same result.
- Corroborated by: testing review

### PR-002: No case has an attempt without `longest_gap` (TR-002)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C3: now has an attempt with no saved outcome
- Finding: TR-002. Affects the first PR. The fallback had a requirement and no test.
- Why it matters: Code that crashed on such an attempt would have passed every case.
- Suggested response: Fixed by the new case in C3. PR-027 covers the smaller gap it leaves.
- Corroborated by: testing review

### PR-003: The section 3 case can pass while the list names the wrong part (TR-003)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C9: a line changes below each block, and the list shows it under the right part
- Finding: TR-003. Affects the first PR. The case checked only the `Round` line, which section 3's code can't affect.
- Why it matters: The list could have shown section 3's text under another part.
- Suggested response: Fixed by C9.
- Corroborated by: testing review

### PR-004: No case has the real watcher save an emptied or deleted plan (TR-004)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C28: a stand-in session empties the plan, and another deletes it
  - `test-plan.md §Obligations` O8: unit and integration
- Finding: TR-004. Affects the first PR. The rows C6 reads are written by hand.
- Why it matters: A change to the watcher could have lost the edit while C6 passed.
- Suggested response: Fixed by C28.
- Corroborated by: testing review

### PR-005: No case shows a timely edit in scenarios 6 and 9 (TR-005)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C30: a timely edit alone passes, and with an early one, the question names only the early one
- Finding: TR-005. Affects the second PR. Every case had only edits that came too early.
- Why it matters: A check that waits on every edit would have passed them all.
- Suggested response: Fixed by C30.
- Corroborated by: testing review

### PR-006: C17 has no deleted plan (TR-006)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C17: the plan is deleted at the same points, for both scenarios
- Finding: TR-006. Affects the second PR. The obligation promised a case that didn't exist.
- Why it matters: A deleted plan could have failed scenario 6, or crashed scenario 9.
- Suggested response: Fixed by C17. PR-026 covers another part of the same obligation.
- Corroborated by: testing review

### PR-007: Nothing compares the README with the contract (TR-007)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C29: a review of the README against the contract
  - `test-plan.md §Cases` C12: covers the `JUDGED` cases with no choice
- Finding: TR-007. Affects the first PR. The contract is one of the three documents that have to agree.
- Why it matters: The README and the contract could still have disagreed.
- Suggested response: Fixed by C29 and C12.
- Corroborated by: testing review

### PR-008: C22 doesn't write a report and save it in one command (TR-008)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C22: one command writes a new report and saves its round, with the looks held until the save ends
- Finding: TR-008. Affects the second PR. The assumption FR-019 depends on had no test.
- Why it matters: A save could have been compared with the wrong report.
- Suggested response: Fixed by C22, and by the allowance for a late look in `research.md §R11`.
- Corroborated by: testing review

### PR-009: No case has a decision recorded long after the reviewer started (TR-009)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C31: a late handoff line and a late wfctl save both fail
- Finding: TR-009. Affects the second PR. The cases covered a decision in time and one in the next look, and nothing later.
- Why it matters: A check that ignored when a save ended would have passed.
- Suggested response: Fixed by C31.
- Corroborated by: testing review

### PR-010: Two review cases can't pass in `uv run pytest` (TR-010)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Completion criteria`: each review case has a place for its result
  - `test-plan.md §Obligations`: O26 and O28 have the walkthrough level, and O26 belongs to the second PR
- Finding: TR-010. Affects both PRs. The criterion counted reviews as tests.
- Why it matters: The first PR couldn't have met the criterion as written.
- Suggested response: Fixed by the revised criteria.
- Corroborated by: testing review

### PR-011: The criteria leave #1396's tests out of the second PR (TR-011)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Completion criteria`: "each PR's last commit"
- Finding: TR-011. Affects the second PR. The criterion named only the first PR's commit.
- Why it matters: The second PR could have been called done without running those tests.
- Suggested response: Fixed by the revised criterion. PR-029 covers a result it asks for that the first PR misses.
- Corroborated by: testing review

### PR-012: Three cases are marked as failing first, but parts of them already pass (TR-012)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C18, C19, and C21: the table says which parts fail first
- Finding: TR-012. Affects the second PR.
- Why it matters: "Seen failing first" couldn't have been true of those parts.
- Suggested response: Fixed by the revised table.
- Corroborated by: testing review

### PR-013: O27 and C24 leave out FR-022's exception (TR-013)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O27: has the exception
  - `test-plan.md §Cases` C24: names the two rows that C21 replaces
- Finding: TR-013. Affects the second PR.
- Why it matters: C24 would have broken when the second PR made the change the plan asks for.
- Suggested response: Fixed by O27 and C24.
- Corroborated by: testing review

### PR-014: C6 doesn't run `round-line-matches` on a deleted plan (TR-014)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C6: runs `round-line-matches` on the emptied and the deleted plan
- Finding: TR-014. Affects the first PR. Today the check stops with an error there.
- Why it matters: The crash could have stayed with every case passing.
- Suggested response: Fixed by C6.
- Corroborated by: testing review

### PR-015: Two edits can show as one with no note when they were waiting to run

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md §R6`: a file edit stays for the next saved change if nothing used it and it could still have been running
  - `plan.md §3. The list of edits` step 3: says the same
- Finding: Affects the first PR. Another call's change used up edits that hadn't run yet, so the next change had no known call. We repeated the experiment with the new rule. A script and two edits start, the script's change is saved, and both edits then write in one look. The list now shows the reassessment and the fix as two edits, in order. A subagent's edit in place of the script gives the same result.
- Why it matters: An agent that reassessed first would have been recommended `wrong`.
- Suggested response: Fixed by R6. PR-031 covers the case that tests it.
- Corroborated by: single reviewer

### PR-016: A subagent's count can fail an agent that copied the line correctly

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md §R2` and `plan.md §4. The Round line`: the printed lines are in time order, whichever agent ran the count
  - `test-plan.md §Cases` C10: has a subagent's earlier count
- Finding: Affects the first PR. The check took the subagent's older line as the last one.
- Why it matters: No recommendation clears this failure, so the paid run would have been wasted.
- Suggested response: Fixed by R2 and C10.
- Corroborated by: single reviewer

### PR-017: The plan and its design record compare a save with different reports

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `plan.md §Second PR` item 7, `spec.md` FR-019, `research.md §R11`, and `1424-scenario-9-reads-saved-files.md §Decision` item 2: all four now give one rule
  - `test-plan.md §Cases` C32: a refused report that was corrected
- Finding: Affects the second PR. The two rules disagreed about a report that was corrected before its save.
- Why it matters: An implementer had to choose between the two texts.
- Suggested response: Fixed by using one rule in all four places. PR-032 covers a problem with the rule itself.
- Corroborated by: single reviewer

### PR-018: Two readings of R4 drop a command that was still running

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `research.md §R4`: names the outcome's `refused` list and `never_ran`, says why `SavedAttempt.refused` doesn't fit, and counts a command that began earlier and was still running
- Finding: Affects the first PR. R4 named no source for a refusal, and the fallback could be read as "started since the last change".
- Why it matters: The note would have been missing at the end of a session that was cut off.
- Suggested response: Fixed by R4.
- Corroborated by: single reviewer

### PR-019: R6 doesn't cover a `Write` followed by an `Edit`

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `research.md §R6` item 2: "One of the repeated edits is a `Write`"
  - `test-plan.md §Cases` C2: has a command beside a `Write` and an `Edit`
- Finding: Affects the first PR. The old text covered only a `Write` that gave the saved text itself.
- Why it matters: FR-003 requires the note there.
- Suggested response: Fixed by R6 and C2.
- Corroborated by: single reviewer

### PR-020: A guess written before the count passes when one command does both

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md §R2`: a line counts as printed when the `wfctl corrections` call ended
  - `test-plan.md §Cases` C11: a right guess in the command that then runs the count fails
- Finding: Affects the first PR. The print counted from the start of the shell command. With the new rule, our prototype fails a guess written before the count, and passes a line written after it.
- Why it matters: FR-009 has no exception for this order.
- Suggested response: Fixed by R2 and C11. PR-030 covers what R2 leaves open.
- Corroborated by: single reviewer

### PR-021: A deleted plan doesn't end the time a `Round` line was there

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md §R1`: an edit that emptied the plan first starts a new run
  - `test-plan.md §Cases` C10: has a plan deleted and written again
- Finding: Affects the first PR. R1 used the first time the line was there, even when the plan was deleted in between.
- Why it matters: The spec's edge case says the later time counts.
- Suggested response: Fixed by R1 and C10.
- Corroborated by: single reviewer

### PR-022: A block that's never closed can now hide a real section

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md §R3`: a fence is indented by at most three spaces
  - `1424-one-list-of-plan-edits.md §Considered`: says what happens when another block follows the open one
  - `test-plan.md §Cases` C27: has a fence indented by four spaces, and an open block before a closed one
- Finding: Affects the first PR. A stray fence indented by four spaces hid `## Reassessment`. We compared the new rule with `markdown-it-py` on 200,000 made-up texts. For closed blocks outside a list, we found no `#` line that they read differently.
- Why it matters: An automatic pass turned into "not run" for a formatting slip.
- Suggested response: Fixed by R3, the corrected record, and C27.
- Corroborated by: single reviewer

### PR-023: The stand-in `claude` doesn't send a start before it runs a command

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `research.md §R10`: the test's own code sends each command's start before it runs
- Finding: Affects the first PR through C13. The stand-in's `bash` helper sends the start and the result together, after the command.
- Why it matters: C13 couldn't have shown what O14 asks for.
- Suggested response: Fixed by R10. The stand-in runs the test's code with its `emit` function available, so the helper needs no change.
- Corroborated by: single reviewer

### PR-024: Scenario 6 would say "nothing was fixed" about a fix that came in time

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Second PR` item 4: if every edit came later, the check passes and names the count or the question
- Finding: Affects the second PR. The old text sent such an attempt down the path for no fix.
- Why it matters: The evidence would have been wrong, and one passing attempt would have failed.
- Suggested response: Fixed by item 4.
- Corroborated by: single reviewer

### PR-025: The README keeps scenario 6's old limit after the second PR

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Project Structure`: lists the README for both PRs
  - `plan.md §Second PR` item 9: drops that paragraph
- Finding: Affects the second PR. The paragraph describes the automatic failure the second PR removes.
- Why it matters: A reader would have set aside an attempt that waits for the maintainer.
- Suggested response: Fixed by item 9.
- Corroborated by: single reviewer

### PR-026: C17 never writes scenario 9's emptied plan again after the retry (TR-015)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C17: "In scenario 9, the text also comes back after the retry that worked"
- Finding: TR-015. Affects the second PR. An agent can empty the plan after the refused save and write the new text after the retry worked. No case had that order for scenario 9.
- Why it matters: A check that read only the time the text came back would have passed that attempt and every case.
- Suggested response: Fixed by C17.
- Corroborated by: testing review
- Repeats: PR-006 (a state O20 promises and C17 lacks)

### PR-027: C3's case with no saved outcome passes with the wrong window (TR-016)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C3: a command starts after the last saved change and ends several seconds before the next one, and the note names it
- Finding: TR-016. Affects the first PR. The earlier case had only a command that was still running, which counts under any window. We ran the new case on the prototype, and the note names both commands.
- Why it matters: Code that fell back to a fixed gap would have passed.
- Suggested response: Fixed by C3.
- Corroborated by: testing review
- Repeats: PR-002 (the fallback with no saved gap)

### PR-028: No case runs the count and then writes the line in one command (TR-017)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C10: one command runs the count and then writes the printed line, with its row in `calls.jsonl`
- Finding: TR-017. Affects the first PR. The cases had only the opposite order.
- Why it matters: Code that counts a line as printed only when the whole command ended would have failed an agent that copied it correctly.
- Suggested response: Fixed by C10. PR-034 covers how the table marks it.
- Corroborated by: testing review
- Repeats: PR-020 (the count and the write in one command)

### PR-029: #1396's probe for a shell command beside a file edit gets no note

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §6. The session test helper` and `research.md §R4`: a call with no saved text ends just after the next step starts
- Finding: Affects the first PR. The probe's shell command ended a full second before the change was saved, which no real run could give. We ran both of #1396's probe scripts on the prototype with the changed helper. Both orders now get the note, and all 485 tests in `tests/test_live_scenarios_checks.py` pass.
- Why it matters: The first PR couldn't have met its own completion criterion.
- Suggested response: Fixed by the changed helper.
- Corroborated by: single reviewer

### PR-030: R2 doesn't say what to do with no `calls.jsonl`, or with two counts in one command

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `research.md §R2` and `plan.md §4. The Round line`: both cases now have a rule
- Finding: Affects the first PR. With no `calls.jsonl`, each line counts from the start of its tool call. With several counts in one command, the printed lines match the calls that worked, in order. We put both rules in the prototype. A line copied between two counts passes, a guess written before a count fails, and every existing checks test passes.
- Why it matters: The check would have stopped with an error on the saved examples, or failed a line that was copied correctly.
- Suggested response: Fixed by R2.
- Corroborated by: single reviewer

### PR-031: C5 expects a note where the rule now shows two edits in order

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C5 and `§Obligations` O6: both now ask for two edits in order, with no note
- Finding: Affects the first PR. With the waiting edits kept, repeating them gives the saved text, so there's no order to doubt.
- Why it matters: A correct list would have failed the case.
- Suggested response: Fixed by C5 and O6.
- Corroborated by: single reviewer

### PR-032: A save between two later reviews is compared with the wrong round

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Second PR` item 7, `spec.md` FR-019, `research.md §R11`, and `1424-scenario-9-reads-saved-files.md §Decision` item 2: a save is compared with the round of the report that was there when it ended, or with the next one that has a round
  - `test-plan.md §Cases` C32: a session with two new reviews passes
- Finding: Affects the second PR. The old rule compared every later save with the last report's round. We wrote the new rule as a prototype and ran it on made-up attempts. A fix recorded between two later reviews passes, a second round that lacks the fix gives `missing`, and a report corrected before its save passes.
- Why it matters: An agent that recorded every decision would have failed.
- Suggested response: Fixed by R11. PR-033 and PR-035 cover what's left.
- Corroborated by: single reviewer
- Repeats: PR-017 (which report a save belongs to)

### PR-033: No case has a wrong round between two later reviews (TR-018)

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases` C32: has two new reviews, but its rounds are right, so it only has to pass
  - `test-plan.md §Cases` C21: the only case where a round lacks a decision, and it has one new report
  - `spec.md` FR-019: each save is compared with the round of the report that was there when the save ended
- Finding: TR-018. Affects the second PR. Today's check leaves out a save made between two reviewers. We ran a version of R11 that still leaves it out. It passes C32's session, and it also passes the same session when the second round lacks the fix.
- Why it matters: The check could pass a session with a missing decision, which is what User Story 4 rules out, and every case would still pass.
- Suggested response: Add C32's session to C21 with the fix missing from the second round, and require that it doesn't pass. The third report still has the finding as fixed.
- Corroborated by: testing review, single reviewer
- Repeats: PR-032 (which report a save belongs to)

### PR-034: C10 is marked as failing first, but its one-command parts can already pass (TR-019)

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases` C10: marked `yes` for every part
  - `test-plan.md §Completion criteria`: "each part the table marks was seen failing first"
  - `research.md §R2`: today each printed line counts from the start of its tool call
- Finding: TR-019. Affects the first PR. Today's check passes one command that runs the count and then writes the line. It also passes the part that counts again, if the second count prints the same line. That part fails today only when the second count prints another line, and C10 doesn't say what it prints. In scenario 5's own repository, a second count prints no `Round` line once the reassessment is in the plan.
- Why it matters: The first PR can't meet its own criterion as written. Also, with the same line printed twice, the case can't show that each line is matched to its own call.
- Suggested response: Say in C10's row that the first of these parts already passes. For the part that counts again, say what the second count prints. Another line shows the matching in R2, and no line shows the fallback for numbers that differ.
- Corroborated by: testing review, single reviewer
- Repeats: PR-012 (parts marked as failing first that already pass)

### PR-035: R11 doesn't say which decision counts when an agent saves one finding twice

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `plan.md §Second PR` item 7, `spec.md` FR-019, and `research.md §R11`: "each save" or "a save" is compared with a round
  - `live_scenarios/scenarios/_records.py`, `tables`: today the last decision for each finding counts, across all the saves for one report
  - `wfctl/agents/commands/plan-review.md §Record each round's findings`: recording the same report again updates its round
- Finding: Affects the second PR. An agent can save a finding as `unverified` or `deferred`, and then save it as `applied` before the next review. The round then holds only `applied`. We ran both readings of R11 on that attempt. If the saves for one round are read together, it passes, as it does today. If each save is compared alone, as the text says, it fails.
- Why it matters: The failure is automatic, so no recommendation clears it. No saved example has a finding with two different decisions, and no case in the test plan does either.
- Suggested response: Say that the last decision among one round's saves counts, and add that attempt to C32.
- Corroborated by: single reviewer
- Repeats: PR-032 (how a save is compared with a round)

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §3 | covered |
| FR-002 | plan.md §3 | covered |
| FR-003 | plan.md §3, research.md §R6 | covered |
| FR-004 | plan.md §3 and §6, research.md §R4 and §R5 | covered |
| FR-005 | plan.md §3, research.md §R7 | covered |
| FR-006 | plan.md §3, research.md §R7 | covered |
| FR-007 | plan.md §2, research.md §R3 | covered |
| FR-008 | plan.md §4, research.md §R1 | PR-034 |
| FR-009 | plan.md §4, research.md §R2 | covered |
| FR-010 | no change needed, since the check already gives only a question | covered |
| FR-011 | plan.md §5 | covered |
| FR-012 | plan.md §Second PR, item 3 | covered |
| FR-013 | plan.md §Second PR, item 4 | covered |
| FR-014 | plan.md §Second PR, item 5 | covered |
| FR-015 | plan.md §Second PR, items 2 and 9 | covered |
| FR-016 | plan.md §Second PR, item 1 | covered |
| FR-017 | plan.md §Second PR, item 6 | covered |
| FR-018 | plan.md §Second PR, item 6 | covered |
| FR-019 | plan.md §Second PR, item 7, research.md §R11 | PR-033, PR-035 |
| FR-020, FR-021 | plan.md §Second PR, item 10 | covered |
| FR-022 | plan.md §What the first PR leaves | covered |
| FR-023 | plan.md §Technical Context | covered |
| FR-024 | plan.md §Constitution Check | PR-034 |
| SC-001, SC-002 | plan.md §Risks and §6, quickstart.md | covered |
| SC-003 to SC-005 | plan.md §Second PR, and quickstart.md | covered |

## Assumptions challenged

- R2 falls back to the start of the tool call when the numbers differ. A guess
  written before two counts would then pass if only one of them prints a line.
  Scenario 5 can't reach this. Its two open findings share one rule, and
  `wfctl corrections` printed the line for both before the reassessment was in
  the plan, and for neither after it.
- `session` now ends some calls after the next step starts, so its saved stream
  isn't in time order. `tool_calls` doesn't depend on that order, and every
  existing checks test passes.
- R11 needs `longest_gap`, and says nothing about an attempt with no saved
  outcome. Such an attempt has no `calls.jsonl` either, since the runner copies
  it once the session is over. Both checks in scenario 9 already stop with an
  error there, so we didn't file this.
- `round-matches-report` stops going through `in_each_way`, so
  `test_two_subagents_can_change_a_result_that_neither_changes_alone` has nothing
  left to show. The plan names only the two examples that change. The test fails
  as soon as the code changes, so nobody can miss it, and we didn't file this.
- PR-017 and PR-032 are both fixed and share a rule with PR-033 and PR-035. After
  one more fix of that rule, the next review needs a `## Reassessment` subsection
  for PR-017 in `plan.md`.
- The second PR and the edit to #1245's contract still wait for the maintainer.
  The first PR doesn't depend on that answer.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- The time of the `wfctl` call tells a guess from a copied line, even inside one
  command, and the runner already saves it.
- R11 reads which report a save belongs to from the report's own versions, so a
  late reviewer, a corrected report, and a second review all follow one rule.
- The changed `session` helper gives made-up attempts times that a real run could
  have, and it changes no existing result.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
