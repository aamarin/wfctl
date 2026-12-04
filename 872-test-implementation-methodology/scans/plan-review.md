# Plan review scan for #872

## Review 2026-12-04T21:15Z
- Verdict: satisfied
- Reviewed: plan.md f84e11f969c6464ef43fb80e587af6adbfa5892a, spec.md e5b9b9ec6dae86c605d991279b3c47575986c125, .specify/memory/constitution.md absent, design.md a270b77b83b65f8cc68e4177f0f40397fee19692, docs/architecture/design/872-test-guidance-split-by-reason-to-change.md 9f82f4ba86324b02cef36a7612b32145793e7747, docs/architecture/implementation-evidence-in-test-plan.md 24ac0aab6be789e1a5f02687e76ee5e673b31c0f, research.md 62dbc2c79b6f9d6cc6cb6a586d2dc7ee9e2ccc1d, data-model.md acf87d75e49edb51eb0ff498e9e7bb8507c2ad7e, quickstart.md ed6342fd137a6275854b359e8355c09930305a6b, contracts/implementation-section.md c3c00d6873acd2f30b4d0d90ff7b5b5158fe53f6, test-plan.md f8245df34f29578edb9433d0e2ef7b7fc5b41328, docs/architecture/test-plan-in-spec-folder.md ed4ccfd53c16450939eeeac77878536606ef86cf, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1
- Review type: full (no earlier report)
- Open: BLOCKER 0 · MAJOR 5 · MINOR 5 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/872-test-implementation-methodology/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-003, PR-007, PR-010) |
| Architecture and boundaries | Outstanding (PR-006, PR-008) |
| Adversarial implementation and verification | Outstanding (PR-001, PR-002, PR-004, PR-005, PR-009) |
| Security and reliability | Deferred (the change is Markdown guidance and tests that read it; it adds no gate and crosses no trust boundary) |

### Findings

- **PR-001, MAJOR, open.** `plan.md §Implementation order` commits the tests before `implementing-the-plan.md` exists, so they fail on `FileNotFoundError`, which `spec.md §FR-004` says isn't evidence. Stands because the plan orders the tests first.
- **PR-002, MAJOR, open.** A recorded failing commit stops resolving after a rebase, and nothing says what happens then or where a squashed branch's commits are found. Stands because the contract treats commit ids as durable.
- **PR-003, MAJOR, open.** The no-spec route has no point after the code that finishes the `Implementation` section. Stands because only the implement wrapper carries FR-018's deadline.
- **PR-004, MAJOR, open.** `Fails before` means regression-only in `plan-contract.md`, `SKILL.md`, and the implement wrapper, and every new added-behavior case in `spec.md §FR-003`. Stands because the plan doesn't change those sentences.
- **PR-005, MAJOR, open.** The examples record real changes whose history can't supply the evidence `spec.md §FR-013` asks for. Stands because the plan doesn't say whether the sections are illustrative.
- **PR-006, MINOR, open.** The placement reads "after Assessment" in the record, FR-001, and O1, and "last" in the contract and C1; `/plan-review`'s fallback would append a missing `Assessment` after `Implementation`.
- **PR-007, MINOR, open.** No case for SC-004, the last-run commit in FR-002, or the sub-feature and squash edge cases.
- **PR-008, MINOR, open.** Two sub-features in one wave can write the same parent plan, and no rule says who writes which rows.
- **PR-009, MINOR, open.** The contract's example nests `##` and `### Cases` headings that the test helpers read as section ends, and `Cases` repeats a plan section's name.
- **PR-010, MINOR, open.** Focused feedback, regression runs, fixtures, and `wfctl verify` from the issue are neither planned nor ruled out.

## Review 2026-12-04T21:19Z
- Verdict: satisfied
- Reviewed: plan.md b1a52b81f7a6ca4b3745dc8118dc828b944c902c, spec.md 47383843e53f9a00b1384a16e2a5234fc8dce6e9, .specify/memory/constitution.md absent, design.md a270b77b83b65f8cc68e4177f0f40397fee19692, docs/architecture/design/872-test-guidance-split-by-reason-to-change.md 9f82f4ba86324b02cef36a7612b32145793e7747, docs/architecture/implementation-evidence-in-test-plan.md 24ac0aab6be789e1a5f02687e76ee5e673b31c0f, research.md 62dbc2c79b6f9d6cc6cb6a586d2dc7ee9e2ccc1d, data-model.md acf87d75e49edb51eb0ff498e9e7bb8507c2ad7e, quickstart.md ed6342fd137a6275854b359e8355c09930305a6b, contracts/implementation-section.md 4b8ee6d32d738e713ee779fafc96e923ab8c35d7, test-plan.md a95b9e02033f924f7c5db6f723c7dd6e829d60ce, docs/architecture/test-plan-in-spec-folder.md ed4ccfd53c16450939eeeac77878536606ef86cf, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, plan-review.plan.md f84e11f969c6464ef43fb80e587af6adbfa5892a (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 3 · Fixed since the earlier review: 10
- Detail: /home/pfms/wfctl-specs/872-test-implementation-methodology/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-011, PR-013) |
| Architecture and boundaries | Resolved (PR-006, PR-008 fixed) |
| Adversarial implementation and verification | Outstanding (PR-012) |
| Security and reliability | Deferred (the change is Markdown guidance and tests that read it; it adds no gate and crosses no trust boundary) |

### Findings

- **PR-001 to PR-010, fixed.** Fixed by the revised `plan.md §Implementation order`, `§Running tests`, `§Sub-features`, and `§Source Code`; `spec.md` FR-001, FR-003, FR-011, FR-018 to FR-022; contract rules 2, 9, and 10 and its renamed subsections; and test plan obligations O17 to O24 with cases C15 to C19.
- **PR-011, MINOR, open.** SC-001, quickstart steps 1 and 2, and the design record's Verification still say the installed reference is read before each test, while the revised order writes the tests against a stub. Stands because those three texts weren't revised.
- **PR-012, MINOR, open.** `data-model.md` still names the subsection `Cases`, which the contract renamed `Case evidence`.
- **PR-013, MINOR, open.** O5 and C5 don't name fixtures and test data, which FR-011 now lists.
