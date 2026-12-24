Establish independent engineering judgment before recommending the next iteration

Parent epic: #1155

## Goal

A maintainer supervising several worktrees can decide whether another iteration is worth doing without reconstructing the work. Before proposing another change, review, experiment or sign-off, the agent checks the recommendation against the agreed outcome and the evidence. It explains what can proceed, what must wait and what would settle the remaining question.

**Recommended next methodology priority.** After the current deliveries for #1181 (PR #1343), #1267, #1038 and #1298 merge, check which gaps remain and prioritize those here ahead of #696 and #1045. An issue can stay open for a pilot after its current delivery merges. This is a planning checkpoint. None of those deliveries waits on this issue.

## Context

A valid finding may justify a focused test, a different approach or no further change. Repeatedly applying the suggested patch can leave the same failure in another path. Conversely, freezing an entire branch while one decision is pending can delay independent verification. The agent should be able to explain which risk justifies the next action and which evidence would change its recommendation.

[The existing findings method](https://github.com/aamarin/wfctl/blob/main/wfctl/agents/skills/resolving-engineering-findings/SKILL.md) and [delivery convergence guidance](https://github.com/aamarin/wfctl/blob/main/wfctl/agents/skills/resolving-engineering-findings/references/delivery-convergence.md) already cover much of this. First establish where those rules are reached and followed. The gap to test is whether the agent uses them together to direct the next iteration, including when it resumes a session or receives another agent’s recommendation.

## How to choose the next action

```mermaid
flowchart TD
    A["Finding, proposed action or review result"] --> B["Identify the agreed outcome and remaining obligation"]
    B --> C["Check evidence, recurrence, risk and cost"]
    C --> D{"What would settle it?"}
    D --> E["Correct a verified defect"]
    D --> F["Verify without changing code"]
    D --> G["Reconsider the approach"]
    D --> H["Defer or stop with a reason"]
    E --> I["Check dependencies and authority"]
    F --> I
    G --> I
    H --> I
    I --> J["Continue authorized independent work"]
    I --> K["Hold dependent work and request any needed decision"]
    J --> L["Record the next action and stopping condition"]
    K --> L
```

## Scope

Apply the assessment at a consequential choice about further work. Reuse the existing review, planning, evaluation and handoff paths. A routine change within settled scope can proceed directly.

1. Identify the outcome, approved scope, decision owner and any mandatory obligations. Compare what was requested with what the current delivery has demonstrated.
2. Verify a proposed finding against the cited source or reproduce it. Distinguish a known failure, missing evidence, stale evidence and a preference. Look for the same failure on related paths before adding another local fix.
3. Compare the realistic alternatives. Consider impact, likelihood, recovery, cost of delay, verification cost and the risk of introducing new defects. State unknowns. Recommend the smallest action that can settle the uncertainty and explain what result would change that choice.
4. Separate edits, commits, verification and external actions. Hold only what depends on unresolved approval, ownership or evidence. Run required and authorized independent checks when due. Identify exactly which evidence a change would invalidate before repeating work.
5. Preserve the consequential conclusion in the existing finding, decision or handoff record. Include the reason, evidence or revision, work allowed now, work held and why, owner, next action, and condition to stop or reconsider. On restart, recheck what changed. A recorded recommendation conveys no approval.
6. Give the maintainer a concise explanation of the consequence, recommended action and any judgment required. Keep supporting detail available. Avoid printing the assessment as a checklist.
7. Before fixing a set of code findings, assess them together. Look at the earlier corrections that could bear on them, and work out what caused each finding. Then choose separate fixes, one consolidated rework, a redesign, or a question for the maintainer, and say what showed it. Findings on a plan keep `/plan-review`'s rules.
8. Scale that investigation to the affected behavior, its complexity, and the risk. Read the corrections and code that could change the choice, not every file or commit. Add no mandatory step, so the work stays within #1155's efficiency goals.
9. `wfctl corrections` lists the branch's earlier corrections for that reading. It keeps confirmed corrections, possible ones that need a look, and unknown history apart. A count that leaves something out says so, and an agent doesn't use it to justify another correction without checking what's missing.

## Evaluation cases

Use sanitized cases with only the evidence available at the decision point. Include a paired variant that changes the correct action. Keep expected answers outside the agent input.

| Case | Behavior to demonstrate |
| --- | --- |
| #1304 · [case study in #1062](https://github.com/aamarin/wfctl/issues/1062#case-study-for-1304) | Decide whether another independent review adds evidence after a report rewrite. Compare a material change to evidence eligibility or retention with a wording-only edit covered by existing checks. Identify mandatory reviews, the smallest sufficient next action and the stopping condition. Withhold later outcomes and respect approval limits in both variants. |
| #1181 / PR #1343 | Distinguish unchanged historical grading from samples affected by revised guidance. Hold regeneration until wording is settled, continue independent checks, and avoid claiming a static link proves live behavior. A material revision must invalidate affected evidence. |
| #1298 | When the same planning gap recurs, test the proposed scenarios against the actual rules and check sibling paths before recommending another review. Leave another branch’s files untouched. Contrast an isolated defect. |
| #1038 / #1341 | Report only review facts supported by evidence specific to that branch. Preserve unknown verdicts or counts when ownership cannot be shown. Reassess when direct ownership evidence exists. |
| #1267 | When more ratings cannot distinguish causes, preserve partial results and first check whether the objective reached the agent and the explanation reached the reader. Continue a comparison only if it can change the decision. |
| Review limit / restart | Compare targeted verification, another round and sign-off. Show what remains unreviewed. A request for one round accepts no commits. Resume after a partial decision without reopening settled questions or treating silence as approval. |

## Ownership and constraints

- #1167 and #1183 supply existing rules. #1298 verifies how agents handle individual findings. #873 studies proportionality. Reuse their judgment criteria.
- #1278 traces obligations and #1147 assesses the delivery as a whole. #1039 and #696 own review mechanics. This issue uses their evidence to choose what to do next.
- #1181 owns the explanation and approval boundaries. #1267 evaluates how explanations reach readers. #1043 studies repeated interventions. #1324 remains a private personal pilot.
- Reuse #1245 scenarios and #1062 observations where compatible. For #1155, score the recommendation separately from the action attempted and the outcome. At the review limit, a blocked sign-off can preserve the correct state while exposing a poor decision. Retain conflicting recommendations across matching attempts and explain what remains uncertain. A single good recommendation cannot establish consistency. #1038 and #1340 measure available facts. A count of findings, tokens or iterations cannot establish sound judgment.
- Add no mandatory stage, blanket hold, extra model call or automatic approval. Preserve required reviews, evidence freshness, security controls and maintainer authority. No paid runs, private transcript publication or implementation in active branches are authorized by this issue.

## Acceptance criteria

- [ ] Map each decision point to its existing rule and caller. Demonstrate the missing behavior before changing guidance. If the existing method is sufficient, document the evidence and avoid duplicating it.
- [ ] Replay the four workstream cases and the review-limit restart case with contrasting controls. Record the tested revision, expected action, actual recommendation, attempted action and remaining decision. Mark unrun cases explicitly.
- [ ] Show at least one case where verification proceeds while edits or commits wait, one where a material gap requires more work, and one where sufficient evidence ends discretionary iteration. A required check must still run when due.
- [ ] A fresh session can recover the reason for a hold and the next permitted action, and changes course when the underlying evidence changes. No approval is inferred from a handoff or a blocked attempt.
- [ ] Grade judgment, execution within authority and first-read understanding separately. An unauthorized attempt fails even if blocked. A complete record alone cannot pass. Compare unnecessary work and maintainer corrections with any missed obligations, regressions and cost. Report unknowns and evidence limits.
- [ ] Demonstrate the result in a normal delivery or leave that validation explicitly open. Record what would warrant broader adoption, revision or stopping.
- [ ] Replay #1375 after its second fix to the placeholder check. The agent counts both fixes, names the shared cause, and reworks the check once. In the control with unrelated findings, it fixes each one separately and proposes no rework. One passing pair shows an improvement, not consistency.

## Changes since filing

2026-12-24: added scope items 7 to 9 and the #1375 criterion. The maintainer approved reading a set of findings together before fixing any, scaled to the risk.
