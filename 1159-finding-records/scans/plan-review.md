# Plan review scan for #1159

## Review 2026-12-14T14:48Z

- Verdict: unsatisfied
- Reviewed: plan.md 7a5a7f48cb1f8c297a4daa5b5a0a1a7119aa0bb1, spec.md 4fb67932fd973fe1db4a54eec7882c6c81265d3c, .specify/memory/constitution.md absent, research.md b3df234a81245f80d27c52240e6c87d9193abbae, data-model.md 3e3ca242cb44e75e5cbbcc507cc421b540797714, quickstart.md aeb2137839e3112f06bce477e5eabe07babc958b, contracts/review-findings.md edc49923ee9a4250df50beac5cba062ee0fad213, contracts/measure-findings.md 7fb362fb6876699b90d88b01ea9aa22badd4edce, design.md 1146724f34d3010fc6fadb79e1358c3a61faed51, docs/architecture/design/1159-finding-identity-from-report-position.md e49af61a59ef0fc13265b16daf84a3ac26dc2a3d, docs/architecture/finding-records-beside-reports.md 6665a9bcb6eaa889f22e782e23b2672cd598431d, docs/architecture/install-history-in-event-log.md e33c282deca527b5e088aeabe6a6db62c126ad4e, docs/architecture/security-change-needs-threat-model.md 58068e67722e9e3867845671684dc44a966f967d, test-plan.md 66def9f6a7f2999cc07ebd7aa740c9d5c683ed20, testing-review.md 9740a906f4d20559dfd58a9fe2dc625e32488b48
- Review type: full (no plan copy from an earlier review)
- Open: BLOCKER 1 · MAJOR 18 · MINOR 12 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1159-finding-records/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-005, PR-006, PR-012) |
| Requirements and traceability | Outstanding (PR-001, PR-002, PR-006, PR-007, PR-008, PR-014) |
| Architecture and boundaries | Outstanding (PR-004, PR-005, PR-012, PR-013) |
| Adversarial implementation and verification | Outstanding (PR-001, PR-002, PR-010, PR-011) |
| Testing adequacy | Outstanding (PR-015 to PR-031, carried from TR-001 to TR-017) |
| Security and reliability | Outstanding (PR-003, PR-004, PR-009, PR-020) |

### Findings

- **PR-015, BLOCKER, open.** Carried from TR-001. C17 runs only `fanning-out-code-review` Step 5 on an installed tree. The `code-review` and `reviewing-security` edits (FR-012d) and the Step 4 format check (FR-012e) are never exercised, which `testing-policy` requires for a change under `wfctl/agents/`.
- **PR-001 to PR-005, MAJOR, open.** The format correction has no write path, since `relay` won't overwrite a report. A transcript install and its event are listed twice. A `code` entry marked `vulnerability: confirmed` without `security: true` keeps its details. The plan doesn't answer `security-change-needs-threat-model`. Research R10's claim about older readers contradicts `read_records`.
- **PR-016 to PR-028, MAJOR, open.** Carried from TR-002 to TR-014: test-plan gaps in cases and obligations.
- **PR-006 to PR-014 and PR-029 to PR-031, MINOR, open.** See the report.

## Review 2026-12-14T15:08Z

