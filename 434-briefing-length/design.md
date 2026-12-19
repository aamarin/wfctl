# Session briefing says what matters

Contexts: session-continuity, agent-host

## Problem Statement

When a session starts, the agent briefs the user on what matters: the progress
made, the obligations that remain, the material risks or blockers, the next
action, and the decisions that need the user. The agent reads the whole
handoff and gives its detail when the user asks for it, but it doesn't copy the
handoff into the briefing. An outstanding question appears once, and a handoff
grants no approval.

## Background

Previously, PR #1216 replaced the fixed status table with a few plain
sentences, and wfctl started listing the facts the briefing must include as
`Notices` (`session-briefing-covers-notices.md`). One of those notices says the
handoff's In Flight section has entries, and step 7 of `/start-session` tells
the agent to quote those entries word for word.

Currently, that rule makes the briefing long whenever a handoff has open work.
On 2026-12-16, `/start-session` ran on `1207-review-rounds-per-delivery` after
its PR merged. The agent copied all eight In Flight entries, 447 words, into
the briefing. It also asked the same question three times:

1. As the handoff's first action, which step 8 tells it to quote.
2. Inside the copied In Flight entries.
3. As the closing question.

The agent followed the skill, so the skill is what changes. The same run got
two things right, and this change keeps both: the agent started no paid run,
push, or review, and it treated the handoff as granting no approval.

## Recommended Direction

The In Flight notice stays, and the agent still has to act on it. What changes
is how the briefing reports it. The agent summarizes the entries in its own
words, as part of the five things the briefing covers, and keeps every
decision, limit, and authorization boundary they record. When an entry is a
question still waiting on the user, the briefing ends on that question and
doesn't repeat it anywhere else.

The maintainer confirmed the five things on 2026-12-16. For example, the
briefing the #1207 session should have given reads:

> #1207's PR is merged. The issue stays open for four live agent runs, and for
> one check that waits on #1212. #1181's branch has changed the message those
> runs test, so I'd use its newest commit. Three measurement files still need
> saving to the spec store.
>
> Do you approve the four paid live runs, about $1.20 in total?

## Behavior

| Situation | Before | After |
|---|---|---|
| In Flight has entries | The briefing quotes each entry word for word | The briefing summarizes them within the five things it covers |
| The handoff's first action is a question waiting on the user | The agent quotes it as the first action, then asks it | The agent asks it once, at the end of the briefing |
| An In Flight entry records a question | The question appears in the quoted entries and again as the closing question | The question appears once, as the closing question |
| The user asks for the detail | The detail was already in the briefing | The agent gives it from the handoff it read |
| A hook nudges the agent while the question is open | The agent replies in one line and holds | Unchanged |
| A handoff names a push, a PR, or a paid run | The agent asks first | Unchanged |

Nothing else in the briefing changes. Every notice still reaches the user, and
a notice the agent thinks looks routine is still not the agent's to drop.

## Where the quoting rule changes

The 2026-12-16 comment on #434 lists five places that state the rule. They
change together, since one left behind tells the agent to quote again:

1. Step 7 of `wfctl/agents/skills/start-session/SKILL.md`, and the paragraph
   "In Flight is quoted word for word" in its `references/rationale.md`.
2. `tests/test_start_session_briefing.py`, which asserts the step 7 sentence.
3. Item 2 of the accepted record `session-briefing-covers-notices`.
4. FR-009 in the first delivery's spec, and C26 and C37 in its test plan.
5. The second acceptance criterion of #1209, which expects a restarted session
   to quote a decision word for word.

Two more lines carry the same instruction, and they change too:

1. Step 8's "From the handoff" and "Check the handoff" routes say to quote the
   first action. When that action is a question waiting on the user, the agent
   asks it rather than quoting it, since quoting it and asking it is two of the
   three repeats.
2. The In Flight notice wfctl prints ends "quoted in the handoff below". The
   handoff is printed below it in full, so the words still hold, but "quoted"
   reads as an instruction to the agent. It becomes "in the handoff below".

`end-session` keeps its own "word for word" rule. That rule carries In Flight
from one handoff to the next, which another agent reads, so it isn't part of
the briefing.

## Decisions made under auto-approve

Auto-approve is on, so each question below is answered here with its basis, and
the maintainer reviews the answers at the PR.

1. **This delivery has its own spec folder.** wfctl finds a spec folder by
   issue number, so this branch resolved to `434-session-briefing`, the first
   delivery's folder. That folder records a finished pipeline, a stale plan
   review with 13 MAJOR findings never decided, and level-3 exceptions written
   for a branch that added records. This delivery amends an accepted record,
   and its pipeline should start from its own design. Issues 1065, 11, and 40
   already have two folders each. As a result, the full `wfctl doctor` prints
   one more line saying issue 434 has two folders, and its exit code doesn't
   change.
2. **The first delivery's spec stays as written.** It records what PR #1216
   shipped. This delivery's spec states that it replaces FR-009, C26, and C37,
   and the PR body says so. We didn't choose editing the old spec because a
   reader of #1216 would then find requirements that PR never met.
3. **#1209's second acceptance criterion is edited** to say the restarted
   session states the decision and holds on it. The maintainer's comment says
   the five places change together, and #1209 is still open, so the person who
   runs its check would otherwise test for the old rule.
4. **Steps 7 and 8 get no longer.** A test holds them under 4424 bytes, and
   every session start reads them, as does every automatic restart. The new
   sentences replace the old ones within that limit.

## Level 2: the boundary

The split of ownership in `session-briefing-covers-notices` stays. wfctl decides
which facts need the user, and the agent decides how to say them. Item 2 is the
one place the record took the wording away from the agent, so the amendment
removes its last sentence and states the In Flight rule the same way as the
other five items. The record gains an `amended` line in its `Log`.

The record was accepted on the trunk, so `wfctl arch agent-accept` refuses it,
and the maintainer accepts the amendment (using `wfctl arch accept
session-briefing-covers-notices`). In Claude Code's auto mode the worktree
guard refuses that command, so the maintainer runs it in their own terminal.
The PR can't open until that's done.

## Level 3: structure

This change makes no structural choice. It rewrites sentences in a skill, a
record, and a test, and changes one string wfctl prints. That's why level 3 has
no record and is answered with `wfctl step none brainstorm.software-design`,
once for each context.

## Software design decisions

No level-3 record: the change rewrites prose and one printed string, and makes
no structural choice.

## Not doing

1. Changing which notices wfctl lists, or how `wfctl status --session` prints
   them, apart from the one word in the In Flight notice.
2. How the agent presents a decision, which #1181 owns.
3. The terminal checks of briefing order and restart recovery, which #1209 owns.
   This change edits #1209's criterion to match and leaves the checks to it.
4. Recovery after an automatic compaction, which #682 owns.

## Verification

1. Unit tests assert the new step 7 and step 8 sentences, the record's item 2,
   and the notice text, and that the quoting sentence is gone from all three.
2. A live session runs the #1207 scenario from the issue body: a merged PR, an
   open issue, eight In Flight entries with one question, and three unsaved
   spec files. It passes on the five conditions the issue lists, with the
   question appearing once and no approval taken from the handoff.
3. A repeat session over an unchanged handoff, and a session with a failed
   tracker read, show the briefing still names every notice.

The first item runs in the suite. The other two run in a live session after
`uv run wfctl install-skills --agent claude`, and the test plan records what
each one showed.
