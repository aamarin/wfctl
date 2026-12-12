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

## Review 2026-12-05T13:50Z
- Verdict: satisfied
- Reviewed: plan.md b1a52b81f7a6ca4b3745dc8118dc828b944c902c, spec.md 573cd6c6160c7082083007bc3d884dd6a1a59c14, .specify/memory/constitution.md absent, design.md a270b77b83b65f8cc68e4177f0f40397fee19692, docs/architecture/design/872-test-guidance-split-by-reason-to-change.md fb48d6aa69be406d819eb85acbef7208fba0702a, docs/architecture/implementation-evidence-in-test-plan.md b74a415b6f957fdfd450f98b7aa252009ac2271e, research.md 62dbc2c79b6f9d6cc6cb6a586d2dc7ee9e2ccc1d, data-model.md 37b1863fea3b27dd2e333bb53d121bba4582ff80, quickstart.md 4a0a097d5f9920170da1ff0063a45f235478043a, contracts/implementation-section.md 4b8ee6d32d738e713ee779fafc96e923ab8c35d7, test-plan.md 42911dc05266960d5b7d30a3223f235ca6867359, docs/architecture/test-plan-in-spec-folder.md ed4ccfd53c16450939eeeac77878536606ef86cf, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, wfctl/agents/skills/test-planning/SKILL.md 080c16c16d3f6589fc304aa814054c157dae5489, wfctl/agents/skills/test-planning/references/plan-contract.md 248e11b873cf58b9653c5f127a7abe68733dc174, wfctl/agents/skills/test-planning/references/implementing-the-plan.md 7751a393e92a0eb109c90664be2ecd9599d74b0f, wfctl/agents/skills/clean-code/references/tests.md 19bf33f787b543c7aec598d85fbbda04f37e2ede, wfctl/agents/skills/design-passes/SKILL.md c707815c470d787e78f4b18b2c46991a41546540, wfctl/agents/commands/speckit.implement.md dad6c00dcf1a0074562dec4e53219967d4bae4b2, wfctl/agents/commands/plan-review.md 64a76a568693acf51ad364a56149075769f8a6d0, plan-review.plan.md b1a52b81f7a6ca4b3745dc8118dc828b944c902c (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 2 · Fixed since the earlier review: 3
- Detail: /home/pfms/wfctl-specs/872-test-implementation-methodology/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Resolved (PR-011, PR-013 fixed) |
| Architecture and boundaries | Outstanding (PR-014) |
| Adversarial implementation and verification | Outstanding (PR-015) |
| Security and reliability | Deferred (the change is Markdown guidance and tests that read it; it adds no gate and crosses no trust boundary) |

### Findings

- **PR-011 to PR-013, MINOR, fixed.** Fixed by SC-001, the quickstart, and the design record now following the implementation order; `data-model.md` naming `Case evidence`; and O5 and C5 naming fixtures and test data.
- **PR-014, MINOR, open.** The record's revised Consequences has the planning agent write the section's pending line, while `spec.md` FR-001, `plan.md §Summary`, and `contracts/implementation-section.md §Placement` still say only the implementing agent writes it. Stands because those three texts weren't revised with the record.
- **PR-015, MINOR, open.** The C12 row in `test-plan.md §Cases` holds evidence in place of `O13` and a `Fails before` cell, and the C12 row in `§Implementation` still says the follow-up issue wasn't filed, though #961 is open.

## Review 2026-12-05T13:55Z
- Verdict: satisfied
- Reviewed: plan.md f9c0b95044909493b638ae8ede051a0c2f96c838, spec.md 828368842804c2898623931493c138cced6ff6cd, .specify/memory/constitution.md absent, design.md a270b77b83b65f8cc68e4177f0f40397fee19692, docs/architecture/design/872-test-guidance-split-by-reason-to-change.md fb48d6aa69be406d819eb85acbef7208fba0702a, docs/architecture/implementation-evidence-in-test-plan.md b74a415b6f957fdfd450f98b7aa252009ac2271e, research.md 62dbc2c79b6f9d6cc6cb6a586d2dc7ee9e2ccc1d, data-model.md 37b1863fea3b27dd2e333bb53d121bba4582ff80, quickstart.md 4a0a097d5f9920170da1ff0063a45f235478043a, contracts/implementation-section.md fc0cae440e1a75bf94cdc3e99ae45752a686938d, test-plan.md 08ccf0715205af3756609ab0e41e7c8898879407, docs/architecture/test-plan-in-spec-folder.md ed4ccfd53c16450939eeeac77878536606ef86cf, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, wfctl/agents/skills/test-planning/SKILL.md 080c16c16d3f6589fc304aa814054c157dae5489, wfctl/agents/skills/test-planning/references/plan-contract.md 248e11b873cf58b9653c5f127a7abe68733dc174, wfctl/agents/skills/test-planning/references/implementing-the-plan.md 7751a393e92a0eb109c90664be2ecd9599d74b0f, wfctl/agents/skills/test-planning/examples/localized-bug.md dfef60d8ac5ee00e7d4b9bb05e421927738ece1f, wfctl/agents/skills/test-planning/examples/cross-boundary-feature.md d463b28d99ae94518d7594208a07c73fc1fd9fc8, wfctl/agents/skills/clean-code/references/tests.md 19bf33f787b543c7aec598d85fbbda04f37e2ede, wfctl/agents/skills/design-passes/SKILL.md c707815c470d787e78f4b18b2c46991a41546540, wfctl/agents/commands/speckit.implement.md dad6c00dcf1a0074562dec4e53219967d4bae4b2, wfctl/agents/commands/plan-review.md 64a76a568693acf51ad364a56149075769f8a6d0, plan-review.plan.md b1a52b81f7a6ca4b3745dc8118dc828b944c902c (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 2 · Fixed since the earlier review: 2
- Detail: /home/pfms/wfctl-specs/872-test-implementation-methodology/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-016, PR-017) |
| Architecture and boundaries | Resolved (PR-014 fixed) |
| Adversarial implementation and verification | Resolved (PR-015 fixed) |
| Security and reliability | Deferred (the change is Markdown guidance and tests that read it; it adds no gate and crosses no trust boundary) |

### Findings

- **PR-014, MINOR, fixed.** Fixed by `spec.md` FR-001, `plan.md §Summary`, and `contracts/implementation-section.md §Placement`, which now give the pending line to the planning agent and the rest of the section to the implementing agent.
- **PR-015, MINOR, fixed.** Fixed by the C12 row in `test-plan.md §Cases`, which links O13 again, and its `§Implementation` row, which names #961.
- **PR-016, MINOR, open.** Nothing says what a commit made after the completion record, such as a step 9c fix or a review fix, does to the `Implementation` section. Stands because the wrapper reruns only the refactor pass after a 9c fix. The step 9c case is tracked in #977.
- **PR-017, MINOR, open.** The three rules the CodeRabbit round added (an untaken branch of a reached decision is a gap, cases that share code commit their failing tests together, and the gap analysis runs after the refactor) aren't in `spec.md`, the feature contract, or a test plan obligation. Stands because only the shipped files were revised.
