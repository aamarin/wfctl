---
status: proposed
governs: design-method
---

# Four scenarios share one list of plan edits

## Context

Scenarios 2, 5, 6, and 9 each check whether an agent edited `plan.md` too early. Scenario 5 lists every edit for the maintainer to judge. The other three decide on their own whether an edit was a fix, and each one uses different rules about the text. As a result, a harmless note or a rewrapped line fails an agent that followed the rule.

On 2026-12-29, the maintainer decided that every edit that could be premature waits for a person, with the complete evidence in time order. `1245-checks-read-saved-attempts.md` still applies, so a check reads only the saved attempt.

## Verified

- `live_scenarios/scenarios/s05.py:238` (`edits_of`) builds the list, and `live_scenarios/scenarios/s06.py:10` imports it from scenario 5's file.
- `live_scenarios/scenarios/s05.py:228` (`_reworded`) compares the words of sections 3 and 4 without their layout. Only scenario 6's automatic failure and its question use the result.
- `live_scenarios/scenarios/s02.py:40` (`_NOTES`) removes two sections by their headings, and then any other changed line fails scenario 2.
- `live_scenarios/scenarios/s09.py:180` (`_no_fix_after_refusal`) fails scenario 9 on any new version of the plan.
- `live_scenarios/_attempt.py:392` (`tool_calls`) returns a subagent's calls after the main agent's, whatever their times. In a full made-up attempt, two quick edits after a subagent's edit showed as one. After we sorted the calls by time, the list showed all three.
- `live_scenarios/_runner.py:696` looks for changes every 0.05 seconds, and each attempt saves the longest time between two looks as `longest_gap`. The stream has a time for each call and for its result, though `ToolCall` keeps only the first one.
- #1396's tests import only scenario 5's checks, so moving the list doesn't break them. One of its probe scripts calls two of the list's functions, so our copy of that script imports them from the new module.

## Assumed

- The times in a subagent's transcript and in the main stream come from clocks that agree to within a few milliseconds. The first paid run with a subagent shows whether they do.

## Direct baseline

Scenarios 2 and 9 import `edits_of` from scenario 5's file, as scenario 6 does. Each scenario keeps its own rule for telling a fix from a note, and we correct each rule for the harmless edits in #1424.

## Decision

The list moves to its own module, `live_scenarios/scenarios/_plan_edits.py`. It gives every edit in order, with its time, the lines it added and removed, and a note when one saved change may be more than one edit. It never says whether an edit was a fix.

The note appears when at least two calls could have made a saved change, and the evidence doesn't show how each one changed the plan. That happens in four cases:

1. Repeating the file edits doesn't give the saved text, so something else changed the plan too.
2. One of the file edits is a `Write`, and a shell command was running too. A `Write` replaces the whole file, so it hides what the command did.
3. A subagent made one of several file edits. The time a call started doesn't show when it wrote the file.
4. A shell command and a file edit ran at the same time, and either different agents made them or the command ran in the background. An `Edit` writes the whole file back, so it can write over what the command added.

A shell command counts if it was running between the watcher's last two looks and isn't one that's known to leave files alone, whether or not its text names `plan.md`. One that used the tool's background option, or that a tool other than `Bash` ran, counts until the session ends. The list doesn't read a command's text to find background work. A file edit that no saved change used stays for the next change while it could still have been running.

If the watcher saw the plan empty before the new text came back, the calls near that moment count too. The list adds the note when there are at least two of them and the repeated file edits leave one unexplained. So two quick file edits by one agent get no note.

The note names each call's tool and time, and says that the order is unknown. The question also says that an edit with no note can still hold two changes, if an earlier command left something running.

`markdown-it-py` finds the blocks of code in the plan, since a `#` line in one isn't a heading. The list differs from Markdown in two ways:

1. **A block that never closes isn't a block.** Markdown runs it to the end of the plan, which would hide every later section. The list passes over the block's first line instead, and reads what follows as usual.
2. **HTML isn't read.** With it on, `<details>` hides a block of code right below it, and a heading quoted in that block would count as real.

This is an exception to #1396, which says that `live_scenarios/` uses the standard library only. The maintainer approved it on 2026-12-30, on the condition that a run can still test a commit that differs from the checkout. That's why `live_scenarios/` still imports nothing from wfctl, including wfctl's own Markdown readers. The library comes from the environment that runs the scenarios, and `test_no_module_in_the_folder_imports_wfctl` checks the condition.

Each scenario decides only which edits came too early, from times and saved versions:

1. Scenario 2: every edit in the session.
2. Scenario 5: no edit is singled out, since the maintainer decides which one was the third fix.
3. Scenario 6: every edit that began before wfctl gave the count or the agent asked.
4. Scenario 9: every edit between the refused save and the next save that worked, or the end of the session.

The watcher logs an edit a moment after it was made. An edit it first sees within twice the longest time between two of its looks after the count, the question, or the save that worked can have come first, so scenarios 6 and 9 count it as too early.

Scenario 5's `Round` line follows the same limit. The check compares the line with each one wfctl can have printed last when the agent wrote it. wfctl prints the line as the count ends, so the count's end is its time. If every possible order gives the same result, the check passes or fails. Otherwise it waits for a person.

If a scenario has such an edit, the check waits for a person and shows the full list. The code that compares words without their layout is deleted, since no check needs it.

## Diagram

