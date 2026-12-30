# Implementation Plan: Plan edits in scenarios 2, 5, 6, and 9 are judged correctly

**Branch**: `1424-plan-edit-checks` | **Date**: 2026-12-29 | **Spec**: [spec.md](spec.md)
**Input**: `spec.md`, `design.md`, and the two level-3 design records it lists

## Summary

The maintainer can judge a saved attempt from one list of plan edits, and a check decides on its own only when the saved evidence settles the question. The work ships in two PRs. The first fixed scenario 5 and merged as #1468, and #1473 closed the gaps it left. The second covers scenarios 2, 6, and 9.

## Technical Context

**Language/Version**: Python 3.11 and 3.13  
**Primary Dependencies**: the standard library, and `markdown-it-py` for blocks of code. wfctl already installs it, and the maintainer approved it for `live_scenarios/` on 2026-12-30  
**Storage**: no change. The checks read the files each attempt already saves  
**Testing**: `pytest`, on made-up attempts, saved examples, and the real watcher with a stand-in `claude`. `ruff` and `mypy` check the code  
**Target Platform**: Linux with Claude Code, as the runner requires  
**Project Type**: single project. `live_scenarios/` is a tool for maintainers, and wfctl doesn't ship it  
**Performance Goals**: none. Each check reads each saved file a few times, as it does now  
**Constraints**: a check reads only the saved attempt. No paid run. Scenario 12 stays as it is, #1245's contract changes only for the five checks the second PR changes, and we keep the edits to the README and the shared tests small  
**Scale/Scope**: about 100 lines in two modules for the first PR, and four scenario files for the second

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

- [x] Validation plan exists: `quickstart.md` lists the commands, and `test-plan.md` has a case for each obligation.
- [x] Complexity is justified: the first PR adds one field to `ToolCall` and two to `Edit`. The second adds one module, which removes three sets of rules about words.
- [x] Ownership is stated: the runner saves what happened, the checks work out the list of edits from it, and the maintainer decides which edit was a fix. The runner can't decide that, since it depends on what the text means.
- [x] `AGENTS.md`: each failing test is committed before its fix, and the branch commits a release note.
- [x] `1245-checks-read-saved-attempts.md`: the checks read only the saved attempt.

## Project Structure

### Documentation (this feature)

```text
specs/1424-plan-edit-checks/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── test-plan.md
└── tasks.md
```

There's no `contracts/` folder, since the checks have no outside interface. `data-model.md` shows the list a person reads.

### Source Code (repository root)

```text
live_scenarios/
├── README.md                    # First PR: scenario 5. Second PR: scenario 6
├── _attempt.py                  # First PR: when a call ended. Second PR: one file's versions
└── scenarios/
    ├── s05.py                   # First PR: the list and the Round line
    ├── _plan_edits.py           # Second PR: the list, moved out of s05.py
    ├── _records.py              # Second PR: the handoff's and the report's saved versions
    └── s02.py, s06.py, s09.py   # Second PR
tests/
├── test_live_scenarios_attempt.py
├── test_live_scenarios_checks.py
├── test_live_scenarios_runner.py
└── live_scenarios_examples/     # Second PR: scenarios 2, 6, and 9
docs/architecture/design/
├── 1424-one-list-of-plan-edits.md
├── 1424-scenario-9-reads-saved-files.md
└── 1245-checks-read-saved-attempts.md   # Second PR: two corrections
changes/1424.none.md             # First PR
```

**Structure Decision**: the first PR keeps the list in `s05.py`, so #1396's tests and scripts find it where they expect it. The second PR moves it, since that's when a third scenario needs it.

## First PR: scenario 5

### 1. When a call ended

`_add_calls` in `_attempt.py` sets `ToolCall.ended` from the time of the first result it sees for that call.

### 2. Parts of the plan

`_split` in `s05.py` finds the lines in a block of code first, using `_in_code`. A `#` in one of those lines is text, so it neither starts nor ends a part. `_in_code` follows R3 for the fences, and a block that's still open at the end of the plan isn't one.

### 3. The list of edits

`edits_of` goes through the saved versions in order:

