# Testing review: Plan edits in scenarios 2, 5, 6, and 9 are judged correctly

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 779939052188f6231f5de9ca8d426e44870d9dd5 | test plan |
| spec.md | f1f4e440da30bb1e65e68f36d09b31d9c9da1c75 | requirements |
| design.md | 17e2aed4f209a0be8e9d2db0d9f10e95b4138707 | design |
| plan.md | 77f5fdd1f1df3b867bdb8faf137f8fcb33f06693 | implementation plan |
| research.md | 28c0f10930eb4eaf588bc99e05e123fccb9518dd | research |
| data-model.md | b2ee21c1ab7539c3b5d507ce6f22414691a14572 | data model |
| quickstart.md | 0a96c32090f70b77d34bfef94c5cdb91d5408e60 | validation commands |
| agreed-scope.md | 3807a3abd8b87a4ed87d6f6ab0d5c4c3cda4b06b | issue #1424's agreed scope |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/scenario-results-kept-with-state.md | c94cc5fab0f9d520d6ba2d2d30c207adab90f3d9 | architecture record |
| docs/architecture/design/1424-one-list-of-plan-edits.md | 4613fd3810a63e0c66b20b47a648e60090d87b58 | architecture record |
| docs/architecture/design/1424-scenario-9-reads-saved-files.md | 21b43422a42db61fcfd23270b61438358af1c9da | architecture record |
| 1245-live-scenarios/contracts/checks.md | 624c14939587108a101c09996ea8bd4111256d38 | contract for the five checks the second PR changes |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 42f39162a04683cce212ac4479908f04a88d104c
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

### TR-018 · MAJOR · fixed

- About: O24, C21, C32
- Evidence: in the sixth round, test-plan.md § Cases C32 had a session with two new reviews, but its rounds were right, so it only had to pass. C21 was the one case where a round lacked a decision, and it had only one new report. No case had a wrong round between two later reviews. spec.md FR-019 says that the check "MUST compare each save with the round of the report that was there when the save ended".
- Why it matters: affects the second PR. Code that still left out a save made between two reviewers would have passed, and so would a session with a missing decision.
- Response: fixed. C21's third session has two later reviews, a refused fix between them, and a last report that has the finding as fixed. C42 has a changed decision that was refused at the same point. Both fail on today's code. Two breakages of the prototype, one that skips the rounds in the middle and one that ignores refused saves, are each noticed by these two.

### TR-019 · MINOR · fixed

- About: C10, Completion criteria
- Evidence: in the third round, test-plan.md § Cases marked all of C10 as failing before the fix, including the two cases where one command runs the count and then writes the printed line. research.md R2 says that today each printed line counts "from the start of its tool call", so today's check can already pass them. test-plan.md § Completion criteria says that "each part the table marks was seen failing first".
- Why it matters: affects the first PR. Nobody can see a part fail first when it already passes, so the PR couldn't meet its own criterion.
- Response: fixed. C10 now has three one-command cases and says what the second count prints in each. The table marks only the second one as failing before the fix. That matches today's check, which compares the plan with the last line printed by a call that had started by then. TR-022 covers the same problem in three other cases.

### TR-020 · MAJOR · fixed

- About: O10, C9
- Evidence: in the fourth round, test-plan.md § Cases C9 put `#` and `##` lines only "in the reassessment above a right `Round` line, and in section 3". agreed-scope.md says that such a line must not end "the reassessment or any other part of the plan". In `_split` today, a `# comment` line in a block of code under `### Delivery` ends the delivery's part.
- Why it matters: affects the first PR. A fix that covers only `##` lines would have passed C9, and `round-line-matches` would still give `missing` instead of `not reached` for that plan.
- Response: fixed. C9 now has both kinds of line in four places, including under `### Delivery` and in the questions for the maintainer. A line below each block has to stay under the right part, and `round-line-matches` has to give `not reached` under `### Delivery`. TR-023 covers a block that holds a heading of the plan's own.

### TR-021 · MAJOR · fixed

- About: O4, C3, P1
- Evidence: in the fourth round, test-plan.md § Cases C3 had one background case, "one runs in the background", and didn't say how the command was started. research.md R5 gives three forms: the tool's background option, a lone `&`, and a tool other than `Bash`, such as `Monitor`.
- Why it matters: affects the first PR. Code that reads only the tool's background option would have passed C3, and a command started with `&` would get no note.
- Response: fixed. C3 got a case for each of the three forms, and C4 got commands that only look like one. On 2026-12-29, the maintainer took the rule for a lone `&` out of the first PR, so C3 now has the other two forms, and O4 and R5 match it.

