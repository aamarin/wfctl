Trace missed acceptance criteria from brainstorm to PR and have the agent flag gaps early

## User problem

The maintainer repeatedly has to reopen the source issue and compare each acceptance criterion with the proposed delivery. Have the agent do that comparison itself and surface only the gaps, consequences and decisions by default.

## Investigation

Trace #1212 / PR #1276 and #1181 / PR #1257 through the issue, brainstorm, plan, tasks, verification and PR. Identify the first point where each obligation was missed, changed, lost supporting evidence or was correctly disclosed but left unresolved. Distinguish a planning omission from an intentional partial delivery. Record unknowns where artifacts are unavailable.

In #1276 the PR explicitly reported that the live two-worktree approval steps had run on earlier code. The full suite passed. The question is when the workflow should have surfaced the need to rerun those steps and whether the closing claim was justified.

## How the four issues fit together

```mermaid
flowchart TD
    A["#1278 · Trace each acceptance criterion"] --> B["#1147 · What did this delivery prove?"]
    A -->|Live work required| C["#1320 · Who owns the rollout and verification?"]
    B -->|Delivery evidence| D["#1286 · What remains across deliveries?"]
    C -->|Open actions or verified results| D
```

The arrows show where evidence goes. The work can proceed in parallel.

Flag any criterion that needs live evidence during planning. Link the owner and the expected proof while the implementation is still in progress.

[Assess the delivery (#1147)](https://github.com/aamarin/wfctl/issues/1147) · [Track rollout and verification (#1320)](https://github.com/aamarin/wfctl/issues/1320) · [Show remaining work (#1286)](https://github.com/aamarin/wfctl/issues/1286)

## Acceptance criteria

- [ ] Document the earliest observable gap in each case and which existing workflow step could have caught it. Check #1183 and #1147 for existing coverage before proposing changes.
- [ ] Before implementation, have the agent compare the original issue and agreed changes directly with planned work and verification. Flag any omitted criterion even if every planned task has a test. Account for criteria added later.
- [ ] Have the agent complete available checks within its authority and identify exactly what remains when blocked. Keep unresolved requirements visible even when CI passes or a follow-up exists.
- [ ] Default to a brief count and exceptions with practical consequences and next actions. Make supporting evidence available on demand.
- [ ] Demonstrate with a criterion missing from the plan, the stale approval evidence from #1276, and a fully covered delivery. Verify that the first two surface without a maintainer prompting the agent and the last needs no lengthy report.

Reuse the existing planning and review flows. Coordinate final assessment and PR wording with #1147 to avoid duplicate reviews.

