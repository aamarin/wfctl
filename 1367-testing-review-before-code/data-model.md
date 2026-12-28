# Data model: Implementation waits for a testing review

Nothing new is stored. wfctl works out every value below each time it reads status.

## TestingHold

A named tuple in `_evidence.py`, held by `Evidence.testing_hold`. It is `None` when nothing holds.

| Field | Type | Meaning |
| --- | --- | --- |
| `reason` | `str` | Why the step is held |
| `command` | `str` | `/testing-review` or `/test-planning` |
| `approval` | `str \| None` | What a person does to clear the hold, or `None` when the agent can clear it |
| `plan` | `str \| None` | The planned part's identity now, or `None` with no plan |

## When it is set

wfctl reads the hold only when both of these are true:

1. `exceptions/plan.plan-review.md` is recorded for the branch's spec folder.
2. `tasks_open` is true and `uncopied_record` is false.

The first row that matches sets it. If none does, it's `None`.

| State | `reason` | `command` | `approval` |
| --- | --- | --- | --- |
| No `test-plan.md`, or an empty one | `TESTING_NO_PLAN` | `/test-planning` | `None` |
| No `Reviewed` line for a planned part | `TESTING_UNCOVERED` | `/testing-review` | `None` |
| `Reviewed` line with another identity | `TESTING_STALE` | `/testing-review` | `None` |
| `testing-review.md` is missing, or `read_findings` refuses it | `TESTING_UNREADABLE` | `/testing-review` | `None` |
| `read_findings` returns a BLOCKER with status `open` | names each one | `/testing-review` | `answer <ids> in testing-review.md` |

Rows 2 and 3 come from `_testing_review_check`, and rows 4 and 5 from `read_findings` in `wfctl/evidence/_rounds.py`, which already parses this report.

## Fields added to existing types

| Type | Field | Set by | Read by |
| --- | --- | --- | --- |
| `Assessment` | `command: str \| None = None` | the `implement` reader | `_infer_steps` |
| `_PipelineStep` | `hold_command: str \| None = None` | `_infer_steps`, cleared by `_apply_block_hold` | both callers of `next_step_content` |

`approval` already exists on both types, and `_derive_attention` already reports it as kind `approval`. `hold_command` isn't added to the status payload, since `next_command` already carries it.

## States

```
no plan ──/test-planning──► unreviewed ──/testing-review──► reviewed ──no BLOCKER open──► implement
                                ▲                            │    │                          │
                                │                BLOCKER open│    └◄── reviewer closes it    │
                                │                            ▼                               │
                                │                     waits on a person                      │
                                └───────────── plan refined while a task is open ◄───────────┘
```
