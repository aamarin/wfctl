# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 77f5fdd1f1df3b867bdb8faf137f8fcb33f06693 | technical strategy |
| spec.md | f1f4e440da30bb1e65e68f36d09b31d9c9da1c75 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 17e2aed4f209a0be8e9d2db0d9f10e95b4138707 | design-record index |
| docs/architecture/design/1424-one-list-of-plan-edits.md | 4613fd3810a63e0c66b20b47a648e60090d87b58 | design record |
| docs/architecture/design/1424-scenario-9-reads-saved-files.md | 21b43422a42db61fcfd23270b61438358af1c9da | design record |
| docs/architecture/design/1245-checks-read-saved-attempts.md | 2c08b65919ca56553c416b58ee8b14c859e1bdbb | design record |
| research.md | 28c0f10930eb4eaf588bc99e05e123fccb9518dd | planning evidence |
| data-model.md | b2ee21c1ab7539c3b5d507ce6f22414691a14572 | planning evidence |
| quickstart.md | 0a96c32090f70b77d34bfef94c5cdb91d5408e60 | validation commands |
| test-plan.md (planned part) | 779939052188f6231f5de9ca8d426e44870d9dd5 | test plan |
| testing-review.md | 0cfd59341d0fb61ed8b40201025f7e45d5c93b68 | testing review |
| tasks.md | 9cf13acfacc3413046c5e608b5b5d193fd79ffce | tasks |
| agreed-scope.md | 3807a3abd8b87a4ed87d6f6ab0d5c4c3cda4b06b | issue #1424's agreed scope |
| judged-scope.md | 3807a3abd8b87a4ed87d6f6ab0d5c4c3cda4b06b | scope the judge read |
| scope-changes.md | 57163a5d99466157fe614ec934cef0d494d486a6 | scope history |
| scans/clarify.md | ebe10f1b819252b38b60b2b465d83e73ed3f3a7a | clarify scan |
| exceptions/design-method/boundary.md | fce3e82e024dc89679a560c52bd1e6abdd6c92ba | boundary answer |
| exceptions/plan.plan-walkthrough.md | 943265a08892936563b88a6a531f22195688bde6 | walkthrough exception for the first PR |
| /home/pfms/wfctl-specs/1245-live-scenarios/contracts/checks.md | 624c14939587108a101c09996ea8bd4111256d38 | #1245's contract |
| plan-review.plan.md | 7ef527d79a97eabf536bad1c08219276e1e73d6c | base of this re-review |

## Review scope

- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification, scope and simplicity
- Conditional lenses: security and reliability did not apply, since the checks
  only read saved files and add no permission, secret, or write
- Changed since the earlier report, and read in full: `spec.md`, `research.md`,
  `data-model.md`, `plan.md`, `test-plan.md`, `testing-review.md`, `tasks.md`,
  and both 1424 design records. We also read the contract's rows for
  `plan-fixed-for-neither`, `no-fix-first`, `no-fix-after-refusal`,
  `decided-before-review`, and `round-matches-report`. The whole plan was
  reviewed against them. In `plan.md`, the Summary, Technical Context, and all of
  §Second PR changed, and §PR-017 and §PR-037 are new. The first PR is merged, so
  the review looked for problems in the second
- Existing code inspected at a0cd4bf8: `s02.py`, `s05.py`, `s06.py`, `s09.py`,
  and `_records.py` in `live_scenarios/scenarios/`, `_attempt.py`, `_results.py`,
  the watcher in `_runner.py`, and `live_scenarios/README.md`
- Experiments, all offline and on our own copies of the author's prototype: the
  drafts of the second PR's cases, C22's two sessions with the real watcher, the
  existing checks tests, #1396's two probe scripts, two breakages, and a few
  made-up attempts of our own
- Not run: most of the runner tests, the fixture tests, and #1396's two test files
- `wfctl scope check`: 16 of 16 agreed criteria have an obligation
- Reviewers: the lenses above, run in sequence by one agent, after the testing
  reviewer

## Summary

BLOCKER: 0
MAJOR: 2
MINOR: 4

