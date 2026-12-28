# Contract: the hold in status

## `wfctl status --json`

The payload's shape and version don't change. While the hold stands:

| Field | The agent can clear it | A BLOCKER is open |
| --- | --- | --- |
| `current` | `implement` | `implement` |
| `next_command` | `/testing-review` or `/test-planning` | `/testing-review` |
| `auto` | `true` | `false` |
| `attention` | `null`, unless something else needs a person | kind `approval`, step `implement`, with a detail naming each open BLOCKER |
| `steps[implement].state` | `in_progress` | `in_progress` |
| `steps[implement].reason` | the hold's reason | the hold's reason |
| `steps[implement].annotation` | the task count, two spaces, and the reason | the same |
| `checks["testing review"].state` | `needs-run`, or `current` when only the report can't be read | `current` |

The `testing review` entry says whether a review names the current plan. The hold also reads what that review left open, so the entry can read `current` while the hold stands.

## Reasons

```
no test plan to review; run `/test-planning`
no testing review recorded, and waiving the plan review doesn't cover it; run `/testing-review`
the test plan changed since its testing review
can't read the findings in testing-review.md; run `/testing-review`
the testing review left a BLOCKER open: TR-001, TR-004
```

The `attention` detail for the last one reads `answer TR-001, TR-004 in testing-review.md`.

The readiness entry keeps its own reason when the plan is missing, since the entry describes the review and not the plan.

## `next-step.md`

`wfctl next` and `wfctl resume` write the same command and `auto` value, with the reason on the `why:` line.

## Order

A host block on `implement` comes first and routes as it does today. The hold comes next. With neither, the step routes to `/speckit.implement`.
