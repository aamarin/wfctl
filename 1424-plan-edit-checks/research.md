# Research: plan edits in scenarios 2, 5, 6, and 9

No unknowns are left. Each decision below was checked against the code at 19abd98c, except R12 and the last part of R11, which we checked at 76d72445.

PR #1473 changed two of these after the first PR merged. `markdown-it-py` now finds the blocks of code (R3), and the note also covers a shell command that another agent's edit could have written over, or that ran in the background beside an edit (R6). `1424-one-list-of-plan-edits.md` has the current rules, and it wins where the two differ.

## R1. When the `Round` line was written

- **Decision**: for each `- Round:` line in the finished plan, find the last continuous run of edits that hold that exact line, and use the first one's time. An edit that emptied the plan first starts a new run, since the line was gone in between.
- **Rationale**: a placeholder, a guess, and a sentence are different lines, so none of them sets the time. A line that was removed and written again counts from the later time.
- **Alternatives considered**: using the last edit that touched the line, which gives the same answer but has to match added lines against removed ones.

## R2. What counts as printed by then

- **Decision**: the line must equal the last one wfctl had printed by the time it was written, with the printed lines in time order, whichever agent ran the count. A line counts as printed when the `wfctl corrections` call that printed it ended, which `calls.jsonl` gives. That call began and ended within the tool call. When one tool call has several, its printed lines match the calls that worked, in order. If the numbers differ, or the attempt has no `calls.jsonl`, each line counts from the start of its tool call, as it does today.
- **Rationale**: a subagent's calls come after the main agent's in `tool_calls`, so today its older line can count as the last one. One shell command can also print the line and write it, or write a guess and then run the count. The time of the `wfctl` call tells those two apart, and the time of the tool call doesn't. Scenario 5's saved examples have no `calls.jsonl`, so the check can't require it. The runner always writes one, and a file that's there but empty is still an error.

## R3. Headings in a block of code

- **Decision**: `_split` uses `_in_code`. In `_in_code`, a closing fence has nothing after it, an opening fence of backticks has no other backtick on its line, and a fence is indented by at most three spaces.
- **Rationale**: CommonMark defines both. Without them, ````python` inside a block closes it early, and a line such as ````a``` b` opens one that isn't there. A fence that's indented further is text, or belongs to a list. The lines in that list are indented too, so none of them starts with `#`.
- **Alternatives considered**: `markdown-it-py` in the check itself. The design record says why we didn't choose it. A test still compares the two on blocks that are closed.

## R4. Which calls could have made a saved change

- **Decision**: a call counts when it ran at some moment between `at - 2 * longest_gap` and `at`, where `at` is the saved change's time. With no `longest_gap` saved, the window starts at the last saved change. That covers a command that began earlier and was still running. The calls are:
  1. Each file edit on `plan.md` that no earlier change used.
  2. Each shell command that isn't known to leave files alone and wasn't refused. A refused one is in the outcome's `refused` list, or `never_ran` says so. `SavedAttempt.refused` doesn't fit here, since it also holds commands that were cut off while they ran.
- **Rationale**: the previous look can be up to one gap earlier, and `at` is taken after the look has read the files, so one gap alone could be too short. `writes(..., refused=True)` already answers "unclear" for a command it can't clear, whether or not the text names `plan.md`.
- **Consequence**: a second command in the look just before can add a note that isn't needed. The note says "may", so it misleads nobody.
- **#1396's probe**: its made-up shell command ends a full second before the change is saved, and no real run could give that, since an earlier look would have saved the command's change by itself. The probe builds its attempts with the `session` helper in `tests/test_live_scenarios_checks.py`. In that helper, a call given no saved text now ends just after the next step starts, so the next saved change holds both. We tried this on a prototype. Both orders in the probe got the note, and all 485 tests in that file passed.

## R5. When a command ends

- **Decision**: `ToolCall` gets `ended`, the time its result came back. A command counts as running until its session ends if it has no result, uses the tool's background option, or runs through a tool other than `Bash`, such as `Monitor`. A command's text isn't read for a lone `&`. The maintainer took that rule out on 2026-12-29, since recording which command started each program is planned as separate work and would replace it.
- **Rationale**: the stream and the transcripts already have a time for each result, and `_add_calls` already receives it.