- Verdict: unsatisfied
- Reviewed: plan.md e354e73d7c91e3932d60c0453f17c4c3e0c9cb40, spec.md 4fb67932fd973fe1db4a54eec7882c6c81265d3c, .specify/memory/constitution.md absent, research.md 0bde89028f140b24a8a3bd0b858fcd818c0fd03a, data-model.md f858d40c072b26db4a2fb5b0089ab4824cc01c6f, quickstart.md aeb2137839e3112f06bce477e5eabe07babc958b, contracts/review-findings.md edc49923ee9a4250df50beac5cba062ee0fad213, contracts/measure-findings.md 7fb362fb6876699b90d88b01ea9aa22badd4edce, design.md 1146724f34d3010fc6fadb79e1358c3a61faed51, docs/architecture/design/1159-finding-identity-from-report-position.md e49af61a59ef0fc13265b16daf84a3ac26dc2a3d, docs/architecture/finding-records-beside-reports.md 9f0254d7130e6704950641ce948085cf855a9e99, docs/architecture/install-history-in-event-log.md e33c282deca527b5e088aeabe6a6db62c126ad4e, docs/architecture/security-change-needs-threat-model.md 58068e67722e9e3867845671684dc44a966f967d, test-plan.md fa4fa753b72c6719872acf55678f295dea2f4022, testing-review.md 0eb1ff2d2eb2c0c1da67ec2d1a9b69590520e5fa, plan-review.plan.md 7a5a7f48cb1f8c297a4daa5b5a0a1a7119aa0bb1 (base)
- Review type: re-review
- Open: BLOCKER 2 · MAJOR 16 · MINOR 17 · Fixed since the earlier review: 7
- Detail: /home/pfms/wfctl-specs/1159-finding-records/plan-review.md
- Reason: correction
- From fixes: 3

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-036, PR-042) |
| Requirements and traceability | Outstanding (PR-006, PR-007, PR-008, PR-014) |
| Architecture and boundaries | Outstanding (PR-012, PR-013) |
| Adversarial implementation and verification | Outstanding (PR-010, PR-011, PR-038) |
| Testing adequacy | Outstanding (PR-017 to PR-035, except fixed PR-015 and PR-016) |
| Security and reliability | Outstanding (PR-009, PR-037, PR-039, PR-040, PR-041) |

### Findings

- **PR-020, BLOCKER, open.** Carried from TR-006. C9 covers neither threat model W5, a `security: true` entry in another group, nor W7, a custom group running `reviewing-security`.
- **PR-033, BLOCKER, open.** Carried from TR-019. No case asserts a security entry's stored record has no commit SHA (W4), and W6's `rule` form has no case.
- **PR-037, PR-039, PR-040, MAJOR, open.** The format-only check lets a correction lower a severity, an unmarked `same_as` duplicate of a security finding keeps its details, and a security group added on the branch isn't treated as security.
- **PR-001 to PR-005, PR-015, PR-016, fixed.** R14, R12, R5, R15, and R10 now answer them, and C17 and C37 cover TR-001 and TR-002.
- **Remaining MAJOR and MINOR findings, open.** See the report.

## Review 2026-12-14T15:52Z

- Verdict: satisfied
- Reviewed: plan.md 8807b6c03343780c7826eeee42213afbc4ea061a, spec.md b93f0fe848416beda8be676c939afc0a6406189f, .specify/memory/constitution.md absent, research.md 6f8bd2a0eccb4493d6295bc5d37b9db763c54c75, data-model.md 79e0b3bf57326b6bcfe34ec651fc44ec8ce56d4b, quickstart.md aeb2137839e3112f06bce477e5eabe07babc958b, contracts/review-findings.md 1ef7999f0b11b70581492c2d1d1d56276c8d1115, contracts/measure-findings.md 61832d1254f63a4011cda52c6a0246b491b4aafb, design.md 5033723074d82d580bc569ec591c3ab6fea14f18, docs/architecture/design/1159-finding-identity-from-report-position.md a868efe0a6145a098e4b46accf203fb507a841c4, docs/architecture/finding-records-beside-reports.md 25a531358a923a5779f9e3231c113802e4be0e18, docs/architecture/install-history-in-event-log.md c9528e65811a0c8f820773d22ceb790971e4105e, docs/architecture/security-change-needs-threat-model.md 58068e67722e9e3867845671684dc44a966f967d, test-plan.md 1ffee73b22f66a66202e83de332d5c3cb13e7dd8, testing-review.md 602937810fc56f82423f9267b76beb77c1fe4fab, plan-review.plan.md e354e73d7c91e3932d60c0453f17c4c3e0c9cb40 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 3 · MINOR 7 · Fixed since the earlier review: 35
- Detail: /home/pfms/wfctl-specs/1159-finding-records/plan-review.md
- Reason: correction
- From fixes: 4

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Resolved (PR-036, PR-042 fixed) |
| Requirements and traceability | Outstanding (PR-045, PR-046, PR-047, PR-049) |
| Architecture and boundaries | Resolved (PR-012, PR-013 fixed) |
| Adversarial implementation and verification | Outstanding (PR-043) |
| Testing adequacy | Outstanding (PR-050, PR-051, PR-052) |
| Security and reliability | Outstanding (PR-044, PR-048) |

