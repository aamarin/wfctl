# Metrics for 1065-refinement-scope

This is a baseline recovered after the work for the #1062 pilot and the #1038 effectiveness analysis. Nobody enrolled the branch before the work started, so it shows only what the existing records hold. It covers PR #1114, item 3 of #1065, from the branch's creation at 2026-12-09T20:46:48Z to the second extraction at 2026-12-10T01:31Z, with the branch at f9220c9.

Each value says where it came from:

1. `[tool]` for a value read from a Claude Code transcript, the wfctl event log, git, or GitHub.
2. `[agent]` for a value the agent states about its own work.
3. `unknown (<reason>)` for a value no record holds. Nothing here is estimated.

This is the second version of this file. The first, stored at 8e2c1abc, listed compaction usage as missing. The harness does record it, so it's measured below.

## Environment

| Item | Value | Source |
|---|---|---|
| wfctl | 0.32.0, the release at `main` c45d4750, which the branch started from | `[tool]` doctor output in every session |
| Skill bundle | Both layers, base and `claude`, installed at 20:49:20Z from this worktree's working copy, which then held c45d4750 with no branch commits. No reinstall ran until 01:22:51Z, after the delivery. | `[tool]` install output in the transcripts |
| Skill bundle hash | unknown (the 01:22:51Z reinstall rewrote `.wf-skills-manifest.json`, and no transcript printed the earlier hash) | |
| Drift during delivery | `doctor` reported "bundled skills changed since install" in sessions 53cc1b01 and 8f034c64, since the branch's commits edit `wfctl/agents/`. Nobody reinstalled, so the installed skills stayed at c45d4750. | `[tool]` |
| Coordinating model | `claude-opus-5-5` in all 4 sessions | `[tool]` |
| Subagent models | 4 on `claude-opus-5-5`, 5 on `claude-sonnet-5-5`, listed below | `[tool]` |
| Claude Code | 2.1.341 on every transcript record | `[tool]` |
| Auto-approve | on from 21:04:51Z, at the user's request | `[tool]` event log |

## Sources and method