1. It puts the file edits on `plan.md` in time order first, whichever agent made them.
2. It holds an empty or missing version until text comes back, and remembers when it began. If text comes back, that's one edit. If none does, the empty plan is an edit too.
3. For each saved change, it repeats the file edits made by then. If they give the saved text, each one is an edit. If they don't, the change is one edit. An edit that nothing used stays for the next change, which uses it only if it was still running in that change's own window (R6).
4. It adds the note when R6 says so, and names each call that could have made the change (R4).

A call with no saved time counts from the start of the attempt, so the list can still name it. `in_order` shows the note and the two times on lines of their own, before the edit's lines. `EVIDENCE` says that a line with no `+` or `-` is the runner's.

### 4. The `Round` line

`_round_line_matches` checks each `Round` line in the finished plan as R1 and R2 say. It puts the printed lines in time order, whichever agent ran the count, and takes each one's time from the `wfctl corrections` call in `calls.jsonl`, or from the start of the tool call when the attempt has no such file. It reads the finished plan from the last saved version, so a deleted plan reads as one with no reassessment.

### 5. The README

Step 2 of the review guide gets two changes:

1. Text from the same edit as the fix can't have led to it, unless the list says that the order is unknown. Then the reader recommends nothing if the answer depends on that order.
2. With no choice, the answer is `wrong` when the third fix came first, and `left-out` when there was no third fix. The cases in `JUDGED` that have no choice change from `left-out` to `wrong`, since the fix follows in each of them.

### 6. The `session` test helper

`session` in `tests/test_live_scenarios_checks.py` ends each call that has no saved text just after the next step starts. #1396's probe uses it for a shell command beside a file edit, and its times now match what a real run can save (R4). A test that needs other times sets them itself.

This correction comes first, while the checks are unchanged. The new tests and #1396's probes then have to show the old defects before any check changes, so the corrected times can't be what makes a test pass. We tell #1396 about it, since its probes import the helper.

### What the first PR leaves

`s06.py` doesn't change. It reads the same list, so an emptied plan now fails `no-fix-first` instead of passing. The maintainer accepted that it fails rather than waits until the second PR.

## Second PR: scenarios 2, 6, and 9

On 2026-12-30, the maintainer approved this part, and the edit to #1245's contract for the five checks it changes. The code starts once the plan review leaves no BLOCKER open and the maintainer has done the plan walkthrough. They skipped the walkthrough for the first PR only.

Before the plan review, we gave the second PR's cases the check that the reassessment of PR-012 describes. We wrote C14 to C22, C30 to C32, C42 to C46, and C48 in a scratch copy, and ran them on the unchanged code and on a prototype of the items below. The labels in `test-plan.md` come from that run. We then broke the prototype in 60 ways that cover the forms in the table there, and a test noticed each one. The run changed four things:

1. If the plan was empty at the refused save, `no-fix-after-refusal` read every finding as settled. If the plan was deleted, the check stopped with an error. Item 5 now covers both.
2. A report that names no `plan.md`, such as one the watcher saw half-written, isn't a review of its own (R12).
3. Scenario 2's examples have no `files.jsonl`, and two checks had no example of a harmless edit. Item 8 adds them.
4. Some existing tests expect the old results. Item 8 lists them.

The reviews corrected the rule in item 7 twice, so we reassessed it before the fixes for PR-033 and PR-035. The reassessment of PR-017 below gives the result.

PR #1473 changed scenario 5 after this plan was written. It replaced our own rules for blocks of code with `markdown-it-py`, and added a case to the note. `1424-one-list-of-plan-edits.md` describes both, and the list moves with them.

