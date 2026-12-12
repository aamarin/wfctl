# Contract: the test plan's `Implementation` section

This is the shape `plan-contract.md` gains as its eleventh section. wfctl's code doesn't parse it. The implementing agent writes it, and the post-code testing reviewer and the maintainer read it.

## Placement and ownership

- `Implementation` is the last `##` section, after `Open clarifications`, so the ten existing sections keep their order and positions.
- `/plan-review` adds a missing `Assessment` section before `Open clarifications`, not at the end, so it never lands after `Implementation`.
- The implementing agent fills it in. The planning agent writes only its pending line on a new plan and never removes it, and the assessor never writes it.
- Until implement starts, it reads "Pending: implementation hasn't started."
- A sub-feature from decompose writes only the rows for the cases it delivers, and stores the spec folder before the next wave starts.

## Shape

The section opens with a `Coverage` line, then two `###` subsections, `Case evidence` and `Gaps`, each holding one table. The example below shows the line and the two tables, without the heading lines:

```text
Coverage: branch, `uv run pytest --cov=wfctl --cov-branch` on the tests below, read against the lines this branch changes

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_status.py::test_stale_plan_stops_implement | failed at a1b2c3d: `AssertionError: 'stale' not in '...'`; passes at 9f8e7d6 |
| C2 | tests/test_plan.py::test_inputs_rehash | reused, unchanged; passes at 9f8e7d6 |
| C3 | tests/test_plan.py::test_inputs_rehash_marks_issue | reused, changed for O4: expected `ok` became `stale`; passes at 9f8e7d6 |
| C4 | tests/test_cli.py::test_help_lists_new_flag | can't fail before: shows behavior the change preserves; passes at 9f8e7d6 |
| C5 | walkthrough: drop a task, run analyze | ran at 9f8e7d6: analyze reported one HIGH finding for O1 |

| Gap | Where | Disposition |
| --- | --- | --- |
| G1 | wfctl/_plan.py:88, the branch where the issue lookup times out | supplemental case C9 |
| G2 | wfctl/_plan.py:120, `else` after an exhaustive match | no test: unreachable, the caller validates the route first (wfctl/_plan.py:40) |
| G3 | wfctl/_plan.py:140, unknown family name in the policy | escalated as E3 |
```

## Rules

1. Every case in the plan's `Cases` gets a row in `Case evidence`, by its id. A case the agent couldn't write gets a row saying why, and the obligation goes to `Escalations`.
2. `Fails before` means "expected to fail on the code before the change": a regression, or a new case for added or fixed behavior. For each such case, `Evidence` names the commit where the test was committed failing and the failure line, which is an assertion about the behavior. A failure from a missing import, an undefined name, a missing file, or a broken fixture isn't evidence; the agent adds a stub that exists and is wrong, and reruns.
3. A new case for behavior the change preserves says "can't fail before" and why.
4. A reused test is `unchanged` or `changed for <obligation>` with the old and new expectation. With no obligation that states the new value, the agent escalates instead of editing.
5. Every row names the commit it last passed at.
6. `Gaps` lists every uncovered decision in the changed lines, each with exactly one disposition: `supplemental case <id>`, `no test: <reason>`, or `escalated as <E id>`. With none, the table is replaced by "The analysis ran and found no uncovered decision in the changed lines."
7. The `Coverage` line says which kind of coverage was read (branch or line) and the command, or "none: no coverage tool; decisions read from the diff".
8. The agent never writes `accepted risk`, `adequate`, or any verdict on its own tests here.
9. If the branch's history is rewritten after a row is recorded, such as by a rebase or an amend, the agent reruns each affected test at its new commit and records the new ids. After a squash merge, a reader finds the branch's commits through the PR, such as GitHub's `refs/pull/<n>/head`.
10. Rows are written as each test is committed. The section is complete before `wfctl step complete implement` on the spec route, and before step 6 of the design passes hands off on the no-spec route.
