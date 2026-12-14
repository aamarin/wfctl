# Data model: stage attribution in wfctl measure

## Record changes (`measurement-records.jsonl`, format `measure-records 2`)

| Kind | Field | Type | Source | Absent in older records |
| --- | --- | --- | --- | --- |
| event | `seconds` | int or float | raw `seconds` on `verify` | the outcome's `seconds` is null |
| event | `step` | str, trimmed | the leading step name of the raw `step` | the next merge trims a stored step, with or without the event log, and the record keeps its ID |
| commit | `corrects` | bool | `%(trailers:key=Corrects,valueonly)` not empty | rule 5 declines, and the correction window needs a finding |
| call | `measurement` | bool | the call's own commands only | older records keep the turn-wide value until the next collection re-reads the log |

A field that's present but of the wrong type is dropped by the reader, as `_EVENT_FIELDS` does today.

## Label (in memory, per call)

| Field | Values |
| --- | --- |
| `position` | `planning`, `implementation`, `review`, `pre-open`, `complete`, `unknown` |
| `activity` | `planning`, `implementation`, `review`, `correction`, `verification`, `unattributed` |
| `basis` | `recorded`, `inferred`, `unattributed` |
| `reason` | set only when `basis` is `unattributed`: `no-step-event`, `no-activity-evidence`, `no-evidence-after-review`, `concurrent-sessions`, `run-never-completed` |
| `rule` | the name of the rule that gave the label, for tests and the comparison, not written to the summary |

Position maps the step of the last `start` or `resume` at or before the call: a planning step from `_PLANNING_STEPS` gives `planning`, `implement` gives `implementation`, `review` gives `review`, `pre-open` and `complete` give themselves, any other step gives `implementation`, and none gives `unknown`.

## Context (in memory, per branch)

| Field | What it holds |
| --- | --- |
| `steps` | the `start` and `resume` events with a step, sorted by instant |
| `runs` | each review run with a start time: group, run, start, completion or none, and the sum of its reports' severities |
| `windows` | each run's review window, from start to completion or, for a run never completed, to the next review start, sign-off, or step event |
| `corrections` | each correction window, from a completed run to the next review start, sign-off, or `start` or `resume` for `pre-open` or `complete`, with whether the run found anything and whether a `Corrects` commit falls inside |
| `spans` | per window, each coordinator session's first and last call inside it |
| `fix_calls` | the call IDs matched to exactly one `Corrects` commit |
| `writers` | the `(session, subagent)` pairs that wrote a review pass |
| `first_review` | the earliest run start, or none |

`Context` is built once from the records and never changes them (FR-017).

## Rule order

1. `report_link`, 2. `pass_writer`, 3. `reviewer_description`, 4. `verification_command`, 5. `fix_commit`, 6. `run_window`, 7. `correction_window`, 8. `task_counts` (only with the proposed record), 9. `subagent_coordinator`, 10. `pipeline_position`.

Rule 9 needs the coordinator's label, so `attribute` labels coordinator calls first and subagent calls second.