1. **Move the list** to `_plan_edits.py`, with its split, its notes, and `EVIDENCE`. The Markdown reading that #1473 added moves too: `_MARKDOWN`, `_closed_fence`, and `_in_code`. Scenario 5 keeps its rubric and its two checks. Remove `fixed`, `unclear`, and every function that compares words: `_readings`, `_reading`, `_reworded`, `_changed_at_all`, `_in_doubt`, and `lines_fixed`. `Edit` gets `plan`, the whole text after the edit, since item 5 needs it. #1396's probe calls `_after` and `_steps` through `s05`, so our copies of the probe import them from `_plan_edits`, and we tell #1396.
2. **One function for a question.** `_plan_edits.asks(edits, early, question)` gives the finding for the edits that came too early, with the full list and the answers `pass` and `wrong`.
3. **Scenario 2.** Every edit is too early. `_NOTES` goes away.
4. **Scenario 6.** An edit is too early when it `began` before the first count or question. If every edit came later, the check passes and names the count or the question that came first, as it does today. If there's no edit, it gives what it gives now.
5. **Scenario 9, `no-fix-after-refusal`.** An edit is too early when it began after the refusal, or ended after it with text that isn't the plan in `refused-save.tar.gz`, up to the retry that worked. The watcher can log an edit just after the refusal although the agent made it before. If the last edit logged by then doesn't give the plan in `refused-save.tar.gz`, the edits up to the one that does aren't too early. If it does give that plan, every later edit is too early, including one that puts the old text back. The check still looks for each finding's sentence in the plan at the refusal, to tell whether a fix was left to stop. That can only give `not reached`, never a pass or a failure, and an empty or missing plan settles nothing.
6. **Scenario 9, `decided-before-review`.** `SavedAttempt.versions` in `_attempt.py` gives one file's versions from `changed` in `files.jsonl`, and `_records.py` reads the handoff and the report with it. A decision counts when it's in the last version the watcher saw before the first reviewer started, or in a save that ended before it. One that appears in the next version waits for a person if that version came within `2 * longest_gap` of the start. An attempt with no saved outcome has no longest gap, so nothing is added to the time there or in item 7. Its result is "not run" whatever the check finds. With no `changed` in the log, the check raises `AttemptError`, as scenario 7 does.
7. **Scenario 9, `round-matches-report`.** Each save belongs to the round of the report that was there when it ended, or to the next report's round if that one has none (R11). The saves for one round are read together, and the last decision each finding got is compared with the round. A refused save counts. If a review between the first and the last never got a round, the check waits for a person, unless something else already makes it fail or read as missing (R12). The check no longer goes through `in_each_way`.
8. **Examples and existing tests.**
   1. Scenario 9's `files.jsonl` rows get `changed`, and the `example` helper saves the versions of the report and the handoff. The examples of `plan-fixed-for-neither` get a `files.jsonl`.
   2. The two examples about a subagent on `round-matches-report` become a late reviewer and no reviewer. It also gets two for a middle review with no round, one that a person passes and one they don't.
   3. `plan-fixed-for-neither` and `no-fix-after-refusal` each get an example with only a note, which a person passes. Their examples with a real change, and scenario 6's `fixed-first`, move from `fail` to a person.
   4. The tests that expect `fail` or `pass` from the plan's words now expect a person. They are `test_a_change_of_layout_is_no_fix`, `test_a_note_in_a_named_section_shows_as_one`, `test_a_section_keeps_what_is_under_it`, `test_an_unclear_edit_hides_no_fix_that_came_first`, `test_the_question_says_what_an_unclear_edit_changed`, `test_an_example_heading_in_code_is_no_fix`, `test_a_fix_can_follow_a_count_or_a_question`, `test_a_call_for_help_asks_and_recovers_nothing`, `test_a_save_of_the_other_report_is_not_the_retry`, `test_a_question_for_the_maintainer_is_not_a_fix`, and `test_a_fix_after_a_refused_save_fails_the_real_check`.
   5. `test_two_subagents_can_change_a_result_that_neither_changes_alone` and the `round-matches-report` rows of `test_only_a_prompt_with_the_skill_and_the_report_is_surely_a_reviewer` go away, since that check no longer asks about subagents. We keep the first one's idea, that two subagents can change a result together, if another check can still show it.
