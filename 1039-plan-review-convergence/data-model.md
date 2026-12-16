# Data model: Plan review converges on a sufficient plan

No stored state is added. These are the shapes the change writes into existing files.

## Finding (in `plan-review.md`)

The eight existing fields, plus one optional field:

| Field | Values | Written by |
| --- | --- | --- |
| `Repeats` | the most recent earlier finding ID of the same family, as `- Repeats: PR-NNN`, with an optional #871 family name in parentheses | the agent reviewer |

`references/report-format.md` defines which findings form a family and how its `fixed` findings are counted, and `plan.md §Design 1.1` gives that text. This file doesn't restate it.

## Handoff entry (under `## In Flight` in `session-summary.md`)

| Form | Counts at | Holds the pass |
| --- | --- | --- |
| `rejected: plan review <feature> <ID> "<title>" at plan.md <identity>: <check>` (#1174) | the named identity only | a BLOCKER only |
| `stands: plan review <feature> <ID> "<title>": <who, where>` (#1174) | any identity | a BLOCKER only |
| `deferred: plan review <feature> <ID> "<title>" to #<n>` (new) | any identity | never |

## Reassessment (in `plan.md`)

```markdown
## Reassessment

### PR-002

1. Intended outcome and binding decisions: …
2. Failure mechanism: …
3. Earlier corrections and their shared assumption: PR-002, PR-005 …
4. Alternatives and the choice: …
5. Verification obligations affected: …

Choice: continue | redesign | escalate
```

## State transitions for one MAJOR

```
undecided ──fix──────► (plan.md edited) ──next review──► fixed | undecided
undecided ──defer────► deferred line + issue          (pass done, no round; skipped from then on)
undecided ──reject───► rejected line at identity      (pass done, no round)
undecided ──ask──────► user answers ──► one of the three above
                       (unanswered: an item in "Open for the maintainer", which the
                        next review grades BLOCKER until the plan records the answer)
rejected ──plan.md changes──► line no longer counts ──► undecided again
```

## Maintainer decision (in `plan.md`)

An item under "Open for the maintainer" names the finding or choice, what the maintainer decides, and, once answered, who answered and where. For a security finding, the item names only the finding ID, since `plan.md` is pushed to `specs-trunk`. The reviewer grades an item with no answer a BLOCKER. wfctl reads the BLOCKER count from `plan-review.md` on disk, so the hold outlasts the session.
