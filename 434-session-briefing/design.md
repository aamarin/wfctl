# Session briefing and the stale handoff check

Contexts: session-continuity, agent-host

Issues: #434 (the briefing) and #1172 (a stale handoff), under #619 and #1155.
Mode: auto-approve, so each gate's answer is written here and in the two
records, and the maintainer approves at the PR.

## Problem Statement

When a session starts, the user gets a short briefing in plain words: what the
issue is, where the work stands, what the agent does next and why, and anything
that needs the user. A session that starts from a handoff the last stop left
unchanged checks it against the work done since, rather than redoing that work.

## Recommended Direction

wfctl already builds the session report the agent reads (`wfctl status
--session`, #432). This change adds two things to that report, and shrinks the
skill steps that read it:

1. A `Start` line naming one of five routes: from the handoff, from the
   pipeline, check the handoff, ask with a default, or ask. Step 8's four-row
   table and its six rules become "follow the `Start` line", plus the two calls
   the route leaves to the agent. A stale handoff gets the check route, which
   lists the commits made since the session that left the handoff unchanged
   started.
2. A `Notices` section listing each fact not in its ordinary state. Step 7's
   ten bullets become one paragraph: brief the user in a few sentences, include
   every notice and anything `doctor` printed that wasn't a ✓, and leave out
   the rest.

The agent still quotes the first action, still judges whether the listed
commits cover it, and still writes the briefing. Those three calls need reading
prose or knowing the conversation, which wfctl can't do.

Variations considered in idea-refine's Phase 1, and why each was set aside:

1. **Diff against the last session's report** (#434's first framing). Set aside
   because an unchanged notice, such as yesterday's uncommitted work, still
   needs the user, and it adds stored state.
2. **wfctl renders the briefing.** Set aside because the maintainer rejected a
   fixed template on 2026-12-11.
3. **Prose-only rewrite of steps 7 and 8.** Set aside because the stale check
   needs the event log to find the right commits, and nothing would show a
   dropped notice.
4. **Always ask on a stale handoff.** Set aside as the recommendation, and kept
   as the maintainer's alternative. See Open Questions.
5. **wfctl matches TODO words against commit subjects.** Set aside because a
   word match starts the wrong work unattended.
6. **A new `wfctl session brief` command.** Set aside because #1155 says not to
   add a command merely to replace prose, and `status --session` already is
   the report.

## Behavior

### What the user reads

Each state below shows the briefing the agent gives. Each one was read in its
state and judged true.

Normal continuation, on an issue branch with a fresh handoff:

```
Picking up #434. The last session finished the plan and left plan review
as the first action, so I'm running /plan-review now. Nothing needs you.
```

First session on an issue branch, with no handoff:

```
#434 has no work on it yet. I'm starting with /speckit.brainstorm.
```

Stale handoff, and the commits since cover its first action:

```
The handoff wasn't updated at the last stop (09:12). Its first action,
"finish T012", is already done in 3a1f9c2, so I'm going by the pipeline
instead: /speckit.implement picks up at T013.
```

Stale handoff, and none of the commits touch its first action:

```
The handoff wasn't updated at the last stop (09:12), but none of the 2
commits since then touch its first action, so I'm doing it: "Run
/plan-review on the revised plan."
```

Stale handoff, and the agent can't tell:

```
The handoff wasn't updated at the last stop (09:12), and I can't tell
whether 4 commits since then already did "tidy the review fixes". What are
we working on today? I'd suggest that item, unless it's done.
```

Exception case, with notices:

```
Picking up #434 at implement. Two things first: there are 3 uncommitted
files from the last session, and the PR read timed out, so I don't know
its checks yet. I'll re-read the PR before relying on it, then continue
with T007.
```

Trunk branch, wrapped last stop:

```
You're on main and the last session wrapped up. What are we working on
today? The last handoff's top item was "file the #1047 follow-up".
```