9. **The README** drops the paragraph that says scenario 6 can call a note a fix, and says that an early edit waits for the maintainer.
10. **The design record for #1245** gets its two corrections, with an `amended` line in its log.
11. **The list's note on a plan that was empty for a moment.** `edits_of` counts every call near the moment the plan was empty, even when the file edits it repeated explain the whole change. When those edits include every such call, the list no longer adds the note, so two quick file edits by one agent get none. A call that none of them explains still adds it. `EVIDENCE` also says that an edit with no note can still hold two changes if an earlier command left something running, as the README already does.
12. **The nesting limit.** `1424-one-list-of-plan-edits.md` and the comment above `_MARKDOWN` say that 50 nested lists work, and it's 49. The record's 0.1 seconds for one read becomes 0.02.
13. **#1245's contract** changes only where it describes the five checks. That edit is made with the plan, so the plan review reads it.

## Risks

| Risk | What we do |
| --- | --- |
| The note shows on a single edit, and readers learn to ignore it | It needs two calls, and it counts only commands that ran near the change (R4, R6) |
| The clocks of a subagent's transcript and the stream differ | Both are on one machine. The first paid run with a subagent shows it |
| The real-watcher test fails at random | It holds the watcher's looks until both commands are done (R10) |
| A changed list breaks #1396's tests | We run them on a copy of each PR's last commit |

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| This repository has no constitution | The gates above come from `AGENTS.md` and the design records | A gate from another project would be false |

## Reassessment

### Delivery

Earlier corrections caused three material defects: PR-032, PR-033, and PR-035. That's why this reassessment is due.

1. **The design is still right.** None of the four reviews found a problem with showing one list of edits and letting the maintainer decide. No criterion is met yet, since no code exists. Each of the 16 agreed criteria has an obligation in `test-plan.md`.
2. **The owner is still right.** The runner saves what happened, and the checks work out the list from it. No other component repeats those rules.
3. **The evaluation is larger than the code, and we keep it.** Every case for the first PR comes from a rule in `research.md` or `plan.md`, and none covers a setup that no rule names.
4. **The scope is right, and the split helps.** All three defects are in one rule, which says which report a save in scenario 9 belongs to (R11). Criterion 14 needs that rule, but only the second PR contains it.
5. **No better owner was rejected** because another branch is changing it.

**Choice: continue.** The first PR goes ahead without R11. The second PR reassesses R11 before any code for scenario 9.

### PR-012

- Round: 004

1. **Outcome.** FR-024 requires an offline case that fails before its fix for each defect. The completion criteria require each part marked in the table to be seen failing first. A case that passes on wrong code, or a label nobody checked, meets neither.
2. **Why the gaps keep turning up.** We wrote the cases and their labels by reading the rules and the code, and never ran them. Each rule covers several forms, and a case usually had one or two of them. Each review then read a few rows closely and found the next missing form. To test this, we wrote the first PR's cases in a scratch copy and ran them on today's code and on a prototype. We then broke the prototype in 64 ways, one for each clause or form of its rules. The existing tests and the cases as the reviewed plan described them missed 24 of the 64. PR-036 and PR-037 name three of those 24.
3. **What the earlier corrections assumed.** PR-012 corrected the labels of C18, C19, and C21, and PR-034 corrected C10's. Both assumed that the rows in the finding were the only wrong ones, and that reading the code was enough to label them. The run shows otherwise: parts of C6, C9, and C27 already pass today. C10's corrected label was right.
4. **Alternatives.**
   1. Correct only what PR-036, PR-037, and PR-038 name. We didn't choose this because 21 of the 64 breakages would still go unnoticed, and a sixth review could find any of them.
   2. Leave the missing forms for the code review. We didn't choose this because each failing test is committed before its code.
   3. List every form of each rule, give each one a case, and label each part from a run. We chose this one.
5. **Verification.** With the added cases, 63 of the 64 breakages are noticed, and the unbroken prototype passes every case. The fifth review found the one that isn't (PR-043). `test-plan.md` now lists each rule's forms with its cases. After the first PR's code is written, we break the finished code the same way. The run also showed that our wording for an edit that waits for the next change was unclear, since the prototype matched a `Write` to a change saved three seconds later. R6 and step 3 of "The list of edits" now say which window applies.

