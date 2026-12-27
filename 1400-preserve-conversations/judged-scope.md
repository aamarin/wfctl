Preserve Claude Code and IBM Bob Shell conversations for wfctl workflow analysis

## Goal

A maintainer can reconstruct how a recent wfctl delivery unfolded across sessions and machines, even after cleanup or loss of the original host. Use that evidence to decide which changes to the CLI and engineering workflow could speed up production-ready delivery, reduce avoidable intervention and rework, and preserve quality and security (#1155, #1062).

The first release covers **Claude Code and IBM Bob Shell**. Keep each CLI’s discovery and recovery rules separate so another CLI can be added later (#883). Defer other runtimes and a general plugin framework.

## Current direction: assess discovery before building an archive

Pause the previous automatic-copy plan and further reviews of that plan. Preserve the criteria below for comparison. The next deliverable is a reduced scope proposal for maintainer review. No deferred criterion counts as delivered.

1. Use the #1181 review of two recent merged PRs to identify what the existing evidence can answer. Reuse its results if available. Record only the gaps that affect a decision. Respect the separate authorization for any local transcript access.
2. Compare native history and `wfctl measure` with the discovery options in #1156. Check whether CASS or Entire can identify the correct branch, session, continuation, and missing evidence. Check whether Claude Code insights or IBM Labs Bob Insights can help locate the relevant exchanges. Verify Bob **Shell** support separately from IDE support. A friction score alone cannot establish a cause.
3. Recommend the smallest approach, including no new command if existing tools suffice. Separate confirmed expiry from unavailable hosts and unknown causes. Note any risk before retiring a host. Give #1406 the minimum evidence needed for recovery and leave reviewer capture to #1407.
4. Map every existing criterion to retained, proposed for deferral, or proposed for removal, with the consequence and owner. Record what finding would justify revisiting automatic copies. Submit the proposal before rewriting accepted records or resuming implementation planning.

#1156 owns the broader comparison. This branch need not wait for it or repeat it. Use documentation and synthetic examples for third-party comparisons. Do not expose private histories to new tools or change retention settings.

## What the evidence must let us answer

| Question | Evidence to recover or link | Existing work |
| --- | --- | --- |
| Why did a decision need a second explanation? Did the agent act within the reply? | Prior context, first visible explanation, follow-ups, maintainer reply, attempted action and recorded approval. Distinguish requests for detail from corrections. | #1155 → #1181, #1267 and #1037 → #1043 |
| When did the agreed outcome or scope change? | Original outcome, acceptance priorities, later request or assumption, authorization and evidence of completion. | #1155, #1377, #1183, #1255, #1147 |
| Why did work repeat? What justified another attempt or a deferral? | Finding, consequence, recommendation, correction, result, reassessment and intervention. | #1346, #1298, #873 |
| Which planning or later security reviews changed the work, and at what cost? | Link the exchange to the review round, resulting plan or code change and existing measurements where available. | #623, #1039, #696, #1045, #1038, #1062 |
| Did resuming a session change what the agent understood or did next? | Continuation order, handoff, available guidance and evidence of what was actually consulted. | #619, #434, #1181 |

#1400 preserves and retrieves evidence. The linked issues interpret it and decide what to change. #1181 can start with its two most recently merged PRs using available authorized history now. That sample is a retrieval example, not a retention limit. No new review gates, changes to approval authority or dependencies on #1400.

## First design deliverable

Before choosing storage, map each question to what existing wfctl records already establish, what only the conversation adds, what each CLI can actually recover and what remains Unknown. Use documented behavior and synthetic examples. Propose the smallest useful set of material to preserve, how to identify eligible conversations in an authorized repository, and when copies expire. Explain any gap that would prevent an analysis or require a maintainer decision. Compare destinations only after establishing those needs.

## Preservation and retention

A maintainer enables automatic preservation for a repository on a particular machine under their own user account. Start with wfctl. Select deliveries for analysis separately, once the research question is known. #1403 evaluates how preferences could carry over to a replacement machine. It does not block this work or grant access on another machine.

| Material | Proposed treatment |
| --- | --- |
| Raw conversations and associated tool outputs | Keep wfctl's copies for a configurable rolling period. Use **90 days from each session’s last message** as the initial design assumption. A new message restarts the clock for that session. Copying or reading it does not. |
| Evidence needed for an active investigation | A maintainer can explicitly hold named sessions past expiration. Record the question, who approved the hold, and when to review it. Release the hold when the need ends. Apply the original clock and expire overdue copies unless another approved hold applies. A hold grants no analysis or publication rights. |
| Approved findings, aggregate measurements, and engineering decisions | Keep these useful beyond the raw evidence window under the owning records’ retention and privacy rules. Exclude private exchanges and sensitive tool output from longer-lived summaries. |

**Before choosing the default**, compare 90 and 180 days against the actual intervals between deliveries, retrospectives, and follow-up evaluations in #1062, #1038, and #1181. Identify a before-and-after comparison the shorter window would lose, if any. Consider whether a targeted hold could have been placed in time, how much additional storage and privacy exposure the longer window would create, and what remains Unknown. Use authorized records, existing counts, and synthetic examples. Recommend the shortest window that supports the planned research and leave the final decision to the maintainer.

Expiration applies to copies wfctl manages, including associated files and any approved remote copies. The original CLI history follows its own settings. Explain when cleanup runs, how offline or failed deletions are retried, and how to distinguish pending deletion from verified removal. Keep only the minimum permitted information needed to distinguish expired evidence from missing history.

## Acceptance criteria

- [ ] Demonstrate discovery and ordered retrieval separately for Claude Code and IBM Bob Shell. Verify each CLI’s supported history format, continuation behavior and limitations. Report unsupported or unverified behavior explicitly. Claude results cannot establish Bob support.
- [ ] Automatically preserve eligible main conversations in each opted-in repository. Recover the full available sequence across sessions and resumptions, including successful, interrupted, and abandoned work, sessions without a decision request, and work with no PR or branch-specific delivery. Account for tool results stored separately. Count identifiable subagent conversations and report them as excluded. This delivery does not save them, even under a hold. #1407 covers preserving selected subagent conversations for an investigation while the originals still exist. Flag the gap for #1038. Holds on main conversations remain in scope. Preserve original wording, speaker and order, with enough surrounding context to check an interpretation. Identify gaps and exclusions. Isolated excerpts, summaries and paths alone cannot satisfy this.
- [ ] Match repository, branch history, worktree (including removed paths), host, runtime and session identity. Distinguish reused names, duplicate copies and unrelated projects. Link existing workflow, review and measurement records where supported (#1042, #1038, #1062). Distinguish observed facts from agent reports. Mark uncertain matches, missing context and unavailable evidence **Unknown**. Distinguish confirmed deletion or expiry from inaccessible history.
- [ ] Capture periodically and before worktree removal, including direct removal, and recheck before state deletion (#932). Cover late writes, active sessions and planned remote host retirement. Assess removal separately for each CLI. Warn and proceed only when removal cannot destroy the last recoverable evidence. Otherwise require a verified copy or explicit acceptance of the loss. Show what is recoverable, local only, excluded or Unknown. If required preservation fails, retain the last copy and recovery information, prevent unsafe state deletion and explain how to retry without duplicates.
- [ ] Require explicit opt-in and verify the approved private destination before each transfer. Keep conversations, sensitive metadata and secrets out of public stores and logs. Keep exports out of the state repository. Coordinate access, exclusions, retention, deletion and large-file handling with #1358. Preserve source restrictions. Permission to preserve does not grant permission to analyze, publish or reuse for personal preference research.
- [ ] Use synthetic sessions to demonstrate expiration at both candidate settings, resumption, a review and release of an investigation hold, and a failed cleanup followed by a safe retry. Define how to handle disabled preservation, revoked permission, and a session resumed after expiry without silently importing old history. Show that approved findings remain usable after the raw copies expire.
- [ ] With synthetic conversations for each CLI on two hosts, retrieve and verify an original exchange and continuation after cleanup with the source offline. Show that a reader can trace a clarification to the resulting action and a failed correction to the next decision. Include a successful case and a missing exchange that prevents a conclusion. Test an unreachable destination, interrupted transfer, missing transcript and safe retry. Report gaps without claiming a complete backup.

## Boundaries

Design and synthetic evaluation only at this stage. No storage provider has been selected. Enabling preservation, importing existing sessions, paid tests, creating infrastructure, and transferring real conversations each require separate approval. Keep real material local. This issue does not authorize new access to real histories, an indefinite archive, preservation in unauthorized repositories, workflow experiments, changes to security reviews or restoring a running agent process.

## Changes since filing

2026-12-25 — Extended the original Claude Code recovery scope to IBM Bob Shell and tied preservation to the existing methodology questions. Retained cross-machine recovery and cleanup safeguards.

2026-12-25 — Separated automatic preservation from research selection. Added configurable expiry, investigation holds, and a comparison of 90 and 180 days before choosing the default. Deferred routine subagent capture and linked #1403 for preferences across machines.