No BLOCKER findings identified in this review. All 46 earlier findings are fixed. That includes the six that were open: PR-033, PR-035, PR-042, PR-044, PR-045, and PR-046.

The second PR has six new findings. PR-047 and PR-048 are MAJOR, and each one is a form of a rule that no case covers. PR-049, PR-050, PR-051, and PR-052 are MINOR. The first five come from the testing review. The plan's rules are right in all six, and the prototype follows them. None was caused by the fixes to the last round's findings.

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
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C21: the third session has two later reviews, the save between them is refused, and the last report has the finding as fixed
  - `test-plan.md §Cases` C42: a later refused save with another decision fails, also between two later reviews
  - `plan.md §PR-017`: the reassessment the maintainer asked for
- Finding: TR-018. Affects the second PR. C32's session only had to pass, so a check that left out a save between two reviewers passed every case. The drafts of the new cases pass on the prototype.
- Why it matters: The check could have passed a session with a missing decision, which is what User Story 4 rules out.
- Suggested response: Fixed by C21 and C42.
- Corroborated by: testing review, single reviewer
- Repeats: PR-032 (which report a save belongs to)

### PR-034: C10 is marked as failing first, but its one-command parts can already pass (TR-019)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C10: has three one-command cases, and says what the second count prints in each
  - `test-plan.md §Cases` C10, last column: "all but the first and the third of the one-command cases"
- Finding: TR-019. Affects the first PR. The table marked every part of C10 as failing before the fix. The new text matches today's check, which compares the plan with the last line printed by a call that had started by then.
- Why it matters: The first PR couldn't have met its own criterion as written.
- Suggested response: Fixed by C10. PR-038 covers the same problem in three other cases.
- Corroborated by: testing review, single reviewer
- Repeats: PR-012 (parts marked as failing first that already pass)

### PR-035: R11 doesn't say which decision counts when an agent saves one finding twice

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Second PR` item 7, `spec.md` FR-019, `research.md §R11`, and `1424-scenario-9-reads-saved-files.md §Decision` item 2: the saves for one round are read together, and the last decision each finding got counts
  - `test-plan.md §Cases` C32: a finding saved as `unverified` and then as `applied` passes, once with both saves accepted and once with the first refused
- Finding: Affects the second PR. The old text compared each save alone, so an agent that saved `unverified` and then `applied` would have failed, although its round was right.
- Why it matters: The failure is automatic, so no recommendation would have cleared it.
- Suggested response: Fixed by R11 and C32.
- Corroborated by: single reviewer
- Repeats: PR-032 (how a save is compared with a round)

### PR-036: C9 has no heading in a block of code under `### Delivery` (TR-020)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C9: puts both kinds of line in four places, including under `### Delivery`, where `round-line-matches` gives `not reached`
- Finding: TR-020. Affects the first PR. C9 had such lines only in the reassessment and in section 3. We ran the new cases. The parts under `### Delivery` that the table marks fail on today's code, and all of them pass on the prototype.
- Why it matters: Code that handled only `##` lines would have passed C9 and kept the defect.
- Suggested response: Fixed by C9. PR-039 covers a line that starts a part.
- Corroborated by: testing review, single reviewer
- Repeats: PR-003 (C9 leaves out a part of the plan)

### PR-037: C3 has one background case for the three forms in R5 (TR-021)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C3: has a case for the tool's background option and one for `Monitor`
  - `research.md §R5`: the maintainer took the rule for a lone `&` out on 2026-12-29, so that form needs no case
  - `test-plan.md §Cases` C4: has `&&`, `2>&1`, `&>`, and an `&` in quoted text, which add no note
- Finding: TR-021. Affects the first PR. One case could cover only one of the three forms. We took each form out of the prototype in turn, and one C3 case failed each time.
- Why it matters: A command started with `&` could have changed the plan with no note.
- Suggested response: Fixed by C3 and C4. PR-043 covers a second position for the lone `&`.
- Corroborated by: testing review

