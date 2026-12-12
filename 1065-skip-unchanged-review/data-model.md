# Data model: Skip an unchanged plan review

The change adds no stored state. Its only entity is the mode table in section 1 of `wfctl/agents/commands/plan-review.md`, which maps a reading of the `plan-review` pass to a mode.

## Pass reading

Read from `wfctl status --json`: the `plan` step's `plan-review` sub-step, with its `state` and `annotation`.

| State | Annotation | Meaning |
| --- | --- | --- |
| `done` | none | The review matches `plan.md` with no open BLOCKER, or a sign-off accepted the current `plan.md` |
| `in_progress` or `done` | a scan annotation | The review ran, and its scan section is missing or short |
| `in_progress` | `N BLOCKER findings open` | The review matches `plan.md` and left BLOCKERs open |
| `in_progress` | none, or a staleness or missing-record annotation | No usable review of the current plan |

## Input check result

Computed by the command, never stored. It's one of:

1. **Unchanged**: every checked `## Reviewed inputs` row matches its file, the test plan's planned part matches `testing-review.md`, and no testing review is owed.
2. **Changed**: any checked row doesn't match, the planned part changed, or there's nothing to compare, because the report has no `## Reviewed inputs` table or no row left to check (FR-010).
3. **Testing review owed**: `testing-review.md` is missing, or the last `Testing adequacy` row reads `Deferred` because no reviewer could start.

The checked rows are every row except `plan.md`, `plan-review.plan.md`, `plan-review.md`, and `test-plan.md`.

## Mode transitions this change touches

| Reading | Input check | Arguments | Mode | Writes |
| --- | --- | --- | --- | --- |
| scan annotation | not run | any | scan | the scan section |
| `done`, no annotation | unchanged | any | none | nothing |
| `done`, no annotation | changed or testing review owed | any | review | report, plan copy, scan section, testing review |

Every `in_progress` row keeps its mode, and the `N BLOCKER findings open` rows keep running the input check.
