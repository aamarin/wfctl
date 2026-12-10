# Metrics for 1108-architecture-model-research

This is a recovery sample for #1062, collected after the work and not measured as it ran. #1108 wasn't enrolled in measurement before or during the delivery, so nothing here was collected prospectively. Each value is marked by source, as `1062-convention.md` asks: `[tool]` for a value read from a transcript, a wfctl record, or git, `[agent]` for a value the agent states, and `unknown` with the reason where no record holds it. Nothing is estimated.

## Sources and method

- Transcripts: the three Claude Code sessions in this worktree's project folder (`293323b1`, `2971e212`, `8b39d3a5`) and their 27 subagent transcripts [tool]. No other transcript covers the work. Five sessions outside this worktree mention the branch, and each belongs to another issue's worktree or the main checkout [tool].
- wfctl records: the branch's `events.jsonl`, the eight `run.json` files and 24 reports under `reviews/`, and `verify.json` [tool].
- Git: the branch's reflog and commit times [tool].
- Extraction: `extract-1108.py` beside this file (`1108-extract v1`, sha256 prefix `4792269ec4e5`), adapted from #1101's `tok3.py`. It counts each assistant message once by message ID, keeping the last usage record, so a streamed message isn't counted twice. It assigns each message to a stage by its own timestamp, so a session spanning two stages splits between them. Raw transcripts stay local.
- Interval: worktree creation at 2026-12-09T21:18:29Z to the extraction run, which read transcript records up to 2026-12-10T01:19:36Z [tool].

## Stages

The stage boundaries come from `events.jsonl` [tool]:

| Stage | Start | End | Elapsed |
| --- | --- | --- | --- |
| Research and pilot (implement) | 21:18:39 `start` | 22:32:18 `resume review` | 1 h 14 min |
| Code review, rounds 1 - 4, then the wait for sign-off | 22:32:18 | 23:14:33 `review-sign-off` | 42 min |
| Full verify | 23:14:33 | 23:34:22 | 20 min |
| Pre-open and opening the PR | 23:34:22 | 23:35:40 (PR #1117 created) | 1 min |
| After the PR opened | 23:35:40 | 01:19:36 | extraction cutoff |

The review stage holds two parts. The eight review runs took 15 minutes, from the first `review-start` at 22:32:24 to the last light verify at 22:47:24. Then the branch waited 27 minutes for the person's sign-off, from the handoff at 22:47:35 to the user's prompt at 23:14:27 [tool].

The full verify ran twice. The first run failed on two tests that read another branch's half-written plan, and the second passed with no change to the branch. That failure is #1118 [tool].

Active effort apart from waiting is unknown, except for the sign-off wait above (the transcripts don't record when a person is at the prompt).

## Tokens

All coordinating sessions ran `claude-opus-5-5`, and every subagent ran `claude-sonnet-5-5`, as recorded on each message [tool].

| Stage | Who | Calls | Input | Output | Cache reads | Cache writes |
| --- | --- | --- | --- | --- | --- | --- |
| Before `wfctl start` | coordinating | 2 | 4 | 199 | 77,699 | 38,701 |
| Research and pilot | coordinating | 128 | 264 | 96,229 | 24,080,601 | 285,884 |
| Research and pilot | 3 research subagents | 36 | 74 | 29,032 | 1,920,868 | 162,493 |
| Code review | coordinating | 110 | 224 | 60,381 | 19,150,186 | 232,654 |
| Code review | 12 security reviewers | 84 | 168 | 42,365 | 4,167,099 | 642,267 |
| Code review | 12 code reviewers | 124 | 248 | 88,744 | 7,881,919 | 866,572 |
| Full verify | coordinating | 11 | 26 | 1,930 | 749,254 | 11,548 |
| Pre-open and PR | coordinating | 14 | 32 | 6,337 | 1,393,391 | 56,779 |
| After the PR opened | coordinating | 37 | 74 | 15,278 | 5,647,401 | 197,447 |
| Coordinating total | | 302 | 624 | 180,354 | 51,098,532 | 823,013 |
| Subagent total | | 244 | 490 | 160,141 | 13,969,886 | 1,671,332 |
| Total | | 546 | 1,114 | 340,495 | 65,068,418 | 2,494,345 |

The "After the PR opened" row covers the issue filing for #1118, the lint fix in 2fc3a41, and the first 10 calls of this collection (20 input, 6,104 output, 1,619,968 cache reads, and 166,249 cache writes) [tool]. The rest of this collection ran after the cutoff and isn't counted.

The evaluation scan's finding 9 quotes 62,762, 69,968, and 80,255 tokens for the three research subagents. Those are the harness's per-agent totals, a different measure from the categories above, so the two aren't comparable [tool].

## Review rounds

Each group ran 4 rounds, the cap. In every run, slot 1 and 2 were Claude, slot 3 was a Claude stand-in for Codex, and slot 4 (Codex) was empty, since Codex was out of credits and Copilot out of its monthly quota [tool for the roster, agent for the reason]. No run completed, since slot 4 never reported, so no run has a `completed_at` [tool]. The person signed off through 367aeec at 23:14:33 [tool].

| Run | Head | Commits | Security verdicts | Code verdicts | Code findings (warning / nit) | Reviewer tokens, output (security / code) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 3ef9db6 | 3 | 3 Approve | 2 Request changes, 1 Approve | 6 / 7 | 12,366 / 24,319 |
| 2 | 7488299 | 4 | 3 Approve | 3 Approve | 2 / 12 | 9,743 / 27,321 |
| 3 | 6db95ea | 5 | 3 Approve | 1 Request changes, 2 Approve | 1 / 7 | 10,808 / 22,139 |
| 4 | cd64924 | 6 | 3 Approve | 3 Approve | 1 / 3 | 9,448 / 14,965 |

Findings are counted per report from lines that open with a severity, so a finding two reviewers raised counts twice. Merged-duplicate counts and the disposition of each finding are unknown (no wfctl record holds the disposition table, and the branch's handoff lists only the rejected findings). The security group reported no findings. Each reviewer subagent ran for 23 - 93 seconds, from its first message to its last [tool].

## Corrective iterations

1. Review fixes: four commits answered review findings, 7488299, 6db95ea, cd64924, and 367aeec, one after each round [tool]. The last one, 367aeec, was covered by the sign-off and reviewed by no group.
2. Verify reruns: one full verify rerun, caused by #1118 and not by the branch [tool].
3. After the PR opened: CI's `lint` job failed on five ambiguous variable names in the pilot scripts, since CI runs ruff over the whole repository and `wfctl verify` checks only `wfctl/` and `tests/`. 2fc3a41 fixes it. At the cutoff it was committed and light-verified, not reviewed, and not pushed [tool].
4. Session restarts: two automatic restarts on context size, at 22:22 and 22:47 [tool].

## Missing measurements

1. Codex and Copilot usage: none ran, so there is nothing to measure.
2. Active effort apart from waiting: unknown (no record of when a person is at the prompt), except the 27-minute sign-off wait.
3. Merged-duplicate finding counts and dispositions: unknown, as above.
4. The work before the worktree existed, such as drafting #1108 and its handoff: outside this interval, so not counted.
5. This collection's own cost after the cutoff: not counted.