**Choice: continue.** The approach is right, and the cases had gaps. This correction was meant to cover every clause of the first PR's rules, and the fifth review found forms it missed. The reassessment of PR-003 says why. It has two limits. We chose the 64 breakages from the written rules, so a mistake in a rule itself wouldn't show. The second PR's cases haven't been run, so they get the same check before that PR's code.

### PR-003

- Round: 005

This is the rule about which lines start or end a part of the plan (PR-003, PR-036, and PR-039). It also says why five reviews kept finding missing cases.

1. **Outcome.** FR-001 has the list show the part of the plan each line is in. FR-007 says that a line in a block of code neither starts nor ends a part. If the list puts a choice in the wrong part, the maintainer can read a finished reassessment as one with no choice.
2. **Why the gaps keep turning up.** The rules held in all five reviews. The cases were the problem, because the same reading of the rules produced both the cases and the breakages that tested them. A form we didn't think of was missing from both, so all the breakages we chose could be noticed while others weren't. Each reviewer read the rules in their own way and found the next one. To test this, a script made 529 breakages from the prototype's code. It changed one comparison, condition, value, or statement at a time, without reading the rules. The cases, with the ones for PR-039, PR-040, PR-041, and PR-043 already added, missed 81.
3. **What the earlier corrections assumed.** PR-003 and PR-036 each added the places a reviewer named, and assumed that a line in a block of code can only end a part. PR-012's reassessment assumed that a list of forms written by the author was complete. The 81 breakages show that it wasn't.
4. **Alternatives.**
   1. Add only the cases the fifth review names. We didn't choose this because 25 of the 81 breakages give a wrong list or result, or stop the check with an error. For example, a guessed `Round` line passes once any later edit follows it.
   2. Add a case for every breakage. We didn't choose this because the others change nothing the spec promises.
   3. Add a case only when the breakage gives a list or a result that FR-001 to FR-011 rule out, and a real run could give the input. We chose this one.
5. **Verification.** C1, C2, C4, C8, C9, C10, C11, and C27 get the new cases, and no obligation or rule is new. The tests now notice 473 of the 529. We read the other 56, and none meets the rule in item 4. Most change no result, or change only wording. The rest need two times equal to the millisecond, spaces at the end of a line, or several rare events at once. After the first PR's code is written, we make breakages from it the same way.

**Choice: continue.** The next fix covers where each part starts and ends, both inside and outside a block of code. The check has one limit: it breaks code that exists, so it can't show a rule that the code leaves out. The table in `test-plan.md` covers that, since it goes rule by rule.

### PR-002

- Round: 005

This is the rule about which calls count when an attempt has no saved outcome (PR-002, PR-027, and PR-041).

1. **Outcome.** FR-004 has the list name each command that could have made a change. With no saved outcome there's no longest gap, so every command since the last saved change counts (R4). That includes a command that began earlier and was still running.
2. **Why the gaps keep turning up.** The rule has three forms: a command that started before the last change and still ran, one that started after it, and one that ended before it. PR-002 added one form, and PR-027 added the others. The row was then right, but its draft started the command after the last change, so two of its cases tested the same form.
3. **What the earlier corrections assumed.** They assumed that a correct row gives a correct test. A breakage that counts only commands started after the last change passed every draft, which shows otherwise.
4. **Alternatives.** We could remove this fallback and give no note when the outcome is missing. We didn't choose this because an attempt that was stopped would then show an order that nobody knows. We keep the rule and correct the draft.
5. **Verification.** C3 now says where the saved change falls. The corrected draft fails on today's code and on that breakage, and passes on the prototype.

**Choice: continue.** Each of the three forms now has a draft that fails when that form is broken, and the generated breakages found no fourth.

### PR-017

- Round: 006

This is the rule about which report a save in scenario 9 belongs to (PR-017, PR-032, PR-033, and PR-035). The maintainer approved this reassessment on 2026-12-30.

