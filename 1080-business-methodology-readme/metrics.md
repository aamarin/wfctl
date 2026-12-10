# Baseline measurements for #1080 (#1062 pilot, recovered)

This summary recovers what one delivery cost, from records that already existed when the measurement was asked for. It's a baseline for the #1062 pilot, not a prospective measurement: nobody enrolled the branch before the work started, and no `pilot-1062.md` entries were written during the review runs. Every value below is copied from a record, and a value no record holds is listed under Missing.

- Delivery: #1080, PR #1115, branch `1080-business-methodology-readme`, no-spec route, auto-approve on.
- Measurement interval: 2026-12-09T21:19:48Z, when the worktree session started, to 2026-12-10T01:19:37Z, when the maintainer asked for this summary. The extraction itself falls outside it.
- Method: wfctl 0.32.0, skills bundle `6e52978e8133`, installed 2026-12-09T21:19Z [tool]; trunk `wfctl.json` `47c31662a48c` [tool]; pilot convention at `docs/architecture/scans/1062-convention.md` on `main` [agent].
- Extracted: 2026-12-10, by the agent on the branch, with a one-off script that stays local because it holds private paths.

## Sources and extraction

1. Claude Code transcripts for this worktree: two coordinating sessions, `9a9caaec` (21:19:48Z - 21:49:16Z) and `a61758ee` (21:49:18Z onward), and 25 subagent transcripts under the first session. The second session began when the context restart hook cleared the first at 304,447 tokens of occupancy.
2. wfctl state for the branch: `events.jsonl`, each review run's `run.json`, and the modification times of the reports.
3. Git history of the branch against `origin/main`.

Claude Code writes one transcript line per content block and repeats the message's usage on each line. The extraction counts each assistant message once, keyed by its message ID, and skips synthetic messages. Input, output, cache creation, and cache read are kept as separate columns and never added together, since a cache read costs far less than fresh input. A coordinating session's messages are split into stages by timestamp, using the boundaries in the stage table.

## Elapsed time

| Interval | Start | End | Elapsed | Source |
|---|---|---|---|---|
| Worktree session start to PR open | 21:19:48Z | 23:15:11Z | 1h 55m 23s | transcript, `pr-create` event |
| Drafting to first commit | 21:19:48Z | 21:24:36Z | 4m 48s | transcript, commit 972105ab |
| Review loop, first run start to last fix commit | 21:25:03Z | 21:48:30Z | 23m 27s | `review-start` event, commit 4816ad67 |
| Wait for the maintainer, after restart | 21:49:25Z | 22:15:38Z | 26m 13s | `start` event, first prompt |
| Maintainer's edit request to sign-off | 22:15:38Z | 22:19:29Z | 3m 51s | prompt, `review-sign-off` event |
| Sign-off to PR open | 22:19:29Z | 23:15:11Z | 55m 42s | `review-sign-off`, `pr-create` events |

All times are on 2026-12-09. The full test suite ran three times to completion: 566.7 s at 972105ab (marked inconclusive), 533.1 s at 4816ad67, and 645.1 s at c4a073c9. A fourth full run at 4816ad67 was stopped by the agent once the earlier run's pass was found, and it left no record.

## Coordinating agent tokens by stage

| Stage | Window | Messages | Input | Output | Cache creation | Cache read |
|---|---|---|---|---|---|---|
| Implement: draft, test plan, pre-code testing review | 21:19:48Z - 21:24:36Z | 41 | 84 | 27,100 | 132,471 | 4,638,882 |
| Review: 8 runs and 5 corrective commits | 21:24:36Z - 21:48:30Z | 106 | 212 | 38,925 | 141,308 | 23,589,666 |
| Handoff and automatic restart | 21:48:30Z - 21:49:25Z | 12 | 24 | 4,445 | 56,994 | 3,379,472 |
| Session start and verify confirmation | 21:49:25Z - 22:15:38Z | 8 | 16 | 2,208 | 6,114 | 503,315 |
| Maintainer-requested vision.md edit and sign-off | 22:15:38Z - 22:19:30Z | 13 | 28 | 3,678 | 23,785 | 988,796 |
| Full verify, pre-open, PR description, PR open | 22:19:30Z - 23:15:11Z | 16 | 32 | 5,494 | 18,864 | 1,560,398 |
| Bot review wait after the PR opened | 23:15:11Z - 01:19:37Z | 8 | 16 | 1,586 | 9,212 | 901,322 |
| Total | | 204 | 412 | 83,436 | 388,748 | 35,561,851 |

All messages are from `claude-opus-5-5`. The stage totals match the per-session totals: 158 messages in `9a9caaec` and 46 in `a61758ee` before the cutoff.

