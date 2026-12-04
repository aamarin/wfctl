# Plan review scan for #947

## Review 2026-12-03T22:53Z

- Verdict: satisfied
- Reviewed: plan.md 2ab651bb3aea8985c06202368f2c95df7ee6d3a6, spec.md 470d424bc5da2e4103e9a07dfb72d587d2e07d48, .specify/memory/constitution.md absent, design.md 225427b606c6af423ca1b4b983449b818eb2f271, research.md 1417989565e9c123ee79a7853b286a3f9af3816c, data-model.md 900f69995ade6f8cc0d8e4d4b838508b84c852e6, quickstart.md 597607ed09bb0e604a29c874d693345543e6d05b, contracts/doctor-and-accept.md f50d7a5861f635876282ec54ff82cecdd868bb35, test-plan.md fe38bea9f71a00a1dedce999f4848306c6173dbc
- Review type: full (no earlier report, so no plan copy to diff against)
- Open: BLOCKER 0 · MAJOR 1 · MINOR 7 · Fixed since the earlier review: 0
- Detail: /Users/andremarin/Development/wfctl-specs/947-threat-markers/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-004) |
| Requirements and traceability | Outstanding (PR-001, PR-003, PR-007) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-002, PR-006, PR-008) |
| Security and reliability | Outstanding (PR-005) |

### Findings

- **PR-001, MAJOR, open.** `plan.md` puts the check in `accept_blockers` with no status condition, and `data-model.md` says accept refuses a non-proposed record first. `cli.py` lets an accepted record through to the blockers when it needs a re-accept or a redraw, so those paths would refuse a mismatch that FR-012 and C20 say stays quiet. Stands because the plan doesn't say which way those paths go.
- **PR-002, MINOR, open.** C12 checks only accepted records, which the status filter already silences, so it can't fail for the reason SC-003 exists. Stands because no case runs the check over the repo's proposed records.
- **PR-003, MINOR, open.** C14 asserts FR-001 and FR-003 only, and the spec's Validation Strategy asks for FR-001 to FR-007. Stands because FR-002, FR-004, and FR-005 have no assertion.
- **PR-004, MINOR, open.** The contract shows doctor lines as `warning  my-record  <msg>`, and doctor prints `⚠ <slug>: <msg>`. The contract's order also differs from `data-model.md`'s. Stands because both artifacts still disagree with the code and each other.
- **PR-005, MINOR, open.** Neither `research.md` nor `data-model.md` says how heading case is matched, so `## Threat Model` or `### Must Keep Catching` turns the check off silently. Stands because the matching rule isn't stated.
- **PR-006, MINOR, open.** In a record with several drawings, one broken SVG is dropped by `_svg_drawings`, and every item coded only on it then warns "has no marker", against the spec's edge case. Stands because the plan doesn't quiet the check when any drawing has a problem.
- **PR-007, MINOR, open.** An uncoded item in a record whose other items carry codes gets no notice. Stands because no requirement asks for one.
- **PR-008, MINOR, open.** The contract's example marker sits over the skeleton's own edge label, which would show in the evidence PNG. Stands because the example's coordinates are unchanged.

## Review 2026-12-03T23:46Z

- Verdict: satisfied
- Reviewed: plan.md 13d7361ea6781a1dcba9c32fd5aa023bcad0d33c, spec.md b97d74fb859b0fe269c174ba7100e26b6c8e5b16, .specify/memory/constitution.md absent, design.md 225427b606c6af423ca1b4b983449b818eb2f271, research.md ecfc7871dcd236ec1c0e48c5c088438687d92d31, data-model.md 6bd8af19af24e7a7b1a26b0b1bfe0852db30bf3b, quickstart.md 597607ed09bb0e604a29c874d693345543e6d05b, contracts/doctor-and-accept.md 9d795ca161b34f8e49ff512cb3b17a1dc945622e, test-plan.md c54100b1c7dfabcbb74081db8b35abc1ad6eb0ab, plan-review.plan.md 2ab651bb3aea8985c06202368f2c95df7ee6d3a6 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 2 · Fixed since the earlier review: 8
- Detail: /Users/andremarin/Development/wfctl-specs/947-threat-markers/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Resolved (PR-004 fixed) |
| Requirements and traceability | Outstanding (PR-010) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-009) |
| Security and reliability | Outstanding (PR-009) |

### Findings