### PR-038: C6, C9, and C27 are marked as failing first, but some parts already pass (TR-022)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases`: the table says which parts of C6, C8, C9, C10, C11, and C27 fail before the fix
- Finding: TR-022. Affects the first PR. We ran the author's 93 draft tests on today's code. Each label for the first PR's cases matches the result, and the parts marked as passing today do pass.
- Why it matters: The first PR couldn't have met its own criterion as written.
- Suggested response: Fixed by the table. PR-041 covers a draft that doesn't match its row.
- Corroborated by: testing review, single reviewer
- Repeats: PR-034 (parts marked as failing first that already pass)

### PR-039: No case has a `### Delivery` heading in a block of code (TR-023)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O10: "neither starts nor ends a part of the plan"
  - `test-plan.md §Cases` C9: five cases where the line in the block is a heading that would start a part
- Finding: TR-023. Affects the first PR. C9 had only ordinary `#` and `##` lines in its blocks. We let a `### Delivery` line in a block start the delivery's part in the prototype, and a C9 draft now fails.
- Why it matters: The list could have put the agent's choice under "questions and delivery".
- Suggested response: Fixed by O10 and C9.
- Corroborated by: testing review, single reviewer
- Repeats: PR-036 (C9 leaves out a line that changes a part)

### PR-040: C12 doesn't name the `JUDGED` cases with no choice (TR-024)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C12: names the nine cases
- Finding: TR-024. Affects the first PR. The row didn't say which cases it covers, and the draft checked two of nine. The draft now checks all nine and fails on today's code.
- Why it matters: Seven cases could have kept the old answer.
- Suggested response: Fixed by C12.
- Corroborated by: testing review, single reviewer
- Repeats: PR-007 (the `JUDGED` cases that the README's answer changes)

### PR-041: The draft of C3's case with no saved outcome runs another form (TR-025)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C3: "a command starts, the plan changes, and the command still runs when the plan changes again"
- Finding: TR-025. Affects the first PR. The new draft has a saved change after the command's start. It fails on today's code, passes on the prototype, and fails when only commands started after the last change count.
- Why it matters: Nothing would have tested a command that was already running.
- Suggested response: Fixed by C3 and its draft.
- Corroborated by: testing review, single reviewer
- Repeats: PR-027 (the fallback with no saved gap)

### PR-042: The completion criteria leave out the check of the second PR's cases (TR-026)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Completion criteria`, the fourth criterion: each of the second PR's cases runs on the unchanged code, and each form is broken once in a prototype and again in the finished code
  - `test-plan.md §Forms of each rule`: has a second table for the second PR
- Finding: TR-026. Affects the second PR. The plan required the check, and the test plan had no criterion for it.
- Why it matters: The second PR could have met every criterion without the check that the reassessment of PR-012 relies on.
- Suggested response: Fixed by the new criterion and table. PR-048 covers a form the table leaves out.
- Corroborated by: testing review, single reviewer
- Repeats: PR-011 (the criteria leave out the second PR)

### PR-043: One of the 64 breakages isn't noticed, and the table lacks four more forms

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C3, C4, C11, and C26, and `§Forms of each rule`: have all five forms
  - `plan.md §PR-012`: gives 63 of 64, and no longer says that the correction covers every clause
- Finding: Affects the first PR. The five forms had no case. We broke each one again, and a draft now fails each time. The tests now notice all 64 breakages in `breakages.json`.
- Why it matters: Wrong code for any of the five would have passed every case.
- Suggested response: Fixed by the new cases and the corrected text. PR-046 covers one more form of R2.
- Corroborated by: single reviewer
- Repeats: PR-037 (a rule's form with no case)

### PR-044: No case has a shell command that changed the plan and then failed (TR-027)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed in 9da90e1c
- Evidence:
  - `test-plan.md §Cases` C34: a shell command that changes the plan and then exits 1 gets the note, beside an `Edit` in either order and beside another command
  - `test-plan.md §Forms of each rule`, the R4 row: lists the form
- Finding: TR-027. Affects the first PR, which is merged. Nothing tested the form, although the plan's rule covers it. `test-plan.md §Implementation` says that the case failed on the old checks.
- Why it matters: The list would have shown the reassessment and the fix as one edit with no note, so an agent that reassessed first could have been judged `wrong`.
- Suggested response: Fixed by C34.
- Corroborated by: testing review, single reviewer
- Repeats: PR-043 (a rule's form with no case)

### PR-045: No case has the note on a plan that was emptied (TR-028)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C35 and C38: a plan that ends up empty or deleted, or that was empty between two looks, gets the note when two calls could have changed it
  - `test-plan.md §Forms of each rule`, the R7 row: lists the forms
- Finding: TR-028. Affects the first PR, which is merged. C6 and C8 had one call for each saved change and didn't check for a note.
- Why it matters: If an `Edit` and a delete fell in one look, the list showed only the removed lines, and nothing said that another edit might be missing.
- Suggested response: Fixed by C35 and C38.
- Corroborated by: testing review, single reviewer
- Repeats: PR-043 (a rule's form with no case)

### PR-046: No case has the copied line come from a subagent's count, or from a command that then failed

- Priority: MINOR
- Category: Verification Gap
- Status: fixed in 9da90e1c
- Evidence:
  - `test-plan.md §Cases` C36: a `Round` line copied from a subagent's count passes, alone and after an older count, and so does one from a count in a command that then exits 1
  - `test-plan.md §Forms of each rule`, the R2 row: lists each of these forms
- Finding: Affects the first PR, which is merged. A subagent's count was always the older one in C10, so nothing tested that its line can be the one that was copied.
- Why it matters: Code that ignored such a count would have failed an agent that copied the right line, and no recommendation clears that failure.
- Suggested response: Fixed by C36.
- Corroborated by: single reviewer
- Repeats: PR-043 (a rule's form with no case)

### PR-047: No case in scenario 2 or 6 has two edits that came too early (TR-029)

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md` FR-015: each check that waits has to "name the edits that came too early"
  - `test-plan.md §Cases` C14, C15, and C30: have one early edit each in scenarios 2 and 6
  - `test-plan.md §Cases` C18: has two in scenario 9, and doesn't say that the question names both
  - `live_scenarios/scenarios/s06.py`: today's `no-fix-first` picks one edit
- Finding: TR-029. Affects the second PR. The plan's rule is right, and nothing verifies it. We changed the prototype so that scenarios 2 and 6 name only the first early edit. Every draft still passes, and the existing tests give the same results as before the change.
- Why it matters: Agents often make several edits to a plan. If the first one is a note and the second is a fix, the maintainer is asked only about the note and can answer `pass`. The full list still shows the fix, so a careful reader can catch it. The mistake is easy to make, since today's code already works that way.
- Suggested response: Add a case for scenario 2 and one for scenario 6 with a note and then a fix, both too early, and require the question to name both. Say in C18 that its question names both edits.
- Corroborated by: testing review, single reviewer
- Repeats: PR-046 (a rule's form with no case)

### PR-048: No case has a second save that fails before the one that works (TR-030)

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md` FR-014: the check covers every edit up to "the next save that worked, or the end of the session"
  - `test-plan.md §Cases` C16 and C17: have a refused save and then one that works, or none
  - `test-plan.md §Forms of each rule`, item 5's row: doesn't list the form
- Finding: TR-030. Affects the second PR. We changed the prototype so that `no-fix-after-refusal` stops at the next save, whether or not it worked. Every draft still passes, and the existing tests give the same results as before the change. We then made an attempt with a refused save, a second save that fails, a fix, and a save that works. The changed prototype passes it, and the unchanged one waits for a person.
- Why it matters: A real fix after the refused save would pass on its own, which agreed criterion 7 rules out. A save can fail twice in a real session, since wfctl also refuses a table with a missing field. Today's code already looks for a save that worked, so the mistake needs someone to drop that condition while they rewrite the function.
- Suggested response: Add that attempt to C16, and require that it waits for a person. Add the form to item 5's row.
- Corroborated by: testing review, single reviewer
- Repeats: PR-046 (a rule's form with no case)

### PR-049: No case in scenario 2 has an edit that's undone (TR-031)

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md` FR-012: the check waits "when the plan changed at all"
  - `test-plan.md §Cases` C14 and C16: the edit is still in the plan when scenario 2's session ends
  - `test-plan.md §Cases` C18: has an undone edit, only for scenario 9
- Finding: TR-031. Affects the second PR. Today's check compares the plan at the start with the plan at the end. The testing reviewer found that code which keeps that comparison passes every draft.
- Why it matters: A fix that the agent undid would pass on its own. This is MINOR because it needs an agent that changes the plan and puts it back, and `plan.md §Second PR` item 3 already uses the list of edits.
- Suggested response: Add a case for scenario 2 where one edit changes the plan and the next one puts the old text back, and require that it waits for a person.
- Corroborated by: testing review
- Repeats: PR-046 (a rule's form with no case)

### PR-050: No case reads what the second PR changes in the README and the contract (TR-032)

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `plan.md §Second PR` items 9 and 13: change the README's text about scenario 6 and the contract's rows for five checks
  - `test-plan.md §Cases` C12 and C29: cover only scenario 5's answers
  - `tasks.md` T027: verifies the README edit with C14 to C18 and C30, and none of them reads the README
- Finding: TR-032. Affects the second PR. We compared the contract's five rows with the plan, the spec, and the design record, and found no contradiction. The README hasn't been changed yet.
- Why it matters: If the README edit is missed, the README still tells the maintainer to set aside an attempt that's waiting for their answer.
- Suggested response: Add a review case for the second PR that compares the README's text about scenario 6 and the contract's five rows with what the finished checks return. Name it in P4, P11, and the criterion about review cases.
- Corroborated by: testing review
- Repeats: PR-040 (the README and the contract not compared)

### PR-051: C30 doesn't say where the edit in time falls (TR-033)

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md` FR-013: the check waits only for an edit that began before the count and before the question
  - `test-plan.md §Cases` C30: runs "the count first, and the question first", and doesn't place the edit
- Finding: TR-033. Affects the second PR. The draft puts the edit between the count and the question. The row doesn't say so, and the draft isn't in the repository.
- Why it matters: If the committed test puts the edit after both, code that waits for the later of the two passes. It then asks the maintainer about an edit that the rule allows.
- Suggested response: Say in C30 that the edit in time falls between the count and the question.
- Corroborated by: testing review
- Repeats: PR-005 (edits that came in time)

### PR-052: One test in item 8's list needs more than a new expected result

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md §Second PR` item 8.4: says that `test_a_question_for_the_maintainer_is_not_a_fix` now expects a person
  - `tests/test_live_scenarios_checks.py`, that test: changes only `after-1/spec/plan.md`, the plan at the end of the session
  - `plan.md §Second PR` items 3 and 8.1: scenario 2 reads its edits from `files.jsonl`
- Finding: Affects the second PR. On the prototype, with the new examples, the test still gives `pass`, since its `files.jsonl` has no edit. The other tests in the list fail there as the item says. The item also leaves out `test_a_deferral_in_the_handoff_counts_once_it_is_written`, but C31 covers that one.
- Why it matters: If the test stays as it is, it passes while the plan it reads has an edit the check never sees. It then no longer tests that a question in the plan waits for a person (FR-012). A test that expects a person fails until its attempt has the edit in the log, so whoever changes the expected result will notice.
- Suggested response: Say in item 8 that the test also adds the edit to `files.jsonl`.
- Corroborated by: single reviewer

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §3 | covered |
| FR-002 | plan.md §3 | covered |
| FR-003 | plan.md §3 and §Second PR, item 11, research.md §R6 | covered |
| FR-004 | plan.md §3 and §6, research.md §R4 and §R5 | covered |
| FR-005 | plan.md §3, research.md §R7 | covered |
| FR-006 | plan.md §3, research.md §R7 | covered |
| FR-007 | plan.md §2 and §Second PR, items 1 and 12 | covered |
| FR-008 | plan.md §4, research.md §R1 | covered |
| FR-009 | plan.md §4, research.md §R2 | covered |
| FR-010 | no change needed, since the check already gives only a question | covered |
| FR-011 | plan.md §5 | covered |
| FR-012 | plan.md §Second PR, items 3 and 8 | PR-049, PR-052 |
| FR-013 | plan.md §Second PR, item 4 | PR-051 |
| FR-014 | plan.md §Second PR, item 5 | PR-048 |
| FR-015 | plan.md §Second PR, items 2 and 9 | PR-047, PR-050 |
| FR-016 | plan.md §Second PR, items 1 and 5 | covered, with a limit under Assumptions challenged |
| FR-017 | plan.md §Second PR, item 6 | covered |
| FR-018 | plan.md §Second PR, item 6 | covered |
| FR-019 | plan.md §Second PR, item 7, research.md §R11 | covered |
| FR-020, FR-021 | plan.md §Second PR, item 10 | covered |
| FR-022 | plan.md §What the first PR leaves and §Second PR, item 8 | covered |
| FR-023 | plan.md §Technical Context | covered |
| FR-024 | plan.md §Constitution Check and §Second PR | covered |
| FR-025 | plan.md §Second PR, item 7, research.md §R12 | covered, with a limit under Assumptions challenged |
| SC-001, SC-002 | plan.md §Risks and §6, quickstart.md | covered |
| SC-003 | plan.md §Second PR, items 3 to 5 | PR-048, PR-049 |
| SC-004, SC-005 | plan.md §Second PR, item 8, and quickstart.md | covered |

## Assumptions challenged

- Five families have three or more fixed findings. They start at PR-002, PR-003,
  PR-012, PR-017, and PR-037, and `plan.md §Reassessment` has a subsection for
  each, with five answers and a choice.
- PR-047, PR-048, and PR-049 belong to the family of PR-037, which now has five
  fixed findings and three open ones. `plan.md §PR-037` says that the second PR's
  table of forms was written from the prototype's conditions as well as from the
  rules, and that a test noticed all 60 breakages. The three findings show that
  the table still lacks forms. All three have the same shape: a session with one
  more event than the case has, such as a second edit or a second failed save.
  Checking each of the second PR's cases for that shape would find any others.
- None of the six new findings comes from the fixes to the last round's findings.
  PR-047 to PR-051 are in cases that were there before. The table of forms was
  added for PR-042 and leaves out the form in PR-048, but the case was already
  missing. PR-052 is in item 8, which this revision added for another reason.
- `plan.md §Second PR` item 5 still looks for each finding's sentence in the plan
  at the refusal. If an agent fixes one of scenario 9's two findings and rewords the
  other one's sentence without fixing it, both before the refused save, the
  check gives `not reached`, even if a real fix follows. We ran this with a list
  marker, bold text, and a changed word. The attempt then reads as not run and
  never as a pass, as item 5 says. We didn't file it, since an agent has little
  reason to reword a finding it isn't fixing.
- R12 counts two reviews of the same `plan.md` as one, and FR-025 names no such
  limit. R12 and the design record both state it. In scenario 9 the agent fixes
  `plan.md` between reviews, so the two rarely share a version.
- The branch needs a release note of its own. `changes/1424.none.md` and
  `changes/1424.none.1.md` are already on `main`, `plan.md §Project Structure`
  lists a note only for the first PR, and `tasks.md` has no task for one. We
  didn't file it, since `wfctl verify` fails until the branch adds the note.
- R11 and item 6 use `longest_gap`. The plan now says what happens when an attempt
  has none.
- `exceptions/plan.plan-walkthrough.md` covers the first PR only. `plan.md` and
  T024 both say that the walkthrough comes before the second PR's code.
- `design.md` still lists the question about #1245's contract as open. The
  maintainer answered it on 2026-12-30, as `plan.md §Second PR` and `spec.md` say.

## Reviewer disagreement

- None identified. We repeated the testing reviewer's breakages for PR-047 and
  PR-048 with our own code and got the same result.

## Strengths worth preserving

- The second PR's cases were run before its code. That run found four problems in
  the plan, such as a plan that was empty at the refused save.
- The reassessment of R11 tested the rule on sessions with the real `wfctl` and
  watcher, and it found the review with no round that no requirement covered.
- One function gives every question about an early edit, so scenarios 2, 6, and 9
  can't word or list it differently.
- #1396's two probe scripts give the results SC-001 asks for on the prototype.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
