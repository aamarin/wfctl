Show what remains on an objective when one delivery merges and the parent stays open

## Goal

A maintainer can see what shipped, what remains unverified and what to work on next when several PRs contribute to one outcome. Decide which evidence the portfolio prototype can safely use for this distinction.

## Context

Part of #1157. The accepted worktree grouping calls a merged PR or closed issue Done. Reusing that rule for a capability would overstate progress. Conversely, counting only closed parent issues hides delivered behavior. #1147 evaluates one delivery. This question concerns what a reader sees across deliveries, including after the worktrees are removed.

## Visualization

| Historical case | What shipped | What the parent still needs at the audit date |
| --- | --- | --- |
| #1257 → #1181 | Shared questioning guidance | Human evaluation and normal-delivery pilot |
| #1258 → #1271 → #1190 | Correction counting and finding decisions | Deferred live evidence under #1245 |
| #1263 → #1270 → #1175 | Local report protection | Separately authorized private sync under #1261 |

## Scope

This issue asks for research and a recommendation. It doesn't approve code changes or new issues until the findings are reviewed.

Use these cases inside #1157's prototype comparison. Keep tracker state, worktree activity, delivery evidence and maintainer-approved objectives distinct. #1278, #1183 and #1147 own the upstream acceptance assessment. No second tracker, automatic prioritization, production UI, data store or runtime selection. No dependency on a deployed dashboard.

## Decisions and constraints

Verified from the linked PRs and issues on 2026-12-17. The worktree grouping and the portfolio answer different questions. The maintainer owns priorities and scope changes. Use one short comparison with these public examples and a synthetic control. Report unavailable evidence as unknown. Use no private reports or transcripts.

## Parent acceptance across deliveries

This issue owns the view across deliveries. #1278 traces criteria through planning and implementation. #1147 assesses each delivery against the approved scope from #1183. Reuse those assessments and link to their evidence. Keep the agreed spec in its existing store, even when no spec file appears in the application repo.

## How the four issues fit together

```mermaid
flowchart TD
    A["#1278 · Trace each acceptance criterion"] --> B["#1147 · What did this delivery prove?"]
    A -->|Live work required| C["#1320 · Who owns the rollout and verification?"]
    B -->|Delivery evidence| D["#1286 · What remains across deliveries?"]
    C -->|Open actions or verified results| D
```

The arrows show where evidence goes. The work can proceed in parallel.

Show what each PR proved alongside any remaining rollout work. For example, a merged migration can still need an operator to compare production totals.

[Trace criteria (#1278)](https://github.com/aamarin/wfctl/issues/1278) · [Assess the delivery (#1147)](https://github.com/aamarin/wfctl/issues/1147) · [Track rollout and verification (#1320)](https://github.com/aamarin/wfctl/issues/1320)

## Acceptance criteria

- [ ] Compare the merged/closed baseline with one proposed read-only outcome view on all three cases and a fully delivered control. A reader can identify delivered value, residual obligation, decision owner and next eligible action without counting PRs.
- [ ] Replay an approved exception, a deferred check later completed, a reopened issue and a missing evidence link. Keep the historical merge intact, distinguish an exception from a passing result, and avoid counting a parent and its delivery record twice.
- [ ] Demonstrate drill-down from a project priority to the source evidence on narrow and wide layouts using #1157's prototypes. Separate dependency constraints from priority. Identify which facts a second tracker would need without assuming GitHub closing keywords exist there.
- [ ] Use a synthetic example where one parent criterion spans an external spec revision, two issues and two PRs. After the server PR merges, show what shipped, the remaining client work, who owns it and what blocks acceptance. After both merge, keep the end-to-end check unverified until matching evidence arrives. Then show the criterion as verified once. If the spec or evidence is inaccessible, identify what is unknown.
- [ ] Include an implementation recommendation for the parent view. For each agreed criterion, show the source revision, contributing deliveries, verification evidence, remaining work and next action. Flag criteria with no assigned delivery. Identify any missing inputs from #1278 or #1147 for review before implementation.
- [ ] Record a short scan with coverage, limitations and a recommendation for maintainer review. If a case cannot be resolved from available evidence, identify the missing input and stop there.
- [ ] Reconstruct #1298 after #1375 and #1346 after #1393 using their merge-time records. Show what shipped, which behavioral checks failed or were never run, who can authorize the next action, and what can proceed now. Trace C41 through #1351 without counting it twice. Demonstrate that later evidence updates only the matching obligation and preserves the original merge assessment. Reuse the #1147 replay.

## References

- [Worktree grouping](https://github.com/aamarin/wfctl/blob/21bacb55fabaf8e04fed40d278d285c0343d71c9/docs/architecture/supervisory-screen-owns-grouping.md). #487 and #883 cover supervision and runtime continuity.
- #1044 covers product intent. #1156 covers finding authoritative supporting knowledge.
