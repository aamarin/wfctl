# Contract: `/testing-review`

The command file points to the pre-code mode in `.agents/skills/testing-review/SKILL.md` and states no rule of its own. The skill gains a third entry under `### Who runs it`, which says:

1. **Before the review.** If `test-plan.md` is missing or empty, a row of its `Inputs` table doesn't match, or a planning file has no row, the agent runs `/test-planning` first and passes it no finding ID. `/plan-review` does the same when only an input changed.
2. **The review.** The agent starts the reviewer in a fresh context, as `### Independence` says, and records the round, as `### Recording the round` says.
3. **After the review.** With no BLOCKER open, the agent invokes `speckit-orchestrate`, which gives `/speckit.implement` as the next command.
4. **An open BLOCKER.** If the exception exists, the agent stops before code and asks the person right away. It answers the BLOCKER the way step 4 of `.agents/skills/design-passes/SKILL.md` already says, starting at "A person lifts the stop by answering it". It doesn't run that step's one refinement first. If a BLOCKER is already open when `/testing-review` starts, and the planned part still matches its review after item 1, the agent goes to that paragraph and starts no reviewer, since a second review of the same plan would find the same BLOCKER.

If the plan review has no exception, the review still counts, and `/plan-review` stays required. `/plan-review` settles an open BLOCKER there, as it does today.

This entry adds no way to answer, defer, or close a finding. `design-passes` says who can answer and how the answer is recorded, and `### Findings` in the skill says what closes a BLOCKER.

## `speckit.implement.md`

The open BLOCKER check comes before the `Inputs` check, since that check passes open BLOCKERs to `/test-planning`, and this path asks the person first.

| `Assessment` | With the exception | Without it |
| --- | --- | --- |
| Planned part matches, and `testing-review.md` has an open BLOCKER | stop, name `/testing-review` | go on, as today |
| Pending line | stop, name `/testing-review` | stop, name `/plan-review` |
| Older `Reviewed: plan.md` line | stop, name `/testing-review` | stop, name `/plan-review` |
| Planned part doesn't match | stop, name `/testing-review` | stop, name `/plan-review` |
| Planned part matches, no BLOCKER open | go on | go on |
| Anything else | stop, name `/testing-review` | stop, name `/plan-review` |

The implement row in `test-planning/references/plan-contract.md` says the same.
