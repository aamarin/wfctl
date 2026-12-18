# Plan review scan for #1278

## Review 2026-12-18T21:57Z

- Verdict: unsatisfied
- Reviewed: plan.md e5e1d00f969d23cba5fefb2fd697bd935057383e, spec.md 81c3980e0696b9ccf18f450fb014a3a016d6c2f2, .specify/memory/constitution.md absent, design.md 9a110a96037009b9194a0ab2a22cec0262409ead, research.md 4c63a11a588467db78741f97a7a10eb1da5cd87d, data-model.md 124ff1c06e4c3dfd46df3416836c5c56dfa470e9, quickstart.md 5471bac0a929f118f997ae28bb9bd377a675fda0, contracts/cli.md 773b0f0ea2c7b05cd887f82fd53565a134fc1651, agreed-scope.md 02cbb9fddecfc02c53229a67b67975818b4dc54c, test-plan.md (planned part) 4a2303a989e6bec39300daf4558e9d3e8519231b, testing-review.md 57f92d85072a07ceea5569cf0e2a83834db3d3b0, docs/architecture/design/1278-coverage-prints-with-scope-check.md 7d8b19d3318679dfde30c00cd26ddce492e9c74c, docs/architecture/walkthrough-evidence-goes-stale.md 5da2fe3337d4f3168ab226b7f92288de2775865b, docs/architecture/design/plan-review-boundaries.md d42bf8973577c710e0c1e558f0bfc8fd204fa105
- Review type: full (no earlier report and no plan copy)
- Open: BLOCKER 3 · MAJOR 7 · MINOR 7 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1278-acceptance-trace/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-013) |
| Requirements and traceability | Outstanding (PR-017) |
| Architecture and boundaries | Outstanding (PR-014, PR-016) |
| Adversarial implementation and verification | Outstanding (PR-015) |
| Testing adequacy | Outstanding (PR-001 to PR-012, carried from TR-001 to TR-012) |
| Security and reliability | Deferred (the change adds read-only checks and touches no trust boundary) |

### Findings

- **PR-001, BLOCKER, open.** From TR-001: FR-008's "no agreed scope saved prints no coverage line" has no obligation or case in `test-plan.md`.
- **PR-002, BLOCKER, open.** From TR-002: C25 reuses a guard test whose path never loads `_pre_open.py`, so it can't show O26.
- **PR-013, BLOCKER, open.** `plan.md § Open for the maintainer` item E1 has no recorded answer. Waits on the maintainer.
- **PR-003 to PR-007, MAJOR, open.** From TR-003 to TR-007: missing cases for pre-open's unknown-number and earlier-scope problems, the commit-list limit, alternate `ran at` forms, a missing `Case evidence` table, and the scope check's exit codes 1 and 2.
- **PR-014, MAJOR, open.** `plan.md § Implementation outline` step 6.3 edits the pipeline-neutral `skills/plan-review/SKILL.md`, which `plan-review-boundaries.md` keeps free of wfctl text.
- **PR-015, MAJOR, open.** `research.md`'s `git log … -- <pathspec>` call is unverified, and history simplification can hide the merge from `main`.
- **PR-008 to PR-012, PR-016, PR-017, MINOR, open.** Test plan wording and coverage gaps, under-specified wiring in `cli.py`, and no plan step for FR-015 or SC-004.

## Review 2026-12-18T22:06Z

- Verdict: unsatisfied
- Reviewed: plan.md 6440f79f9ec0f94df4d40cbfc25dbb963542a0e5, plan-review.plan.md e5e1d00f969d23cba5fefb2fd697bd935057383e (base), spec.md 81c3980e0696b9ccf18f450fb014a3a016d6c2f2, .specify/memory/constitution.md absent, design.md 9a110a96037009b9194a0ab2a22cec0262409ead, research.md 4c63a11a588467db78741f97a7a10eb1da5cd87d, data-model.md 124ff1c06e4c3dfd46df3416836c5c56dfa470e9, quickstart.md 5471bac0a929f118f997ae28bb9bd377a675fda0, contracts/cli.md 773b0f0ea2c7b05cd887f82fd53565a134fc1651, agreed-scope.md 02cbb9fddecfc02c53229a67b67975818b4dc54c, test-plan.md (planned part) ebfb90c55f6779a32340d5942c7cea694c096d64, testing-review.md a77a9a5bd404fff22b5db6089294fdc441cafc8e, and the three design records at their earlier identities
- Review type: re-review
- Open: BLOCKER 1 · MAJOR 1 · MINOR 9 · Fixed since the earlier review: 10
- Detail: /home/pfms/wfctl-specs/1278-acceptance-trace/plan-review.md
- Reason: correction
- From fixes: 3

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-013) |
| Requirements and traceability | Outstanding (PR-017) |
| Architecture and boundaries | Outstanding (PR-016; PR-014 fixed) |
| Adversarial implementation and verification | Outstanding (PR-021; PR-015 fixed) |
| Testing adequacy | Outstanding (PR-008, PR-010 to PR-012, PR-018 to PR-020; PR-001 to PR-007 and PR-009 fixed) |
| Security and reliability | Deferred (the change adds read-only checks and touches no trust boundary) |