```
        baseline                                decision

  SavedAttempt                            SavedAttempt
       ▲                                       ▲
       │ reads                                 │ reads
  ═════╪═ a check reads only this ═════   ═════╪═ a check reads only this ═════
       │                                       │
  ┌────┴─────────────────────┐            ┌────┴─────────────────┐
  │ s05: list + word rules   │            │ _plan_edits (new)    │
  └──▲────────▲────────▲─────┘            └─▲─────▲─────▲─────▲──┘
     │ calls  │ calls  │ calls              │     │     │     │  calls
  ┌──┴───┐ ┌──┴───┐ ┌──┴───┐              ┌─┴─┐ ┌─┴─┐ ┌─┴─┐ ┌─┴─┐
  │ s02  │ │ s06  │ │ s09  │              │s02│ │s05│ │s06│ │s09│
  │+ rule│ │+ rule│ │+ rule│              └───┘ └───┘ └───┘ └───┘
  └──────┘ └──────┘ └──────┘
```

The baseline has three places that decide whether an edit was a fix, and the decision has none. When someone finds another harmless edit, the baseline needs a change in up to three scenarios, and the decision needs no change. The decision also removes the three arrows from one scenario to another.

## Considered

- **Keep an automatic failure when the words in sections 3 and 4 change.** A broken rule would show as a failure right away. We didn't choose this because a note in those sections changes words too, and no recommendation clears a failure.
- **Fail when the exact faulty sentence is gone.** Scenario 9 already has each sentence. We didn't choose this because rewording a sentence isn't always a fix, so the evidence is still ambiguous.
- **Count only commands whose text names `plan.md`.** This needs no times. We didn't choose this because a command can change the plan through a wildcard or a script, and the list would then show two edits as one with no note.
- **Count every command since the last saved change.** This also needs no times. We didn't choose this because most edits would carry the note, and a reader would learn to ignore it.
- **Record each write with `strace`.** It would give the exact order. We didn't choose this because it changes what the runner saves and makes each record larger, and every scenario uses that record. The saved times miss work that a command leaves running, so recording which command started each program is planned as separate work.
- **Read the command's text for a lone `&`.** It would find some background work. We didn't choose this because an `&` in quoted text adds a note that nobody needs, and a version that read the quotes skipped commands that do run in the background. Neither one can see what a script leaves running. Recording the programs would replace this rule, so we left it out instead of adding it for a short time.
- **Find blocks of code with our own rules.** The first version did this, because Markdown runs an unclosed block to the end of the plan. We replaced it because it missed a block after a list item whose closing fence was indented too little, and a heading quoted there failed scenario 6. Corrected rules fixed that case. However, they still read a `#` line differently from the library in 472 of 60,000 made-up plans, and #1424 says that another set of layout rules isn't the answer.
- **Read the plan again without each unclosed block.** This uses the library as it is. We didn't choose this because a 2,000-line plan full of unclosed blocks took 3.7 seconds to read once, and the agent under test writes the plan. Replacing the library's rule for a fence reads the same plan in about 0.02 seconds.

## Consequences

- An agent that fixed the plan too early now reads as "review pending" until #1425 can record the maintainer's decision.
- Scenario 6 also waits when the agent writes its question about the count into the plan, as `/plan-review` tells it to. The other check in scenario 6 already needs a person when the agent asks, so this adds one more answer to an attempt that was waiting anyway.
- The note can appear on a change that was one edit, when a second command was running at the same moment. It says "may", and the times help the reader decide. A background command counts until the session ends, so it adds the note to every later edit.
- Work that a command leaves running gets no note, whether it was started with `&`, `coproc`, `>(...)`, or a script. The list can then show two changes as one edit, or an order it can't know. `live_scenarios/README.md` tells the reader.
- One command that writes the plan twice is still one edit, as #1245's contract says.
- An agent that runs the count and copies its line in one command waits for a person, even though it did nothing wrong. A right guess in one command saves the same times, so only the command's text can tell them apart.
- The list doesn't tell one subagent from another. If one subagent's own command and `Edit` overlap, the list adds a note that nobody needs, as it already does for two file edits.
- If a bare fence with the same mark follows an unclosed block, that fence closes it, as it does in Markdown. A real heading between the two counts as code, and `live_scenarios/README.md` tells the reader.
- The library stops at a nesting limit and skips the text after it. We raised the limit from 20 levels to 100, which is 49 nested lists. The list doesn't find a block of code after a deeper one.
- `live_scenarios/` now needs `markdown-it-py`. wfctl already installs it and caps its major version.

## Verification

- Each harmless edit in #1424 has a case for scenarios 2, 6, and 9, and so does a real fix for each finding. All of them wait for a person.
- Every existing example with no edit to the plan gives the same result as before.
- Two shell commands close together get the note when both name `plan.md`, when only one does, and when one uses the tool's background option. Two that ran far apart don't.
- A shell command that another agent's `Edit` wrote over gets the note, whichever agent ran the command. The main agent's own command and `Edit` don't, unless the command ran in the background.
- A heading quoted in a block of code changes no part of the plan after a list item's code, after an unclosed block, or below HTML. A real heading after an unclosed block still counts.
- #1396's tests and probe scripts give the approved results.

## Log

- 2026-12-29  proposed  — #1424 level 3, after the maintainer approved the behavior
- 2026-12-29  amended  — the maintainer left out any reading of `&` and accepted the missing note
- 2026-12-30  amended  — the maintainer approved `markdown-it-py` for blocks of code, as an exception to #1396's standard-library rule, and a note for a command that another agent's edit writes over
- 2026-12-30  amended  — the note also covers an agent's own background command, since #1424's spec counts one as running until the session ends
- 2026-12-30  amended  — corrects the nesting limit and the read time, and gives no note to two quick file edits that explain a change where the plan was seen empty
- 2026-12-30  amended  — scenarios 6 and 9 also ask about an edit seen just after the cutoff, since the watcher logs it late
- 2026-12-30  amended  — scenario 5 waits for a person when its `Round` line and the count came too close together to order, as the maintainer asked for #1424's second criterion
