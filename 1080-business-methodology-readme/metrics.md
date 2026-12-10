# Metrics for 1080-business-methodology-readme

These measurements were recovered after the work, for the #1062 pilot and the #1038 analysis. Nobody enrolled the branch before it started, and no `pilot-1062.md` entries were written during the review runs, so this is a baseline rather than a prospective measurement. Every value comes from a Claude Code transcript, a wfctl record, or git. A value no record holds is `unknown`, and nothing is estimated.

- Delivery: #1080, PR #1115, no-spec route, auto-approve on.
- Measurement interval: 2026-12-09T21:19:48Z, when the worktree session started, to 2026-12-10T01:19:37Z, when the maintainer asked for these measurements. Extracting them falls outside the interval.
- wfctl 0.32.0, skills bundle `6e52978e8133`, installed 2026-12-09T21:19Z, the same for the `base` and `claude` layers. Trunk `wfctl.json` `47c31662a48c`.
- Models: `claude-opus-5-5` for the main agent and every review subagent, `claude-sonnet-5-5` for the pre-code testing review.

## How these were extracted

1. Transcripts. The worktree has two main-agent sessions: `9a9caaec`, from 21:19:48Z to 21:49:16Z, and `a61758ee`, from 21:49:18Z on. The context restart hook started the second one after the first reached 304,447 tokens. The first session launched all 25 subagents, at spawn depth 1.
2. Transcript-measured tokens. Claude Code writes one transcript line per content block and repeats the message's usage on each line, so each assistant message is counted once, keyed by its message ID. Synthetic messages are skipped. One counted message is one model call.
3. Harness totals. Each subagent's completion notice carries the harness's own `subagent_tokens`, `tool_uses`, and `duration_ms`. Two notices were repeated, so they're counted once per agent. These totals include cache reads, so they aren't comparable with any single column of the transcript tables.
4. wfctl records: the branch's `events.jsonl`, each review run's `run.json`, the reports' severity and `Verdict` lines, and the reports' modification times.
5. Git: commit times, and `git log -S` to find the commit that added each sentence a later run flagged.

The stage boundaries are commit times, wfctl events, and the maintainer's prompt times, and each one is named in the table. The extraction scripts stay local because they contain private paths.

## Tokens

| Stage | Window (UTC) | Who | Calls | Input | Output | Cache reads | Cache writes |
|---|---|---|---|---|---|---|---|
| Implement: draft, test plan | 21:19:48 - 21:24:36, first commit | main agent | 41 | 84 | 27,100 | 4,638,882 | 132,471 |
| Implement: pre-code testing review | 21:21:28 - 21:22:32 | 1 subagent | 11 | 22 | 6,238 | 703,787 | 68,908 |
| Review: 8 runs, 5 fix commits | 21:24:36 - 21:48:30, last fix commit | main agent | 106 | 212 | 38,925 | 23,589,666 | 141,308 |
| Review: security runs 1 - 4 | 21:25:03 - 21:40:20 | 12 subagents | 128 | 256 | 58,621 | 7,389,527 | 808,218 |
| Review: code runs 1 - 4 | 21:26:36 - 21:48:16 | 12 subagents | 416 | 832 | 183,592 | 32,172,280 | 1,074,654 |
| Handoff and automatic restart | 21:48:30 - 21:49:25, `start` event | main agent | 12 | 24 | 4,445 | 3,379,472 | 56,994 |
| Session start, verify confirmed | 21:49:25 - 22:15:38, maintainer's first prompt | main agent | 8 | 16 | 2,208 | 503,315 | 6,114 |
| Maintainer's vision.md edit and sign-off | 22:15:38 - 22:19:30, `review-sign-off` event | main agent | 13 | 28 | 3,678 | 988,796 | 23,785 |
| Full verify, pre-open, PR description, PR open | 22:19:30 - 23:15:11, `pr-create` event | main agent | 16 | 32 | 5,494 | 1,560,398 | 18,864 |
| Bot review wait after the PR opened | 23:15:11 - 01:19:37 | main agent | 8 | 16 | 1,586 | 901,322 | 9,212 |
| Total | | | 759 | 1,522 | 331,887 | 75,827,445 | 2,340,528 |

The main agent made 204 calls in total: 158 in `9a9caaec` and 46 in `a61758ee` before the cutoff. Its stage rows add up to those session totals.

