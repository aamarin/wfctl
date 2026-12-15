# Plan review scan for #1182

## Review 2026-12-15T04:15Z

- Verdict: unsatisfied
- Reviewed: plan.md 2271e1a8d3c75188c338810f6705a887e7f4061b, spec.md ceceb2694bd2b4d78607837cae4b0ec62038ae0c, design.md cce9da19de5af4dab8a171f140c846e197bbcb37, research.md e68c5b06f750cd963c71f769583b4d6131d5606b, data-model.md 5faf2afbe45b216b2cf1de9cd778b7ae5d71fa1d, contracts/round-records.md 492b76a283843b5dad74c541182c679fc4a1e8f5, quickstart.md c2df9806723b405ceb9c8bb467b00f31dd2c551a, scans/clarify.md 4f9acb59738779102abe921f9a52725fbc99e056, test-plan.md adcadb67de64be705b3eb433ded1a860e076410a, testing-review.md b538b711f7f15b30e45c9bd0c48802bf572cf4cd, docs/architecture/finding-records-beside-reports.md bfa1aa83df44ba69853f61570b8b6918e81b8784, docs/architecture/design/1182-round-records-follow-report.md 3353bfbe3537c7dd43fafd707e9cd1689cc982e0, docs/architecture/design/1182-undecided-findings-readiness-line.md 250bd963ee0e6fd0d2d9537760fd7e677a2af6a1, docs/architecture/readiness-is-not-a-step-state.md 13b04260a9091492fd9444c4bf86284cd33c8026, .specify/memory/constitution.md absent
- Review type: full (no earlier report)
- Open: BLOCKER 4 · MAJOR 13 · MINOR 10 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1182-review-finding-records/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-019) |
| Requirements and traceability | Outstanding (PR-019, PR-021) |
| Architecture and boundaries | Outstanding (PR-023, PR-026) |
| Adversarial implementation and verification | Outstanding (PR-020, PR-022, PR-024, PR-025, PR-027) |
| Testing adequacy | Outstanding (TR-001 to TR-018) |
| Security and reliability | Outstanding (PR-019) |

### Findings

- **PR-001 to PR-018.** These carry TR-001 to TR-018 at the same priority: 3 BLOCKER, 9 MAJOR, and 6 MINOR, all gaps in `test-plan.md`.
- **PR-019, BLOCKER, open.** With the trunk not opted in, an `applied` security finding fixed by a plan edit is refused with its ref and refused without it.
- **PR-020, MAJOR, open.** Testing findings are fixed before the next testing review, and no recording step falls there.
- **PR-021, MAJOR, open.** The plan review lists `test-plan.md` by its whole-file hash, so an unchanged test plan passes as a fix.
- **PR-022, MAJOR, open.** A damaged round file has no time, so it can't be matched to a pass.
- **PR-023, MAJOR, open.** The `/plan-review` wrapper isn't granted the recording command.
- **PR-024 to PR-027, MINOR, open.** Bad field values, an ambiguous bare `same_as`, a readiness line that reads a step state, and undefined totals across rounds.

## Review 2026-12-15T04:19Z