- Four Claude Code sessions ran in this worktree: 728848ea, 53cc1b01, 8f034c64, and c7820fcd. They had 9 subagents between them, all in the first two sessions. Raw transcripts stay local and aren't stored here. `[tool]`
- The wfctl event log for the branch gave the step boundaries, the verify runs, the sign-offs, and the session restarts. `[tool]`
- The scan files, `plan-review.md`, and `testing-review.md` in this folder gave the review runs and findings. `[tool]`
- Extraction script `metrics-extract.py` in this folder, version `1065-2`, is derived from `tok3.py` (#1101). `metrics-data.json` holds its output, which is counts and timestamps only. `[tool]`

The script does five things:

1. It counts usage once per assistant message ID and keeps the last usage record for each ID. It skipped 600 repeated records of the same messages.
2. It assigns each message to the wfctl step named by the latest `start` or `resume` event before it. After 21:57:07Z, the pipeline sat at `review` and then `complete`, so later work is split at the user's prompt times, which the script lists by name.
3. It reads the one compaction call from the harness's model-call record.
4. It reads the harness's own total for each subagent from the notification that reported the subagent done.
5. It lists every prompt, marks the ones the session-restart hook sent, and measures the wait since the agent's last message.

To run it again, give it the transcript folder, the branch's `events.jsonl`, and an output path. Since the counting is by message ID, a second run over the same transcripts gives the same totals.

## Tokens

Delivery of item 3, by role. Input is the input outside the cache.

| Who | Calls | Input | Output | Cache reads | Cache writes |
|---|---|---|---|---|---|
| Coordinating sessions | 228 | 488 | 139,120 | 44,363,931 | 613,435 |
| 7 subagents | 89 | 178 | 77,787 | 6,559,486 | 630,636 |
| Compaction, session 53cc1b01 at 21:28:51Z | 1 | 2,055 | 6,088 | 320,654 | 1,013 |
| Total | 318 | 2,721 | 222,995 | 51,244,071 | 1,245,084 |

Coordinating sessions, by stage:

| Stage | Calls | Input | Output | Cache reads | Cache writes |
|---|---|---|---|---|---|
| brainstorm, including the design record and its two commits | 50 | 108 | 28,189 | 5,650,897 | 154,239 |
| specify | 8 | 18 | 6,522 | 1,345,144 | 15,545 |
| clarify | 6 | 14 | 4,850 | 1,102,191 | 14,153 |
| plan | 19 | 42 | 17,196 | 3,983,899 | 40,289 |
| tasks, including the plan and test plan revisions | 21 | 44 | 20,432 | 5,271,138 | 35,344 |
| analyze | 2 | 6 | 4,879 | 537,517 | 15,109 |
| decompose | 3 | 8 | 356 | 856,801 | 7,121 |
| implement | 45 | 94 | 29,564 | 14,534,921 | 62,886 |
| review: round cap reached, handoff, session restart | 18 | 34 | 7,488 | 4,635,062 | 131,680 |
| review: sign-off, full verify, pre-open | 20 | 46 | 4,309 | 1,451,702 | 65,573 |
| open the PR | 17 | 36 | 7,388 | 2,131,265 | 52,261 |
| after the PR: comment check and spec-folder fixes | 19 | 38 | 7,947 | 2,863,394 | 19,235 |

The compaction ran during `implement`, on `claude-opus-5-5` at medium effort, according to its request record.

Subagents, by purpose. The stage column is where the event log places them. wfctl had already advanced to `tasks` when the second plan review and testing review ran, so those two appear under `tasks`.

| Subagent | Model | Stage | Calls | Input | Output | Cache reads | Cache writes | Harness total | Duration |
|---|---|---|---|---|---|---|---|---|---|
| Plan review, run 1 | claude-opus-5-5 | plan | 16 | 32 | 17,010 | 1,231,764 | 113,230 | 114,741 | 2m 31s |
| Plan review, run 2 | claude-opus-5-5 | tasks | 22 | 44 | 26,436 | 2,083,358 | 124,562 | 139,492 | 3m 33s |
| Pre-code testing review, run 1 | claude-sonnet-5-5 | plan | 14 | 28 | 14,014 | 1,052,935 | 104,818 | 105,895 | 2m 0s |
| Pre-code testing review, run 2 | claude-sonnet-5-5 | tasks | 12 | 24 | 10,882 | 920,261 | 89,936 | 103,566 | 1m 37s |
| Walkthrough C9, plan review route | claude-sonnet-5-5 | implement | 8 | 16 | 2,437 | 404,825 | 63,985 | 64,633 | 32s |
| Walkthrough C10, design passes route | claude-sonnet-5-5 | implement | 8 | 16 | 2,499 | 397,519 | 65,485 | 66,201 | 30s |
| Walkthrough C16, nothing named | claude-sonnet-5-5 | implement | 9 | 18 | 4,509 | 468,824 | 68,620 | 69,591 | 48s |

The harness total and the transcript categories measure different things. For every subagent here, the harness total equals the input, output, cache reads, and cache writes of the subagent's last call alone. It's the size of the final context plus the last reply, not what the subagent consumed across its calls. That's why the 7 harness totals add up to 664,119 while the transcript categories add up to 7,268,087. The #1088 file reads its per-agent harness totals as including cache reads, and this match suggests they count only the last call too, but nobody has checked those transcripts.

The same worktree did two other things, which the delivery totals leave out:

| Work | Who | Calls | Input | Output | Cache reads | Cache writes |
|---|---|---|---|---|---|---|
| Item 1 check of the merged #1111, 20:46:53 - 20:51:30Z | coordinating session | 39 | 78 | 11,632 | 3,108,243 | 85,649 |
| Item 1 check of the merged #1111 | 2 replay subagents, claude-opus-5-5, harness totals 71,266 and 72,188 | 21 | 46 | 8,272 | 1,166,877 | 127,390 |
| Measurement: first summary, 01:17:59 - 01:22:10Z | coordinating session | 34 | 68 | 24,463 | 6,445,935 | 199,138 |
| Session restart and `/start-session` | coordinating session | 5 | 10 | 1,099 | 268,106 | 48,762 |
| Measurement: check that the first summary was stored | coordinating session | 9 | 20 | 1,881 | 689,974 | 20,490 |
| Measurement: this version, up to extraction at 01:31Z | coordinating session | 39 | 78 | 26,329 | 4,910,538 | 65,681 |

The last row stops at extraction, so writing and storing this file isn't counted.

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
| PR opened to the last spec-folder fix stored | 23:11:00Z | 00:05:29Z | 54m |
| Measurement, first summary | 01:17:59Z | 01:22:10Z | 4m |

Step boundaries are when wfctl recorded each advance, not when work on the step began.

Verification:

| Run | At | Head | Result | Duration |
|---|---|---|---|---|
| `wfctl verify --light` | 21:30:21Z | f9220c9 | pass | 7.9 s |
| `wfctl verify`, full | 22:31:52Z | f9220c9 | pass | 583.5 s |
| CI `test (3.11)` on PR #1114 | | f9220c9 | pass | 8m 3s |
| CI `test (3.13)` on PR #1114 | | f9220c9 | pass | 11m 55s |

## Human interventions and waiting

During the delivery, from 20:51:30Z to 00:13:18Z, the user typed 16 prompts `[tool]`:

1. 2 restarts by hand, each a `/clear` and a `/start-session`, at 20:58Z and 21:57Z.
2. 1 pipeline command, `/speckit.brainstorm`, at 21:03Z.
3. Turning auto-approve on, at 21:04Z.
4. A question about whether to continue in a new session, at 21:56Z.
5. The review sign-off at the round cap, 22:10Z, and a question about it at 22:12Z.
6. A second "Sign" and a "Yes" to start the full verify, 22:21 - 22:22Z.
7. A "yes" to open the PR, 23:09Z.
8. Asking for review comments, 23:16Z, and deciding to fix the two doc findings without another review round, 23:17Z.
9. A "Yes" to the plan sign-off, 00:04Z, and confirming the PR's state, 00:13Z.

The session-restart hook sent 1 more prompt, `/end-session restart` at 21:32:35Z, with no person involved.

Decisions only the user made: turning auto-approve on, the review sign-off at f9220c9 (22:10:42Z), starting the full verify, opening the PR, skipping a review round for the doc fixes, and the plan sign-off (00:05:24Z).

Waiting time is the time from the agent's last message to the user's next prompt `[tool]`:

| Window | Prompts with a measured wait | Wait |
|---|---|---|
| Delivery | 12 of 16 | 2h 30m 33s |
| Largest single waits | at the round cap 23m 37s, before opening the PR 37m 37s, before the plan sign-off 47m 9s | |
| Between delivery and measurement | 1 | 1h 4m 34s |

The other 4 delivery prompts open a new session, so there is no earlier message in the same transcript to measure from. Waiting time includes the time the user spent reading the agent's output, so it isn't idle time.

## Review rounds

| Review | Runs | Reviewers | Findings | Disposition |
|---|---|---|---|---|
| Plan review | 2, at 21:16Z and 21:23Z, plus 1 sign-off at 00:05Z | 1 `claude-opus-5-5` subagent per run, running three lenses in sequence | Run 1: 8, PR-001 to PR-008, 5 MAJOR and 3 MINOR. Run 2: 3 new, PR-010 MAJOR, PR-009 and PR-011 MINOR, and 0 BLOCKER | PR-001 to PR-008 fixed before run 2. PR-009 and PR-010 fixed by the code in tasks T009 and T006. PR-011 fixed in the spec folder after the PR opened and signed off without a third run |
| Pre-code testing review | 2 | 1 `claude-sonnet-5-5` subagent per run | TR-001 to TR-005, 3 MAJOR and 2 MINOR. Run 2's report lists TR-006, MINOR, as open | TR-001 to TR-005 fixed before run 2. TR-006 carried into plan review as PR-009, fixed by the code, and its case row added after the PR opened |
| Clarify, analyze | 1 each | coordinating session | satisfied | |
| Code review groups, security and code | 0 | none | none | #1111 had already used the issue's round cap, since rounds count per issue. The user signed off at f9220c9 at 22:10:42Z. The sign-off event records 6 rounds per group |
| CodeRabbit | 1 | external | "No actionable comments were generated" | |
| Codex | 1 attempt | external | none, since the Codex usage limit was reached | |

## Corrective iterations

1. Plan revision after plan review run 1, fixing PR-001 to PR-008, five of which carried TR-001 to TR-005. `[tool]`
2. Test plan refinement after testing review run 1, fixing TR-001 to TR-005. `[tool]`
3. An incomplete fix. Run 1's fixes for PR-001 and PR-002 widened the plan from four callers to nine places, but left SC-003 in `spec.md` and the plan's design record line still counting four callers. Plan review run 2 found this as PR-011. `[tool]`
4. Implementation folded PR-009 and PR-010 into tasks T009 and T006. The branch has no fix-up commit: its four commits are the design record, a design record follow-up, the failing tests, and the fix. `[tool]`
5. Both verify runs passed on the first try. `[tool]`
6. After the PR opened, the spec text was fixed for PR-011 and the test plan for TR-006. The changes stayed in the spec folder, the plan edit was signed off without a third plan review, and no commit or review round followed. `[tool]`

No record shows a defect that an earlier fix introduced into the code. No code review panel ran on this branch, so none would have been found. PR-011 is the one case where a fix left an earlier statement stale, and it stayed in the spec and plan text.

## Unresolved findings

- PR-011 and TR-006 are fixed in the spec folder, but the review reports still list them as open, since nobody re-ran either review. The PR body says so. `[tool]`
- The design record `refinement-fixes-named-findings` is still `proposed`, waiting on the maintainer. `[tool]`
- PR #1114 is open, with passing checks and 0 unresolved review threads. `[tool]`

## Missing measurements

- Skill bundle hash during delivery: unknown, for the reason in Environment.
- Active effort: unknown. Elapsed time and waiting time both include the time the user spent reading.
- Waiting time for the 4 prompts that open a session: unknown, since there is no earlier message in the same transcript.
- External reviewers' usage, such as CodeRabbit and the failed Codex attempt: unknown. Neither reports it here.
- Code review panel tokens: none, since no panel ran on this branch.
- #1111's usage, which spent the review rounds this branch inherited: out of scope, since it ran in another worktree.
- Cost in money: not computed, since the transcripts hold token counts only.
- Collection overhead: 87 calls up to the second extraction `[tool]`, across the three measurement rows above. The calls that wrote and stored each version of this file aren't counted.