## R6. When the list adds the note

- **Decision**: at least two calls could have made the saved change, counting the ones that were repeated to get its text, and one of these holds:
  1. Repeating the file edits doesn't give the saved text.
  2. One of the repeated edits is a `Write`, and a shell command was running too. A `Write` replaces the whole file, so it hides what the command did.
  3. Two or more file edits could have made the change, and a subagent made one of them. Their start times don't show which one was written first, and one can write over the other.
- **Rationale**: an `Edit` changes only its own text, so an exact match shows that nothing else changed the plan. One call alone gives the reader no order to doubt.
- **A call that was still waiting to run**: a file edit stays for the next saved change if nothing used it. The next change uses it only if it was still running in that change's own window (R4), so an edit that ended seconds earlier is never matched to a later change. Claude Code can send the start of two edits before the first one runs. Dropping them at another call's change would show them later as one edit with no note.

## R7. An emptied or deleted plan

- **Decision**: an empty or missing version is held until the next version with text. If text comes, both are one edit, with `began` and `at`. If none comes, the empty plan is an edit of its own.
- **Rationale**: a script can empty the file just before it writes, and the watcher can look in between.

## R8. An edit with no line to show

- **Decision**: the list says "changed no line with text" for an edit that changed only blank lines, or that emptied the plan and put the same text back.
- **Rationale**: today such an edit gets a number and no line, so the list skips from edit 1 to edit 3.

## R9. #1396's probe scripts

- **Decision**: `_after` keeps its parameters. `_steps` takes the calls made by then, the text before, and the text after, and gives the steps with the calls it used.
- **Rationale**: `probe-three-defects.py` calls both. It checks how many parameters `_steps` has, and skips its made-up version of the subagent case when the number isn't four. We run that case on a full saved attempt instead, as #1396's handoff asks.

## R10. Two commands in a real run

- **Decision**: the integration test holds the watcher's looks until the stand-in `claude` has sent the results of both commands, and then requires one edit with the note. The test's code sends each command's start before it runs, since the stand-in's `bash` helper sends the start and the result together, after the command.
- **Rationale**: a test that waited for both writes to fall in one 0.05-second look would fail at random on a busy machine. One that accepted either result could pass without ever showing the note.

## R11. The report that a save belongs to (second PR)

- **Decision**: a save is compared with the round of the report that was there when the save ended. If that version has no round, it's compared with the next version that has one. A version that shows up within `2 * longest_gap` after the save ended counts as already there. The saves for one round are read together, and the last decision each finding got is compared with the round. A refused save counts. The first report and the last one each still need a round with every finding.
- **Rationale**: each saved round names the report it's for, so the check can look the round up. A report can be corrected after wfctl refuses it, and that version never gets a round, so the save counts toward the corrected one. An agent can save `unverified` and later `applied` for the same report, and the round then holds only `applied`. A refused save counts because it's the only sign of a decision that was lost.
- **Alternatives considered**: comparing every later save with the last report's round. A session that reviews the plan twice records a fix in the second round, and the third round has no decision for it, since the finding is already fixed. That rule would fail an agent that recorded everything. `plan.md` §PR-017 has two more, and the sessions we tested them on.

## R12. A review that never got a round (second PR)

- **Decision**: the check groups the saved versions of the report by the `plan.md` identity each one names, which `files.jsonl` already has as `reviewed`. Each group is one review. If no version of a review between the first and the last has a round, the check waits for a person, who answers `pass` or `left-out`. If the check already fails or reads as missing for another reason, that result stands.
- **Rationale**: with no round, nothing shows whether the agent decided that review's findings. A report that's corrected after wfctl refuses it still names the same plan, so it isn't a review of its own. In 16 scripted sessions, this flagged the three with an unsaved review and no others.
- **A version that names no `plan.md`** isn't a review. The watcher can see the report half-written, and that version never gets a round.
- **Limit**: two reviews of the same `plan.md` count as one, such as when only the test plan changed between them.
- **Alternatives considered**: reading it as missing. The agent can have saved the same decisions in the next round, so an automatic failure could be wrong.
