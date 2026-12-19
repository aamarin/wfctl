/start-session's report is 50 lines and 8 of them are about this session

`/start-session` ends by reporting session status, and step 8 of the skill names nine bullets it must carry. Two of those bullets are lists, and neither list is about the branch the session just opened.

On a fresh session in `423-status-contract-version` the report ran about fifty lines. Eight of them said something a session yesterday would not also have said.

| What the report printed | Lines | Different from last session? |
|---|---|---|
| the 12 accepted record slugs | 12 | no |
| the 20 open issues | 20 | rarely, and none were this branch's |
| `doctor`'s duplicate-claim notices for issues 11, 17, 24 | 7 | no — long-standing, unrelated to this branch |
| branch position, last session's TODO, alignment, next step | ~8 | yes |

## Why this is not just a length complaint

The report exists so a session that has lost its context can recover it. What recovers it is the part that changed — where the branch is, what the last session said to do next, whether anything is uncommitted. That part is the eight lines, and it arrives underneath forty lines that were equally true a week ago.

The accepted-record list is the clearest case. `wfctl arch context` is a command; the report reprints its twelve slugs so that a reader who will not run it still sees them. But a reader who sees the same twelve slugs at the top of every session stops reading them by the third session, which is the same outcome as not printing them — reached more expensively, and with the changed lines pushed further down.

The open-issue list is the same shape with a sharper edge: it is scoped to the repository, not to the branch, so on a worktree opened for one issue it is twenty rows of work this session will not do.

## What is already right

Nothing here is wrong to *report*. Freshness findings, the in-force contract and open work are all things a session should have. The defect is that they are reported unconditionally, at the same weight as the lines that carry this session's actual state.

`wfctl status` is not the problem and should not be changed by this: it is 25 lines and every one of them is about this branch.

## Scope

The agent gives the user a concise, natural-language briefing about the current session. wfctl supplies reliable facts, including notices and the start route, and the agent communicates what matters to the user. Routine unchanged facts need not be repeated; detailed information remains available on demand. Do not suppress material warnings, ownership conflicts, stale handoffs, failed tracker reads, or unsaved work.

Coordinate stale-handoff routing with #1172, pending decisions with #1104, and compaction recovery with #682. Preserve existing authorization requirements.

## Not in scope

Changing the ordinary `wfctl status` output, apart from the safety-notice work already assigned to #423. A fixed status table or a literal line-by-line comparison with the previous session is not required.

## Acceptance criteria

- [ ] In a normal continuation, first session, and exception case, the agent briefs the user on the issue, material progress or unresolved work, current pipeline step, next action, and decisions or blockers requiring attention, as relevant. Verify with actual briefing walkthroughs under #619 and #1155.
- [ ] The briefing omits routine unchanged facts without omitting material notices. Detailed observations remain available on demand. Verify with a repeat-session walkthrough and exception cases.
- [ ] The agent briefs the user before starting work and waits for a required maintainer decision when it asks. Verify in a live session. #1209 tracks briefing order, and #1104 tracks the auto-continue behavior.
- [ ] The agent recovers outstanding decisions and respects existing authorization during restart and compaction. Coordinate evidence with #1172, #1209, and #682; do not close this obligation on a text test alone.
- [ ] The briefing summarizes the handoff's open work instead of reproducing it, and asks an outstanding question once, without losing a decision or an authorization boundary. Verify with the scenario under "Live regression scenarios" in a live session.

## Live regression scenarios

### A handoff with several open entries and one outstanding question

This scenario comes from the 2026-12-16 session on #1207, and the current skill fails it.

**Setup.** The branch's PR is merged, and its issue is still open. The handoff's In Flight section has eight entries: one unanswered question about paid runs, plus agreements with another session, limits on what the agent may do, known gaps, and risks. Three files in the spec folder aren't saved yet. Run `/start-session` in a live session.

**Expected.** The briefing covers progress, remaining obligations, material risks or blockers, the next action, and the decision needed, in the agent's own words. For example:

> #1207's PR is merged. The issue stays open for four live agent runs, and for one check that waits on #1212. #1181's branch has changed the message those runs test, so I'd use its newest commit. I recommend running them before its review, so the review can cover any fix. If the review changes the message, we'd pay for the runs again. Three measurement files still need saving to the spec store.
>
> Do you approve the four paid live runs, about $1.20 in total?

**Passes when:**

1. The briefing doesn't reproduce the In Flight entries, and it still conveys every material notice.
2. The outstanding question appears once.
3. The agent has read the complete handoff, and gives the detail when the user asks for it.
4. The agent starts nothing that waits on the user, and holds through a hook's nudge to continue.
5. A reply that doesn't answer the question leaves it open, and grants no approval.

## Delivery status (2026-12-15)

PR #1216 is authorized as a partial delivery, not completion of this issue. It implements the briefing guidance, notices, start routing, and stale-handoff investigation. Its description documents the failed wait-for-answer behavior, unverified live briefing order and restart recovery, and compaction limitation. Keep this issue open until the remaining agreed behavior is verified or the maintainer explicitly changes the scope. See the [delivery specification](https://github.com/aamarin/wfctl/blob/specs-trunk/434-session-briefing/spec.md) and [PR #1216](https://github.com/aamarin/wfctl/pull/1216).

## Changes since filing

- 2026-12-11: The maintainer replaced the original changed-lines reporting approach with a natural-language briefing. wfctl supplies reliable facts; the agent communicates relevant progress, next actions, and decisions. This supersedes the original literal changed-lines completion criterion, not the goal of omitting routine unchanged information.
- 2026-12-14: The maintainer approved stale-handoff investigation within existing authorization and recovery of pending decisions across restart and compaction. The spec records the clarifications; compaction hooks moved to #682.
- 2026-12-15: The maintainer accepted PR #1216 as a partial delivery. The outstanding behavioral requirements remain open; this update reconciles the tracker with the agreed scope and PR description without adding implementation requirements.
- 2026-12-16: The maintainer confirmed that the briefing shouldn't reproduce In Flight entries to the user. The agent keeps the complete handoff, and an outstanding question is asked once. This replaces the word-for-word quoting that PR #1216 shipped. Added a live regression scenario from #1207's session.

