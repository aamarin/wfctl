# Baseline measurement for 1143-measurement-capability

This branch built the design and plan for delivery measurement, and it stopped before implementation. From 2026-12-11T22:38:41Z to 2026-12-12T13:33:00Z it used 289 model calls and 377,219 output tokens, and the plan had not passed its review.

The maintainer said the session stopped because tokens ran out. No log records that. The logs show no activity from 13:32:21Z, after the last push, until "Continue" at 17:44:21Z, so this baseline ends at 13:33:00Z.

## How this was measured

1. The extractor is `docs/architecture/scans/1062-measure.py`, version `1062-measure 2`, run in recovery mode with no model call. Its digest is `251d6d5e043b95ef69803546e934dec327ee3f3e10f2c54b96e2f21c15fffa61`.
2. The records are in `measurement-records.jsonl`, up to 2026-12-12T18:23Z. They hold counts, times, and flags, and no message text.
3. The extractor marks a turn as "measurement" when a command names a measuring script. Design work on this branch read that script, so 121 design calls were marked. The tables below clear the flag. The records keep it.
4. The session that wrote the handoff before the branch existed ran elsewhere and isn't counted.

## Tokens

The counts are what Claude Code recorded. The stage is assigned by the extractor's rules.

| Stage | Role | Calls | Input | Cache writes | Cache reads | Output |
| --- | --- | --- | --- | --- | --- | --- |
| Planning | Coordinator | 212 | 450 | 1,598,493 | 33,292,939 | 178,438 |
| Review | Reviewer subagents | 69 | 140 | 919,963 | 7,871,833 | 176,992 |
| Verification | Coordinator | 6 | 12 | 45,183 | 1,212,678 | 21,651 |
| Unattributed | Coordinator | 2 | 4 | 44,899 | 79,323 | 138 |
| Total | | 289 | 606 | 2,608,538 | 42,456,773 | 377,219 |

"Planning" covers discovery, architecture, design, planning, and test planning. wfctl records the pipeline step only when a session starts or resumes, so these can't be separated reliably.

| Model | Role | Calls | Cache writes | Cache reads | Output |
| --- | --- | --- | --- | --- | --- |
| `claude-opus-5-5` | Coordinator | 21 | 124,546 | 2,033,592 | 6,380 |
| `claude-sonnet-5-5` | Coordinator | 199 | 1,564,029 | 32,551,348 | 193,847 |
| `claude-sonnet-5-5` | Reviewer subagents | 69 | 919,963 | 7,871,833 | 176,992 |

## Design and review iterations

The testing review and the plan review each ran three times. Each repeat followed edits made to fix the blockers from the round before.

| Review | Started (UTC) | Calls | Cache reads | Output | Plan review result |
| --- | --- | --- | --- | --- | --- |
| Testing 1 | 12:51 | 13 | 1,292,516 | 35,217 | |
| Plan 1 | 12:55 | 21 | 3,251,885 | 39,928 | Unsatisfied, 10 blockers open |
| Testing 2 | 13:02 | 7 | 518,227 | 19,857 | |
| Plan 2 | 13:04 | 13 | 1,452,089 | 30,447 | Unsatisfied, 4 blockers open |
| Testing 3 | 13:09 | 8 | 684,700 | 22,640 | |
| Plan 3 | 13:12 | 7 | 672,416 | 28,903 | Unsatisfied, 7 blockers open |

At the third testing review, the coordinator reported 6 new blockers, mostly from the fixes it had just made. After the third plan review, it reported that some of the 7 open blockers came from its own last fixes. Both are the agent's statements. No record links a finding to the fix that caused it.

wfctl recorded no review run for any of these, so it has no run records, verdict notes, or iteration numbers for them. The order above comes from the reviewers' transcripts.

## Human interventions

| Time (UTC) | What the maintainer did | Effect |
| --- | --- | --- |
| 12-11 23:30 | Narrowed #1143 to promoting the existing extractor, with constraints on reuse, privacy, and opt-in collection | Replaced the open design task in the handoff |
| 12-11 23:36, 12-12 03:04 | Asked what the agent's decisions rested on, and corrected words attributed to the maintainer | A process failure was raised and filed as an issue |
| 12-12 03:11 | Asked for research on storing state, spec, and measurement files | A research prompt |
| 12:05, 12:08 | Widened the purpose to evaluating the method itself, and separated agent usage from engineering activity | `measurement.json` kept apart from the call records |
| 12:17 to 12:22 | Sent three rounds of feedback on the proposal | Proposal rewritten |
| 12:25 | Approved the contract with conditions, such as collection that publishes nothing and recording requested and observed models | Contract version 2 and the records |
| 12:34 to 12:42 | Ranked measurements by whether they'd change a recommendation, and chose to record a count of defects introduced by fixes | Essential and secondary facts |
| 12:59 | Turned on auto-approve | wfctl turned it off after the third plan review |
| 13:31 | Asked for the branch and specs to be pushed | Spec files first saved to GitHub |

The logs hold 23 prompts from a person and 10 from hooks. Waiting on the person was 14h 04m across 20 prompts, which includes sleep and reading time. It isn't active effort. Agent time was 47m 48s.

## Session continuity and skills

1. Five sessions, with four restarts by wfctl and no compaction.
2. Six reviewer subagents.
3. Claude Code 2.1.346 and wfctl 0.32.0, with skill bundle `3fad2d0c08a6` in the `claude` layer from the start. The `base` and `codex` layers were reinstalled at 13:59:22Z, after the cutoff, so their earlier hash is unknown.

## State at the cutoff

Decisions waiting on the maintainer:

1. Whether removing the label stops automatic collection.
2. Whether a manual run still measures when the label history can't be read.
3. Whether a manual run after a recovered range also covers the rest of the branch.
4. Whether to fix the 7 blockers and run one more plan review.

Verification gaps:

1. No implementation and no test run.
2. The plan review was unsatisfied with 7 blockers open.
3. The testing review had 6 blockers, 16 major findings, and 2 minor findings open.
4. `tasks.md` wasn't written and analyze hadn't run.
5. The `measurement-evidence-kept-with-specs` record was proposed, not accepted.

## After the cutoff

This work came after the baseline and before the maintainer's request for it. It isn't in any figure above. It covers 13:33:00Z to 18:23:00Z, as the extractor counted it: 92 calls and 122,330 output tokens on delivery, with 13 more calls and 7,364 output tokens it marked as measurement. It included four reviews, a passing plan review, and `tasks.md`.

## Unavailable

1. The person's active effort.
2. Which fix caused which finding.
3. Time and tokens per pipeline step inside planning.
4. Why the session stopped, apart from the maintainer's statement.
