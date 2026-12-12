# Metrics for 1042-defect-evidence-retention

This is a baseline recovered after the fact for the #1062 pilot, not a prospective measurement. Nobody enrolled the branch before the work started, so it shows only what the existing records already held. It covers PR #1120, the #1042 evaluation, from the worktree's creation at 2026-12-09T21:19:40Z to extraction at 2026-12-10T01:23:14Z, with the branch at 42fb3b6.

Each value says where it came from:

1. `[tool]` for a value read from a Claude Code transcript, the wfctl event log, the review records, git, or GitHub.
2. `[agent]` for a value the agent states about its own work.
3. `missing (<reason>)` for a value no record holds. Nothing here is estimated.

## Sources and method

- Two Claude Code sessions ran in this worktree: d68892f4 (21:19:44 - 00:11:26Z) and 21c47e98 (from 00:11:29Z). The first had 24 subagents, all reviewers. The second had none. Raw transcripts stay local and aren't stored here. `[tool]`
- The branch's wfctl event log gave the review runs, the verify runs, the sign-off, the session restart, and the user-prompt times. The review records in the state repository gave each run's head, reviewers, and verdicts. `[tool]`
- Extraction script `metrics-extract.py` in this folder, version `1042-1`, is derived from #1065's script and `tok3.py` (#1101). It counts usage once per assistant message ID and keeps the last usage record for each ID. It skipped 486 repeated records of the same messages. `metrics-data.json` holds its output, which is counts only. `[tool]`
- The branch ran no spec pipeline (`wfctl spec none`), so wfctl recorded no step boundaries before `review`. Each coordinator message belongs to the delivery stage whose start time precedes it, using the event times listed in the script. A subagent belongs to the stage its first message falls in. `[tool]`

Run it again with the transcript folder, the branch's `events.jsonl`, and an output path. Since the counting is by message ID, a second run over the same transcripts gives the same totals.

## Setup

- wfctl 0.32.0 installed both skill layers, `base` and `claude`, at 2026-12-09T21:19:41Z, one second after the worktree was created. Both layers have bundle content hash `6e52978e8133071ace8defe2a38abe9e71e5bab4339c9e300d6243d456c341de`. Both values come from the worktree's `.wf-skills-manifest.json`. `[tool]`
- Every session and subagent ran `claude-opus-5-5`. The harness cost record also lists `claude-haiku-5-5` calls, described under Tokens. `[tool]`
- Auto-approve was on from 21:19:43Z, according to the event log. `[tool]`

## Tokens

Every session and subagent ran `claude-opus-5-5`. Input tokens outside the cache stayed under 200 in every row, so the tables leave them out. `metrics-data.json` keeps them.

By role:

| Who | Calls | Output | Cache reads | Cache writes |
|---|---|---|---|---|
| Coordinating sessions | 277 | 143,592 | 41,390,856 | 589,894 |
| 12 security reviewers | 109 | 50,275 | 5,952,199 | 831,337 |
| 12 code reviewers | 163 | 129,562 | 10,249,520 | 840,911 |
| Total | 549 | 323,429 | 57,592,575 | 2,262,142 |

Coordinating sessions, by stage:

| Stage | Calls | Output | Cache reads | Cache writes |
|---|---|---|---|---|
| evaluation: coverage rows, inventory, sample run, scan, script | 82 | 57,328 | 11,316,688 | 186,733 |
| review panel: 4 security and 4 code runs, with the fixes between them | 85 | 31,056 | 12,967,025 | 185,685 |
| final fix and full verify at 42fb3b6 | 15 | 7,765 | 2,962,052 | 13,980 |
| handoff and session restart | 7 | 3,458 | 1,455,207 | 11,062 |
| sign-off, store specs, pre-open, open the PR | 25 | 8,583 | 1,997,669 | 100,704 |
| follow-ups: inventory comments on #1088 and #1038, issues #1121 and #1122 | 26 | 13,084 | 3,776,768 | 34,066 |
| this summary, up to extraction, including saving commit 0f30e3ab | 37 | 22,318 | 6,915,447 | 57,664 |

Reviewers, by run. Each run had 3 Claude reviewers, one of them a stand-in for a Codex slot. The fourth slot, a second Codex reviewer, never ran. `[tool]`

| Group | Runs | Reviewers | Calls | Output | Cache reads | Cache writes |
|---|---|---|---|---|---|---|
| security | 4 | 12 | 109 | 50,275 | 5,952,199 | 831,337 |
| code | 4 | 12 | 163 | 129,562 | 10,249,520 | 840,911 |

A security reviewer averaged 9 calls and 4,190 output tokens, and a code reviewer 14 calls and 10,797 output tokens. Per-reviewer rows are in `metrics-data.json`. `[tool]`

The harness's own cost record for session d68892f4, which includes its subagents, reports 285,773 output and 46,458,366 cache-read tokens for `claude-opus-5-5`, against 279,444 and 44,902,691 counted here, and $26.59. It also reports 14,043 output tokens from `claude-haiku-5-5` calls that no transcript holds. `[tool]`

## Elapsed time

All times are wall-clock from the event log, git, and GitHub `[tool]`. They include time spent waiting on the user.