### Findings

- **PR-043, MAJOR, open.** The format-only comparison runs only when the coordinator kept `<slot>.before-format.md`, so a correction made without the copy is never compared.
- **PR-044, MAJOR, open.** The security-group lookup returns no groups when either `wfctl.json` has a problem, so a custom group running the security skill stops counting as security, which R5 says fails closed.
- **PR-050, MAJOR, open.** Carried from TR-022. C59 doesn't show that an opted-in security entry is still a security finding.
- **PR-045 to PR-049, PR-051, PR-052, MINOR, open.** The opt-in and the accepts haven't reached every artifact, `source_commit` and `duplicates` aren't in the data model, and two test plan gaps from TR-023 and TR-024. See the report.
- **PR-020, PR-033, and the 33 other findings open last round, fixed.** The round 2 fix pass and test-plan O47 to O67 answer them.

## Review 2026-12-14T16:43Z

- Verdict: unsatisfied
- Reviewed: plan.md 8807b6c03343780c7826eeee42213afbc4ea061a, spec.md b93f0fe848416beda8be676c939afc0a6406189f, .specify/memory/constitution.md absent, research.md 689fc86acfb07c1ed5c4e82891f3f5f71cd3e67d, data-model.md 79e0b3bf57326b6bcfe34ec651fc44ec8ce56d4b, quickstart.md aeb2137839e3112f06bce477e5eabe07babc958b, contracts/review-findings.md 1ef7999f0b11b70581492c2d1d1d56276c8d1115, contracts/measure-findings.md 61832d1254f63a4011cda52c6a0246b491b4aafb, design.md 5033723074d82d580bc569ec591c3ab6fea14f18, docs/architecture/design/1159-finding-identity-from-report-position.md a868efe0a6145a098e4b46accf203fb507a841c4, docs/architecture/finding-records-beside-reports.md 6919bb2f4a355d686b31976c912b298fc53a927d, docs/architecture/install-history-in-event-log.md c9528e65811a0c8f820773d22ceb790971e4105e, docs/architecture/security-change-needs-threat-model.md 58068e67722e9e3867845671684dc44a966f967d, test-plan.md 17c5af88bf5c0155d587503943233322b7086632, testing-review.md 58678ea3d6109331dfa2bc1ac4bcf2503fdc7724, tasks.md f5ed70c88265cd184a3cd76bcb846fdffda2f080, scans/analyze.md b2edc231dbae4ca9ea1fdb947a14d3c88ad1e1d5, plan-review.plan.md 8807b6c03343780c7826eeee42213afbc4ea061a (base)
- Review type: re-review
- Open: BLOCKER 2 · MAJOR 2 · MINOR 10 · Fixed since the earlier review: 1
- Detail: /home/pfms/wfctl-specs/1159-finding-records/plan-review.md
- Reason: changed-input
- From fixes: 1

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-045, PR-049, PR-057) |
| Architecture and boundaries | Outstanding (PR-048) |
| Adversarial implementation and verification | Outstanding (PR-046, PR-047, PR-056) |
| Testing adequacy | Outstanding (PR-050 to PR-055) |
| Security and reliability | Outstanding (PR-044) |

### Findings

