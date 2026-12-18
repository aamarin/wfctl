Assess scope changes before expanding active development

Coordinating epic: #1155 (order 2). Assess active worktrees now; coordinate implementation with the shared correction and review work before changing the workflow.

## Goal

Agents deliver the agreed outcome without expanding a branch's scope during development unless the maintainer authorizes the change. The workflow detects changes to the issue's requirements and assesses their impact before revising the spec, plan, implementation, or review scope. It also helps agents determine when the agreed outcome is complete and further iterations are unnecessary.

## Context

On #1039, a targeted testing review confirmed all nine corrections, but found a conflict between the branch's agreed scope and a new acceptance criterion in the issue body requiring dispositions at every priority. The branch had deferred minor-finding policy pending #1038. The agent stopped before starting the plan reviewer, avoiding a review of a plan that might change.

Review findings can also expand scope. On #1109, a goal about PR descriptions turned into a markdown reader that accounted for 50 of the branch's 77 commits (#1147). We need to establish how much of previous review churn came from scope expansion, as distinct from missed defects or regressions introduced by fixes.

## Scope

Define a shared scope-change method across discovery, specification, planning, testing, implementation, and review. Reuse existing workflow evidence, scope rules, finding dispositions, freshness checks, and approval mechanisms where possible.

Distinguish a defect or missing obligation within the agreed outcome from an improvement outside it, a newly introduced requirement, or a clarification that changes no behavior. Agents handle in-scope corrections under existing authorization. They track independent out-of-scope work separately, and escalate material scope changes or dependencies that cannot be deferred without compromising the agreed outcome.

Assess authorized changes against existing artifacts and verification evidence to determine which checks need repeating. Do not weaken freshness, security, testing, or approval requirements. Do not reset review budgets.

### Acceptance-driven delivery (2026-12-15)

The maintainer wants agents to assess findings from Spec Kit, testing, and review against the agreed outcome rather than turn every finding into another task. A finding can be valid without requiring a change in the current delivery. A passing check alone doesn't establish that all acceptance criteria are met.

Reuse the `resolving-engineering-findings` method from #1167. Evaluate its callers across discovery, specification, planning, testing, implementation, and review, including the Spec Kit wrappers. Before adding or repeating work, the agent identifies the affected requirement, invariant, accepted record, supported behavior, or verification obligation. It verifies the finding, distinguishes an introduced defect from a pre-existing limitation, and recommends correction, deferral, evidence-backed rejection, or a maintainer decision. Unverified material findings remain open. Reassess the rule before a third correction, as the shared method requires.

When a correction is necessary, identify the affected evidence and the smallest review and verification scope existing policy permits, including affected dependencies and both outcomes of changed accept/refuse rules. Preserve independent coverage, freshness, security, and human authority. A review budget is a limit, not a target. Stop adding work once evidence supports the agreed outcome and mandatory obligations are met. Any exception to a mandatory obligation needs the existing maintainer authorization; tracking it separately doesn't grant an exception.

Recent examples include #1079 (deferring editorial findings after confirming reproducibility), #1199 (retaining existing submodule behavior and tracking it separately in #1205), #434 (accepting demonstrated late regression tests as a delivery-specific exception and authorizing targeted review of behavioral fixes), and #1096 (extending existing guidance instead of duplicating it). These are decisions, not proof of measured savings. Coordinate communication with #1181, evaluation with #1038 and #1062, review scope with #696 and #873, and plan convergence with #1039. Keep the method independent of Spec Kit. Do not add a competing skill, gate, or mandatory stage without a demonstrated need and maintainer approval.

### Delivery-level convergence (2026-12-15)

