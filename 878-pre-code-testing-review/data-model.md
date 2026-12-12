# Data model: Pre-code testing review

All entities are Markdown in the spec folder. wfctl's code reads none of them.

## Testing review report (`testing-review.md`)

Written by the testing reviewer, replaced whole on each run.

| Part | Content | Rule |
| --- | --- | --- |
| Title | `# Testing review: <plan title>` | |
| `## Reviewed inputs` | `\| Input \| Identity \| Role \|` rows | One row per input read; `test-plan.md (planned part)` always; `absent` for a looked-for file not found |
| `## Review scope` | mode (`pre-code`), route, depth, review type (`first` or `re-review`), whether the reviewer had a fresh context, and the rubric parts run | A shallower depth than the plan's is a finding, not a scope choice |
| `## Findings` | one block per finding | IDs `TR-001` up, never reused |
| `## Disagreements` | where the reviewer and the plan's stated reasoning differ without a finding | Optional |

## Finding

| Field | Values |
| --- | --- |
| ID | `TR-NNN` |
| Priority | `BLOCKER`, `MAJOR`, `MINOR`, with the plan review's priority tests |
| Status | `open`, `fixed` |
| About | an obligation (`O3`), a case (`C2`), a family (`P2`), an escalation (`E1`), or a plan section |
| Evidence | the plan's text and the source's text, each with its location |
| Why it matters | what would go untested or be tested against an invented rule |
| Response | the smallest change to the plan that would close it |
| Decides | for an unstated outcome or an exemption outside policy, the person who decides |

State: a finding is `open` when first written and `fixed` when a later run finds
its evidence no longer holds. A fixed finding keeps its block.

## Planned part

The text of `test-plan.md` before the first line equal to `## Assessment`,
`## Open clarifications`, or `## Implementation`. Identity:

```bash
cat <FEATURE_DIR>/test-plan.md | sed -e '/^## Assessment$/,$d' -e '/^## Open clarifications$/,$d' -e '/^## Implementation$/,$d' | git hash-object --stdin
```

## Assessment section

| State | Text |
| --- | --- |
| Spec route, not reviewed | `Pending: plan review hasn't assessed this plan yet.` |
| No-spec route, not reviewed | `Pending: the testing review hasn't assessed this plan yet.` |
| Reviewed, no open finding | `Verdict: adequate`, then the `Reviewed` line |
| Reviewed, open findings | `Verdict: gaps`, a bullet per open `TR` finding, then the `Reviewed` line |
| Reviewed before this feature | `Reviewed: plan.md <id> on <timestamp>`, naming no planned part; read as not yet assessed by a testing review |
| Stale | any reviewed state whose `Reviewed` identity differs from the planned part now; a reader recomputes it, and the text doesn't change until the next review |

Transitions: pending → reviewed by the testing reviewer, on both routes. Reviewed → stale by a refinement above
`## Assessment`. Stale → reviewed by the next review. The planning agent makes
no transition.
