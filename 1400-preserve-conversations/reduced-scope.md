# Reduced scope for #1400 (draft)

Status: superseded on 2026-12-27 by `existing-tools-proposal.md`. It was a draft for the maintainer on 2026-12-26, and the maintainer never approved this scope. The earlier spec, plan, and records stay as they are for reference. If this is approved, the other planning files follow it.

## Goal

A maintainer can see which conversations exist for a delivery, where they are, and which ones can't be read, before relying on them. Existing records come first, and a conversation fills in what they leave out.

## What ships

1. **`wfctl measure` reports the sessions behind a delivery.** It already finds a branch's Claude Code conversations, including after the worktree is removed. It doesn't compare them with the sessions wfctl logged, so a missing one goes unnoticed. The report adds a count for each state below. Session details print only in the terminal, since `measurement.md` can be published.
2. **Each session start logs the machine's name.** The log has no machine today. Without it, a conversation on another machine looks the same as a deleted one.
3. **A conversation folder inside a worktree isn't supported.** wfctl warns at a session start. A removal looks for Claude Code conversation files in the worktree and stops if it finds any.

| State | Meaning |
| --- | --- |
| Available | The conversation is on this machine. The report gives the date Claude Code's setting would let it be deleted |
| On another machine | The log names a different machine. Nothing here shows whether the file still exists |
| Confirmed deleted | A record shows the deletion. A missing file alone never counts |
| Not supported | The CLI has no verified way to find it, such as Bob Shell today |
| Unknown | None of the above |

No new command is needed. `wfctl measure` rewrites the branch's measurement files each time it runs, so the plan has to decide whether checking the sessions should do that too.

## The original criteria

| #1400 criterion | Result | What changes |
| --- | --- | --- |
| 1. Discovery and ordered retrieval for each CLI | Retained for Claude Code, deferred for Bob Shell | Bob Shell shows as not supported until a live check |
| 2. Preserve every eligible conversation automatically | Removed | Finding every session, naming gaps, and counting subagent conversations stay |
| 3. Match sessions to a repository, branch, and machine, and mark what's uncertain | Retained | This becomes the main deliverable |
| 4. Capture before a removal, and check before a state deletion | Capture removed, state deletion check deferred to #932 | The stop for a conversation inside the worktree stays |
| 5. Opt-in and a verified private destination for each transfer | Moved to #1406 | #1404 still keeps exports out of the state repository |
| 6. Expiry, holds, and findings that outlive the conversations | Expiry of copies removed, holds deferred | Findings that stand on their own stay |
| 7. Recovery on a second machine | Moved to #1406 | Tracing one decision, and reporting a missing exchange, stay as tests on one machine |

## Keeping evidence for one investigation

Raising Claude Code's retention setting isn't a substitute. It covers every project on the machine, and it can't keep only the sessions an investigation needs. This scope leaves that need open. The report's dates show when a decision is due. We take it up when a named question needs a conversation past its date, or when #1407 finds that subagent conversations are worth keeping.

## What #1406 needs from this

For each session: the CLI, session ID, machine, branch and issue, first and last activity, the conversation's files with their sizes, its state, and its deletion date. #1406 can read the CLI's own files with that, so it needs no local archive first. Whether it needs a temporary copy while sending is #1406's decision.

## Not in this delivery

Automatic copies, a private archive, permission for each clone, expiry, holds, and any transfer. #1404 and #1407 stay independent.
