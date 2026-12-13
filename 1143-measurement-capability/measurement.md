# Measurement of 1143-measurement-capability through PR #1164

From 2026-12-11T22:38:00Z to 2026-12-13T17:00:12Z, delivering this branch took 3,179 Claude Code model calls, 2,213,743 output tokens, and 11h 31m of agent time. It ran 24 code and security review runs and 5 passes each of plan review and testing review. These figures leave out the Codex and PR bot reviewers, whose usage is unavailable.

The checkpoint is commit `4eb0f9f7` with [PR #1164](https://github.com/aamarin/wfctl/pull/1164) open and not merged. The pipeline showed every step done. All required CI checks on that commit had passed when read at 17:02Z, after the cutoff. If more engineering happens before merge, this file is out of date until it's measured again.

The earlier baseline, from the start of work to 2026-12-12T13:33:00Z, is kept in [`measurement-baseline-2026-12-12.md`](measurement-baseline-2026-12-12.md) with its records. This measurement includes that period, so don't add the two together.

## Method

1. The extractor is `docs/architecture/scans/1062-measure.py`, version `1062-measure 2`, unmodified, in recovery mode with no model call. The branch was never labeled `measure`, so the interval was chosen afterward.
2. The method follows [`1062-evaluation.md`](https://github.com/aamarin/wfctl/blob/main/docs/architecture/scans/1062-evaluation.md).
3. One adjustment was made to the input. The extractor marks a whole turn as measurement when a command names a measuring script. This branch built a command from that script, so development turns that read it were marked too. The flag was cleared on every call except turn 6 of session `d1de8885`, which produced the earlier baseline. Without this, delivery reads as 2,915 calls and 1,908,319 output tokens.
4. Review run counts, verdicts, and findings come from wfctl's run records and reports. The extractor doesn't read them.

## Tokens by stage

The token counts are what Claude Code recorded. The extractor's rules assign the stage, and nobody recorded it.

| Stage | Role | Calls | Input | Cache writes | Cache reads | Output |
| --- | --- | --- | --- | --- | --- | --- |
| Planning | Coordinator | 346 | 740 | 2,528,149 | 52,672,882 | 272,466 |
| Implementation | Coordinator | 241 | 494 | 491,612 | 43,814,252 | 113,935 |
| Implementation | Subagents | 6 | 12 | 87,985 | 347,719 | 3,814 |
| Verification | Coordinator | 222 | 452 | 442,530 | 44,228,160 | 235,498 |
| Verification | Subagents | 12 | 24 | 25,200 | 1,431,986 | 11,628 |
| Review | Coordinator | 858 | 1,750 | 2,507,254 | 143,772,310 | 309,066 |
| Review | Subagents | 789 | 1,582 | 5,617,790 | 70,288,786 | 762,133 |
| Correction | Coordinator | 132 | 268 | 180,851 | 25,750,172 | 122,987 |
| Correction | Subagents | 571 | 1,144 | 2,460,951 | 50,310,012 | 382,078 |
| Unattributed | Coordinator | 2 | 4 | 44,899 | 79,323 | 138 |
| Delivery total | | 3,179 | 6,470 | 14,387,221 | 432,695,602 | 2,213,743 |
| Compaction, counted apart | | 3 | 14,574 | 1,037 | 841,372 | 18,181 |

The correction subagent row is mostly review. 16 Claude subagents stood in for Codex reviewers, and the extractor doesn't recognize their descriptions as reviews. They account for 497 calls and 347,938 output tokens. Counted as review, review subagents are 1,286 calls and 1,110,071 output tokens, and correction subagents are 74 calls and 34,140 output tokens.

## Tokens by model and role

Delivery only, without compaction.

| Model | Role | Calls | Input | Cache writes | Cache reads | Output |
| --- | --- | --- | --- | --- | --- | --- |
| `claude-opus-5-5` | Coordinator | 1,186 | 2,410 | 2,609,360 | 212,039,541 | 539,844 |
| `claude-opus-5-5` | Subagents | 940 | 1,882 | 3,968,830 | 85,284,720 | 628,292 |
| `claude-sonnet-5-5` | Coordinator | 615 | 1,298 | 3,585,935 | 98,277,558 | 514,246 |
| `claude-sonnet-5-5` | Subagents | 438 | 880 | 4,223,096 | 37,093,783 | 531,361 |

## Reviews by type

| Review | Runs or passes | Claude subagents | Calls | Cache writes | Cache reads | Output |
| --- | --- | --- | --- | --- | --- | --- |
| Security | 15 runs | 38, of which 8 stood in for Codex | 531 | 3,548,476 | 38,834,424 | 312,908 |
| Code | 9 runs | 26, of which 8 stood in for Codex | 730 | 3,019,025 | 70,950,422 | 575,581 |
| Plan | 5 passes | 5 | 64 | 852,956 | 8,042,951 | 154,600 |
| Testing, before code | 5 passes | 5 | 47 | 683,484 | 4,202,987 | 112,750 |
| Clarify | 1 | none | not separated | | | |
| Analyze | 1 | none | not separated | | | |

The coordinator's work to start and reconcile reviews is in the review stage above and isn't split by type. One other subagent, a refactor triage, isn't a review.

The security and code runs had 96 reviewer slots, 48 assigned to Claude and 48 to Codex. Of the Codex slots, Codex wrote 12 reports, a Claude stand-in wrote 16, and 20 have no report.

## Code and security runs

Each run after the first in its group was triggered by commits its group hadn't reviewed. The Commits column counts them. "Findings as written" counts severity labels in the reports by pattern. A problem found by several reviewers is counted once for each, and the findings weren't deduplicated or checked for this measurement.

| Run | Started (UTC) | Commits | Reports | Approve | Request changes | Findings as written | Ended |
| --- | --- | --- | --- | --- | --- | --- | --- |
| security 1 | 12-12 21:46 | 36 | 4 of 4 | 4 | 0 | none matched | completed 22:12 |
| security 2 | 12-12 22:15 | 3 | 4 of 4 | 4 | 0 | none matched | completed 22:18 |
| code 1 | 12-12 22:18 | 39 | 4 of 4 | 0 | 4 | 4 BLOCKER, 20 WARNING, 16 NIT | completed 22:30 |
| security 3 | 12-12 22:41 | 5 | 4 of 4 | 4 | 0 | none matched | completed 22:44 |
| code 2 | 12-12 22:44 | 5 | 4 of 4 | 0 | 4 | 4 BLOCKER, 13 WARNING, 13 NIT, 7 High, 3 Medium | completed 22:52 |
| security 4 | 12-12 22:58 | 3 | 4 of 4 | 4 | 0 | none matched | completed 23:02 |
| code 3 | 12-12 23:03 | 5 | 4 of 4 | 0 | 4 | 1 BLOCKER, 6 WARNING, 9 NIT | completed 23:13 |
| code 4 | 12-12 23:18 | 2 | 4 of 4 | 0 | 4 | 11 WARNING, 11 NIT | completed 23:24 |
| security 5 | 12-13 03:52 | 11 | 4 of 4 | 2 | 2 | 3 Medium | completed 03:55 |
| security 6 | 12-13 04:28 | 2 | 4 of 4 | 2 | 2 | 2 Medium | completed 04:31 |
| security 7 | 12-13 04:34 | 2 | 4 of 4 | 0 | 4 | 3 Low | completed 04:37 |
| security 8 | 12-13 04:39 | 2 | 2 of 4 | 2 | 0 | none matched | signed off 04:45 |
| code 5 | 12-13 04:47 | 13 | 2 of 4 | 0 | 2 | 1 BLOCKER, 4 WARNING, 8 NIT | replaced by run 6 |
| security 9 | 12-13 05:24 | 7 | 2 of 4 | 2 | 0 | none matched | replaced by run 10 |
| security 10 | 12-13 05:31 | 9 | 2 of 4 | 2 | 0 | none matched | replaced by run 11 |
| code 6 | 12-13 05:33 | 20 | 2 of 4 | 0 | 2 | 1 BLOCKER, 5 WARNING, 4 NIT | replaced by run 7 |
| security 11 | 12-13 05:42 | 11 | 2 of 4 | 2 | 0 | none matched | signed off 11:50 |
| code 7 | 12-13 05:44 | 22 | 2 of 4 | 1 | 1 | 5 WARNING, 9 NIT | signed off 11:50 |
| security 12 | 12-13 14:10 | 14 | 4 of 4 | 2 | 2 | 2 Medium | completed 14:12 |
| code 8 | 12-13 14:14 | 27 | 4 of 4 | 0 | 4 | 5 BLOCKER, 7 WARNING, 3 NIT | completed 14:19 |
| security 13 | 12-13 14:39 | 4 | 4 of 4 | 1 | 3 | 1 Low | completed 14:41 |
| code 9 | 12-13 14:42 | 3 | 2 of 4 | 1 | 1 | 7 WARNING, 3 NIT | signed off 15:25 |
| security 14 | 12-13 15:23 | 4 | 2 of 4 | 2 | 0 | none matched | signed off 15:25 |
| security 15 | 12-13 16:16 | 6 | 2 of 4 | 2 | 0 | none matched | signed off 16:26 |

wfctl recorded 14 completed runs out of 24. The other 10 ended at a sign-off or were replaced by a later run. The user signed off 6 times, and the agent didn't sign off at the round cap.

## Planning reviews

| Plan review pass | Started (UTC) | Verdict | Open blockers | Open major | Open minor | Blockers fixed so far |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 12-12 13:00 | unsatisfied | 10 | 18 | 5 | 0 |
| 2 | 12-12 13:08 | unsatisfied | 4 | 22 | 7 | 8 |
| 3 | 12-12 13:15 | unsatisfied | 7 | 27 | 7 | 12 |
| 4 | 12-12 17:51 | unsatisfied | 1 | 31 | 7 | 19 |
| 5 | 12-12 18:22 | satisfied | 0 | 37 | 8 | 20 |

Each later pass followed edits made to fix the blockers from the one before. The testing review ran 5 times, and only its latest report is kept, so earlier testing verdicts and finding counts are unavailable here. Clarify and analyze each ran once, both satisfied.

## PR review threads

At the checkpoint, CodeRabbit had opened 9 threads on PR #1164, 6 of them unresolved. Codex had opened 3, all unresolved. Neither reviewer's usage is available.

## Verification and commits

1. Light verify ran 19 times, with 15 passes and 4 failures.
2. Full verify ran 5 times, with 2 passes and 3 failures.
3. The branch has 88 commits, 52 of them after the first code or security run.

## People and time

| Measure | Value |
| --- | --- |
| Agent time on delivery | 11h 31m 35s |
| Waiting on the person | 30h 33m 14s, across 86 of 89 prompts |
| Longest waits | 6h 39m, 5h 53m, 4h 12m |
| Prompts from a person | 89 |
| Prompts from hooks | 66 |
| Idle until a hook prompted | 58s |

Agent time runs from each prompt to the agent's last call before the next one, and includes tool runs and permission prompts. Waiting includes sleep and reading, so it isn't the person's effort. The extractor inferred the sender of 36 of the 155 prompts.

Decisions from the person that changed the approach, after the earlier baseline:

1. Turned auto-approve back on to finish planning and implement.
2. Asked, before another review group, whether the fixes were repairing bugs the branch had itself introduced.
3. Changed what the spec promises to compare, to match what can be run without an API key.
4. Skipped the threat model pass and ran a further security round.
5. Ran some review rounds with Claude reviewers only.
6. Asked for two reviews from first principles of the design and plan, rather than of the latest commits.
7. Approved keeping the duplicate-record rule in the merge step over changing how records are stored.

## Session continuity and skills

1. 19 sessions and 75 subagents. wfctl restarted the session 18 times.
2. 3 compactions, all with recorded usage.
3. Claude Code 2.1.346 and wfctl 0.32.0 throughout.
4. The skills came from the working copy and were reinstalled 20 times in 8 groups, between 12-12 18:49 and 12-13 15:52.
5. The installed bundle was `dd3347565ab9` from 12-12T23:30Z. The earlier baseline records `3fad2d0c08a6` in the `claude` layer before 12-12T13:33Z. The bundles installed between those two times are unavailable.

## Measurement overhead

Kept out of every delivery figure above.

| What | Calls | Input | Cache writes | Cache reads | Output |
| --- | --- | --- | --- | --- | --- |
| Producing the earlier baseline | 26 | 56 | 139,910 | 3,715,614 | 30,857 |
| This measurement, partway through | 14 | 30 | 115,929 | 1,970,476 | 20,444 |

The first row is a whole turn, which also did some analyze work, and it took 5m 17s of agent time. The second row is a lower bound, since building, writing, and storing this file continued after it was read. Design work on the measurement command itself is delivery, not overhead.

## Unavailable

These are unknown, not zero.

1. Usage of the 12 Codex reports and of the PR bot reviews.
2. The person's active effort.
3. Time and tokens per pipeline step inside planning.
4. Which fix caused which finding, which findings repeat across runs, and how each was resolved.
5. Testing review verdicts and finding counts before the last pass.
6. Skill bundles between the two hashes above.
7. Sessions outside this worktree, such as the one that wrote the first handoff.
8. Money.

The observed zeros are calls before the interval, records copied from a forked session, compactions without usage, and agent sign-offs.

## Records

1. `measurement-records.jsonl` holds the extractor's records up to the cutoff, with its own measurement flags unchanged. They hold counts, times, and flags, and no message text.
2. `measurement-events.jsonl` holds the wfctl events up to the cutoff that the extractor reads, reduced to event names, times, steps, and review and verify results.
3. Usage digest: `1ac49792a3c84c555eca1388105707e51e6c6508255ac05092d9c480daa8dd1f`. It's the same with and without the flag adjustment.

To reproduce the tables, clear `measurement` on the calls named in step 3 of Method, copy `measurement-events.jsonl` to `events.jsonl` in an empty folder, then run:

```bash
python3 docs/architecture/scans/1062-measure.py 1143-measurement-capability \
  --from-records <adjusted records> \
  --recover 2026-12-11T22:38:00Z 2026-12-13T17:00:12Z \
  --state-dir <that folder>
```

The extractor's reviewer slot counts also need the run records in the state directory, which aren't stored.
