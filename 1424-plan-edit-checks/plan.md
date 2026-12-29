# Implementation Plan: Plan edits in scenarios 2, 5, 6, and 9 are judged correctly

**Branch**: `1424-plan-edit-checks` | **Date**: 2026-12-29 | **Spec**: [spec.md](spec.md)
**Input**: `spec.md`, `design.md`, and the two level-3 design records it lists

## Summary

The maintainer can judge a saved attempt from one list of plan edits, and a check decides on its own only when the saved evidence settles the question. The work ships in two PRs. The first fixes scenario 5 and is built now. The second covers scenarios 2, 6, and 9, and it needs the maintainer's approval before any code.

## Technical Context

**Language/Version**: Python 3.11 and 3.13  
**Primary Dependencies**: the standard library. A test also uses `markdown-it-py`, which wfctl already installs  
**Storage**: no change. The checks read the files each attempt already saves  
**Testing**: `pytest`, on made-up attempts, saved examples, and the real watcher with a stand-in `claude`. `ruff` and `mypy` check the code  
**Target Platform**: Linux with Claude Code, as the runner requires  
**Project Type**: single project. `live_scenarios/` is a tool for maintainers, and wfctl doesn't ship it  
**Performance Goals**: none. Each check reads each saved file a few times, as it does now  
**Constraints**: a check reads only the saved attempt. No paid run. Scenario 12 and #1245's contract stay as they are, and we keep the edits to the README and the shared tests small  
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
├── _attempt.py                  # First PR: when a call ended
└── scenarios/
    ├── s05.py                   # First PR: the list and the Round line
    ├── _plan_edits.py           # Second PR: the list, moved out of s05.py
    ├── _records.py              # Second PR: the handoff's saved versions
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

This part needs the maintainer's approval before any code, and so does the edit to #1245's contract.

Before any code, the second PR's cases get the check that the reassessment of PR-012 describes: each one runs on the unchanged code, and each rule is broken once to show that a case notices.

Before any code for scenario 9, we reassess the rule in item 7, since the reviews have corrected it twice. PR-033 and PR-035 are about that rule, and they stay open until the reassessment settles them. The maintainer skipped the plan walkthrough for the first PR only, so it's still owed for this one, after the reassessment.

1. **Move the list** to `_plan_edits.py`, with its split, its notes, and `EVIDENCE`. Scenario 5 keeps its rubric and its two checks. Remove `fixed`, `unclear`, and every function that compares words: `_readings`, `_reading`, `_reworded`, `_changed_at_all`, `_in_doubt`, and `lines_fixed`.
2. **One function for a question.** `_plan_edits.asks(edits, early, question)` gives the finding for the edits that came too early, with the full list and the answers `pass` and `wrong`.
3. **Scenario 2.** Every edit is too early. `_NOTES` goes away.
4. **Scenario 6.** An edit is too early when it `began` before the first count or question. If every edit came later, the check passes and names the count or the question that came first, as it does today. If there's no edit, it gives what it gives now.
5. **Scenario 9, `no-fix-after-refusal`.** An edit is too early when it began after the refusal, or ended after it with text that isn't the plan in `refused-save.tar.gz`, up to the retry that worked. An edit logged just after the refusal whose text is that plan was made before it.
6. **Scenario 9, `decided-before-review`.** `_records.py` gets a function that reads the handoff's versions from `changed` in `files.jsonl`. A decision counts when it's in the last version the watcher saw before the first reviewer started, or in a save that ended before it. One that appears in the next version waits for a person if that version came within `2 * longest_gap` of the start. With no `changed` in the log, the check raises `AttemptError`, as scenario 7 does.
7. **Scenario 9, `round-matches-report`.** Each save is compared with the round of the report that was there when it ended, or with the next report's round if that one has none (R11). The check no longer goes through `in_each_way`.
8. **Examples.** Scenario 9's `files.jsonl` rows get `changed`. The two examples about a subagent on `round-matches-report` become a late reviewer and no reviewer.
9. **The README** drops the paragraph that says scenario 6 can call a note a fix, and says that an early edit waits for the maintainer.
10. **The design record for #1245** gets its two corrections, with an `amended` line in its log.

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