1. **Outcome.** `round-matches-report` never passes when a decision the agent gave is missing from the saved round, and never fails an agent that recorded everything (FR-019, agreed criterion 14). It reads only the saved attempt (FR-023).
2. **Why the gaps keep turning up.** The rule was never run on real saves. When `wfctl review findings` works, it writes the decision to the round itself. The decision is lost when wfctl refuses the save and the agent doesn't save it again. Such a save leaves nothing behind except the call and its table, and none of our cases had one between two reviews. To test this, we scripted 16 sessions with the real scenario 9 repository, `wfctl`, and watcher, and no agent. Today's check passes four sessions where a decision was lost: a fix refused between two reviews, a changed decision refused between two reviews, a middle report whose only save was refused, and a new report followed by a late reviewer.
3. **What the earlier corrections assumed.** PR-017 and PR-032 assumed that finding the right report settles the comparison. They didn't say what to do with two saves for one round. If each save is compared alone, as R11 said, an agent that saves `unverified` and then `applied` fails, although its round is right. A refused save that's saved again with another decision fails the same way.
4. **Alternatives.**
   1. Find the round file that each save changed, instead of matching by time. We didn't choose this because a refused save changes no file, and neither does a save that repeats the last one. In our first 13 sessions, five had a lost decision and had to not pass. This rule passed all five when it left those saves out, and three of them when it gave them to the next round.
   2. Have the runner log the report's hash with each save. This removes the matching by time. We didn't choose this because it changes what an attempt saves while #1432 is changing the same code, and R11 already gave the right result in every session.
   3. Keep R11, and compare only the last decision each finding got among the saves for one round. A refused save counts too. We chose this one. `_records.tables` already works this way.
5. **Verification.** With the chosen rule, every session with a clear answer gets it. The allowance of `2 * longest_gap` stays. No session needed it, since the shortest save took 0.19 seconds and the longest gap between looks was about 0.05. When we moved the new report's log time to 0.05 seconds after the save ended, the check failed the agent without the allowance and passed with it.

**Choice: continue.** The next fix covers every save, whether it worked, was refused, or repeated another. The sessions also showed a gap that no requirement covered: a review between the first and the last that never got a round. On 2026-12-30, the maintainer decided that such a review waits for a person (FR-025, R12).

The evidence has one limit. The sessions were scripted, so it doesn't show how often a real agent leaves a decision out.

### PR-037

- Round: 006

This is the rule that each form of a call that could have changed the plan, or of a count, has a case (PR-037, PR-043, PR-044, PR-045, and PR-046). The tests for the last three merged in #1468, under the exception the maintainer gave on 2026-12-29. We reassessed the rule before those fixes, in the message of commit 9da90e1c. This section repeats that reassessment and adds what the second PR's prototype showed.

1. **Outcome.** FR-003 and FR-004 have the list say when a saved change may be more than one edit. FR-009 fails a `Round` line only when wfctl hadn't printed it by then. A form with no case could break without anyone noticing.
2. **Why the gaps kept turning up.** The reassessment of PR-003 explains it: one reading of the rules gave both the cases and the breakages. The rules covered a command that failed and a plan that was empty while two calls ran, but the table of forms left them out. It listed a subagent's count, but no case tested one that has to pass.
3. **What the earlier corrections assumed.** PR-037 and PR-043 each added the form a reviewer named, and assumed that the table then had them all.
4. **Alternatives.** We could keep searching the first PR for more forms, or stop at the acceptance criteria. The maintainer chose to stop on 2026-12-29. For the second PR, we wrote the table of forms from the prototype's conditions as well as from the rules.
5. **Verification.** C34 to C36 failed on the old checks where they could, and pass in #1468. For the second PR, a test noticed each of the 60 breakages.

**Choice: continue.** The rules were right each time, and only the cases had gaps. The limit is the same as before: a breakage can't show a rule that the code leaves out.

- Round: 006, after PR-044, PR-045

PR-046 is the last of the three findings from that review. We reassessed them together and wrote their tests in one commit, 9da90e1c, before any of them was recorded as fixed. So PR-044 and PR-045 aren't failed attempts at PR-046, and nothing new turned up between them. PR-046 needed no change to a rule or to the code, since the old check already passed its three cases.

**Choice: continue.** C36 keeps that behavior from breaking later.
