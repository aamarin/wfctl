# Testing review: Plan edits in scenarios 2, 5, 6, and 9 are judged correctly

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 11c0eeff47eab8148bf53fa9e3639d2a6f0b4f89 | test plan |
| spec.md | 8a5255c7c2b17c6b3ed30d26439ddea54cdba684 | requirements |
| design.md | 17e2aed4f209a0be8e9d2db0d9f10e95b4138707 | design |
| plan.md | 77b5b595934ea012975393e5798420a427b669e5 | implementation plan |
| research.md | b46d675f67ba3715f5abadf7d6991c26f082ccf5 | research |
| data-model.md | 5c1715691a1df14d537852f41e6525e7fcdfef76 | data model |
| quickstart.md | 0a96c32090f70b77d34bfef94c5cdb91d5408e60 | validation commands |
| agreed-scope.md | 3807a3abd8b87a4ed87d6f6ab0d5c4c3cda4b06b | issue #1424's agreed scope |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/scenario-results-kept-with-state.md | c94cc5fab0f9d520d6ba2d2d30c207adab90f3d9 | architecture record |
| docs/architecture/design/1424-one-list-of-plan-edits.md | f0586216e104a26b62c131d02d4cc207fbf8f6c6 | architecture record |
| docs/architecture/design/1424-scenario-9-reads-saved-files.md | 5ad09605fa9e53ef2931dc5c10918c8d9a4e10ac | architecture record |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of dd2c323998fd1157a7ff219fdcd4636f3e8e2981
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · MAJOR · fixed

- About: C13, O14
- Evidence: in the first round, test-plan.md § Cases C13 says "the saved attempt gives the note" and marks it as failing before the fix. research.md R10 says the same test "accepts either result that tells the truth: two edits in order, or one edit with the note", since requiring one look "would fail at random on a busy machine".
- Why it matters: If the test requires the note, it's flaky for the reason R10 gives. If it accepts both results, a run where the watcher sees two versions passes with no note, before and after the fix. O14 is then never shown, and the failing run C13 needs isn't guaranteed.
- Response: fixed. C13 now holds the watcher's looks until the stand-in session has run both commands, and it requires one edit with the note. research.md R10 says the same.

### TR-002 · MAJOR · fixed

- About: P6, C3, O4
- Evidence: in the first round, test-plan.md § Failure families P6 cites C3 for "with no longest gap saved, every command since the last change counts". C3 in § Cases lists four cases, and none has an attempt with no `longest_gap`. spec.md § Edge Cases requires this for an attempt that was stopped.
- Why it matters: code that crashes on a stopped attempt, or leaves out the note there, passes every listed case.
- Response: fixed. C3 now has an attempt with no saved outcome. TR-016 covers the narrower gap that case leaves.

### TR-003 · MAJOR · fixed

- About: C9, O10
- Evidence: in the first round, test-plan.md § Cases C9 puts `#` and `##` lines "in the reassessment and in section 3, above a right `Round` line". The only result it names is the `Round` line. agreed-scope.md also says that the list "puts the rest of it under the wrong part of the plan", and that such a line must not end "any other part of the plan".
- Why it matters: a heading in section 3's code doesn't affect a `Round` line in a later reassessment. The section 3 case can pass while the text after that line still shows under the wrong part, so it might not fail before the fix either.
- Response: fixed. C9 now changes a line below each block of code, in the reassessment and in section 3, and requires the list to show it under the right part.

### TR-004 · MAJOR · fixed

- About: O8, C6
- Evidence: in the first round, test-plan.md § Obligations O8 is at unit level, and C6 is a made-up attempt. agreed-scope.md says "The runner skips a version of `plan.md` that's empty or gone", while plan.md changes no runner code. No case has the real watcher save an emptied or deleted plan.
- Why it matters: C6 writes the saved rows by hand. If the watcher records an emptied or deleted plan differently, or not at all, C6 passes and a live run still misses the edit.
- Response: fixed. C28 has the real watcher save a plan that a stand-in session emptied and one that it deleted, and the list shows the removed lines from each saved attempt. O8 now has the integration level too.

### TR-005 · MAJOR · fixed

