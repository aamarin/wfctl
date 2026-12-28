# Where should we spend limited Codex review credits?

Follow-up plan for [#1038](https://github.com/aamarin/wfctl/issues/1038) · 2026-12-28

The decision is whether to reserve Codex for technical plans and test plans, keep it on selected implementation reviews as well, or retain the current allocation. Claude remains the primary reviewer. Earlier detection could prevent rework, but some defects only become visible in code.

[PR #1350](https://github.com/aamarin/wfctl/pull/1350) delivered the measurement changes in [the original implementation plan](plan.md). This study uses that evidence. It does not change the signed-off delivery, required reviews or approval rules.

## 1. Start with existing evidence

Use no new paid reviews. Inventory authorized local reports, findings, dispositions, usage records, review histories and fixes before running any replay. Keep raw reports, measurements and private repository details private. Record missing evidence and identify any expiring records needed for the sample under #1407.

Start with deliveries merged December 14–27, 2026 (UTC), separately by repository. Include clean reviews and report failed, quota-limited and missing runs separately. Record available stalled work outside the merged sample. Declare any expansion of the window and its reason before inspecting further outcomes.

- Separate technical plan, test plan, code and security reviews. Keep GitHub automation separate from local panels. Compare the first round separately from repeat rounds and distinguish defects introduced by a correction.
- Pair independent reviews of the same revision, scope and requirements. Verify the actual reviewer from execution evidence. A configured slot, relay or commit author alone cannot establish who reviewed. Record substitutions, missing reports and Unknown identities. Keep unmatched observations as case studies.
- Match by underlying failure and consequence. Credit both reviewers when both detected it. Separately flag overlap with other tools, including CodeRabbit. Check which findings were already known and whether the defect was observable at that stage.
- Validate against the requirement and a reproducer, regression test or independent artifact review. Blind the evaluator to reviewer identity where feasible. Separate validity from the decision to fix, defer or reject. Score an incorrect proposed remedy separately from a valid diagnosis.

For each stage, report paired cases, Claude-only, Codex-only and shared validated material defects, severity, unsupported findings, unresolved claims and precision among adjudicated findings. Include zero-yield runs. Report effort and actual credits where available, counting shared usage once. Keep tokens separate by type and provider. If credits cannot be attributed, report cost per catch as Unknown. Do not divide by zero.

**First deliverable.** Provide a private baseline and identify the smallest unanswered question that warrants new spending. A later PR finding alone cannot establish a Claude miss. If attribution is weak, show the coverage gap and stop before paid runs.

## 2. Compare stages under an agreed credit cap

Before spending, agree on the total credit limit, eligible cases, risk categories, minimum useful improvement, acceptable quality loss and follow-up window. Use the frozen-case and holdout protocol in #1038. Coordinate with #1325 for plan reviews. Assess test-plan reviews separately because #1325 excludes them.

Compare equal-size panels on identical inputs, replacing one independent Claude reviewer with Codex. Keep instructions, available tools, context and effort comparable. Record observed versions and vary order. Include confirmed defects and clean controls. Hide future fixes from reviewers. Use only information available at the checkpoint. A code-only case cannot establish earlier detection.

### Regression tests for reviewer models and effort settings

Which configuration meets our quality requirements with the least total delivery effort? Evaluate each stage and risk category separately, then estimate the combined result using the observed mix of work in each repository.

1. **Establish the baseline.** In the retrospective, record the agent, host version, requested and observed model, effort setting and reviewer count where available. Mark missing values Unknown. Keep defaults distinct from verified settings. Compare only matched cases and flag configuration changes during a run.
2. **Build a reusable case set.** Freeze representative technical plans, test plans, code and security changes, including clean cases, known misses and defects introduced by corrections. Version the inputs, rubric, expected outcomes and baseline results privately. Keep fixes and answers hidden. Reserve unseen cases for confirming a proposed change.
3. **Screen affordable alternatives.** Start with each agent’s current configuration. Within Claude Code and Codex, vary effort on the same model, then vary the model at a shared supported setting. Include a cheaper option and a higher-capability option where available. Test combinations of model and effort for promising candidates to see whether extra effort helps one model more than another. Skip unsupported combinations. Equal setting names across providers do not imply equal work.
4. **Isolate the effect.** Hold the artifact, instructions, tools, reviewer count and other panel members fixed. Compare agents at similar resource budgets and also report actual consumption. If model and host cannot be separated, report the result for the combination. Randomize order, use fresh sessions and repeat matched cases under #1038’s approved trial protocol. Compare variation across runs before calling a difference a regression.
5. **Check for regressions.** Compare each candidate with the baseline on the same cases. Identify lost and gained material catches, severe misses, false alarms on clean cases, unsupported remedies, repeatability, time and measured usage. Count a defect once across stages and credit earlier detection separately. A severe lost catch triggers investigation even when the average improves. Freeze tolerances and the spending limit before running. Reuse this comparison when a model, default effort or review method changes, subject to approval and available budget.

**Decision report.** For each stage and risk category, recommend a default agent, model and effort, when to escalate, and where a second reviewer adds value. Compare complete workflow options on quality, credits by provider, elapsed time, human effort and downstream rework. Reject options outside agreed quality limits. Among the remaining options, show whether the incremental benefit justifies the extra cost. Where no option clearly wins, state the trade-off or keep the baseline. Offline replay alone cannot establish delivery savings.

Estimate the following allocations from paired results before requesting a live trial.

| Allocation | Where Codex participates |
| --- | --- |
| Current practice | Actual observed use by repository, with a Claude-only comparison where available |
| Planning and testing only | First technical plan and test-plan reviews |
| Selective implementation review | Same early reviews plus code or security review on predefined high-risk changes, such as authorization, sensitive data or irreversible changes |

Keep required code and security reviews in every option. Compare first passes with repeat reviews separately. Stop at the spending cap or pause if a severe defect would lose its only detection path. No live policy change is authorized.

## 3. Decide using quality and cost together

Rank stages by additional validated material defects per measured Codex credit, relative to the same number of Claude reviewers. Report absolute counts, variation by delivery, severity, false alarms, missed reference defects and uncertainty alongside the ratio. Keep GitHub and CLI budgets separate unless their accounting is verified.

For a prospective trial, track later defects, correction-induced defects, repeated reviews, human time and total delivery effort over equal observation windows. Label estimated avoided work separately from observed savings.

Recommend early-only use only if it clears the agreed quality and cost thresholds without unacceptable later misses. Retain targeted implementation coverage if it catches consequential defects unavailable earlier. If the evidence cannot distinguish the options, keep current coverage and name the missing evidence. Bring any proposed change back to the maintainer.