- **PR-009, MINOR, open.** The artifacts don't say whether a heading must match in full or only at its start, and R-003 claims agreement with `has_threat_model(any_case=True)`, which also accepts other heading levels and forms. Stands because C8 tests only a case difference.
- **PR-010, MINOR, open.** The spec says the list-only checks still run when an SVG is broken, and the data model silences everything when the record's only SVG is broken. Stands because the two artifacts disagree and no case covers a single broken SVG with a list problem.
- **PR-001, MAJOR, fixed.** Fixed by FR-017 and clarify Q5, the data model's `needs_redraw` and `needs_reaccept` paragraph, and O25/C25.
- **PR-002, MINOR, fixed.** Fixed by C12, which now runs over proposed and accepted records.
- **PR-003, MINOR, fixed.** Fixed by C14, which now asserts FR-001 to FR-005.
- **PR-004, MINOR, fixed.** Fixed by the contract's doctor block, now in doctor's `⚠ <slug>: <message>` form and the data model's order.
- **PR-005, MINOR, fixed.** Fixed by R-003 and the data model, which match headings without regard to case, and by C8.
- **PR-006, MINOR, fixed.** Fixed by the broken-SVG flag in the data model, which skips the marker comparison, and by C11.
- **PR-007, MINOR, fixed.** Fixed by FR-021, the data model's uncoded-item row, and O26/C26.
- **PR-008, MINOR, fixed.** Fixed by moving the contract's example marker to x 168, clear of the edge label.

## Review 2026-12-04T00:14Z

- Verdict: satisfied
- Reviewed: plan.md 1bf631107b60d2b29c5ac31681778793e25adebd, spec.md 6582a05182ed53a631b7e08331b3c202c1dd1dfd, .specify/memory/constitution.md absent, design.md 17c479aea625f7e02112b115205cca89bf9d75cc, research.md 42dab2f1ebf69bea31cb281c60c7ebbf1dda4c88, data-model.md b65f6e05a29b0093ac8f4fce34dd6ccaeec6d217, quickstart.md 597607ed09bb0e604a29c874d693345543e6d05b, contracts/doctor-and-accept.md 59f5fc3695b7308a697fc80d3eb87a619ba92357, test-plan.md 789197ec613d0d2008267dda96ce6f80389d563c, plan-review.plan.md 13d7361ea6781a1dcba9c32fd5aa023bcad0d33c (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 3 · Fixed since the earlier review: 2
- Detail: /Users/andremarin/Development/wfctl-specs/947-threat-markers/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-011) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-013) |
| Security and reliability | Outstanding (PR-012) |

### Findings

- **PR-011, MINOR, open.** FR-023 prints the placement note whenever the marker check passes, and the data model and contract print it only once every blocker passes. Stands because the two disagree and C28 covers only the all-pass case.
- **PR-012, MINOR, open.** An item is only a numbered line, so a threat model written with bullet items has no items, FR-022 never fires, and the record passes accept. Stands because it conflicts with the decision that no mismatch gets through by any route.
- **PR-013, MINOR, open.** C12 doesn't say which status it passes. With real statuses no record can warn, and with `proposed=True` six accepted records get "items have no codes". Stands because the case either proves nothing or fails on a correct tree.
- **PR-009, MINOR, fixed.** Fixed by the spec's edge case, R-003, and the data model, which state a prefix match at a fixed level with case ignored, and by C8.
- **PR-010, MINOR, fixed.** Fixed by FR-012, the data model's second condition, and the C11 case where the only SVG is broken.

## Review 2026-12-04T00:18Z

- Verdict: satisfied
- Reviewed: plan.md 0a6f23f364474b08060ebc7e570253eb46c9a6a8, spec.md ca3b9d0086e2ec2327b78820971139ff611d033a, .specify/memory/constitution.md absent, design.md 17c479aea625f7e02112b115205cca89bf9d75cc, research.md 884d542237684cc7f1dcfed0cb3b2542de1a5ab1, data-model.md 8b06f0b4d2b4aaf315d926be3c753c250117118c, quickstart.md 597607ed09bb0e604a29c874d693345543e6d05b, contracts/doctor-and-accept.md 59f5fc3695b7308a697fc80d3eb87a619ba92357, test-plan.md 10cbcd207442ef83ea79aea4324843615eaf1bae, plan-review.plan.md 1bf631107b60d2b29c5ac31681778793e25adebd (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 1 · Fixed since the earlier review: 3
- Detail: /Users/andremarin/Development/wfctl-specs/947-threat-markers/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-014) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Resolved (PR-013 fixed) |
| Security and reliability | Resolved (PR-012 fixed) |

### Findings

- **PR-014, MINOR, open.** The data model ties the placement note to `accept_blockers` alone, and accept also refuses through `kind_refusals` and the predecessor check, so the note can print above a refusal. Stands because no artifact places the note after every refusal and C28 can't tell the two apart.
- **PR-011, MINOR, fixed.** Fixed by FR-023's "no blocker of any kind" and C28's blocked case.
- **PR-012, MINOR, fixed.** Fixed by counting bulleted items as items in the spec, R-003, and the data model, and by C27's bullet case.
- **PR-013, MINOR, fixed.** Fixed by C12 running each record's real status and asserting the reader finds items in each existing threat model, and by the plan's Scale line.