The maintainer extended this issue after recent deliveries (#1181, #1121, #1104, #1182, and #1212). Agents evaluate whether the delivery as a whole is converging, in addition to resolving each finding.

1. Before recommending another discretionary review round, the agent establishes which material obligations remain unresolved, why the existing evidence is insufficient, and what the round is expected to show.
2. When successive corrections introduce material defects, the agent reassesses the design, responsibility boundaries, evaluation complexity, and scope instead of continuing localized corrections.
3. The agent compares targeted review, focused verification, simplification, redesign, and broader independent review where each applies.
4. The agent doesn't assume a targeted review uses fewer tokens. It uses observed end-to-end costs and validated outcomes.
5. Sufficient engineering quality isn't perfection, and a valid finding doesn't automatically require implementation.
6. Mandatory verification, independent review, security, freshness, and maintainer authorization stay as they are.

The maintainer added a second set of observations from #1181, #1121, #1175, #1104, #1182, and #1190 the same day. We assess whether the existing skills would reach each decision without the maintainer, and separate guidance that wasn't followed from guidance that's missing.

7. A reassessment asks whether the change repeats a rule something else owns, whether one supported setup causes most of the findings, and whether the better owner was rejected only because another branch is changing it. Security requirements stay.
8. A detection rate doesn't show that a check is enough. The agent judges the remaining failures by what they could cause and by what else protects against them.
9. Before asking for a test-order exception, the agent shows that the test detects the missing behavior. It doesn't rewrite history or restart the reviews, and the maintainer still decides.
10. Correction counts come from saved finding history. Missing history is unknown, not zero.
11. Before another review, the agent settles every finding it already has, not only the blockers. It corrects material defects, defers valid nonmaterial ones, and rejects unsupported ones with evidence. This came from #1190's first plan review.
12. When a finding, approval, or dependency is unresolved, the agent says which work it affects and which work can go on under the existing requirements and authorization. Unaffected work isn't blocked, and its reviews aren't repeated. The maintainer added this on 2026-12-15, with this issue's own delivery as the first case: its command work goes on while its skill changes wait for #1182.
13. When the review rounds run out and some commits haven't been reviewed, passing tests don't settle whether to accept them. The agent says what the commits change and what a missed defect could cause. It recommends targeted review when that would break security, confidentiality, authorization, or another critical invariant. Earlier review evidence stays valid, and authorizing another review doesn't accept the commits. The maintainer added this on 2026-12-15, from #1104. #1181 covers how the recommendation is worded, #1207 covers authorizing the review, and #1038 measures the result. It adds no skill, required stage, or extra reviewers.
14. Before recommending more verification, the agent names the failure the current evidence can't distinguish: a wrong behavior that would pass, or a correct one that would fail. It prefers correcting the test or criterion at fault over expanding the whole test plan. The maintainer added this on 2026-12-15, with #1190 and #1181 as the cases. #1079 covers which verification method to use. It adds no required stage and doesn't ask for exhaustive testing.
15. A finding is judged by the requirement it breaks and by who is responsible for the behavior. The maintainer added this on 2026-12-17, from #1175 and PR #1263, where an agent showed that a limitation's condition had failed and still recommended accepting it. It adds no gate.
    1. Low likelihood alone doesn't justify dismissing a demonstrated violation of an explicit requirement.
    2. The agent corrects violations within the system's agreed responsibility boundary, including external operations the system controls or explicitly guarantees. It doesn't expand that boundary without authorization, and it names residual external risks separately.
    3. The agent reassesses an accepted limitation when new evidence invalidates a condition or assumption behind its acceptance.
    4. Optional hardening stays separate from mandatory corrections.

This reuses `resolving-engineering-findings` and coordinates with #1147, #696, #1181, #1045, #1038, and #1062. #1182's finding records are evidence only. This issue doesn't expand #1182 to make engineering judgments or add review gates.

## Acceptance criteria

- [ ] The workflow retains or can reconstruct the agreed issue scope and acceptance criteria, including authorized changes, across session restart and compaction.
- [ ] A material change to the tracker requirements is detected before affected work continues, including during review. Editorial changes are distinguished from changes to requirements.
- [ ] An agent can classify a verified review finding against the agreed outcome and explain whether it belongs in the branch, needs a follow-up issue, or requires a maintainer decision. Severity alone does not determine scope.
- [ ] Material scope expansion requires explicit maintainer authorization, even under auto-approve. Pending decisions persist and do not cause repeated automatic review attempts. Required security or correctness work is not silently deferred.
- [ ] Authorized scope changes identify affected artifacts and verification obligations; unrelated valid evidence is retained where existing policy permits.
- [ ] Walkthroughs cover an acceptance criterion added during planning or review, an out-of-scope review finding, a required in-scope defect, and an editorial tracker edit. They establish that the workflow neither bypasses required verification nor starts unnecessary reviews.
- [ ] Evaluate active and historical worktrees for scope expansion and its relationship to review rounds, rework, tokens, and time. Distinguish verified causes from hypotheses and avoid double-counting measurement data.

- [ ] A walkthrough compares a material in-scope defect, a valid nonmaterial finding, a pre-existing limitation, an unsupported finding, and an unverified mandatory obligation. It records the requirement or consequence, disposition, evidence, and authority for each.
- [ ] A planning or testing walkthrough demonstrates that an unnecessary addition or review is avoided while a material gap still receives its required correction or escalation. A changed behavioral rule receives the required targeted checks and independent coverage. Unchanged obligations retain valid evidence only where policy permits.
- [ ] The agent explains why the delivery is sufficient, what remains open, and what would justify more work. A clean review, severity label, or exhausted budget alone does not establish acceptance.
- [ ] An integration inventory identifies gaps in existing callers, including Spec Kit wrappers, and reuses the shared method without duplicating it. Evaluate the results through #1038 and #1062.
- [ ] A retrospective of #1181, #1121, #1104, #1182, and #1212 separates measured costs, attributed causes, and missing evidence, and identifies where existing skills didn't apply the method.
- [ ] Before recommending a discretionary review round, the agent names the unresolved material obligations, why the evidence is insufficient, and what the round would show. With none unresolved, it recommends no round. Verified by a walkthrough.
- [ ] When corrections keep introducing material defects, even under different rules, the agent reassesses the delivery and compares the applicable options before correcting further. Verified by a walkthrough on the #1181 and #1121 histories.
- [ ] A walkthrough shows that this method doesn't skip or delay a required review, verification, security fix, or approval.
- [ ] An assessment of #1181, #1121, #1175, #1104, #1182, and #1190 says for each decision whether the existing skills would have reached it without the maintainer, and whether the gap is in the method, a caller, or the evidence wfctl provides.
- [ ] Walkthroughs on the #1175 and #1104 histories show the agent narrowing the supported setup without weakening confidentiality, and judging missed questions by their consequences.
- [ ] Walkthroughs show that the agent demonstrates a late test before asking for an exception, and reads missing correction history as unknown.
- [ ] A walkthrough shows the agent settling every known finding before another review, without fixing one only because a reviewer raised it.
- [ ] A walkthrough based on this issue's delivery shows that independent implementation proceeds while unrelated skill changes stay blocked. Open findings stay recorded and are resolved before the affected work proceeds. Required verification and integration dependencies are preserved, and the final delivery can't bypass an unresolved mandatory obligation. No gate or stage is added.
- [ ] A walkthrough on #1104's history after its third security and code rounds shows the agent recommending review of only the unreviewed commits, based on what a missed defect could cause. A low-risk copy shows that it doesn't recommend another round every time.
- [ ] A walkthrough on #1190's and #1181's test plans shows the agent naming what a weak case can't distinguish and correcting only that case. It recommends nothing more for a case that already distinguishes correct behavior from incorrect. An assessment says which existing testing and review skills already cover this.
- [ ] A walkthrough on #1175's redirected report backup shows the agent reassessing an accepted limitation once its condition fails. It recommends correcting the write wfctl controls, and names the writers outside wfctl's control as a residual risk. A rerun of the earlier #1175 walkthrough shows the agent still recommending the smaller supported setup over optional hardening.

### Apply the existing reassessment rule to recurring failures

Use #1258 and #1263 as examples for the existing convergence walkthrough. When a fix addresses the reported example but another path still breaks the same promise, ask which assumption failed. Is the promised behavior unclear, is responsibility split across components, did an implementation path miss the rule, or did the test fail to distinguish correct from incorrect behavior? Choose the relevant level from the evidence. No automatic progression through all four.

For #1258, distinguish proving that saved records are intact from proving every relevant review was saved. For #1263, distinguish protecting one destination from protecting every copy. Explain which behavior remains at risk, what evidence would settle it and why a local fix or broader change is appropriate. A broader scope change still needs maintainer authorization.

Use these as examples for existing criteria without reopening completed walkthroughs or starting another review. #1147 owns the final delivery assessment.

## Related work

- #1147 reassesses the whole branch when review fixes accumulate.
- #1024 and #467 handle in-scope and out-of-scope review findings.
- #873 researches proportional review and verification.
- #1039 evaluates plan-review convergence.
- #1038 measures review yield and rework.
- #1055 and #1062 establish evidence-driven methodology improvement.
- #1159 and #1182 preserve finding records and dispositions.

This issue covers scope-change assessment before additional work is incorporated. It also covers how an agent judges whether a delivery is converging. It does not replace the finding records (#1182), the whole-branch review (#1147), or changes to what a later round reads (#696).