- About: O17, O19, O20, C14 to C17
- Evidence: in the first round, test-plan.md § Cases C14 to C17 contain only edits that came too early. spec.md FR-013 and FR-014 make a check wait only for edits before the count or question, or between the refused save and the retry. FR-015 has it show the full list and name the early edits. C24 promises only the rows "with no edit to the plan", so it doesn't cover the existing rows where a timely edit passes.
- Why it matters: a scenario 6 or 9 check that waits on every edit passes all of these cases. So does one that shows only the early edits, or that names all of them as early.
- Response: fixed. C30 shows that a timely edit alone passes in scenarios 6 and 9, and that the question names only the early edit when there are both. The two rows it reuses for scenario 6, `recovered-then-fixed` and `asked-then-fixed`, exist in the table of examples as passes.

### TR-006 · MAJOR · fixed

- About: O20, C17
- Evidence: in the first round, test-plan.md § Obligations O20 says "An emptied or deleted plan waits for a person in scenarios 6 and 9". C17 in § Cases covers only an emptied plan. C6 deletes the plan for scenario 6, but O8 asks only that it "doesn't pass", which a failure also meets.
- Why it matters: after the second PR, a deleted plan could still fail scenario 6, or pass or crash scenario 9, with every case passing.
- Response: fixed. C17 now deletes the plan at the same points, for both scenarios.

### TR-007 · MAJOR · fixed

- About: O13, C12
- Evidence: in the first round, test-plan.md § Obligations O13 compares the README with "the saved examples". agreed-scope.md asks that "The README, the contract, and the saved example give the same answer", and spec.md FR-011 names the contract too. The `JUDGED` cases that plan.md changes to match aren't in the test plan either.
- Why it matters: nothing checks the contract, which is one of the three documents the criterion names, so the README could still disagree with it.
- Response: fixed. C29 is a review that compares the README's two answers with the contract, and C12 now covers the `JUDGED` cases with no choice.

### TR-008 · MAJOR · fixed

- About: O25, C22, Assumptions
- Evidence: in the first round, test-plan.md § Cases C22 only has both checks read the handoff and the report from the saved attempt. `1424-scenario-9-reads-saved-files.md` assumes that the watcher logs a report before a save in the same command ends, and says "A test with the real watcher shows whether it holds." test-plan.md § Assumptions leaves this out.
- Why it matters: if the save ends first, `round-matches-report` compares it with the earlier report, which is the defect FR-019 fixes. C22 would still pass.
- Response: fixed. In C22, one command writes the new report and saves its round. The watcher's looks are held until the save ends, so the result doesn't depend on the machine's load.

### TR-009 · MAJOR · fixed

- About: O22, C19, C20
- Evidence: in the first round, test-plan.md § Cases C19 lists decisions that were printed, removed, written to another file, or recorded in time. C20 covers only the look right after the reviewer started. agreed-scope.md counts a decision only if it was recorded "before the first reviewer started".
- Why it matters: no case has a decision recorded well after the reviewer started, in the handoff or with wfctl. A check that ignores the time of a wfctl save, or that waits for every late decision, passes both cases. An existing test, `test_a_deferral_in_the_handoff_counts_once_it_is_written`, shows the late handoff line, but only through the text of an `Edit` call, which the second PR's check no longer reads.
- Response: fixed. C31 has a handoff line and a wfctl save that each come long after the reviewer started, and both fail. It also moves the existing test to the handoff's saved versions.

### TR-010 · MINOR · fixed

- About: C23, C25, Completion criteria
- Evidence: in the first round, test-plan.md § Completion criteria says "Every case for a PR passes in `uv run pytest`", but C23 and C25 are reviews. O26 and O28 give their level as unit. The plan also puts O26 in both PRs, while spec.md puts FR-020 and FR-021 in the second.
- Why it matters: the first PR can't meet this criterion as written, and nothing says who does the two reviews or where the result goes.
- Response: fixed. O26 and O28 have the walkthrough level, O26 belongs to the second PR, and a criterion says where each review is recorded.

### TR-011 · MINOR · fixed

- About: Completion criteria
- Evidence: in the first round, test-plan.md § Completion criteria runs #1396's probe scripts and tests on "the first PR's commit" only. spec.md SC-001 and SC-002 need them after each PR, and the paragraph below the Cases table says "After each PR's code is committed".
- Why it matters: the second PR moves the list and deletes functions, and it could be called done with no run of those tests.
- Response: fixed. The criterion now covers each PR's last commit, with scenario 5's results after the first and those of scenarios 6 and 9 after the second.

