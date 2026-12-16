# Data model: stage attribution in wfctl measure

## Record changes (`measurement-records.jsonl`, format `measure-records 2`)

| Kind | Field | Type | Source | Absent in older records |
| --- | --- | --- | --- | --- |
| event | `seconds` | int or float | raw `seconds` on `verify` | the outcome's `seconds` is null |
| event | `tasks_total`, `tasks_incomplete` | int, 0 or more | raw fields on `start` and `resume`, from `tasks.md` | rule 8 declines |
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
| `reason` | set only when `basis` is `unattributed`: `no-step-event`, `no-activity-evidence`, `no-evidence-after-review`, `concurrent-sessions`, `run-never-completed`, `pass-findings-not-recorded`, `conflicting-evidence` |
| `rule` | the name of the rule that gave the label, for tests and the comparison, not written to the summary |

Position maps the step of the last `start` or `resume` at or before the call: a planning step from `_PLANNING_STEPS` gives `planning`, `implement` gives `implementation`, `review` gives `review`, `pre-open` and `complete` give themselves, any other step gives `implementation`, and none gives `unknown`.

## Working state (in memory, per branch)

The `attribute` function builds these as local values from the records each time it runs. There is no `Context` object.

| Name | What it holds |
| --- | --- |
| `steps` | the `start` and `resume` events with a step, as (instant, step), sorted by instant |
| `runs` | each review run with a start time |
| run windows | each run's window, from its start to its completion. A run that never completed ends at the next run start in its group, a sign-off, or a `start` or `resume` |
| correction windows | each completed run's window, from its completion to the next `review-start`, a sign-off, or a `start` or `resume` for `pre-open` or `complete`. It's correction when the run's reports sum to at least one finding or a `Corrects` commit falls inside |
| pass windows | each finished plan or testing pass made at a planning step, from the pass's time to the next finished pass, a `review-start`, a sign-off, or a `start` or `resume` for another step. It's correction when a plan pass's counts sum to more than zero, and unknown when the pass states no counts (FR-004b) |
| `spans` | per window, each coordinator session's first and last call inside it |
| `fixes` | the committing call IDs matched to exactly one `Corrects` commit. The commit falls at or after the call and no later than the first sign the session moved on: its next call, the next step event, or for a session's last call, the next coordinator call of any session |
| `writers` | the `(session, subagent)` pairs that wrote a review pass |
| `review_began` | the earliest run start or `review-start` event, or none |

Building them changes no record (FR-017).

## Summary values

| Key | What it holds |
| --- | --- |
| `agent_effort` | the delivery's coordinator turn shares plus its subagent call shares, in seconds, inferred. A subagent's first call, and its first call after a prompt in its session, take no share, so the figure is a lower bound (FR-020) |

## Rule order

1. `report_link`, 2. `pass_writer`, 3. `reviewer_description`, 4. `verification_command`, 5. `fix_commit`, 6. `run_window`, 7. `correction_window`, 8. `task_counts` (only with the proposed record), 9. `subagent_coordinator`, 10. `pipeline_position`.

Rule 9 needs the coordinator's label, so `attribute` labels coordinator calls first and subagent calls second.