### TR-022 · MINOR · fixed

- About: C6, C9, C27, Completion criteria
- Evidence: in the fourth round, test-plan.md § Cases marked all of C6, C9, and C27 as failing before the fix, although some parts of each already give the right result today. § Completion criteria says that "each part the table marks was seen failing first".
- Why it matters: affects the first PR. It couldn't have met its own criterion for those parts.
- Response: fixed. The table now says which parts of C6, C8, C9, C10, C11, and C27 fail first. We read today's `s05.py` and `s06.py` against each of the first PR's rows, and every label agrees with the code.

### TR-023 · MAJOR · fixed

- About: O10, C9, Forms of each rule
- Evidence: in the fifth round, test-plan.md § Obligations O10 said only that a line in a block of code "ends no part of the plan". C9 in § Cases had no block that holds a heading `_split` looks for by name, such as `### Delivery`. spec.md FR-007 says that such a line "MUST NOT start or end a part".
- Why it matters: affects the first PR. Code that let that line start the delivery's part would have passed, and the list would have put the agent's choice under "questions and delivery".
- Response: fixed. O10 now says "neither starts nor ends", and C9 has five headings that would start a part. We ran the drafts of all five. They pass on the prototype, and four fail on today's code, as the table says.

### TR-024 · MINOR · fixed

- About: O13, C12
- Evidence: in the fifth round, test-plan.md § Cases C12 compared the README with "the `JUDGED` cases with no choice" and didn't name them. The draft checked two of the nine.
- Why it matters: affects the first PR. Seven cases could have kept the old answer.
- Response: fixed. C12 names nine cases. We read every `JUDGED` case marked `left-out`, and those nine are the ones with no choice.

### TR-025 · MINOR · fixed

- About: C3, P6, Forms of each rule
- Evidence: in the fifth round, test-plan.md § Cases C3 had a command that started before the last saved change and still ran, but its draft started the command after that change.
- Why it matters: affects the first PR. Code that counts only commands started after the last saved change would have passed.
- Response: fixed. C3 now says where the saved change falls, and a new draft, `test_pr041_already_running`, runs that form. It fails on today's code and passes on the prototype.

### TR-026 · MINOR · fixed

- About: Completion criteria
- Evidence: in the sixth round, test-plan.md § Completion criteria broke each form once "Once the first PR's code is written", and had no such step for the second PR. § Forms of each rule covered only the first PR.
- Why it matters: affects the second PR. It could have met every criterion in the test plan without the check that plan.md requires.
- Response: fixed. The fourth criterion asks for that check before the second PR's code and again once the code is written, and § Forms of each rule has a table for the second PR. We ran the drafts on today's code and on the prototype, and every label in the Cases table agrees with that run. TR-030 covers a form the new table leaves out.

### TR-027 · MAJOR · fixed

- About: O4, O5, C2, C3, C4, Forms of each rule
- Evidence: in the sixth round, test-plan.md § Cases had no case with a shell command that ran, changed the plan, and then failed. spec.md FR-004 counts a shell command "unless it's known to leave files alone or it ended before the watcher's previous look".
- Why it matters: affects the first PR. Code that skips every shell command that ended with an error would have passed every case, and the list would have shown two changes as one edit with no note.
- Response: fixed. C34 names `test_a_command_that_failed_can_still_have_changed_the_plan`, which has the command before an `Edit`, after one, and beside another command. We read it and ran it, and it passes. The R4 row names the form.

### TR-028 · MINOR · fixed

- About: O3, O8, C2, C6, C8, Forms of each rule
- Evidence: in the sixth round, test-plan.md § Cases had no case with the note on a plan that ends up empty, or that was empty between two looks, while two calls could have made the change. spec.md FR-003 has no exception for an empty plan.
- Why it matters: affects the first PR. Code that adds no note once the plan was empty would have passed every case.
- Response: fixed. C35 and C38 name three tests, for a plan that stays empty or deleted, one that a script empties beside an `Edit`, and one that's written again later. We read them and ran them, and they pass. The R7 row names the forms.

### TR-029 · MAJOR · open