### Findings

- **PR-013, BLOCKER, open.** `plan.md § Open for the maintainer` item E1 still has no answer. Waits on the maintainer.
- **PR-020, MAJOR, open.** From TR-015, repeats PR-007: the exit code is shown only for the uncovered and no-plan states.
- **PR-018, PR-019, MINOR, open.** From TR-013 and TR-014, repeating PR-004 and PR-005: no case for one or two later commits, or for the 7 - 40 character limits.
- **PR-021, MINOR, open.** `research.md` still gives the plain `git log`, and the reviewer's scratch repository with a `--no-ff` merge listed the merge in both forms.
- **PR-001 to PR-007, PR-009, PR-014, PR-015, fixed.** Fixed by the test plan's O26 and O28 - O30, C10, C11, C27 - C31, and by `plan.md § Implementation outline` steps 3 and 6.3.

## Review 2026-12-18T22:42Z

- Verdict: satisfied
- Reviewed: plan.md 0f5366aab78fd4fde251b4ad38f26d16cf100f05, plan-review.plan.md 6440f79f9ec0f94df4d40cbfc25dbb963542a0e5 (base), spec.md 2f41d04c5bb9409154d6284bfe2e8fe755a13c54, .specify/memory/constitution.md absent, design.md 9a110a96037009b9194a0ab2a22cec0262409ead, research.md 4c63a11a588467db78741f97a7a10eb1da5cd87d, data-model.md 124ff1c06e4c3dfd46df3416836c5c56dfa470e9, quickstart.md 5471bac0a929f118f997ae28bb9bd377a675fda0, contracts/cli.md 773b0f0ea2c7b05cd887f82fd53565a134fc1651, agreed-scope.md aa2dbca45c7a799bc861fb1a81b7ce6d52c8ee1f, test-plan.md (planned part) aa68ecd2480883f491a920236c8d4b02c26264f3, testing-review.md 26659affcb18a3fb834ed6017a576ec0350b172e, docs/architecture/design/1278-coverage-prints-with-scope-check.md 7d8b19d3318679dfde30c00cd26ddce492e9c74c, docs/architecture/walkthrough-evidence-goes-stale.md 5da2fe3337d4f3168ab226b7f92288de2775865b, docs/architecture/design/plan-review-boundaries.md d42bf8973577c710e0c1e558f0bfc8fd204fa105
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 1 · MINOR 10 · Fixed since the earlier review: 2
- Detail: /home/pfms/wfctl-specs/1278-acceptance-trace/plan-review.md
- Reason: correction
- From fixes: 2

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Resolved (PR-013 fixed) |
| Requirements and traceability | Outstanding (PR-017) |
| Architecture and boundaries | Outstanding (PR-016) |
| Adversarial implementation and verification | Outstanding (PR-021) |
| Testing adequacy | Outstanding (PR-008, PR-010 to PR-012, PR-018, PR-019, PR-022, PR-023; PR-020 fixed) |
| Security and reliability | Deferred (the change adds read-only checks and touches no trust boundary) |

### Findings

- **PR-022, MAJOR, open.** From TR-016, repeats PR-020: C32 asserts only exit 0, so it can't fail first or show that each coverage state was reached.
- **PR-008, PR-010 to PR-012, PR-016 to PR-019, PR-021, PR-023, MINOR, open.** Test plan wording and coverage gaps, under-specified wiring in `cli.py`, no plan step for FR-015 or SC-004, the `git log` call in `research.md`, and stale E1 text.
- **PR-013, PR-020, fixed.** Fixed by the maintainer's amendment recorded in `plan.md`, and by C32.
