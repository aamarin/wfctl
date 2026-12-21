Measure review yield, rework, and token cost

Parent epic: #623 (testing methodology and effectiveness). Related epic: #1037 (engineering understanding and ownership).

The measurement protocol evaluates the technical defect-detection contribution of review and automated investigation, not the developer's comprehension. ReviewBench is an offline evaluation method, not a walkthrough step. Coordinate the prospective trial with #881; preserve the independent review and human approval requirements.

## Goal

Measure whether additional adversarial questions find material defects earlier and reduce total review and implementation effort without weakening existing verification or approval rules.

## Starting evidence

Reuse [the #871 evaluation](https://github.com/aamarin/wfctl/blob/main/docs/architecture/scans/871-evaluation.md) and [defect catalog](https://github.com/aamarin/wfctl/blob/main/docs/architecture/scans/871-defect-catalog.md), merged in #898. The historical study covered 238 merged PRs (228 non-release), 442 private panel runs, 311 review notes, and 142 scans. It found 111 distinct confirmed defects, including 66 post-merge fixes, of which 33 were S1 or S2. At least 10 of the 66 came from earlier fixes. Two families, P2 (missing evidence treated as success) and P3 (artifact presence or count substituted for the required condition), accounted for 14 post-merge defects. The panel sample confirmed 20 of 30 findings; unconfirmed findings are not necessarily false positives.

Current unsquashed merges provide a richer prospective source because implementation commits, code-review fixes, security-review fixes, and later corrections remain distinguishable in Git history. Treat those commits as candidate evidence, not automatically confirmed defects. Periodic analysis under #871 validates the failure, establishes where it was introduced or detected when evidence supports that conclusion, deduplicates repeated reports, and decides whether the mechanism is recurring or a high-risk one-off. Reviewed patterns can then inform test planning and lightweight question selection without rereading Git history during every feature.

The historical study supports replay and question selection, but it does not establish a comparable review-round or token baseline. Pre-merge panel reports were retained only from October 24, 2026, branch squash practices changed November 6, and the reports reside in private agent-state storage. #876/#877 introduced testing changes after the baseline cutoff. #905 and #945 also changed review round and group policies. Collect a prospective baseline under the current workflow and record policy/model versions.

## Questioning baseline (2026-12-07)

#1041 develops the question standard, and #1042 evaluates incremental evidence collection after merge and before cleanup. Use the existing defect catalog and preserve a separate holdout. Compare a richer initial question standard with a reduced version only after measuring question usefulness, duplicate or unsupported findings, marginal yield, and end-to-end cost. Do not impose a fixed question count before the pilot. The proposed three-round ceiling remains an unattended budget, not a target. Human comprehension remains a separate outcome under #1037.

## Measurement definitions

| Measure | Definition |
| --- | --- |
| Incremental round yield | New, unique, independently validated material gaps first found in round r; separate previously known, duplicate, and newly introduced defects. |
| Finding precision | Confirmed distinct findings / adjudicated distinct findings. Report unadjudicated and contradicted findings separately. |
| Known-case recall | Applicable reference defects detected / applicable reference defects in a withheld replay set. This is not a measure of all undiscovered defects. |
| Round cost | Actual input/output/cache token counts where exposed by the CLI, active elapsed time, and human effort per round; unknown if not observable. |
| End-to-end review burden | Completed rounds, review-triggered fixes, re-review calls, human escalations, capped outcomes, and total effort per completed comparable change, including the earlier investigation and its fixes. Report stalled/abandoned changes separately and include their costs in cohort totals. |
| Later defect rate | Confirmed material defects first detected after the candidate checkpoint per change, with equal observation windows. Distinguish post-merge defects and inherit #871's limits on introduction attribution. |

Compare round-by-round cumulative validated yield against cumulative cost, including rounds with zero yield. Report marginal tokens per additional validated gap only when the denominator is nonzero. A lower round count is insufficient if later defects, blockers, or unsupported sign-offs increase. Do not use metrics to rank individual developers.

### Separate review performance from released bugs

Report these separately using existing evidence. No extra commit or ticket is required for measurement.

- **Development rework.** Group review-driven changes by reason and review group or round where supported. Distinguish corrections to agreed behavior, test gaps, clarifications, cleanup and new scope. A fix commit is a lead. Several commits can correct one problem, and a change can address several findings. Agent judgments (#1340) alone do not validate them.
- **Review performance.** Compare each group's distinct validated catches and known-case recall (effectiveness), precision (accuracy), repeatability on equivalent runs (reliability), and effort per validated catch (efficiency). Show sample sizes, overlap and unknowns. Credit detection separately from defects introduced by a later fix. Do not infer repeatability from successive rounds on changed code.
- **Released bugs.** Count a distinct confirmed failure of agreed behavior first detected after the affected version shipped or reached production, with evidence of that milestone. Distinguish public release from production deployment. Track acceptance, merge, release and first detection separately where known. A post-acceptance or post-merge discovery before shipping is a separate outcome. Unknown release status stays unknown. Distinguish known issues shipped intentionally from missed defects. The historical 66 post-merge fixes are not a production bug count.

For a later bug, assess whether the relevant reviewer could have caught it on the revision they saw before attributing a miss. Keep existing checkpoint measures and observation windows. Report unavailable evidence without adding a deployment integration.

## Replay and prospective comparison

- Start with #679/#680 (a review fix makes both groups pending), #315 (a tasks file without a checkbox passes), and #673 (a branch rename resets the review cap). The #871 evaluation already reports successful before/after regression-test replay for #315 and #673. Obtain historical plan artifacts where available; do not claim that a code-only replay establishes pre-code detection.
- Select comparable cases across the failure families and severity levels, including valid negative controls with no known defect. Hide the fixes and later review findings from the investigating agent. Independent adjudication must consider both missed known defects and valid new findings. Reserve untouched cases for evaluation after tuning.
- Compare the existing review, scenario-based review (#680), and bounded questioning (up to three rounds). Stop earlier when no material finding remains. Keep independent review and security checks unchanged. Match input artifacts, model/host versions, and risk profiles, and compare under comparable effort budgets as well as actual end-to-end costs.
- Sample existing reports and usage records before designing storage. Review notes establish review coverage, not finding validity. Prefer local parsing and reporting from existing evidence, and do not publish private transcript contents. Evaluate Inspect AI or Promptfoo only if they add measurable value over native reporting.
- Report medians, distributions and denominators, not only averages. Set a sample size/observation window and practical quality and cost acceptance criteria before the prospective trial; avoid claiming a quality improvement from a small sample or changing review policy mid-cohort. Coordinate with #881 rather than duplicate its testing pilot.

## Controlled experiment protocol

Use the published methods below to establish a reference dataset and a repeatable comparison. This protocol is a proposal for the pilot, not an observed result.

### Published methods and adaptations

- GitHub, [ReviewBench methodology](https://github.com/review-bench/ReviewBench/blob/main/docs/METHODOLOGY.md), §§ 3–7 and 9: build a reference set from real PRs, label and match distinct findings, report precision and recall by severity, retain configuration and per-run results, and repeat each configuration three times. Section 8 documents incomplete reference sets and classifier/matcher bias. Use the fixed reference recall as the comparable metric and report validated new findings separately; augmented recall has an agent-dependent denominator. This benchmark measures code review, not plan walkthroughs. Reuse its method, not its published scores as wfctl's baseline.
- Jin and Chen, [Are LLMs reliable code reviewers?](https://doi.org/10.1007/s10515-026-00638-5), §§ 3–4 and 7, and [replication code and data](https://github.com/HollinJ3177/Are-LLMs-Reliable-Code-Reviewers-Systematic-Overcorrection-in-Requirement-Conformance-Judgement): compare correct and defective versions under controlled prompts, then verify original and proposed fixes with spec-constrained tests. Across five models, the filter reduced erroneous rejection of correct programs from 54.8% to 16.3% on HumanEval, 69.0% to 28.9% on MBPP, and 51.0% to 24.0% on QuixBugs. False acceptance increased in some settings. The authors used two re-judgment rounds for their filter; neither this nor ReviewBench's three independent trials establishes our three-round walkthrough ceiling. Use both error types and executable evidence, but do not automatically accept an implementation because limited tests pass.

### 1. Assemble and freeze the cases

Create a manifest with the case ID, stage, risk, failure family, original spec/plan or base and head revisions, evidence provenance, environment, and reference finding IDs. Store reference labels, fixes, later review reports, and held-back tests outside the candidate agent's accessible worktree and context. Use only requirements and accepted decisions available at the evaluated revision. If the original plan cannot be recovered, classify the case as a code-review replay, not a pre-code case.

Start with the following existing examples from #871 and #680. Their suitability for a specific checkpoint must be confirmed before selection.

| Case | Historical behavior | Reference evidence |
| --- | --- | --- |
| D25 / #315 | Prose without a task checkbox satisfies the tasks gate. | `tests/test_tasks_hold_a_task.py`; #871 reproduced 7 failing tests before the fix and all 9 passing afterward. |
| D54 / #673 | A branch rename resets the review-round cap. | `tests/test_review_rename.py`; #871 reproduced 11 failures before the fix and all 16 passing afterward. |
| D27 / #342 | An atomic rewrite loses executable permissions. | `tests/test_io.py`; #871 reproduced 4 failures before the fix and all 11 passing afterward. |
| D48 / #601 | Unpushed spec files are treated as stored before removal. | `tests/test_check_specs.py`; replay remains to be established. |
| #679 / #680 | A fix commit makes both review groups pending again; four plan reviews missed the sequence. | Historical plan and walkthrough evidence; recover the pre-fix artifacts before admitting the case. |

Use these as smoke-test or calibration candidates, not as a blind final test after the method has been tuned against them. Draw additional cases from the catalog across failure families and severity, and reserve a sealed holdout by feature or failure mechanism to reduce leakage. Include corrected versions and independently examined changes with no known defect. A corrected version is only a negative control for its reference defect; it is not proof of a defect-free change.

### 2. Compare the workflow variants

Run each eligible frozen case in isolated sessions under each configuration:

| Variant | Change from control |
| --- | --- |
| A | Existing review skill and workflow, unchanged. |
| B | A plus #680's risk-selected scenario simulation. |
| C | B plus bounded challenge/answer follow-ups and evidence verification, up to three rounds. |
| D (optional ablation) | C with a fresh-context challenger instead of the same agent, only if the added cost is measurable. |

Compare A with B to isolate scenario simulation, and B with C to estimate the additional questioning/verification bundle. If C improves results, isolate questioning from executable verification in a follow-up ablation before attributing the improvement to either. Keep the same model/version, host, starting artifacts, available tools, and environment within a comparison. Randomize execution order and use independent sessions. Record exact prompts/skill revisions, configuration, input identities, and budgets. Use comparable resource limits where the host supports them; also measure actual consumption under each method's normal stop rule. Do not simulate unavailable token counters.

Repeat each configuration independently three times as an initial reproducibility check, following ReviewBench. This is distinct from the maximum three successive investigation rounds within a single trial. Set the final case count and repeat count from the pilot variance, available budget, and a maintainer-approved minimum meaningful effect rather than assuming three repetitions establish statistical significance.

### 3. Score against independent evidence

Freeze the reference set before each evaluation. Match findings by underlying defect, not wording or line overlap alone. A validated finding must identify a requirement or invariant and a concrete failure scenario. Check code claims using a reproducer or other independent evidence where feasible; plan claims must be assessed against the historical intent and artifacts, not a test of code that did not yet exist.

For proposed code fixes, compare the original and repaired versions in an isolated environment using the same requirements-based checks and regression suite. A failure reproduced before the change and resolved afterward supports the claim. If both versions pass, both fail, or the fix introduces a regression, do not automatically approve or dismiss the finding; investigate coverage and record the unresolved outcome. A security or architecture decision still follows its existing authority rules.

Have an evaluator who did not generate the finding adjudicate novel findings, blinded to the variant where practical. Confirm material or disputed judgments with tests, repository evidence, or the maintainer. Separate unsupported, contradicted, duplicate, out-of-scope, and unresolved findings. Retain adjudication provenance and report agreement on a sample; agreement is not correctness.

### 4. Report and decide

Report known-case recall on the same fixed reference set for every variant, precision over adjudicated distinct findings, separately validated novel findings, false alarms on controls, missed high-severity defects, cumulative and marginal yield for each round, and actual time/token cost. Report per-case and pooled results, run-to-run variation, and paired differences with uncertainty intervals (resample by case rather than treating repeated runs or findings as independent samples). Keep incomplete runs and unknown usage visible.

Offline replay establishes detection and false-alarm performance, not the net reduction in future implementation rework. Follow with a prospective comparison of comparable new changes under the current testing policy, recording total effort through independent review and equal post-merge observation windows. Keep existing controls intact and use #881's pilot where possible. Compare quality and total cost together. Agree the acceptable quality margin, minimum useful cost/effort improvement, and stopping budget before evaluating the holdout or prospective cohort. If the evidence is inconclusive, report it rather than declare success. No actual walkthrough performance or token savings have been measured yet.

## Research basis

- Sayash Kapoor et al., [AI Agents That Matter](https://agents.cs.princeton.edu/) (2024 preprint, 2025 publication). Evaluate accuracy and cost jointly, compare against simple baselines, and preserve holdout cases. Apply to marginal review yield and end-to-end resource use.
- Caitlin Sadowski et al., [Modern Code Review: A Case Study at Google](https://research.google/pubs/modern-code-review-a-case-study-at-google/) (ICSE 2018). The study analyzed logs for 9 million reviewed changes alongside interviews and a survey. Use review activity and qualitative outcomes together; do not transplant Google's targets into wfctl.
- Nicole Forsgren et al., [The SPACE of Developer Productivity](https://www.microsoft.com/en-us/research/publication/the-space-of-developer-productivity-theres-more-to-it-than-you-think/) (ACM Queue, 2021). Productivity cannot be represented by one activity metric. Balance quality, effort, flow, and human intervention.
- #871 already maps Orthogonal Defect Classification and the SEI quality profile to wfctl's defect categories and detection phases. Reuse those definitions and document any changes.

## Defect tracking boundary

Keep the local evidence, reproducible baseline and round-by-round comparisons in scope. Separate review activity, measured tokens, attributed findings and independently validated distinct defects. Use #1341 for shared result ownership. Unknown results cannot establish zero defects or justify a round cap. Link to existing authorized follow-up records where safe. #1342 evaluates external trackers separately and does not block this work. No defect lifecycle service or general analytics platform is required here.

## Deliverables

An evidence inventory and local measurement schema; a small replay dataset with separate evaluation cases; a reproducible baseline report with coverage limitations; and a round-by-round yield/cost comparison with a proposed acceptance criterion for the pilot. No mandatory workflow pass, new gate, or approval change is authorized by this issue. The three-round cap is a proposed budget, not a proven optimum.

The cost figures count each reviewer agent once. A run that shares a reviewer agent with another run reports the shared usage once and says so, rather than adding it to both, and a run's elapsed time comes from the per-agent record when it holds one. On #434, testing runs 1 and 2 shared one agent and were counted twice (evidence in the comments).

## Acceptance-driven delivery evaluation (2026-12-15)

We measure whether judging findings against the agreed outcome (#1183), and bringing the maintainer a clear recommendation (#1181), reduces unnecessary work without letting more defects through. #1062 runs this in normal deliveries, and this issue owns the definitions. [The comment on #1062](https://github.com/aamarin/wfctl/issues/1062#issuecomment-7735669923) lists which existing record each measure comes from.

| Measure | Definition |
| --- | --- |
| Review yield | Validated material findings for each round, as defined under "Measurement definitions" |
| Correction-induced defects | Validated defects that a correction on the same branch caused, divided by the corrections made |
| Unnecessary iterations | Rounds with no validated material finding that no mandatory check required. A required re-review that comes back clean isn't unnecessary. |
| Human interventions | Times the maintainer had to clarify, redirect, or decide, with required approvals counted separately |
| Token consumption | Input, output, and cache tokens for the main session and the reviewers, where the host reports them |
| Total delivery effort | Agent time, review time, and corrections, from the first session to the merge |

Rounds avoided through a disposition are an estimate, so we report them apart from measured results. A missing value is unknown, not zero.

- [ ] Each delivery in the sample records these measures before it merges, along with its final reviewed commit, reviewer configuration, installed skill version, authorized exceptions, and open obligations.
- [ ] We compare deliveries from before and after the skill changes in #1183 and #1181, using similar tasks and the same reviewer models and counts.
- [ ] The result reports material defects and missed obligations beside the savings, so a lower review count alone doesn't count as an improvement.

## Model-specific review effectiveness (2026-12-14)

The retrospective joined individual code reviewer reports to normalized model-call records on `specs-trunk`, using branch, group, run, and reviewer slot. It excluded relayed reports, unknown and mixed-model slots, and reports without a verdict. Sources: [#1159](https://github.com/aamarin/wfctl/tree/specs-trunk/1159-finding-records), [#696](https://github.com/aamarin/wfctl/tree/specs-trunk/696-rereview-context), [#1167](https://github.com/aamarin/wfctl/tree/specs-trunk/1167-shared-correction-method), [#1180](https://github.com/aamarin/wfctl/tree/specs-trunk/1180-stage-attribution), [#1078](https://github.com/aamarin/wfctl/tree/specs-trunk/1078-arch-context-index), and [#354](https://github.com/aamarin/wfctl/tree/specs-trunk/354-stale-handoff-warning).

| Observed reviewer model | Reports | Calls | Output tokens | Median output per report | Reported blockers / warnings / nits |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.5 | 51 | 1,099 | 683,015 | 11,662 | 9 / 61 / 115 |
| Sonnet 5.5 | 8 | 134 | 158,327 | 17,636.5 | 1 / 12 / 14 |

Sonnet's median output was 51% higher in this sample. No included review run had both an exclusively Sonnet and an exclusively Opus report. The sample is unbalanced, models reviewed different revisions, and panel size, methodology, and run completion varied. These are reported findings, not validated distinct defects. Token consumption is not subscription quota consumption or dollar cost. This is a diagnostic baseline, not a model ranking.

- [ ] Compare Sonnet and Opus in independent sessions on the same frozen review inputs, with the same rubric, skill bundle, reviewer count, host, review scope, and comparable effort settings. Include a clean negative control and known material defects, and agree on the sample and budget before running. Randomize order and blind adjudication where practical.
- [ ] Join actual model-call usage to reviewer identity, run, revision, and finding disposition using retained records. Account for shared calls once, distinguish configured from observed model, separate incomplete, relayed, mixed-model and unattributed work, and retain missingness. Reuse #1159, #1182, #1125 and #1180; do not require additional agent narration where records suffice.
- [ ] Compare validated unique material findings, missed defects, unsupported findings, regressions from fixes, input/output/cache tokens, elapsed time, and downstream correction and delivery cost. Report per-reviewer and per-delivery distributions with denominators, as well as validated yield per token where meaningful. Do not treat the number of reported findings or agreement as quality.
- [ ] Evaluate reviewer model separately from panel size before using the results to inform #873's model allocation or escalation policy. Keep current authority and required coverage in place.