| Interval | From | To | Elapsed |
|---|---|---|---|
| Worktree created to PR opened | 21:19:40Z | 00:13:53Z | 2h 54m |
| evaluation, to the second commit | 21:19:40Z | 21:32:58Z | 13m |
| full verify at e8aa57b, `seconds` from the event | | 21:42:31Z | 9m 30s |
| no model call; the next prompt was the user's | 21:42:32Z | 23:15:36Z | 1h 33m |
| security runs 2 - 4 and code runs 1 - 4, with their fixes | 23:15:44Z | 23:34:54Z | 19m |
| full verify at 1c9d014 | | 23:41:56Z | 9m 9s |
| waiting for the user's answer on findings 17 and 18 | 23:41:57Z | 23:59:57Z | 18m |
| fix commit 42fb3b6 and full verify there | 23:59:57Z | 00:10:48Z | 11m |
| handoff and session restart | 00:10:50Z | 00:11:34Z | 44s |
| sign-off to PR opened, including the user's sign-off | 00:11:34Z | 00:13:53Z | 2m |
| CI on PR #1120: `test (3.11)` and `test (3.13)` | | | 8m 40s and 11m 38s |

Security run 1 started at 21:33:19Z and its reviewers finished by 21:35:11Z. Active effort is missing, since no record separates working time from waiting time.

## Review rounds

Both groups used the 4-round cap. No run completed, since every run had an empty Codex slot, and the user signed off at 42fb3b6 at 00:12:36Z. `[tool]`

| Run | Head | Security verdicts | Code verdicts | Code findings first raised `[agent]` |
|---|---|---|---|---|
| 1 | e8aa57b | 3 Approve | 1 Approve, 2 Request changes | 7 |
| 2 | 56a5415 | 3 Approve | 2 Approve, 1 Request changes | 5 |
| 3 | 1eadce7 | 3 Approve | 1 Approve, 2 Request changes | 2 |
| 4 | 1c9d014 | 3 Approve | 2 Approve, 1 Request changes | 4 |

After merging duplicates, the code group raised 18 findings. 14 were applied, 12 of them before run 4 and the other 2 in 42fb3b6 after the user agreed. 3 were rejected, and 1 was accepted and not fixed, since the sample holds no case of it. The security group raised none. The counts come from the disposition table the coordinator showed the user at 23:35:57Z, which exists only in the transcript. `[tool]`

External reviewers on PR #1120: CodeRabbit posted one review with 2 inline comments, not yet answered. The Codex connector reported its usage limit and didn't review. `[tool]`

## Corrective iterations

1. Two implementation commits: the coverage rows (a42bdb23) and the evaluation (e8aa57b2). `[tool]`
2. Four corrective commits, each after a code run: 56a5415 after run 1, 1eadce7 after run 2, 1c9d014 after run 3, and 42fb3b6 after run 4. No commit followed a security run. `[tool]`
3. One fix introduced the next round's finding: 1c9d014 made the fingerprint hash report names, and run 4 found it still missed a report rewritten under the same name, which 42fb3b6 fixed. Finding 11 was raised in run 2 and again in run 3. `[agent]`
4. Every verify passed on the first try: full at e8aa57b, 1c9d014, and 42fb3b6 (569.6, 548.7, and 545.2 s), and light at 56a5415, 1eadce7, and 1c9d014 (1.0 s each). `[tool]`

## Human interventions

The user typed 6 turns after the launch prompt, up to extraction. The count comes from the two coordinating transcripts. It counts user entries with typed text and leaves out task notifications, command echoes, the compaction summary, and the `/clear` and `/start-session` commands the restart hook sent. The event log can't give this count, since it records subagent notifications as user prompts too. No question was asked through the question picker. `[tool]`

| Time | What the user did |
|---|---|
| 21:19:44Z | Launch prompt: the handoff written from `main` before the branch existed. Not counted. |
| 23:59:57Z | Agreed to fix findings 17 and 18, after 18m. |
| 00:12:12Z | Asked for the sign-off. |
| 00:12:32Z | Asked to retry the sign-off. |
| 00:16:04Z | Picked which follow-ups to do first. |
| 00:18:46Z | Asked about the follow-up that the board write blocked. |
| 01:18:43Z | Asked for this metrics recovery, 59m 57s after the previous turn. |

Approvals given at a Claude Code permission prompt aren't in the transcripts, so their count is missing.

Unresolved at extraction:

1. One code finding was accepted and not fixed, since the sample holds no case of it.
2. CodeRabbit's 2 inline comments on PR #1120 were unanswered.
3. The pipeline was held on `issue-create`, because the host refused to add #1121 and #1122 to the project board.

## Missing measurements

- Compaction usage: missing. Session d68892f4 compacted at 22:37:21Z, and the compaction record holds no usage.
- Session 21c47e98's harness cost record: missing until the session ends, so its Haiku calls and cost aren't known.
- Work before the worktree existed: missing. The main checkout's session mentions #1042 from 21:04Z, but it ran other work from 20:27Z to 00:49Z, so its share can't be separated.
- Active effort: missing. Elapsed time includes the user's response time. During the 1h 33m gap after 21:42Z, the coordinator made no model call, and security reviewer s2's transcript is the only one with a record in it, its last at 23:15:36Z. No record says what the session was waiting on.
- Finding severity: missing. The reports don't share a severity format, so only verdicts and the disposition counts are reported.
- Defect attribution, meaning where each finding originated and which check should have caught it: not done here. It belongs to #1088's retrospective.
- Codex and Copilot usage: none. Codex was out of credits and Copilot over its monthly quota, so 8 reviewer slots stayed empty. CodeRabbit doesn't report usage.
- Pilot observation notes (`pilot-1062.md`): missing. None were written during the work.
- Collection overhead: 37 calls up to extraction `[tool]`. The calls after extraction, which wrote and stored this file, are missing.