- **PR-053, BLOCKER, open.** Carried from TR-025. The test plan's `Inputs` row for #1159 is stale, since the issue body changed at 16:26Z, and E3 doesn't name the two criteria #1039 added.
- **PR-054, BLOCKER, open.** Carried from TR-026. The issue's criterion that `wfctl status` reports a done plan review pass beside an undecided MAJOR has no obligation, escalation, or deferral in the test plan.
- **PR-044, MAJOR, open.** The security-group lookup still fails open when either `wfctl.json` has a problem.
- **PR-050, MAJOR, open.** Carried from TR-022. C59 doesn't show that an opted-in security entry stays a security finding.
- **PR-056, MINOR, open.** R9, the review-findings contract, the plan's case lists, and quickstart step 5 haven't caught up with R14's refusal writing the copy, and leave out C61. This is the one finding caused by an earlier fix.
- **PR-057, MINOR, open.** plan.md's Summary and R13 still say plan review findings are out of scope, and don't say #1182 ships them.
- **PR-045 to PR-049, PR-051, PR-052, PR-055, MINOR, open.** See the report.
- **PR-043, MAJOR, fixed.** R14's refusal now writes the copy itself.

## Review 2026-12-14T16:54Z

- Verdict: satisfied
- Reviewed: plan.md 8807b6c03343780c7826eeee42213afbc4ea061a, spec.md b93f0fe848416beda8be676c939afc0a6406189f, .specify/memory/constitution.md absent, research.md 689fc86acfb07c1ed5c4e82891f3f5f71cd3e67d, data-model.md 79e0b3bf57326b6bcfe34ec651fc44ec8ce56d4b, quickstart.md aeb2137839e3112f06bce477e5eabe07babc958b, contracts/review-findings.md 1ef7999f0b11b70581492c2d1d1d56276c8d1115, contracts/measure-findings.md 61832d1254f63a4011cda52c6a0246b491b4aafb, design.md 5033723074d82d580bc569ec591c3ab6fea14f18, docs/architecture/design/1159-finding-identity-from-report-position.md a868efe0a6145a098e4b46accf203fb507a841c4, docs/architecture/finding-records-beside-reports.md 6919bb2f4a355d686b31976c912b298fc53a927d, docs/architecture/install-history-in-event-log.md c9528e65811a0c8f820773d22ceb790971e4105e, docs/architecture/security-change-needs-threat-model.md 58068e67722e9e3867845671684dc44a966f967d, test-plan.md f811ceacf215bf0680a06c10805f8f8ac2bee88b, testing-review.md d33b82a04408b6115f2dc7ba714bd9bf19ac398c, tasks.md f5ed70c88265cd184a3cd76bcb846fdffda2f080, scans/analyze.md b2edc231dbae4ca9ea1fdb947a14d3c88ad1e1d5, plan-review.plan.md 8807b6c03343780c7826eeee42213afbc4ea061a (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 2 · MINOR 10 · Fixed since the earlier review: 2
- Detail: /home/pfms/wfctl-specs/1159-finding-records/plan-review.md
- Reason: correction
- From fixes: 0

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-045, PR-046, PR-047, PR-049, PR-056) |
| Requirements and traceability | Outstanding (PR-057) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Clear |
| Testing adequacy | Outstanding (PR-050, PR-051, PR-052, PR-055; PR-053 and PR-054 fixed) |
| Security and reliability | Outstanding (PR-044, PR-048) |

### Findings

- **PR-053, BLOCKER, fixed.** Carried from TR-025. The test plan's #1159 row matches the issue, #1182 has its own row, and E3 quotes both criteria #1039 added.
- **PR-054, BLOCKER, fixed.** Carried from TR-026. E3's answer places the `wfctl status` criterion in #1182, whose Scope carries it.
- **PR-044, MAJOR, open.** The security-group lookup still fails open when either `wfctl.json` has a problem.
- **PR-050, MAJOR, open.** Carried from TR-022. C59 doesn't show that an opted-in security entry stays a security finding.
- **PR-057, MINOR, open.** plan.md's Summary and R13 don't say #1182 ships the plan review criteria, or that this PR doesn't close #1159.
- **PR-045 to PR-049, PR-051, PR-052, PR-055, PR-056, MINOR, open.** Unchanged since the last round. See the report.
