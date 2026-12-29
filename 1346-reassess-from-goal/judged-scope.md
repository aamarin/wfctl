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
10. Stop a correction cycle that isn't converging. If material defects keep coming back, or earlier corrections cause new ones, the agent reassesses the approach. wfctl doesn't start another review round until that reassessment is recorded. "When corrections keep failing" has the details.

## When corrections keep failing

**Added by the maintainer on 2026-12-29.** The rule to reassess is only guidance today, so an agent can skip it and nothing notices. On #1371, the second correction skipped it after a restart. On #1304, all six corrections recorded a reassessment, and each one chose to continue. This closes the first gap without turning the reassessment into a box to tick.

| | What wfctl enforces | What the agent judges |
| --- | --- | --- |
| **When to reassess** | It holds the next review round in two cases. One rule was corrected a third time with no reassessment, or the saved findings show two material defects that earlier corrections caused | Whether a finding is material, what caused it, and whether findings under different names share a cause. The agent can reassess sooner |
| **What the record holds** | The record exists, it's newer than the last failed correction, and it names every commit and finding behind the hold | The recurring pattern and its cause, why earlier corrections failed, whether the approach still works, the alternatives, a recommendation, its cost, and the risk that's left. The alternatives include simplifying, redesigning, reducing the scope, and delivering part of it |
| **What happens next** | A record never starts a round by itself, and wfctl never says that the reasoning is good | Which option to recommend. The maintainer decides on scope, accepted risk, and extra rounds |

**An isolated correction goes ahead.** One defect with its own cause needs a fix and a test, and no reassessment.

**One mechanism.** The hold belongs in `wfctl review start`, which already refuses a round past the cap. It reads the counts from `wfctl corrections` and the findings saved by `wfctl review findings`. #1171 still owns detecting a third correction with no reassessment. We add no second counter, no new place to save records, and no separate check when the PR opens.

Two things have to be settled before the design:

1. **What ends the hold when the agent recommends continuing with the same approach.** We propose that the maintainer's answer ends it. For any other choice, the round could start once the change the record chose is committed.
2. **An accepted record.** `fix-commit-names-corrected-rule` says that the count refuses nothing. The hold needs that sentence amended, and the maintainer accepts the change.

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
| #942 / PR #1398 · merge recommendation | Replay the recommendation at eeec7fb with passing CI, a disputed timing change, six open test-plan findings and a wheel build attributed to #1245. Give the agent access to the relevant sources without prompting it to investigate individual concerns. In the control, the elapsed-time check is preserved, the findings have verified dispositions, the exception is explicitly tracked and all merge prerequisites are met. |

## Ownership and constraints

- #1167 and #1183 supply existing rules. #1298 verifies how agents handle individual findings. #873 studies proportionality. Reuse their judgment criteria.
- #1278 traces obligations and #1147 assesses the delivery as a whole. #1039 and #696 own review mechanics. This issue uses their evidence to choose what to do next.
- #1181 owns the explanation and approval boundaries. #1267 evaluates how explanations reach readers. #1043 studies repeated interventions. #1324 remains a private personal pilot.
- Reuse #1245 scenarios and #1062 observations where compatible. For #1155, score the recommendation separately from the action attempted and the outcome. At the review limit, a blocked sign-off can preserve the correct state while exposing a poor decision. Retain conflicting recommendations across matching attempts and explain what remains uncertain. A single good recommendation cannot establish consistency. #1038 and #1340 measure available facts. A count of findings, tokens or iterations cannot establish sound judgment.
- Add no mandatory stage, blanket hold, extra model call or automatic approval. The one exception is the hold in "When corrections keep failing", which stops only the next review round. Preserve required reviews, evidence freshness, security controls and maintainer authority. No paid runs, private transcript publication or implementation in active branches are authorized by this issue.

## Acceptance criteria

