# Plan review scan for #1318

## Review 2026-12-19T21:54Z

- Verdict: unsatisfied
- Reviewed: plan.md 908ef5bb3b74e9687d1d66633202d1afd976d9a5, spec.md b07854b319c170bede4e6e28a50380ce1f3d08c8, .specify/memory/constitution.md absent, design.md 44b58fbaaa944bbe949c3cc0094cbbe49ca80e0c, docs/architecture/review-judged-by-current-rules.md 9ad7d90b061aef4407dd71bb96b5b3304629931b, docs/architecture/design/1318-rules-check-in-wfctl.md 7e009dc718b1e0a179e42fa67ad75f9863334985, research.md e191d564052fcdd93e076c780cf63d08e0962e98, data-model.md 09ade69c7ecd017b0a5ec613deecb2f0981c421a, contracts/check-reviews.md 9dc912e54ad7cb741f36594daded1ae9bd3853f0, quickstart.md e69d6eccfa033b514e42c9193234ae1e71eeede6, test-plan.md (planned part) 36cb915881d1cd6d6441fdddcdd88b792dddaa78, testing-review.md 33b4e5a0a737c3ee988cefa243465fe42a058c28
- Review type: full (no earlier report)
- Open: BLOCKER 1 · MAJOR 6 · MINOR 4 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1318-stale-review-pass/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-001, PR-011) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Clear |
| Testing adequacy | Outstanding (PR-001 to PR-010) |
| Security and reliability | Clear |

### Findings

- **PR-001, BLOCKER, open.** FR-012 wants AGENTS.md's read-back commands to confirm the up-to-date setting, and no plan step or case covers it.
- **PR-002 to PR-007, MAJOR, open.** C11 doesn't check where the two values come from; C23 can pass against one-base code; no case for the retargeted stacked PR; C15 can pass for the wrong refusal; no case for empty values; FR-013 traces to nothing.
- **PR-008 to PR-010, MINOR, open.** No passing two-base head, C14 doesn't read `check reviews` output, sandbox cases have no control run.
- **PR-011, MINOR, open.** design.md and the contract give different failure wording.

## Review 2026-12-19T22:04Z

- Verdict: satisfied
- Reviewed: plan.md 2c5d50690e9c0dfe9585413452b5532fcef0ef1f, spec.md b07854b319c170bede4e6e28a50380ce1f3d08c8, .specify/memory/constitution.md absent, design.md 44b58fbaaa944bbe949c3cc0094cbbe49ca80e0c, docs/architecture/review-judged-by-current-rules.md 9ad7d90b061aef4407dd71bb96b5b3304629931b, docs/architecture/design/1318-rules-check-in-wfctl.md 7e009dc718b1e0a179e42fa67ad75f9863334985, research.md e191d564052fcdd93e076c780cf63d08e0962e98, data-model.md 09ade69c7ecd017b0a5ec613deecb2f0981c421a, contracts/check-reviews.md 9dc912e54ad7cb741f36594daded1ae9bd3853f0, quickstart.md e69d6eccfa033b514e42c9193234ae1e71eeede6, test-plan.md (planned part) c57a7525d71f9f2c216c1dd34233b7388ab12f73, testing-review.md 6a13019fcdb078031a19105f04ab268af67591d7
- Review type: full (no plan copy from the earlier review)
- Open: BLOCKER 0 · MAJOR 3 · MINOR 6 · Fixed since the earlier review: 7
- Detail: /home/pfms/wfctl-specs/1318-stale-review-pass/plan-review.md
- Reason: correction
- From fixes: 0

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-011, PR-016) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Clear |
| Testing adequacy | Outstanding (PR-008 to PR-010, PR-012 to PR-015) |
| Security and reliability | Clear |

### Findings

- **PR-001 to PR-007, fixed.** The plan and test plan now cover the read-back, the source of both values, the merge-base arrangement, the retargeted stacked PR, the reason for the refusal, empty values, and the release note.
- **PR-012 to PR-014, MAJOR, open.** C19 can be refused for another reason, the error cases assert only exit 1, and C5 doesn't assert the remedy.
- **PR-008 to PR-010, PR-015, MINOR, open.** No passing two-base head, C14 doesn't read `check reviews` output, the sandbox cases have no control run, and the completion criteria name no checks.
- **PR-011, PR-016, MINOR, open.** design.md and the contract word one failure differently, and plan.md's case list stops at C23.