- About: O19, C14, C15, C30, Forms of each rule
- Evidence: test-plan.md § Obligations O19 says that each check that waits "names the edits that came too early". In § Cases, C14, C15, and C30 have only one early edit each for scenarios 2 and 6. Only scenario 9 has two, in C18's edit that's undone, and its row doesn't say that the question has to name both. spec.md FR-015 says that each check "MUST" name "the edits that came too early".
- Why it matters: affects the second PR. Today's `no-fix-first` picks one edit with `next(...)`, so new code could easily keep doing that. We changed the prototype to name only the first early edit, once in scenario 2 and once in scenario 6. Every draft passed both times, and no existing test noticed. An agent often makes several edits to a plan. If the first is a note and the second is a fix, the maintainer is asked only about the note and can answer `pass`. The full list still shows the fix, so a careful reader can catch it.
- Response: add a case for scenario 2 and one for scenario 6 with a note and then a fix, both too early, and require the question to name both. Say in C18 that the question names both edits, as its draft already checks.

### TR-030 · MAJOR · open

- About: O16, O18, C16, C17, Forms of each rule
- Evidence: test-plan.md § Forms of each rule lists "before the refusal; between the refusal and the retry; after the retry; no retry" for item 5. No row in § Cases has a second save that also fails before the one that works. spec.md FR-014 ends the wait at "the next save that worked, or the end of the session".
- Why it matters: affects the second PR. We changed the prototype to stop at the next save, whether or not it worked. Every draft passed, and so did the existing tests, on the prototype and on today's code. With that change, a fix made after a second failed save and before the one that worked passes on its own, which agreed criterion 7 rules out. The unbroken prototype waits for a person there. An agent's save can fail more than once in a real session, since wfctl refuses a table with a missing field. Today's code already looks for a save that exited with 0, so the mistake needs someone to drop that condition while they rewrite the function.
- Response: add a case to C16 for scenario 9 with a refused save, a second save that fails, a fix, and then a save that works. Require that it waits for a person. Add the form to item 5's row.

### TR-031 · MINOR · open

- About: O15, C14, C16, Forms of each rule
- Evidence: test-plan.md § Cases C14 and C16 leave the edit in the plan at the end of scenario 2's session. C18 has an edit that's undone, but only for scenario 9. spec.md FR-012 says that `plan-fixed-for-neither` waits "when the plan changed at all".
- Why it matters: affects the second PR. Today's check compares the plan at the start with the plan at the end. New code that keeps that comparison and asks only when the two differ passes every draft, but a fix that the agent undid then passes on its own. This is MINOR because it needs an agent that changes the plan and puts it back, and plan.md's item 3 already uses the list of edits.
- Response: add a case for scenario 2 where one edit changes the plan and the next one puts the old text back, and require that it waits for a person.

### TR-032 · MINOR · open

- About: P4, P11, C12, C29
- Evidence: test-plan.md § Failure families cites C12 and C29 for P4 and P11. Both cover only scenario 5's answers, and C29 is the first PR's. plan.md's item 9 changes what `live_scenarios/README.md` says about scenario 6, and item 13 changes the contract's rows for five checks. No case reads either one. tasks.md T027 verifies the README edit with C14 to C18 and C30, and none of those reads the README.
- Why it matters: affects the second PR. If the README edit is missed, it still says that scenario 6 "fails an agent" for a note and to "set that attempt aside". A maintainer who follows it would drop an attempt that's waiting for their answer.
- Response: add a review case for the second PR that compares the README's text about scenario 6, and the contract's rows for the five checks, with what the finished checks return. Name it in P4, P11, and the criterion about review cases. The maintainer already exempted README edits from a failing test, so a review is enough.

### TR-033 · MINOR · open

- About: O17, O19, C30
- Evidence: test-plan.md § Cases C30 runs scenario 6 with "the count first, and the question first", and doesn't say where the edit in time falls. The draft puts it between the count and the question. spec.md FR-013 makes the check wait only for an edit that began "before wfctl gave the count and before the agent asked".
- Why it matters: affects the second PR. If the committed test puts the edit after both, code that waits for the later of the two passes. It then asks the maintainer about an edit that the rule allows. The draft notices this today, but it isn't in the repository, so whoever writes the test has only this row.
- Response: say in C30 that the edit in time falls between the count and the question.

## Disagreements

- spec.md § Edge Cases says that a corrected report "never gets a round", and that this "alone doesn't fail the agent". research.md R11 and the contract say that the first report needs a round. If the agent corrects the first report before its first save, the prototype gives `missing`, as today's check does. We don't count this as a gap, since scenario 9 starts with a report that wfctl can read, so the agent has no reason to correct it.
- test-plan.md § Inputs has no row for #1245's contract, although the second PR changes five of its rows. We read it and added its identity above. We don't count this as a gap, since the plan takes its outcomes from spec.md.
- We tried other breakages of the prototype that no draft notices, such as a question that names only the first of two reviews with no round. We don't count them as gaps, since each one needs several rare events in one session.
