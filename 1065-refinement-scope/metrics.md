# Metrics for 1065-refinement-scope

This is a baseline recovered after the fact for the #1062 pilot, not a prospective measurement. Nobody enrolled the branch before the work started, so it shows only what the existing records already held. It covers PR #1114, item 3 of #1065, from the branch's creation at 2026-12-09T20:46:48Z to extraction at 2026-12-10T01:21Z, with the branch at f9220c9.

Each value says where it came from:

1. `[tool]` for a value read from a Claude Code transcript, the wfctl event log, git, or GitHub.
2. `[agent]` for a value the agent states about its own work.
3. `missing (<reason>)` for a value no record holds. Nothing here is estimated.

## Sources and method

- Three Claude Code sessions ran in this worktree: 728848ea, 53cc1b01, and 8f034c64. They had 9 subagents between them. Raw transcripts stay local and aren't stored here. `[tool]`
- The wfctl event log for the branch gave the step boundaries, the verify runs, the sign-offs, and the user-prompt times. `[tool]`
- The scan files, `plan-review.md`, and `testing-review.md` in this folder gave the review runs and findings. `[tool]`
- Extraction script `metrics-extract.py` in this folder, version `1065-1`, is derived from `tok3.py` (#1101). It counts usage once per assistant message ID and keeps the last usage record for each ID. It skipped 527 repeated records of the same messages. `metrics-data.json` holds its output, which is counts only. `[tool]`
- Each message belongs to the wfctl step named by the latest `start` or `resume` event before it. After 21:57:07Z, the pipeline sat at `review` and then `complete`, so the third session is split at its user-prompt times instead. `[tool]`

Run it again with the transcript folder, the branch's `events.jsonl`, and an output path. Since the counting is by message ID, a second run over the same transcripts gives the same totals.

## Tokens

Every coordinating session ran `claude-opus-5-5`. Input tokens outside the cache stayed under 500 in every row, so the tables leave them out. `metrics-data.json` keeps them.

Delivery of item 3, by role:

| Who | Calls | Output | Cache reads | Cache writes |
|---|---|---|---|---|
| Coordinating sessions | 228 | 139,120 | 44,363,931 | 613,435 |
| 7 subagents | 89 | 77,787 | 6,559,486 | 630,636 |
| Total | 317 | 216,907 | 50,923,417 | 1,244,071 |

Coordinating sessions, by stage:

| Stage | Calls | Output | Cache reads | Cache writes |
|---|---|---|---|---|
| brainstorm, including the design record and its two commits | 50 | 28,189 | 5,650,897 | 154,239 |
| specify | 8 | 6,522 | 1,345,144 | 15,545 |
| clarify | 6 | 4,850 | 1,102,191 | 14,153 |
| plan | 19 | 17,196 | 3,983,899 | 40,289 |
| tasks, including the plan and test plan revisions | 21 | 20,432 | 5,271,138 | 35,344 |
| analyze | 2 | 4,879 | 537,517 | 15,109 |
| decompose | 3 | 356 | 856,801 | 7,121 |
| implement | 45 | 29,564 | 14,534,921 | 62,886 |
| review: round cap reached, handoff, session restart | 18 | 7,488 | 4,635,062 | 131,680 |
| review: sign-off, full verify, pre-open | 20 | 4,309 | 1,451,702 | 65,573 |
| open the PR | 17 | 7,388 | 2,131,265 | 52,261 |
| after the PR: comment check and spec-folder fixes | 19 | 7,947 | 2,863,394 | 19,235 |

Subagents, by purpose. The stage column is where the event log places them. wfctl had already advanced to `tasks` when the second plan review and testing review ran, so those two appear under `tasks`.

| Subagent | Model | Stage | Calls | Output | Cache reads | Cache writes |
|---|---|---|---|---|---|---|
| Plan review, run 1 | claude-opus-5-5 | plan | 16 | 17,010 | 1,231,764 | 113,230 |
| Plan review, run 2 | claude-opus-5-5 | tasks | 22 | 26,436 | 2,083,358 | 124,562 |
| Pre-code testing review, run 1 | claude-sonnet-5-5 | plan | 14 | 14,014 | 1,052,935 | 104,818 |
| Pre-code testing review, run 2 | claude-sonnet-5-5 | tasks | 12 | 10,882 | 920,261 | 89,936 |
| Walkthrough C9, plan review route | claude-sonnet-5-5 | implement | 8 | 2,437 | 404,825 | 63,985 |
| Walkthrough C10, design passes route | claude-sonnet-5-5 | implement | 8 | 2,499 | 397,519 | 65,485 |
| Walkthrough C16, nothing named | claude-sonnet-5-5 | implement | 9 | 4,509 | 468,824 | 68,620 |

The same worktree did two other things, which the delivery totals leave out:

| Work | Who | Calls | Output | Cache reads | Cache writes |
|---|---|---|---|---|---|
| Item 1 check of the merged #1111, 20:46:53 - 20:51:30Z | coordinating session | 39 | 11,632 | 3,108,243 | 85,649 |
| Item 1 check of the merged #1111 | 2 replay subagents, claude-opus-5-5 | 21 | 8,272 | 1,166,877 | 127,390 |
| This summary, up to extraction | coordinating session | 17 | 10,473 | 2,900,944 | 173,529 |

The summary's row stops at extraction, so the work of writing and storing this file is missing from it.

## Elapsed time

All times are wall-clock from the event log and git `[tool]`. They include time spent waiting on the user.

| Interval | From | To | Elapsed |
|---|---|---|---|
| Branch created to PR opened | 20:46:48Z | 23:11:00Z | 2h 24m |
| brainstorm to specs stored after implement | 20:51:30Z | 21:31:40Z | 40m |
| brainstorm | 20:51:30Z | 21:08:17Z | 17m |
| specify, clarify | 21:08:17Z | 21:09:58Z | 2m |
| plan, with plan review and testing review run 1 | 21:09:58Z | 21:16:55Z | 7m |
| tasks, with both run 2s | 21:16:55Z | 21:24:59Z | 8m |
| analyze, decompose | 21:24:59Z | 21:26:02Z | 1m |
| implement and store specs | 21:26:02Z | 21:31:40Z | 6m |
| review: waiting at the round cap until the user signed off | 21:31:43Z | 22:10:42Z | 39m |
| full verify, `seconds` from the event | 22:22:05Z | 22:31:52Z | 9m 44s |
| CI on PR #1114: `test (3.11)` and `test (3.13)` | | | 8m 3s and 11m 55s |

Step boundaries are when wfctl recorded each advance, not when work on the step began. Active effort is missing, since no record separates working time from waiting time.

## Review rounds

| Review | Runs | Reviewers | Outcome |
|---|---|---|---|
| Plan review | 2, at 21:16Z and 21:23Z, plus 1 sign-off at 00:05Z | 1 subagent per run | 11 findings. PR-001 to PR-008 fixed before run 2, PR-009 and PR-010 fixed by the code, and PR-011 fixed after the PR opened |
| Pre-code testing review | 2 | 1 subagent per run | TR-001 to TR-005 fixed before run 2. TR-006 fixed by the code, and its case row was added after the PR opened |
| Clarify, analyze | 1 each | coordinating session | satisfied |
| Code review groups (security, code) | 0 | none | #1111 had already used the issue's round cap, since rounds count per issue. The user signed off at f9220c9 at 22:10:42Z. The sign-off event records 6 rounds per group |
| CodeRabbit | 1 | external | no actionable comments |
| Codex | 1 attempt | external | failed, Codex usage limit reached |

## Corrective iterations

1. Plan revision after plan review run 1, fixing PR-001 to PR-008, five of which carried TR-001 to TR-005. `[tool]`
2. Test plan refinement after testing review run 1, fixing TR-001 to TR-005. `[tool]`
3. Implementation folded PR-009 and PR-010 into tasks T009 and T006. The branch has no fix-up commit: its four commits are the design record, a design record follow-up, the failing tests, and the fix. `[tool]`
4. Both verify runs passed on the first try: light at 21:30:21Z in 7.9 s, and full at 22:31:52Z in 583.5 s. `[tool]`
5. After the PR opened, the spec text was fixed for PR-011 and the test plan for TR-006. The changes stayed in the spec folder, the plan edit was signed off without a third plan review, and no commit or review round followed. `[tool]`

## Missing measurements

- Compaction usage: missing. Session 53cc1b01 compacted at 21:27:57Z, and the compaction record holds no usage.
- Active effort: missing. Elapsed time includes the user's response time and the session restart.
- External reviewers' usage, such as CodeRabbit and the failed Codex attempt: missing. Neither reports it here.
- Code review panel tokens: none, since no panel ran on this branch.
- #1111's usage, which spent the review rounds this branch inherited: out of scope. It ran in another worktree.
- Cost in money: not computed, since the transcripts hold token counts only.
- Collection overhead: 17 calls up to extraction `[tool]`. The calls after extraction, which wrote and stored this file, are missing.