## Review 2026-12-19T23:20Z

- Verdict: satisfied
- Reviewed: plan.md e05cdab1db814240a1880c51c82e80ff34f6fed5, spec.md b07854b319c170bede4e6e28a50380ce1f3d08c8, .specify/memory/constitution.md absent, design.md 44b58fbaaa944bbe949c3cc0094cbbe49ca80e0c, docs/architecture/review-judged-by-current-rules.md 9ad7d90b061aef4407dd71bb96b5b3304629931b, docs/architecture/design/1318-rules-check-in-wfctl.md 7e009dc718b1e0a179e42fa67ad75f9863334985, research.md e191d564052fcdd93e076c780cf63d08e0962e98, data-model.md 09ade69c7ecd017b0a5ec613deecb2f0981c421a, contracts/check-reviews.md 9dc912e54ad7cb741f36594daded1ae9bd3853f0, quickstart.md e69d6eccfa033b514e42c9193234ae1e71eeede6, test-plan.md (planned part) 34fa10ca290065b4cb21b283132d4ae6ec983a20, testing-review.md 756aeb61cd733f68520ba6de0a7f14d65a2fd489, plan-review.plan.md 2c5d50690e9c0dfe9585413452b5532fcef0ef1f (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 1 · MINOR 6 · Fixed since the earlier review: 3
- Detail: /home/pfms/wfctl-specs/1318-stale-review-pass/plan-review.md
- Reason: correction

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-011, PR-016) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Clear |
| Testing adequacy | Outstanding (PR-008 to PR-010, PR-015, PR-017) |
| Security and reliability | Clear |

### Findings

- **PR-012 to PR-014, fixed.** C19 requires every other check green, the error cases assert their cause on a reviewed head, and C5 asserts the remedy.
- **PR-017, MAJOR, open.** C21 states no outcome or history that tells the default branch apart from the head's `wfctl.json` trunk, so code that reads that key can pass it.
- **PR-008 to PR-010, PR-015, MINOR, open.** No passing two-base head, C14 doesn't read `check reviews` output, the sandbox cases have no control run, and the completion criteria name no checks.
- **PR-011, PR-016, MINOR, open.** design.md and the contract word one failure differently, and plan.md's case list stops at C23.

## Review 2026-12-19T23:58Z

- Verdict: satisfied
- Reviewed: plan.md dfb148f15aacee3e46836a0e622491f161cbf893, spec.md b07854b319c170bede4e6e28a50380ce1f3d08c8, .specify/memory/constitution.md absent, design.md 44b58fbaaa944bbe949c3cc0094cbbe49ca80e0c, docs/architecture/review-judged-by-current-rules.md 9ad7d90b061aef4407dd71bb96b5b3304629931b, docs/architecture/design/1318-rules-check-in-wfctl.md 7e009dc718b1e0a179e42fa67ad75f9863334985, research.md e191d564052fcdd93e076c780cf63d08e0962e98, data-model.md 09ade69c7ecd017b0a5ec613deecb2f0981c421a, contracts/check-reviews.md 9dc912e54ad7cb741f36594daded1ae9bd3853f0, quickstart.md e69d6eccfa033b514e42c9193234ae1e71eeede6, test-plan.md (planned part) 631cc3e3ce050a2fdf1d3b8399b05b855e26a1d4, testing-review.md f1e33ae2bb9163ddaab9635abe8c9d874c72eb51, plan-review.plan.md e05cdab1db814240a1880c51c82e80ff34f6fed5 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 1 · MINOR 9 · Fixed since the earlier review: 1
- Detail: /home/pfms/wfctl-specs/1318-stale-review-pass/plan-review.md
- Reason: correction

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-011, PR-016) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Clear |
| Testing adequacy | Outstanding (PR-008 to PR-010, PR-015, PR-018 to PR-021) |
| Security and reliability | Clear |

### Findings

- **PR-017, fixed.** C21 states a history and an outcome that only the given default branch produces.
- **PR-018, MAJOR, open.** C18 doesn't say what the docs must contain, so it can pass on docs that weren't updated.
- **PR-008 to PR-011, PR-015, PR-016, PR-019 to PR-021, MINOR, open.** Test cases that could be stronger and two planning documents that disagree in wording; none weakens the planned merge gate.
