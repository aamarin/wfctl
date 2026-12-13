# Data model: Delivery measurement

## Records file

`measurement-records.jsonl`. The first line is `{"format": "measure-records 2", "skipped": {…}}`. Every other line is one record with `kind`, `id`, `ts`, and `source`. Every stored time is UTC, with a time of day and ending in `Z`, as every source wfctl reads writes it. A source time in any other form isn't stored. A log line holding one counts as unreadable, an event holding one is left out, and a review run's start or end time becomes `null`.

A collection merges by `(kind, id)`: a newer read of the same identity replaces the record, and a record no source returns any more is kept. A line that can't be parsed is kept as it is, warns, and makes totals `partial`. An agent log that's empty or has no readable call makes its values `unavailable`. A log with some readable calls and some unreadable lines makes its values `partial` (FR-008).

| Kind | Identity | Other fields |
| --- | --- | --- |
| `enrollment` | source and start | `start` (null means from the first record), `end` (null while open), `source`: `label` or `recovery`. Where intervals overlap, a call counts once, under `label` |
| `extraction` | cutoff | extractor and rules versions, installed skills per layer |
| `call` | message ID, or record UUID | session, role, subagent, turn, model, requested model, four token counts, stage flags, review group, run, slot, `pass` (the identity of its `review-pass`, or null) |
| `prompt` | the log entry's UUID, so a forked session's copy counts once | sender, origin, wait seconds, turn |
| `compaction` | a summary's UUID, or session and time for a model-call record | recorded, model, four token counts or null, and `sessions` when a fork copied it |
| `final-context` | subagent | tokens |
| `host` | agent and version | |
| `install` | session, time, version | source, never a path |
| `event` | time, name, and a digest of the kept fields | only listed fields: step, group, run, head, verify kind, outcome, duration, restart flag |
| `review-run` | group and run | base, head, commits, started, completed, replaced, reason, from-fixes, method, reviewers |
| `review-report` | group, run, slot | relayed, verdict, counts by severity |
| `scan-section` | section time and its order among that time | verdict, reason, from-fixes, a digest of the reviewed inputs, counts by severity |
| `review-pass` | type (`plan` or `testing`) and the reviewer's subagent ID, or the section's timestamp when no reviewer is linked | recorded or unrecorded, inputs, verdict, counts by severity, reason, from-fixes, method |
| `commit` | hash | time |
| `artifact` | name and blob ID | a file name such as `plan.md`, never a path |

## Added to a review run's `run.json`

| Field | Value |
| --- | --- |
| `reason` | `first`, `correction`, `changed-input`, `asked`, `other`, or absent |
| `from_fixes` | how many of the previous run's findings earlier fixes caused, 0 or more, or absent |
| `method` | wfctl version, skill bundle hash, trunk `wfctl.json` blob ID |

A run written before this has none of them, and each reads `unavailable`.

A plan review section gets two optional lines, `- Reason: <value>` and `- From fixes: <n>`. A value that isn't allowed reads `unavailable`.

`from_fixes` is stated on a run and reported on the run before it. A branch's last run has no next run, so its value is `unavailable`.

## Summary

`measurement.json`, computed from the records alone:

- `schema`, `rules`, `extractor`, `branch`, `head`
- `intervals`: start, end, cutoff, source
- `records`: file name, format, sha256
- `identity`: agents, models (observed, requested, changes, reviewer mismatches), skills, trunk config
- `values`: name to `{value, unit, availability, attribution, source, reason}`
- `reviews`: one entry per iteration: type, group, run, why due, reason, method, reviewers, tokens, seconds, findings, from-fixes, commits after, how it ended
- `outcome`: verify results, verdicts, sign-offs, PR opened
- `unavailable`: each missing value with its reason
- `digest`: over everything except the time written

A reader refuses a `schema` it doesn't know.
