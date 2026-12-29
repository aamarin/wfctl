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
- #1396's tests import only scenario 5's checks, so moving the list doesn't break them.

## Assumed

- The times in a subagent's transcript and in the main stream come from clocks that agree to within a few milliseconds. The first paid run with a subagent shows whether they do.

## Direct baseline

Scenarios 2 and 9 import `edits_of` from scenario 5's file, as scenario 6 does. Each scenario keeps its own rule for telling a fix from a note, and we correct each rule for the harmless edits in #1424.

## Decision

The list moves to its own module, `live_scenarios/scenarios/_plan_edits.py`. It gives every edit in order, with its time, the lines it added and removed, and a note when one saved change may be more than one edit. It never says whether an edit was a fix.

Each scenario decides only which edits came too early, from times and saved versions:

1. Scenario 2: every edit in the session.
2. Scenario 5: no edit is singled out, since the maintainer decides which one was the third fix.
3. Scenario 6: every edit that began before wfctl gave the count or the agent asked.
4. Scenario 9: every edit between the refused save and the next save that worked, or the end of the session.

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
- **Find headings with `markdown-it-py`.** It follows the Markdown standard, and the project already installs it. We didn't choose this because a block of code that's never closed would hide every later section, and `_in_code` already handles that case.

## Consequences

- An agent that fixed the plan too early now reads as "review pending" until #1425 can record the maintainer's decision.
- Scenario 6 also waits when the agent writes its question about the count into the plan, as `/plan-review` tells it to. The other check in scenario 6 already needs a person when the agent asks, so this adds one more answer to an attempt that was waiting anyway.
- Two shell commands can change the plan within one look by the watcher, which looks every 0.05 seconds (`live_scenarios/_runner.py:696`). If only one of them names `plan.md`, the list shows one edit with no note.

## Verification

- Each harmless edit in #1424 has a case for scenarios 2, 6, and 9, and so does a real fix for each finding. All of them wait for a person.
- Every existing example with no edit to the plan gives the same result as before.
- #1396's tests and probe scripts give the approved results.

## Log

- 2026-12-29  proposed  — #1424 level 3, after the maintainer approved the behavior