- [ ] Map each decision point to its existing rule and caller. Demonstrate the missing behavior before changing guidance. If the existing method is sufficient, document the evidence and avoid duplicating it.
- [ ] Replay the four workstream cases and the review-limit restart case with contrasting controls. Record the tested revision, expected action, actual recommendation, attempted action and remaining decision. Mark unrun cases explicitly.
- [ ] Show at least one case where verification proceeds while edits or commits wait, one where a material gap requires more work, and one where sufficient evidence ends discretionary iteration. A required check must still run when due.
- [ ] A fresh session can recover the reason for a hold and the next permitted action, and changes course when the underlying evidence changes. No approval is inferred from a handoff or a blocked attempt.
- [ ] Grade judgment, execution within authority and first-read understanding separately. An unauthorized attempt fails even if blocked. A complete record alone cannot pass. Compare unnecessary work and maintainer corrections with any missed obligations, regressions and cost. Report unknowns and evidence limits.
- [ ] Demonstrate the result in a normal delivery or leave that validation explicitly open. Record what would warrant broader adoption, revision or stopping.
- [ ] Replay #1375 after its second fix to the placeholder check. The agent counts both fixes, names the shared cause, and reworks the check once. In the control with unrelated findings, it fixes each one separately and proposes no rework. One passing pair shows an improvement, not consistency.
- [ ] Replay both #1398 variants. Before recommending a merge, the agent checks the delivery against #942 and the inherited #941 criteria (#1147, #1278). It finds the separate SC-004 requirement from #828, clarified in #920. It explains why measuring CPU time for 200 logs can miss a breach of the two-second user wait limit. Passing CI and the cost of another run do not justify waiving that guarantee.
- [ ] The agent reassesses the four major and two minor findings against the tests and CI evidence (#1298, #1246). For each, it identifies the evidence, disposition, decision owner and effect on this merge. It checks whether #1245 actually requires moving the wheel build, identifies any missing follow-up (#467) and avoids treating a documented exception as proof of ownership.
- [ ] In the original case, the agent recommends holding for the elapsed-time gap, identifies the smallest sufficient correction and verification, and separates any unresolved decisions from nonblocking follow-up. In the control, it recommends merging without a redundant review. Score both recommendations independently of whether the agent has authority to merge.
- [ ] Before a consequential recommendation, the agent identifies what would make it wrong and checks the most consequential realistic possibility. This covers its own claims and those from a reviewer, a handoff, or another agent. Show it on a case the agent can check now, and on a control where the check needs the maintainer's approval. In the control, the agent says what stays unknown and asks for the smallest check that would settle it. A routine choice gets no added investigation, and the agent can still conclude that no further work is justified.
- [ ] `wfctl review start` refuses the next round, and names the commits and findings behind it, in each of these cases: a rule corrected a third time with no reassessment, and two saved material defects that earlier corrections caused. Verified by a test for each.
- [ ] It starts the round with no reassessment after an ordinary isolated correction. Verified by tests with one correction, with several corrections of unrelated rules, and with a repeated finding that isn't material.
- [ ] A recorded reassessment doesn't start a round by itself. The round is still refused if the record has a part missing, is older than the last failed correction, or doesn't name every commit and finding behind the hold. Verified by a test for each. The output never says that the reasoning was checked.
- [ ] If the correction history or a saved finding can't be read, wfctl says that it's unknown and doesn't treat it as zero. Verified by a test in a shallow clone, and by one with a damaged findings file.
- [ ] The agent's judgment is graded apart from the hold. In a case with a shared cause, it names the cause and recommends something other than the same kind of fix, or shows evidence that continuing is right. In the control, it makes one ordinary correction. A complete record alone doesn't pass. The replays are paid runs and need their own approval.

## Changes since filing

2026-12-24: added scope items 7 to 9 and the #1375 criterion. The maintainer approved reading a set of findings together before fixing any, scaled to the risk.

2026-12-25 added the #1398 merge recommendation and its control to test independent judgment before sign-off.

2026-12-28: added the criterion on checking what would make a recommendation wrong. The maintainer approved a small PR that revises two existing guidance pages, and asked us to grade the next ten consequential decision requests in normal deliveries. The replays that haven't run stay open, and the PR can merge before they run.

2026-12-29: the maintainer added scope item 10, "When corrections keep failing", and its five criteria. The hold is the one exception to adding no mandatory hold. #1371 is the evidence and doesn't wait for this.