A briefing that lies would read "Nothing needs you" while a notice is listed,
or "starting T012" when the check route listed a commit that did T012. The
first can't happen if the briefing includes every notice. The second is the
agent's call, and asking when unsure is the guard.

### What the agent reads

The `Start` line, one per route, as `status --session` prints it:

```
Start: from the handoff · quote its first action, or take /speckit.plan if it names none
Start: from the pipeline · /speckit.brainstorm · no handoff on this branch
Start: from the pipeline · /speckit.plan · the handoff names no first action
Start: check the handoff · unchanged since the stop at 2026-12-14T09:12:40Z
  2 commits since that session started at 2026-12-14T07:40:02Z
    3a1f9c2 feat(session): ...
    9be0d11 test(session): ...
  If they cover its first action, take /speckit.implement; if not, start on it; if unsure, ask
Start: ask · trunk branch, last stop wrapped · offer the handoff's first action as the default
Start: ask · trunk branch, no handoff
Start: ask · the issue read has no answer (timeout)
```

On 2026-12-14, after plan review round 4, the maintainer changed the check
route. It now lists logged actions and the push state beside the commits, and
caps each list at 20 entries with its total. Its block also carries only
facts. The instruction line above went into step 8, which adds the rule that
a stale handoff grants no approval. `contracts/session-report.md` shows the
current block.

The `Notices` section:

```
Notices
  ⚠ the handoff hasn't changed since the last stop at 2026-12-14T09:12:40Z
  ⚠ In Flight has 1 entry from the last session, quoted in the handoff below
  ⚠ 3 uncommitted changes
  ⚠ PR: timeout, so the PR's state is unknown

Notices: none
```

Each notice line names what is wrong in words the agent can repeat to the
user, and points at the report line that holds the detail.

### Route table

The route is a function of four facts, and this is a real cross product:

| Branch | Handoff | Unchanged since stop | Last stop | Route |
|---|---|---|---|---|
| issue | none, or TODO is the placeholder | any | any | pipeline, or ask if the issue read failed or its body is empty |
| issue | names something | no | any | from the handoff |
| issue | names something | yes | any | check the handoff |
| trunk | none, or TODO is the placeholder | any | any | ask |
| trunk | names something | no | continued | from the handoff |
| trunk | names something | yes | continued | check the handoff |
| trunk | names something | any | wrapped or none | ask, with a default |

"Names something" is wfctl's narrow test, `names_no_first_action`, which reads
only whether the TODO section was filled in. A `worktree-handoff` document has
no TODO section, and wfctl counts it as naming something, so the agent's quote
decides.

### Level-3 consequences of level 1