- Verdict: satisfied
- Reviewed: plan.md 8530a935599ccec2cafe87c796a2a101af279409, spec.md adb1511408d3e386cc83c5979a411b639b8cd1fe, design.md fb2218b0a4c3766cb6e2188b90b312b1f88479a8, research.md bbe596a6279d2c9d571a9c9dab426d070a6a83d1, data-model.md 5faf2afbe45b216b2cf1de9cd778b7ae5d71fa1d, contracts/round-records.md 429964464bf963536eba867167b27a551d9ef0ea, quickstart.md d0da706a6daee112cdc2cde469eebf2aa5df4151, scans/clarify.md 4f9acb59738779102abe921f9a52725fbc99e056, test-plan.md 9bae10a3f475cad901a0fa57209e9a50f83ba706, testing-review.md 969e091a20e24831d39d659942c2ffb71148e9ec, docs/architecture/finding-records-beside-reports.md bfa1aa83df44ba69853f61570b8b6918e81b8784, docs/architecture/design/1182-round-records-follow-report.md 437c95b544dca7a4c14c29945017ee9e42a4617a, docs/architecture/design/1182-undecided-findings-readiness-line.md bbc2562f29d8e09eb2381a735f30de947cbcc01e, docs/architecture/readiness-is-not-a-step-state.md 13b04260a9091492fd9444c4bf86284cd33c8026, plan-review.plan.md 2271e1a8d3c75188c338810f6705a887e7f4061b, .specify/memory/constitution.md absent
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 3 · MINOR 3 · Fixed since the earlier review: 27
- Detail: /home/pfms/wfctl-specs/1182-review-finding-records/plan-review.md
- Reason: correction
- From fixes: 4

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Resolved (PR-019 fixed) |
| Requirements and traceability | Resolved (PR-019, PR-021 fixed) |
| Architecture and boundaries | Resolved (PR-023, PR-026 fixed) |
| Adversarial implementation and verification | Resolved (PR-020, PR-022, PR-024, PR-025, PR-027 fixed) |
| Testing adequacy | Outstanding (TR-019 to TR-024) |
| Security and reliability | Resolved (PR-019 fixed) |

### Findings

- **PR-001 to PR-027, fixed.** The report names the text that fixed each one.
- **PR-028 to PR-030, MAJOR, open.** They carry TR-019, TR-020, and TR-021, three missing cases in `test-plan.md`: a fix to a file no reviewed row names, a readable round beside a damaged one, and the group totals for `fixed` findings.
- **PR-031 to PR-033, MINOR, open.** They carry TR-022 to TR-024, three cases that don't name a state they cover.

## Review 2026-12-15T04:22Z

- Verdict: satisfied
- Reviewed: plan.md 8530a935599ccec2cafe87c796a2a101af279409, spec.md adb1511408d3e386cc83c5979a411b639b8cd1fe, design.md fb2218b0a4c3766cb6e2188b90b312b1f88479a8, research.md bbe596a6279d2c9d571a9c9dab426d070a6a83d1, data-model.md 5faf2afbe45b216b2cf1de9cd778b7ae5d71fa1d, contracts/round-records.md 429964464bf963536eba867167b27a551d9ef0ea, quickstart.md d0da706a6daee112cdc2cde469eebf2aa5df4151, scans/clarify.md 4f9acb59738779102abe921f9a52725fbc99e056, test-plan.md 10265138b0e9411fe3fac8fd26fd04331775b400, testing-review.md 8ca46f666ffa972fda23a257d81481800c68773b, docs/architecture/finding-records-beside-reports.md bfa1aa83df44ba69853f61570b8b6918e81b8784, docs/architecture/design/1182-round-records-follow-report.md 437c95b544dca7a4c14c29945017ee9e42a4617a, docs/architecture/design/1182-undecided-findings-readiness-line.md bbc2562f29d8e09eb2381a735f30de947cbcc01e, docs/architecture/readiness-is-not-a-step-state.md 13b04260a9091492fd9444c4bf86284cd33c8026, plan-review.plan.md 8530a935599ccec2cafe87c796a2a101af279409, .specify/memory/constitution.md absent
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 1 · Fixed since the earlier review: 6
- Detail: /home/pfms/wfctl-specs/1182-review-finding-records/plan-review.md
- Reason: correction

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Resolved (PR-019 fixed) |
| Requirements and traceability | Resolved (PR-019, PR-021 fixed) |
| Architecture and boundaries | Resolved (PR-023, PR-026 fixed) |
| Adversarial implementation and verification | Resolved (PR-020, PR-022, PR-024, PR-025, PR-027 fixed) |
| Testing adequacy | Outstanding (TR-025) |
| Security and reliability | Resolved (PR-019 fixed) |

### Findings

- **PR-028 to PR-033, fixed.** `test-plan.md` now has C43 to C45 and names the missing states.
- **PR-034, MINOR, open.** It carries TR-025: C44 doesn't say the damaged file is the later of the two. The test sets that order when it's written in T015.
