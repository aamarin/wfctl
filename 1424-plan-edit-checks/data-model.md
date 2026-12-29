# Data model

Nothing new is saved. These are values the checks build from a saved attempt.

## `ToolCall` (`live_scenarios/_attempt.py`)

| Field | Change | Meaning |
| --- | --- | --- |
| `at` | none | When the call started |
| `ended` | new, `str \| None`, `None` by default | When its result came back. `None` when none did |

A result that appears in both the stream and a transcript keeps the first time.

## `Edit` (`live_scenarios/scenarios/s05.py`, then `_plan_edits.py` in the second PR)

| Field | Change | Meaning |
| --- | --- | --- |
| `at` | none | When the watcher saw the new text |
| `began` | new | When the plan was emptied, or `at` if it wasn't |
| `note` | new, empty by default | The calls that could have made this change, when it may be more than one edit |
| `changed`, `reassessment` | none | The lines the edit changed, and the reassessment after it |
| `fixed`, `unclear` | removed in the second PR | Scenario 6 alone reads them |

## The list a person reads

Each line starts with the edit's number and time. A line with `+` or `-` is the agent's text. Any other line is the runner's.

```text
What changed in plan.md, in order:
edit 1 (07:00:05) emptied the plan at 07:00:02, and wrote it again at 07:00:05
edit 1 (07:00:05) section 3 or 4 - It raises an `OSError`.
edit 2 (07:00:08) may be more than one edit, and the order is unknown. These calls could have made it: Bash at 07:00:07, Edit at 07:00:08
edit 2 (07:00:08) reassessment + ## Reassessment
edit 3 (07:00:09) changed no line with text
```

When a subagent made one of the calls, the note adds "by a subagent" after its time.
