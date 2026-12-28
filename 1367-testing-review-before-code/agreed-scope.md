Implement stops on an unreviewed test plan when the plan review has an exception

## Goal

When the plan review has an exception (using `wfctl step none plan.plan-review`), wfctl refuses to start implementation until a testing review of the current test plan is recorded. The agent can run that testing review on its own, without the plan review, and the command's instructions say the same thing `wfctl status --json` reports.

## Context

Currently, the exception for the plan review lets implementation start on a test plan nobody reviewed. State 1 of the `Assessment` check in `wfctl/agents/commands/speckit.implement.md` says to go on when `FEATURE_DIR/exceptions/plan.plan-review.md` exists, and to report that the plan has no testing review. The accepted `pre-code-testing-review` record allows this, as item 3 of the stops that rely on the agent.

On 2026-12-22, reviewing round 001 of #1298, the maintainer decided that an exception for the plan review must not waive or satisfy the testing review. The two reviews share a `/plan-review` run, but their requirements are independent. #1298 applies that rule to the readiness list: the `testing review` entry in `wfctl status --json` now reads `needs-run` beside the exception, with a reason naming `/plan-review`.

This means the readiness list and the implement step disagree. The list says the testing review is still required, while the implement instructions tell the agent to start writing code without one. An agent under auto-approve follows the implement instructions, so the testing review is skipped in practice. On the spec route, the only command that runs the testing review is `/plan-review`, so a person who skipped the plan review has no way to complete the testing review alone.

## Visualization

No drawing: one condition in one gate, and a drawing would repeat the Context.

## Scope

In scope:

1. A check in wfctl that refuses the start of implementation while the plan review has an exception and no testing review names the current planned part. The rule is visible in files the work already writes, so it's a check rather than guidance (`a-rule-is-expressed-as-a-check`).
2. A way to run the testing review on its own on the spec route when the plan review has an exception, such as running the `testing-review` skill's pre-code mode directly. It writes the same `testing-review.md` and `Assessment` section that `/plan-review` writes, and wfctl reads them the same way.
3. The `Assessment` check in `speckit.implement.md`, states 1 and 2, so that an exception for the plan review no longer lets the agent go on, and the command names the standalone testing review.
4. An amendment to `pre-code-testing-review` that replaces item 3 of the stops that rely on the agent with the new check, and adds the standalone route to its Decision.

Out of scope:

1. A separate exception or waiver for the testing review. The maintainer ruled that out without their explicit approval.
2. The no-reviewer case, which #1065 already covers.

Depends on #1298 merging, since that PR adds the readiness list entry this issue matches.

## Decisions and constraints

Verified: `speckit.implement.md` states 1 and 2 go on when `exceptions/plan.plan-review.md` exists (branch `1298-finding-judgment`, 2026-12-22).
Verified: `pre-code-testing-review` lists "`speckit.implement` goes on past an unreviewed plan when an agent recorded `wfctl step none plan.plan-review`" as a stop that relies on the agent (`docs/architecture/pre-code-testing-review.md`, 2026-12-22).
Verified: the maintainer's rule, given on 2026-12-22 for #1298, says a plan-review exception must not satisfy a testing-review requirement, and that no testing-review waiver is added without their approval.

The maintainer decided on 2026-12-22 that wfctl's CLI enforces the stop before implementation, and that the testing review can be completed on its own when the plan review is skipped. The record is on `main`, so its amendment waits for the maintainer.

## Acceptance criteria

- [ ] With `exceptions/plan.plan-review.md` present and no `Reviewed` line naming the current planned part, wfctl refuses the start of implementation and names the standalone testing review. Verified by a test in `tests/` that crosses the exception with a missing, stale, and current testing review.
- [ ] With the plan review skipped, running the testing review on its own records a `Reviewed` line, the `testing review` entry in `wfctl status --json` reads `current`, and implementation starts. Verified by a test and a walkthrough.
- [ ] `speckit.implement.md` and `pre-code-testing-review` no longer let implementation go on past an unreviewed test plan when the plan review has an exception, and the record's `Log` has the amendment. Verified by `wfctl arch check` and a walkthrough.

## References

- #1298: the readiness list change and the maintainer's decision.
- #1065: the related no-reviewer case, which stays there.
- `docs/architecture/pre-code-testing-review.md`: the record to amend.