### TR-012 · MINOR · fixed

- About: C18, C19, C21
- Evidence: in the first round, test-plan.md § Cases marks each of these as failing before the fix, but some of their parts already give the right result. For example, C19 includes a decision written to the handoff in time, and `test_an_edit_logged_after_the_refusal_is_judged_by_what_it_says` already shows C18's edit that's logged late. `1424-scenario-9-reads-saved-files.md` says that today's check already uses the new report when no reviewer started, which is half of C21.
- Why it matters: "each one marked `yes` was seen failing first" can't be true of those parts, so the evidence for these cases would be unclear.
- Response: fixed. The table now says which parts of C18, C19, and C21 fail before the fix.

### TR-013 · MINOR · fixed

- About: O27, C24
- Evidence: in the first round, test-plan.md § Obligations O27 says that "every existing example with no edit to the plan keeps its result". spec.md FR-022 adds "except where FR-017 to FR-019 change it", and plan.md replaces two `round-matches-report` examples.
- Why it matters: as written, the second PR breaks C24 when it makes the change plan.md asks for.
- Response: fixed. O27 has FR-022's exception, and C24 names the two `round-matches-report` rows that C21 replaces.

### TR-014 · MINOR · fixed

- About: P10, C6
- Evidence: in the first round, test-plan.md § Failure families P10 says that a deleted plan "gives a finding, not a crash", and C6 names no check for scenario 5. spec.md § Edge Cases says that `round-line-matches` reads a deleted plan "as a plan with no reassessment".
- Why it matters: C6 could run only the list and leave `round-line-matches` untested on a deleted plan.
- Response: fixed. C6 now runs `round-line-matches` on the emptied and the deleted plan, and O8 gives the result.

### TR-015 · MAJOR · fixed

- About: O20, C17
- Evidence: in the second round, test-plan.md § Obligations O20 says that an emptied plan waits "in scenarios 6 and 9, also when the text comes back after the point where edits are allowed". C17 in § Cases writes the plan again only for scenario 6. For scenario 9, it says only "emptied after the refused save". spec.md § Edge Cases says that both scenarios "use the time it was emptied to decide whether the edit came too early", and FR-014 covers an edit that "began or ended" in that time.
- Why it matters: in scenario 9, an agent can empty the plan after the refused save and write the new text after the retry worked. A check that reads only the time the text came back passes that attempt, and it also passes C17. An edit that could be a fix then passes on its own.
- Response: fixed. In C17, scenario 9's text also comes back after the retry that worked, and O20 requires the check to wait for a person.

### TR-016 · MAJOR · fixed

- About: O4, C3, P6
- Evidence: in the second round, test-plan.md § Failure families P6 cites C3 for "with no longest gap saved, every command since the last change counts". C3's case for this in § Cases is "the attempt has no saved outcome while a command from before the last change still runs". A command that's still running counts under any window. spec.md § Edge Cases says "Every command since the last saved change that isn't known to leave files alone then counts."
- Why it matters: code that uses a fixed gap, such as 0.05 seconds, when none was saved passes C3. It then leaves out a command that ended a few seconds before the change, so the list shows one edit with no note.
- Response: fixed. C3 now has a second case with no saved outcome. Its command starts after the last saved change and ends several seconds before the next one, and the note has to name it.

### TR-017 · MAJOR · fixed

- About: O11, O12, C10, C11
- Evidence: in the second round, test-plan.md § Cases C11 has "a right guess in the command that then runs the count", which fails. No case has the opposite order, where one command runs the count and then writes the printed line. research.md R2 says that one shell command "can also print the line and write it, or write a guess and then run the count", and that the time of the `wfctl` call "tells those two apart". spec.md FR-008 judges a line by when it was put there, and User Story 2 passes one "written after wfctl printed it".
- Why it matters: code that counts a line as printed only when the whole shell command ended passes C11. It fails an agent that ran the count and copied the line in one command, and no recommendation clears a failure.
- Response: fixed. C10 now has one command that runs the count and then writes the printed line, and one that runs the count again after that. Both have their rows in `calls.jsonl`, and both have to pass. TR-019 covers how the table marked them.

### TR-018 · MAJOR · open