### Harness totals per subagent

| Run | Agents | Tokens (harness total) | Range per agent | Tool uses | Longest agent |
|---|---|---|---|---|---|
| Pre-code testing review | 1 | 82,807 | 82,807 | 23 | 64 s |
| Security run 1 | 3 | 236,889 | 73,575 - 81,748 | 34 | 70 s |
| Security run 2 | 3 | 240,682 | 72,618 - 86,186 | 31 | 56 s |
| Security run 3 | 3 | 234,392 | 67,450 - 87,493 | 31 | 58 s |
| Security run 4 | 3 | 260,431 | 81,620 - 94,755 | 39 | 70 s |
| Code run 1 | 3 | 312,624 | 102,293 - 105,608 | 115 | 258 s |
| Code run 2 | 3 | 304,962 | 96,604 - 106,390 | 98 | 165 s |
| Code run 3 | 3 | 321,196 | 101,386 - 112,369 | 106 | 182 s |
| Code run 4 | 3 | 302,991 | 76,509 - 117,289 | 117 | 262 s |
| Total | 25 | 2,296,974 | | 594 | |

The harness reports no total for the main agent, so the main agent's harness total is `unknown`.

## Time

| Interval | Elapsed |
|---|---|
| Session start to PR open, 21:19:48 - 23:15:11 | 1h 55m 23s |
| Drafting to first commit | 4m 48s |
| Review loop, first run to last fix commit, 21:25:03 - 21:48:30 | 23m 27s |
| Waiting on the maintainer, all prompts | 65m 21s |
| PR open to the end of the interval, waiting on bot reviews | 2h 04m 26s |

Two waits make up most of the maintainer time. The sign-off question waited 17m 56s, from 21:57:42 to 22:15:38, and the question about opening the PR waited 43m 44s, from 22:31:18 to 23:15:02. Six short exchanges took the remaining 3m 41s.

Verification ran 3 full passes to completion: 566.7 s at 972105ab, marked inconclusive, 533.1 s at 4816ad67, and 645.1 s at c4a073c9. A light pass at c4a073c9 took 1.0 s. A fourth full pass at 4816ad67 was stopped by the agent once the earlier pass's record was found, and it left no record.

The maintainer's active time is `unknown`, since the transcripts record when messages were sent, not when anyone was working.

## Review panel

Both groups ran 4 rounds, the cap. Each run had 2 Claude reviewers, 1 Claude stand-in for the first Codex slot, relayed, and 1 empty Codex slot, since Codex was out of credits and Copilot over its monthly quota. No run completed. Each run ended when the group's next run started, or at the maintainer's sign-off at 22:19:29Z.

| Run | Head | Commits | Security verdicts | Code verdicts | Code findings (warning / nit) |
|---|---|---|---|---|---|
| 1 | 972105ab | 1 | 3 Approve | 3 Request changes | 13 / 17 |
| 2 | e01975a3 (security) / 5a762e43 (code) | 2 / 3 | 3 Approve | 2 Request changes, 1 Approve | 3 / 9 |
| 3 | 5a762e43 (security) / bd0e87e3 (code) | 3 / 4 | 3 Approve | 1 Request changes, 2 Approve | 1 / 11 |
| 4 | bd0e87e3 (security) / 83424f6d (code) | 4 / 5 | 3 Approve | 2 Request changes, 1 Approve | 2 / 10 |

Counts are per report, so a finding two reviewers raised counts twice. No report had a blocker. The security group raised no findings, and s2's run 2 note about auto-approve led to 5a762e43. The pre-code testing review ran once and left one MINOR finding open (TR-001 in `testing-review.md`).

Findings weren't merged across reports, so the number of distinct findings is `unknown`, and so is a per-finding disposition for runs 1 - 3. The main agent's messages say every run 1 finding was applied in e01975a3. Run 4's dispositions can be read from 4816ad67 and the current text:

1. Applied in 4816ad67: the testing strategy claimed to start from stakeholders (c1), "a budget never waives" ignoring the round cap (c3), "Only you can accept a risk" (c1), and the Limits item that left out other Claude Code modes (c3).
2. Kept on purpose: "#1062 is piloting it" (c2, c3). The maintainer's decision on #1055 started the pilot, so 4816ad67 rewrote the other sentence that called #1062 planned.
3. Declined: the 972105ab commit message lacks the exemption line (c2). The PR description carries the claim instead.
4. Fixed later by the maintainer's request: the vision.md tracker row (c1), in c4a073c9.
5. Left by the maintainer's decision: the vision.md "nothing bought off the shelf" line (c1).
6. Left open and not filed: the drawing's maintainer band and three bands against five parties (c3; also code runs 2 and 3), "before it proposes a fix" (c3), example step 7 reading as if every PR needs a sign-off (c1), and two README lines that give accepting and signing off to the maintainer alone (c1).

## Corrective iterations

Five commits fixed review findings: e01975a3, 5a762e43, bd0e87e3, 83424f6d, and 4816ad67. A sixth, c4a073c9, came from the maintainer after the review cap.

### Defects introduced by earlier fixes

| Introduced by | Defect | Found by | Resolved |
|---|---|---|---|
| e01975a3 | "The plan and tasks put first what the risk says" claims a mechanism that doesn't ship | code run 3, c3 (warning) | 83424f6d |
| e01975a3 | Calling the feedback loop "planned" by its dashes made the dashed, shipped test-plan edges look planned too | code run 2, c2 and c3 | bd0e87e3, solid edges and a legend |
| e01975a3 | "#1062 is piloting it" against "All three are planned work" for the same issue | code runs 3 and 4 | 4816ad67 |
| e01975a3 | A new vision.md line ran 112 columns | code run 2, c1 | bd0e87e3 |
| e01975a3, bd0e87e3 | The vision.md method row no longer matched the prose they changed | code run 3, c2 and c3 | 83424f6d |
| 5a762e43 | The agent's sign-off condition was looser than the code | code run 2, c3 | incomplete in bd0e87e3, flagged again in code run 3 by c2 and c3, fixed in 83424f6d |
| 5a762e43 | The auto-approve exception reached the README list but not the drawing | code runs 2, 3, and 4 | open |

One more run 3 finding said the drawing's dashes break the drawing convention, which gives dashes the meaning "a value read later". Its disposition is `unknown`.

### Defects the early runs missed

Two claims from the first commit, 972105ab, survived three code runs and were caught only in run 4: the testing strategy starting from stakeholders, and "a budget never waives a safeguard". The Limits item about which person-only commands the guard refuses was text already on `main`, and code run 2 found it.

### Fixes no reviewer read

Security run 4 reviewed bd0e87e3, so 83424f6d, 4816ad67, and c4a073c9 had no security run. Code run 4 reviewed 83424f6d, so 4816ad67 and c4a073c9 had no code run. The maintainer's sign-off through c4a073c9 covers all of them.

## Human interventions

1. The maintainer typed no prompt during the first session, which ran unattended under auto-approve from the handoff written on `main`.
2. In the second session the maintainer sent 8 prompts before the cutoff. They chose to fix the vision.md tracker row and leave the "nothing bought off the shelf" line, said Gerrit is a code review tool rather than a tracker, waived a review of the one-row edit, signed off at c4a073c9, approved opening the PR, and asked for review comments to be addressed.
3. The agent asked before two outward actions: the sign-off, which wfctl requires from a person, and opening the PR.

## Bots on the PR

Codex's GitHub review of c4a073c9 completed with no findings. CodeRabbit didn't review, because of its free-tier rate limit. Neither produced a corrective iteration.

## Missing evidence

1. The main-checkout session `99b8ea7d`, which wrote the handoff and created the worktree. It ran from 20:27Z to 00:49Z and coordinated other work, and only 37 of its 1,007 transcript lines mention #1080. Its tokens and time for #1080 are `unknown` rather than apportioned.
2. Codex CLI reviewers. No Codex reviewer ran. Two prompt events at 21:25:39Z name sessions `efaefc8b` and `e58f73be`, which have no local transcript, so their usage is `unknown`.
3. Codex's and CodeRabbit's GitHub reviews. Neither host reports usage, so it's `unknown`.
4. The maintainer's active time, and the main agent's harness total: `unknown`.
5. Cost in money: `unknown`. The transcripts carry token counts, not prices.
6. The number of distinct findings and the per-finding dispositions for runs 1 - 3: `unknown`, since the reports weren't merged and the main agent recorded its dispositions only in summary.
7. The cost of collecting these measurements, which falls after the interval: `unknown`.
