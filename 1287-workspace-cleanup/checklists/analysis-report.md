# Analysis report: #1287 workspace cleanup

Read: spec.md, plan.md, tasks.md, test-plan.md, and the three records design.md lists.

| ID | Pass | Severity | Location | Summary | Outcome |
| --- | --- | --- | --- | --- | --- |
| G1 | G · Design-record contradiction | CRITICAL | tasks.md T026, plan.md PR-003 | The hook measured only branches whose issue has the `measure` label, while the accepted record `removal-hook-measures-branch.md` has the hook run `wfctl measure`, which measures every branch | Fixed |
| C1 | C · Underspecification | MEDIUM | spec.md Edge Cases | The plan keeps a worktree whose spec folder is inside it, and the spec never named that case | Fixed |
| C2 | C · Underspecification | LOW | tasks.md T004 | Nothing said the cleanup never lists the checkout it runs from as "remove" | Fixed |

- **G1** Record: `docs/architecture/removal-hook-measures-branch.md` (accepted). Decision: "The removal hook (`wfctl hook worktree-remove`) runs `wfctl measure` for the branch before it stores the spec folder". Task: "using `collect_if_enrolled` (plan.md PR-003)". `wfctl measure` calls `evidence.collect` with no label check (wfctl/cli.py:1844).

Requirement-to-task coverage: 21 of 21 requirements (FR-014 by the reused test C16), and 29 of 29 obligations, every planned one tagged on a task. Every test-plan input matches its recorded id.

## Next actions

No finding stands. Proceed to /speckit.decompose. The plan.md edit makes the plan review stale, so the pipeline may run one more plan review first.

Remediation: settled