1. The payload gains `start` and `notices`, and `contracts/cli.md` lists them.
2. The check route needs the start time of the session that left the handoff
   unchanged. wfctl finds the latest `end` event whose recorded digest differs
   from the current handoff, or that wrote it, and the window starts at that
   `end`. With no such `end`, the window is the whole branch. (Plan research
   R3 moved the start from the next `start` event to the `end` itself, since
   `wfctl start` doesn't always write a `start` line.)
3. The In Flight notice needs to tell an entry from the ordinary "Nothing;
   between tasks", which `end-session` writes as a literal.
4. Steps 7 and 8 of `start-session/SKILL.md` shrink, and `rationale.md` loses
   the step 8 table's argument, which moves to the code's docstrings.

## Boundaries and Ownership

The two level-2 records hold these, accepted by the agent under auto-approve:

- `docs/architecture/session-report-names-start-route.md` — wfctl works out
  the route and the commits for the check route. The agent quotes the first
  action and judges whether the commits cover it.
- `docs/architecture/session-briefing-covers-notices.md` — wfctl decides which
  facts need the user. The agent writes the briefing and includes every
  notice.

The first narrows `session-start-reads-branch-progress`, which left step 8's
routing to the agent. It doesn't supersede it, since that record's decision,
one command builds the report and the branch's evidence decides the start,
still stands.

## Software design decisions

No level-3 record. The route and the notices are two functions beside the
report builder in the session package, which already reads every input they
need, and the skill side is a text change. Both contexts carry a
`brainstorm.software-design` claim saying so.

## Decisions ledger

| # | Level | Decision |
|---|---|---|
| 1 | behavior | the briefing is plain sentences: issue, where it stands, next action, every notice |
| 2 | behavior | a stale handoff takes the check route, not an automatic start or an automatic ask |
| 3 | behavior | unsure in the check route means ask, with the quoted action as the default |
| 4 | architecture | wfctl prints the route; the agent quotes the first action |
| 5 | architecture | wfctl lists the notices; the agent writes the words |
| 6 | design | both live in `session/_session_report.py`'s builder, not in plain `status` |

## Key Assumptions to Validate

| Checked | Assumed |
|---|---|
| `status --session` already omits the two safety notices (`cli.py`, the `if not session` branch) | the first `start` after the last differing `end` marks when the stale session began |
| `doctor --session` omits other issues' claim notices (0 in this worktree's run) | commit dates fall inside the event window, except after a rebase |
| `stale_handoff_since` and `last_stop_event` exist and share one stop reader | a briefing that includes every notice reads as useful, not as a checklist |
| `names_no_first_action` reads only whether the TODO was filled in | dropping the step 8 rationale costs no agent behavior |
| the restart sends `/end-session restart`, and the digest skips the restart note | the auto-continue hook doesn't override an ask in the check route |
| real handoffs open TODO with a status note at times (1079, 420 handoffs) | |

How to test each assumption:

- [ ] The window: a unit test over an event log with two stale stops in a row,
      and one where the handoff was rewritten before `end`.
- [ ] The briefing reads well: the three walkthroughs #1155 asks for, run
      against the installed skill, normal continuation, first session, and the
      exception case, plus the #1172 walkthrough.
- [ ] The auto-continue interaction: read `_auto_continue.py`'s order before
      plan, and test that an ask in the check route is a stop the hook lets
      through.

## MVP Scope

In:

1. `start` and `notices` in the session payload, and their two printed blocks.
2. Steps 7 and 8 of `start-session/SKILL.md` rewritten to read them, and
   `rationale.md` trimmed to match.
3. The reference file names the stale warning line the route reads, which
   #1172 lists as a should.
4. Tests for each route and each notice, and the walkthroughs above.

Out: everything under Not Doing.

## Not Doing (and Why)

1. **The stale warning's wording or condition in `wfctl start`.** #354 decided
   it, and #1172 leaves it out of scope.
2. **Holding the restart until the handoff is refreshed.** #1172 leaves it out,
   and it belongs with the restart work in #425 and #682.
3. **Editing `end-session`.** #1174 is changing it, and this branch only reads
   the In Flight entries #1174 adds.
4. **Saying whether the run is unattended.** That is #462, a sibling under
   #619.
5. **`doctor`'s repair reference.** #619 asks to evaluate it separately, and
   `doctor` is a different command.
6. **Review recovery after a restart.** #865 and #682 own it.

## Open Questions

1. **Answered by the maintainer on 2026-12-14: the check.** The agent
   investigates the outdated handoff, continues when the evidence supports it
   within what the user has already authorized, and stops to ask when the
   evidence is missing, contradictory, or inconclusive on a material decision.
   This holds after an automatic restart and an automatic compaction
   (`spec.md` FR-013). The question as it was asked: when the handoff is stale,
   should the session check the quoted action against the commits since the
   stale session started (recommended), or always ask with the quoted action
   as the default? We recommend the check, because the stale case is mostly
   unattended restarts, where a question stops the run until someone returns.
   The check still asks when the agent can't tell. If the maintainer picks
   asking, the route table's two "check the handoff" rows become "ask, with a
   default", and nothing else in this design changes.