## Subagent tokens by review run

Every subagent ran at spawn depth 1, in its own fresh context, launched by the first coordinating session.

| Run | Agents | Messages | Input | Output | Cache creation | Cache read |
|---|---|---|---|---|---|---|
| Pre-code testing review | 1 (`claude-sonnet-5-5`) | 11 | 22 | 6,238 | 68,908 | 703,787 |
| Security run 1 | 3 | 32 | 64 | 14,680 | 195,853 | 1,860,817 |
| Security run 2 | 3 | 31 | 62 | 14,398 | 199,612 | 1,784,443 |
| Security run 3 | 3 | 30 | 60 | 13,619 | 193,540 | 1,657,371 |
| Security run 4 | 3 | 35 | 70 | 15,924 | 219,213 | 2,086,896 |
| Code run 1 | 3 | 111 | 222 | 54,085 | 270,185 | 8,706,923 |
| Code run 2 | 3 | 94 | 188 | 40,136 | 263,334 | 7,073,813 |
| Code run 3 | 3 | 98 | 196 | 42,335 | 279,481 | 7,605,800 |
| Code run 4 | 3 | 113 | 226 | 47,036 | 261,654 | 8,785,744 |
| Total | 25 | 555 | 1,110 | 248,451 | 1,951,780 | 40,265,594 |

Review subagents ran on `claude-opus-5-5`. In each run, two were the group's Claude reviewers, and the third stood in for the first Codex slot, whose report was relayed.

## Review rounds

Both groups used the 4-round cap. No run completed, since the second Codex slot in each group had no model, so each run ended when the group's next run started or when the maintainer signed off at 22:19:29Z.

| Run | Head | Commits | Started | Last report | Verdicts (Approve / Request changes) |
|---|---|---|---|---|---|
| Security 1 | 972105ab | 1 | 21:25:03Z | 21:26:32Z | 3 / 0 |
| Security 2 | e01975a3 | 2 | 21:32:59Z | 21:34:08Z | 3 / 0 |
| Security 3 | 5a762e43 | 3 | 21:34:28Z | 21:35:26Z | 3 / 0 |
| Security 4 | bd0e87e3 | 4 | 21:38:58Z | 21:40:20Z | 3 / 0 |
| Code 1 | 972105ab | 1 | 21:26:36Z | 21:31:10Z | 0 / 3 |
| Code 2 | 5a762e43 | 3 | 21:35:34Z | 21:38:24Z | 1 / 2 |
| Code 3 | bd0e87e3 | 4 | 21:40:21Z | 21:43:32Z | 2 / 1 |
| Code 4 | 83424f6d | 5 | 21:43:42Z | 21:48:16Z | 1 / 2 |

The pre-code testing review ran once and left one MINOR finding open (`testing-review.md`, TR-001).

## Corrective iterations

1. Five commits after the first answered review findings: e01975a3, 5a762e43, bd0e87e3, 83424f6d, and 4816ad67. Each one is the fix for the run before it, as their messages say.
2. One commit came from a maintainer request after the review cap: c4a073c9, a one-row correction in `vision.md`. The maintainer chose to sign off on it rather than run another review.
3. No commit came from a bot review on the PR. Codex's GitHub review of c4a073c9 completed with no findings, and CodeRabbit didn't review because of its rate limit.

The code group's last round still had 2 reviewers requesting changes when the cap ended the review. This summary doesn't classify which findings were legitimate re-review and which were unnecessary iteration, since that needs the retrospective's attribution procedure (#1088).

## Missing measurements

1. The coordinating session on `main` that wrote the handoff and created the worktree (`99b8ea7d`). It ran from 20:27Z to 00:49Z and coordinated other work too, and its transcript doesn't separate #1080's share. Its tokens and time are left out rather than apportioned.
2. Codex CLI reviewer usage. Codex was out of credits and Copilot was over quota, so no Codex reviewer ran. Two prompt events at 21:25:39Z name sessions `efaefc8b` and `e58f73be`, which have no local transcript, so whatever they consumed is unknown.
3. Codex's and CodeRabbit's reviews on GitHub. Neither host reports usage to the repository.
4. Active effort and the maintainer's attention. The transcripts show when messages were sent, not how long anyone was working, so the waits in the elapsed-time table can't be split into idle and active time.
5. Cost in money. The transcripts carry token counts, not prices, and no price is applied here.
6. Time per subagent. Each transcript has first and last timestamps, but the subagents in a run worked in parallel with each other and with the coordinating agent, so this summary gives each run's start and last report instead.
7. The cost of collecting this summary, which falls after the measurement interval.