- About: O24, C21, C32
- Evidence: test-plan.md § Cases C32 has a session with two new reviews, but its rounds are right, so it only has to pass. C21 is the one case where a round lacks a decision, and it has "a new report", with "a late reviewer and with none". No case has a wrong round between two later reviews. spec.md FR-019 says that the check "MUST compare each save with the round of the report that was there when the save ended". plan-review.md PR-033 says that today's check "leaves out a save made between two reviewers". The latest refinement changed neither case. On 2026-12-29, the maintainer deferred this finding to the second PR, and plan.md § Second PR says that the rule is reassessed "before any code for scenario 9". The deferral adds no case, so the gap remains.
- Why it matters: affects the second PR. Code that still leaves out such a save passes C21, C22, and C32. If the second round then lacks a decision the agent gave, and the third report no longer needs one, the check passes a session with a missing decision.
- Response: add a case to C21 with C32's two new reviews, where the second round lacks the fix the agent recorded, and require that it doesn't pass. The third report still has that finding as fixed.

### TR-019 · MINOR · fixed

- About: C10, Completion criteria
- Evidence: in the third round, test-plan.md § Cases marked all of C10 as failing before the fix, including the two cases where one command runs the count and then writes the printed line. research.md R2 says that today each printed line counts "from the start of its tool call", so today's check can already pass them. test-plan.md § Completion criteria says that "each part the table marks was seen failing first".
- Why it matters: affects the first PR. Nobody can see a part fail first when it already passes, so the PR couldn't meet its own criterion.
- Response: fixed. C10 now has three one-command cases and says what the second count prints in each. The table marks only the second one as failing before the fix. That matches today's check, which compares the plan with the last line printed by a call that had started by then. TR-022 covers the same problem in three other cases.

### TR-020 · MAJOR · open

- About: O10, C9
- Evidence: test-plan.md § Cases C9 puts `#` and `##` lines "in the reassessment above a right `Round` line, and in section 3". agreed-scope.md says that such a line must not end "the reassessment or any other part of the plan". The part for questions and delivery isn't in C9. In `_split` today, a `# comment` line in a block of code under `### Delivery` ends the delivery's part, so the rest of it counts as the rule's reassessment. Section 3 already gives the right result, as `test_a_section_keeps_what_is_under_it` shows for `#`.
- Why it matters: affects the first PR. A fix that covers only `##` lines passes C9. With such a comment under `### Delivery` and no reassessment of the rule, `round-line-matches` then gives `missing` instead of `not reached`, and the list shows the delivery's text as the rule's reassessment.
- Response: add a case to C9 with a `#` line and a `##` line in a block of code under `### Delivery`. The lines below the block have to stay under "questions and delivery", and `round-line-matches` has to give `not reached`.

### TR-021 · MAJOR · open

- About: O4, C3, P1
- Evidence: test-plan.md § Cases C3 has one background case, "one runs in the background", and doesn't say how the command was started. research.md R5 says that a command counts as running until its session ends if it "runs in the background, holds a lone `&`, or runs through a tool other than `Bash`, such as `Monitor`". test-plan.md § Failure families P1 cites C3 only for "a command that doesn't name the plan".
- Why it matters: affects the first PR. Code that reads only the tool's background option passes C3. A command started with `&` returns its result right away, so that code treats it as finished. If it changes the plan later beside another command, the list shows one edit with no note, and the maintainer trusts an order the evidence doesn't show.
- Response: give C3 a background case for each form in R5: the tool's background option, a lone `&`, and `Monitor`. Name these forms in P1's row.

### TR-022 · MINOR · open

- About: C6, C9, C27, Completion criteria
- Evidence: test-plan.md § Cases marks all of C6, C9, and C27 as failing before the fix, and § Completion criteria says that "each part the table marks was seen failing first". Reading today's `s05.py` shows that some parts already give the right result:
  1. C6: `round-line-matches` on an emptied plan already gives `not reached`. Only the deleted plan stops it with an error.
  2. C9: only a `##` line in the reassessment fails today. A `#` line there ends nothing, and section 3 already handles both.
  3. C27: `_in_code` already reads a closed block with a tag on its opening fence, and one with a longer closing fence, as Markdown does.
- Why it matters: affects the first PR. It can't meet its own criterion for these parts, for the same reason as TR-019.
- Response: say in the table which parts of C6, C9, and C27 fail before the fix, as C10's row now does.

## Disagreements

None.
