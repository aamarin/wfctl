Pilot continuous improvement during active development

## Goal

We collect enough evidence during normal development to evaluate changes to our engineering method. Start with plan review and extend the pilot to code review, without waiting for the entire methodology research program or changing the approval requirements for active work.

## Decision objective (2026-12-24)

The maintainer set the question this pilot must answer:

> Based on the evidence we already possess, what should we change about how we develop software today to accelerate product delivery while preserving engineering quality and reducing maintainer involvement?

We judge every methodology recommendation against one business objective: deliver production-ready product features faster, with less unnecessary engineering effort, maintainer intervention, and rework, and without compromising engineering quality or security. Collecting measurements doesn't meet this objective by itself.

**The first retrospective answers the question.** It ranks its recommendations by expected business value, engineering effort, confidence, and risk. It says what to retain, revise, simplify, discontinue, or investigate, and which issue owns each one. It separates observed problems from demonstrated improvements, and wfctl's evidence from the consuming repository's. It doesn't wait for the second retrospective, due 2027-01-09, which tests, challenges, or revises those recommendations.

**Priorities:**

1. Agree on business outcomes and acceptance expectations before technical planning, then verify them before calling a delivery complete (#1377, #1255, #1147).
2. Defer findings that don't materially affect the agreed outcome, correctness, security, or maintainability. Weigh each correction's benefit against the work it causes later (#1346, #1298, #873).
3. After a failed correction, reassess the approach. Retry within a limit only when the cause is understood and the evidence supports it. Otherwise, reconsider the approach, or escalate when the decision is the maintainer's. Independent work continues (#1346).
4. Keep the existing security review requirements. Investigate whether repeat reviews bring diminishing returns, and change no safeguard without sufficient evidence and the maintainer's explicit approval (#873, #1045).

The recommendations go in the delivery after PR #1382. This section adds no gate, review, or paid run, and product development doesn't wait for it.

## Context

[#1055](https://github.com/aamarin/wfctl/issues/1055) and [PR #1060](https://github.com/aamarin/wfctl/pull/1060) establish a proposed retrospective method and a lifecycle feedback and artifact-ownership matrix. The evaluation at [b075199](https://github.com/aamarin/wfctl/blob/b075199e64243f3558eb28655e7ddb75a2e7c57d/docs/architecture/scans/1055-evaluation.md#L197-L233) proposes four small additions: method identity, run trigger, reviewer context per run, and direct citations to originating discussions. The historical analysis demonstrates why these matter. The report is overwritten each review, so prior reviewer context is lost. Of 109 runs following a satisfied review, 99 reviewed an edited plan, 7 followed a change to another input, and 3 lacked adequate historical input identity. The trigger and initiator remain unknown.

The findings support testing a small collection method now, rather than adding a telemetry system or waiting for all proposed plan-review changes. This follow-up tracks delivery after maintainer acceptance of the pilot scope; it does not adopt the unvalidated methodology in #1060.

```mermaid
flowchart TD
    A["Existing review checkpoint"] --> B["Record a small pilot observation"]
    B --> C["Continue under existing workflow rules"]
    C --> D["Preserve approved evidence before cleanup"]
    D --> E["Periodic retrospective on frozen evidence"]
    E --> F["Independent challenge and maintainer decision"]
    F -->|Useful| G["Propose minimal shared guidance or artifact change"]
    F -->|Not useful| H["Remove or revise the pilot"]
    G --> A
    H --> A
```

## Pilot scope

1. Review the current #1060 evaluation and record the maintainer's accepted pilot choices before implementing shared changes. Coordinate with #1039, #1038, #1042, #932, #1043, and #1057. Do not create a second evaluation protocol or decision authority.
2. Define a short optional recording convention using the existing scan, session, and review records. At the next normal checkpoint, capture actual method identity (including the installed skill, command, and materially used references/configuration where available), the run trigger and initiator, actual reviewer composition and separation of context, and direct links to feedback and resulting decisions. Record model/version and duration when reliably available from existing tools. Use unknown where the source cannot establish a fact. Distinguish tool-observed values from agent-reported observations. No estimated token counts.
3. Select a small cohort of active wfctl worktrees and new PRs with the maintainer. Start with additive observations for future review runs, using existing authorized destinations. Do not rewrite historical scans, change hashed inputs solely for the pilot, replace installed skills mid-run, reopen completed steps, invalidate approvals, or rerun review merely to collect data. Keep a baseline and identify the pilot start and method revision. Treat historical observations that cannot be reconstructed as unknown.
4. Preserve the lifecycle feedback route from #1055: discussion at its source, decisions in their authoritative scoped records, current fixes in the relevant artifacts, and unfinished work in the owning issue. Link rather than duplicate. Keep private walkthrough answers, private review evidence, security-sensitive details, and consuming-repository material in their authorized locations. Verify what survives worktree cleanup through existing retention mechanisms. Do not broaden publication or storage policy.
5. Run a second bounded retrospective on plan review and extend the next sample to code review where existing run records expose timing. Use the two monthly cycles approved in the [pilot correction](https://github.com/aamarin/wfctl/issues/1062#issuecomment-7534255099) as a trial rather than a permanent requirement. Reuse #1038/#881 for controlled comparisons. Preserve the frozen input revision, extraction rules, counts and denominators, missing observations, and a reproducible extraction method. Compare the pilot against current practice, including overhead and cases where it added no value.
6. Decide whether to adopt, revise, or remove each field and feedback convention after the pilot. Keep shared authoring guidance in existing owners where appropriate: #1039 for plan-review evidence, #1057 for issue-writing and source links, #1042/#932 for retention, #1043 for learning from interventions. If a new runtime contract is justified, create a scoped implementation issue under the appropriate owner after acceptance.

### Interpreting repeated observations for #1155

When reusing #1245 results, count attempts within a case separately from distinct cases and deliveries. Link the original evidence once, even if #1181 and #1346 both use it. Keep revisions, model configurations and starting conditions distinguishable. Report mixed outcomes, blocked violations, unresolved checks and missing attempts alongside successes. Separate the cost of evaluating instructions from the effort of delivering work. Use existing observations first. This adds no required run or change to the pilot budget.

## Acceptance criteria

- [ ] The maintainer accepts the bounded pilot scope and selection of worktrees.
- [ ] A documented, lightweight convention is usable by a current worktree at its next checkpoint and a newly started worktree, without affecting normal continuation or requiring another review.
- [ ] A sample demonstrates that method identity, trigger, reviewer context, and feedback provenance can be recovered from retained evidence; unavailable values and their reasons remain explicit.
- [ ] The retrospective uses reproducible extraction over frozen evidence and distinguishes legitimate re-review from unnecessary iteration. Compare costs and analytical value, not counts alone.
- [ ] A second retrospective produces independently challenged recommendations and routes remaining work to the existing owners, with a decision on whether to formalize the convention.
- [ ] No change to review caps, approval authority, or private evidence exposure is introduced.

## Non-goals

Mandatory retrospectives on every PR, new pipeline stages, telemetry services, a new scan schema by default, automatic skill mutation, cross-repository collection without authorization, or a Spec Kit replacement. The current #1055 research can be completed independently of this delivery follow-up.

## References

- [PR #1060, continuous-improvement evaluation](https://github.com/aamarin/wfctl/pull/1060)
- [PR #1053, plan-review evaluation](https://github.com/aamarin/wfctl/pull/1053)
- [PR #1051, consolidated walkthrough feedback](https://github.com/aamarin/wfctl/pull/1051#issuecomment-7507549035)
- #1055, #1039, #1038, #1042, #932, #1043, #1057, #881.

## Case study for #1304

**Decision point, 2026-12-22.** Should a research report receive a fourth security review after consolidating its rules? The branch agent reported that the preceding round used about 416,000 tokens. Two of four reviewers approved. The others identified nine confirmed inconsistencies (five medium and four low). The agent reported no vulnerabilities, but two rules could change what evidence counts or what private material remains after permission changes. The proposed fourth round and its outcome are separate observations. The token figure is an estimate pending verification.

Use existing authorized records to compare each finding against the version reviewed and earlier versions. Distinguish earlier omissions, regressions introduced by fixes, changed requirements and Unknown. Count distinct issues separately from repeated reports. Compare what a focused synthetic check could establish with what independent review actually added. Record corrective effort, later misses and cost where observable using #1038. Keep raw evidence private.

Give #1346 only the evidence available when the decision was made. Use later results to evaluate that decision separately. Feed #1045 the lessons about review scope for research documents. This case adds no review, permission or merge requirement to #1304.

## Retrospective procedure and attribution

- [ ] #1088 — Establish a repeatable, resumable retrospective procedure, including defect attribution, reproducible evidence extraction, incremental checkpoints, and follow-up tracking. Reuse #1042 for evidence preservation and #871 for defect classification. Validate within this pilot's approved budget before deciding on further automation.


## Opt-in engineering measurement (2026-12-09)

The maintainer wants to measure selected engineering deliveries without imposing measurement on every change. We need one way to enable measurement for a worktree or delivery, and we need the agent to retain comparable results without relying on a new prompt for each issue.

**Evidence.** PRs #1101, #1110, and #1106 had issue-specific instructions to measure effort and retained usage at different levels of detail. PR #1114 has no `metrics.md` or `pilot-1062.md` on `specs-trunk` at the time of inspection. #1115, #1117, and #1120 do not establish comparable end-to-end token costs either. The existing [pilot convention](https://github.com/aamarin/wfctl/blob/main/docs/architecture/scans/1062-convention.md) is optional and does not define actual token consumption as a field. This is a gap in the shared measurement method, not evidence that the agents consumed no tokens. #1120 shows that local transcripts can still contain evidence that has not reached a durable store.

### Next bounded delivery

- Resume #1062 from current `main` in a new branch. PR #1077 already merged; preserve its convention and prior observations. The earlier pilot approval still applies (two monthly cycles, any authorized wfctl worktree may opt in). Do not expand the pilot into always-on telemetry.
- Establish one documented opt-in choice controlled by the maintainer. Default to measurement disabled. When enabled for a selected delivery, use a durable selection that survives session restart, identifies the measured scope and method revision, and is visible to the agent at its normal checkpoints. Evaluate reuse of existing configuration, worktree/session state, and the pilot convention before proposing a new flag or command. The maintainer can choose to stop measuring or enable measurement for future work; distinguish prospective collection from recovery of earlier evidence. Do not silently attribute pre-enrollment work to the experiment.
- Reuse local transcript and review evidence to produce a consistent summary. Start with the extraction approach used for #1101 (`tok3.py` and its retained metrics), check what can be reused, and coordinate metric definitions with #1038. Separate coordinating-agent and subagent consumption, input/output/cache categories, elapsed time and active effort when observable, review rounds, corrective iterations, and lifecycle stage. Preserve source identities, extraction version, measurement interval, missing observations, and overhead; do not double-count repeated message records or combine incompatible host metrics. No estimates presented as measurements.
- Use the open PRs #1114, #1115, #1117, and #1120 as candidates for a bounded recovery sample where authorized. Ask their agents to preserve available measurements at their next normal checkpoint or before cleanup. Do not restart or rerun reviews, change installed skills mid-run, invalidate approvals, or hold a merge for missing optional measurements. Retain only authorized summaries and references; raw transcripts remain local. Coordinate retention with #1042/#932 and retrospective analysis with #1088.
- Establish how issue-writing and opening-a-change reference the same selected measurement convention. Research issues still specify their own experiment criteria; ordinary issues need not repeat the shared measurement instructions. A measured PR can link its retained summary; an unmeasured PR follows the existing process. Avoid a new mandatory PR field, stage, gate, dashboard, scheduler, or service.
- Demonstrate the proposed convention on a small enabled sample and a disabled control, including restart, late enrollment, repeated extraction, and unavailable host usage. Record the actual collection overhead against the existing pilot budget. If a script or shared skill adjustment is sufficient, recommend that. If a new persisted contract, CLI option, or lifecycle hook is warranted, propose its scope and verification for maintainer approval before implementation.

### Acceptance for this delivery

- The maintainer can select which work is measured without repeating the instructions in each issue. The selected scope and measurement state are recoverable across sessions; disabled work has no new measurement obligations.
- Comparable measured summaries distinguish actual usage from unknowns, original work from review/correction effort, and recovery from prospective measurement. Repeated extraction does not double-count evidence.
- The report demonstrates the enabled and disabled cases, describes limitations and collection cost, and recommends the smallest implementation warranted. The existing pilot and review authority remain unchanged. Any permanent adoption or new runtime contract requires a separate maintainer decision.

This delivery establishes how to measure when we choose to measure. It does not close #1062 or require #1088 to be completed before development continues.

## Harness simplification pilot (2026-12-11)

Coordinate #1155 with this pilot and the existing #1055 evaluation method. Compare existing and simplified instructions on representative tasks and historical failure cases, holding model, configuration, and task inputs constant where practical. Determine whether mandatory guidance still prevents a failure, whether progressive disclosure works at runtime, and whether removing or automating a step changes quality, rework, or intervention. Use #1143 and #1125 for measurement. Keep existing approval and verification requirements in effect until a replacement is accepted.

## Delivery order (2026-12-13)

Implement the accepted shared correction methodology (#1167) first. Record the installed skill snapshot manually until #1125 lands, and measure normal deliveries using the current extractor or #1143 as available. After #1143 merges, deliver #1159 and #1125 together with minimal stage and reviewer attribution fixes. Use #1038 to compare subsequent deliveries. Measurement is not a prerequisite for adopting M1–M4, and missing optional measurements do not hold a merge. See #1155 for the execution order.

## Changes since filing

2026-12-13: Prioritize the shared correction methodology and consolidate the measurement follow-up ([decision](https://github.com/aamarin/wfctl/issues/1062#issuecomment-7678648356)).

2026-12-24: Added the decision objective and priorities for the first retrospective, as the maintainer directed.

