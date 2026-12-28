Assess the whole delivery against its accepted goal and acceptance criteria


## Goal

The maintainer and the agent can tell whether the final delivery fulfills the agreed issue goal and acceptance criteria, including the approved plan and any authorized scope changes. A branch is judged as one delivery, not as a collection of passing checks or individually reviewed commits. Where review fixes accumulate, reassess the whole branch before patching it further.

## Context

Currently, each review round covers only the commits since the group's last completed run. This keeps a round cheap, but the fixes are never reviewed together, and no step asks whether the branch still solves the problem in its issue.

On #1109, a goal about PR descriptions turned into a markdown reader that took 50 of the branch's 77 commits. Each round reviewed the latest fix, found the next edge case in it, and the agent patched again. In the third round, 6 of the 8 findings came from earlier fixes, as #1145 describes. This means a branch can keep passing through review while it drifts from its goal and picks up new bugs from its own fixes.

### Acceptance-to-delivery gap (2026-12-16)

[PR #1257](https://github.com/aamarin/wfctl/pull/1257) for #1181 passed CI and received review approvals, yet a separate acceptance review found obligations and evidence that remained outstanding. The shared questioning method was implemented, but the blind evaluation and real-delivery pilot remained on #1181, the evaluation showed improvement on only one of ten situations and did not rerun all ten against the final commit, and the remaining shared-method integrations were assigned to #1260. The maintainer had authorized five failed evaluation situations as exceptions; those failures are not passing evidence. See [the acceptance review](https://github.com/aamarin/wfctl/issues/1181#issuecomment-7774966581) and the updated #1181 for the evidence and dispositions.

The problem does not depend on review churn. A PR can pass every check and still deliver less than the accepted outcome. We should not depend on the maintainer manually reconstructing an issue, plan and implementation to discover that gap.

### Repeated review iterations and a decision to defer (2026-12-17)

[PR #1274](https://github.com/aamarin/wfctl/pull/1274) for #1121 preserves discarded review commits in local private Git bundles. Eight plan-review rounds had already led to moving bundles outside the state repository, and later implementation reviews produced additional corrections and follow-ups (#1273, #1277, #1275 and #1007).

At `35a18449`, the full verification was reported passing and GitHub CI was green. A subsequent acceptance re-review found that temporary bundle creation could occur inside the state repository when the temporary directory was configured there. An isolated Git reproduction using synthetic data showed that a valid temporary bundle could be staged. An end-to-end wfctl synchronization or disclosure was not demonstrated.

The maintainer decided to defer this remaining concern to a dedicated follow-up because the delivery had already gone through too many iterations. The privacy risk remains open, and the existing local-only storage decision remains in force.

Use this example to examine when the agent should step back from correcting individual findings and reassess the original delivery goal, all paths that implement its promises (including intermediate artifacts), the cumulative cost of further review, and the practical risk of leaving a finding unresolved. Present a concise recommendation to fix, defer with explicit authorization, or revisit the design. Iteration count alone does not authorize waiving a security obligation.

## Visualization

```mermaid
flowchart LR
    A["Round reviews the new commits"] --> B["Agent fixes each finding"]
    B --> A
    B --> C["Final delivery against agreed obligations"]
    D["Accepted issue, plan, decisions and scope"] --> C
    E["Implementation, tests, evaluation and review evidence"] --> C
    C --> F["Met, unmet, unverified, or explicitly dispositioned"]
```

## Scope

Covers:

1. A final acceptance assessment for every delivery, proportionate to its complexity and risk, against the approved goal, applicable acceptance criteria, design/plan obligations and authorized delivery scope. Preserve the original whole-branch reassessment trigger when fixes accumulate.
2. Determine where the existing implementation, testing-review, review reconciliation, pre-open and PR-opening flows already establish each obligation. Reuse their evidence; fill material gaps rather than rerun checks merely to produce a report. A small change may need only a concise assessment; a complex or multi-delivery change may require an explicit obligation-to-evidence mapping.
3. Account for each applicable obligation: what was promised, what behavior or artifact was actually delivered, which current evidence supports it, and what is missing. Distinguish met, partially met, unmet, unverified, not applicable with rationale, and authorized exception or work assigned to a later delivery. A follow-up link alone does not authorize deferral of a mandatory obligation; do not mark deferred work as met.
4. Establish a proportionate trigger and owner for a whole-delivery assessment before recommending merge or issue closure. Compare lightweight synthesis of existing evidence with independent whole-branch review when findings, scope drift, incomplete evidence or risk justify it. An assessment may reuse existing independent coverage; it must not let the implementer waive required independent verification or maintainer approval.
5. When the PR delivers only part of an issue, report the agreed delivery boundary, preserve the remaining issue obligations, and ensure the merge does not imply the entire issue is complete. Escalate material discrepancies with a behavioral explanation and recommended disposition before acceptance.

Doesn't cover:

1. Changing what a normal round reviews.
2. The sibling-path check seeing earlier fixes, which is #729.
3. Redefining approved scope, handling changes to scope during active work (#1183), changing review budgets or mandatory verification, or implementing the remaining #1181 work.
4. Requiring another review round, model call, pipeline stage, or universal new report format for every change.

## Decisions and constraints

The maintainer decided on 2026-12-10 that fixes on a branch like #1109 have to be looked at in their entirety, not commit by commit.

On 2026-12-16 the maintainer agreed to broaden the issue beyond accumulating review corrections. A final acceptance assessment should work across deliveries, with effort proportional to the change. The maintainer still decides the exact trigger, enforcement and any new required independent review after the design has been assessed.

Coordinate with #1183, which owns how the agreed scope is retained, changes are authorized, and findings are classified against it. #1147 owns the final delivery assessment and the existing whole-branch reassessment after repeated fixes. Consume #1183's scope/evidence contract rather than duplicate it. This extension does not change #1183's active delivery or direct #1181 to restart reviews. Preserve existing approval, testing, security, freshness and bounded review rules. Reuse #879's post-code testing assessment and #815's pre-open checks where applicable; #1109's PR reporting should communicate the resulting evidence, not manufacture it.

On 2026-12-20 the maintainer clarified the split with #1278: #1278 covers missing planned verification and stale verification, and this issue covers missing delivery evidence and failed verification that leaves an acceptance criterion unmet.

Verified: a review run covers every commit since the group last completed a run (`fanning-out-code-review`, checked 2026-12-10).

## Acceptance criteria

- [ ] On a branch whose review fixes meet the chosen trigger, the agent runs a whole-branch review before it fixes anything further. Verified by a walkthrough on such a branch.
- [ ] The review's result says whether each acceptance criterion of the branch's issue is met, and what is out of proportion to its goal. Verified by reading the result from that walkthrough.

- [ ] A walkthrough replays #1181 / PR #1257 using the accepted issue, plan, delivery boundary, PR evidence and saved evaluation results. The method identifies the outstanding pilot/evaluation and incomplete adoption, distinguishes authorized exceptions from met criteria, and produces a correct recommendation without treating green CI or reviewer approval as proof of acceptance.
- [ ] A delivery with all required checks passing but one applicable criterion missing is reported as incomplete or requiring authorized disposition. A criterion with insufficient evidence is not marked met. Verify with a controlled example and evidence of the assessment.
- [ ] A simple, fully evidenced change receives a concise assessment without a redundant review round; a material discrepancy on a complex delivery receives appropriately scoped additional verification or escalation. Demonstrate both in walkthroughs and document the basis for the selected trigger.
- [ ] A multi-delivery issue preserves its remaining obligations when one authorized delivery merges; a mandatory obligation cannot be silently moved to a follow-up or waived by an agent. Demonstrate both a valid staged delivery and an unauthorized deferral.
- [ ] Identify existing workflow owners and checks that already supply acceptance evidence, any missing coverage, and the smallest integration needed. Obtain maintainer approval before introducing new required gates or stages. No duplicated scope assessment from #1183 and no weakening of existing safeguards.
- [ ] The maintainer's final approval recommendation identifies material unmet or unverified obligations, their consequences, the proposed disposition and who must decide; it distinguishes a delivery ready to merge from an issue ready to close.

### Check the PR against the delivery

Use the same assessment when `opening-a-change` prepares a PR and when reviewing an existing PR before recommending merge. Start from the original issue, approved plan, test plan, accepted records and authorized changes. Compare them with the full change at the current head, review findings and test or walkthrough results. Then read the actual PR description against that evidence in both directions. Which promises are missing from the PR? Which claims go beyond what was demonstrated?

- [ ] For material promises, identify a plausible case that would disprove the claim even with passing CI. Reuse existing evidence when it covers that case. Where evidence is weak, request or perform the smallest authorized check that distinguishes correct behavior from failure. Distinguish source inspection, isolated reproduction and end-to-end verification. Revisit affected claims when the head changes.
- [ ] Replay #1258 at `352f2f80`. Compare a complete history with a missing review after reassessment, both in a later minute and in the same minute. The assessment flags an unjustified known count even when every saved file passes its checksum. A follow-up about unnecessary stops (#1228) does not by itself resolve a missed stop.
- [ ] Replay #1263 at `10afee72` with sanitized fixtures. Distinguish the authorized deferral of remote backup to #1261 from the current promise that all report copies stay private. Check secondary writes, including copies made on rejection. Keep sensitive evidence private.
- [ ] Replay #1121 / PR #1274 at `35a18449`. Account for the repeated review corrections and existing deferrals, compare the final and temporary bundle-writing paths against the local-only privacy promise, and distinguish the isolated staging reproduction from end-to-end evidence. Demonstrate that the reassessment surfaces the remaining risk, the cost of further iteration, and a proportionate recommendation before another correction round. Preserve the maintainer's authorized deferral and the outstanding follow-up without claiming the risk was resolved.
- [ ] Verify the proposed and published PR body identifies delivered behavior, material gaps, evidence limits and who owns outstanding work. Check that each cited follow-up actually covers the gap and that any required deferral was authorized. Keep the summary concise and link supporting evidence where safe.
- [ ] Align `opening-a-change`, the PR template, shipped equivalents and applicable `check-body` rules. Resolve the template's “exactly one issue” instruction for partial deliveries. Test a partial PR that says “Part of” and closes nothing, a fully delivered PR that may close its issue, and a misleading closing claim on a green PR. Check the actual closing references. Report merge readiness and issue completion separately.

Reuse the existing review and opening flows. Evaluate a shared skill reference before adding a separate skill. This does not authorize a new gate, reviewer or automatic approval.

## How the four issues fit together

```mermaid
flowchart TD
    A["#1278 · Trace each acceptance criterion"] --> B["#1147 · What did this delivery prove?"]
    A -->|Live work required| C["#1320 · Who owns the rollout and verification?"]
    B -->|Delivery evidence| D["#1286 · What remains across deliveries?"]
    C -->|Open actions or verified results| D
```

The arrows show where evidence goes. The work can proceed in parallel.

A PR can satisfy its agreed scope while the feature still needs a live check. Identify the open criterion and link its owner before recommending closure.

[Trace criteria (#1278)](https://github.com/aamarin/wfctl/issues/1278) · [Track rollout and verification (#1320)](https://github.com/aamarin/wfctl/issues/1320) · [Show remaining work (#1286)](https://github.com/aamarin/wfctl/issues/1286)

## References

- #729: another effect of rounds seeing only new commits.
- #1062: the pilot collecting evidence on review churn.
- #815: the epic for checks that need the final branch.
- #1183: acceptance-driven scope and convergence; coordinate the source of agreed obligations and dispositions.
- #1181 / PR #1257: the acceptance-gap example; remaining integrations moved from #1260 back to #1181. PR #1343 is a later delivery. Keep its evidence separate from the original replay.
- #623 and #879: testing obligations and independent post-implementation evidence.
- #1109: delivered value, limitations and evidence in the PR description.
- #1121 / PR #1274: repeated review iterations, intermediate bundle privacy, and the decision to defer the remaining concern.
- #1155: coordinating harness simplification epic.
- #1346 uses this assessment to decide which action is warranted next. This issue retains the whole-delivery review and its trigger. Neither issue waits for the other.

## Changes since filing

2026-12-20: Decisions and constraints names the split with #1278; scope unchanged (https://github.com/aamarin/wfctl/issues/1147#issuecomment-7880548231).

2026-12-21: Corrected the current integration owner after #1260 was consolidated into #1181. Linked #1346 without changing the historical case or review trigger.

