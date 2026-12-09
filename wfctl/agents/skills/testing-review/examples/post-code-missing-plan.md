This report is illustrative. It reviews a change whose spec folder has no
`test-plan.md`, so the reviewer has no obligations to judge the tests
against. The commit id is made up for the example, and a real report writes
the full id the command prints.

## Testing review: 3-retry-on-timeout

Reviewed: 8c9d0e1f2a3b
Plan: none: no test-plan.md
Policy: docs/architecture/testing-policy.md
Verification: light pass at 8c9d0e1f2a3b

| Obligation | Status | Evidence | Finding |
| --- | --- | --- | --- |

### Requirements and risk coverage

The spec folder `wfctl feature-paths` prints holds no `test-plan.md`, so no
obligation traces any source. The issue states two behaviors, a retry after
a timeout and a limit of three retries, and nothing in the plan's place says
which test shows either one.

### Plan fulfillment

With no plan, there are no obligations to give a status. The run's commits
add `tests/test_client.py::test_a_timeout_is_retried`, and no plan says what
it is meant to show.

### Structural coverage

There is no `Coverage` line or `Gaps` table to check against the changed
lines. No percentage threshold applies, since the accepted policy sets none.

### Defect detection

There are no `Fails before` claims to judge without a plan.

No mutation or exploration evidence was recorded.

### Findings

BLOCKER  test-plan.md — the spec folder has no test plan, so nothing says what the tests must show → run `/test-planning`, then record the cases under `Implementation`

Verdict: Request changes (no test plan)
