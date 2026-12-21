# Plan review scan for #1181

## Review 2026-12-20T23:45Z

- Verdict: unsatisfied
- Reviewed: plan.md cc18e6a970ad793130feb7dbe5c833b9d90eea70, spec.md 20ca512923888a3352d6fd1dd2c76397de39642a, .specify/memory/constitution.md absent, design.md 29f75b26cf157593dd396b54418b2fa3eb52a7ab, research.md 97c65020b63db974c416cdad094253f95d225594, data-model.md 5771f74fd09a664301d889bcf850aa04809f857c, quickstart.md ace2cdc07f74f7fa2bab9a2fdaa23d2fb479e03b, contracts/asking-inventory.md 495bfae0908baac2b467b55b250bec3d20585294, test-plan.md (planned part) c2bbb2310d25cc6f330d9010b890e7048f9249d5, testing-review.md 494aec421bbe22f5ee9e2f6b2bf275d4b4ee3fa1, agreed-scope.md fd4312b2188b0b83603c014039abf79e68a3b1c7, docs/architecture/shared-communication-standard.md 35cacb2d71cc4536111fe06fee2fea0bbf268320, docs/architecture/a-rule-is-expressed-as-a-check.md 81e9a7d67301935f73a6e3b97c9b06284310879f, docs/architecture/vendor-upstream-skills.md b2d02b2055d7b000b20c64d09668f7d1bae030d0, docs/architecture/agent-facts-stay-per-context.md 58d81f68e00a8bc29d8b2edabb4eb9c85a2caf7c, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b
- Review type: full (no earlier report)
- Open: BLOCKER 4 · MAJOR 5 · MINOR 3 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1181-decision-communication/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-004) |
| Requirements and traceability | Outstanding (PR-001, PR-002, PR-003, PR-010) |
| Architecture and boundaries | Outstanding (PR-011, PR-012) |
| Adversarial implementation and verification | Outstanding (PR-011, PR-012) |
| Testing adequacy | Outstanding (PR-005, PR-006, PR-007, PR-008, PR-009) |
| Security and reliability | Deferred (no trust boundary is crossed and no secret is handled) |

### Findings

- **PR-001, BLOCKER, open.** `plan.md § Open for the maintainer` item 1 (E1, AC3) has no recorded answer. Waits on the maintainer.
- **PR-002, BLOCKER, open.** Item 2 (E2, live walkthroughs for AC6 and AC12) has no recorded answer. Waits on the maintainer.
- **PR-003, BLOCKER, open.** Item 3 (E3, integration order and the #1155 roadmap) has no recorded answer. Waits on the maintainer.
- **PR-004, BLOCKER, open.** `wfctl scope check` counts 13 criteria, so the test plan's AC14 and AC15 name criteria that don't exist in its numbering, and the two criteria the maintainer added aren't counted.
- **PR-005, MAJOR, open.** Carries TR-001: nothing compares `asks` with `main`, so a skill can flip to `asks = false` and drop its link.
- **PR-006, MAJOR, open.** Carries TR-002: FR-013 has no case.
- **PR-007, MAJOR, open.** Carries TR-003: O9's ownership outcome isn't shown by C11.
- **PR-008, MAJOR, open.** Carries TR-004: no case exercises the guide after `install-skills`.
- **PR-009, MINOR, open.** Carries TR-005: the README, guide, and FR-015 text checks are loose.
- **PR-010, MAJOR, open.** The inventory drops the question type and conflicting-instruction fields AC10 names.
- **PR-011, MINOR, open.** Research R4 both lists and excludes `start-session` as an exception.
- **PR-012, MINOR, open.** The ratchet compares an exception's key, not its issue.

## Review 2026-12-21T01:14Z

- Verdict: satisfied
- Reviewed: plan.md 93d1fcf6f75fcdcc370348bb29b41d7e3cfe142a, spec.md 37fda377d24767f0f7aa7661a1488383e996e7d8, .specify/memory/constitution.md absent, design.md b1644bcbd362f0a8e45dc401848552cdb16597e4, research.md 97c65020b63db974c416cdad094253f95d225594, data-model.md 5771f74fd09a664301d889bcf850aa04809f857c, quickstart.md ace2cdc07f74f7fa2bab9a2fdaa23d2fb479e03b, contracts/asking-inventory.md 495bfae0908baac2b467b55b250bec3d20585294, contracts/narrative-coherence.md 2d6fe794316d0cd6cf9982b6fc696d08a1851914, test-plan.md (planned part) 5a01189a1886d744cd96c7e0a9e9bbca5f85e938, testing-review.md 601d5201da84db0143b950b03417554e5889ca70, agreed-scope.md fd4312b2188b0b83603c014039abf79e68a3b1c7, docs/architecture/shared-communication-standard.md 35cacb2d71cc4536111fe06fee2fea0bbf268320, docs/architecture/a-rule-is-expressed-as-a-check.md 81e9a7d67301935f73a6e3b97c9b06284310879f, docs/architecture/vendor-upstream-skills.md b2d02b2055d7b000b20c64d09668f7d1bae030d0, docs/architecture/agent-facts-stay-per-context.md 58d81f68e00a8bc29d8b2edabb4eb9c85a2caf7c, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b
- Review type: full (no plan copy from the earlier review)
- Open: BLOCKER 0 · MAJOR 8 · MINOR 13 · Fixed since the earlier review: 9
- Detail: /home/pfms/wfctl-specs/1181-decision-communication/plan-review.md
- Reason: correction
- From fixes: 2

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-025, PR-026, PR-027, PR-030) |
| Architecture and boundaries | Outstanding (PR-011, PR-012) |
| Adversarial implementation and verification | Outstanding (PR-028, PR-029) |
| Testing adequacy | Outstanding (PR-009, PR-013 to PR-024) |
| Security and reliability | Deferred (no trust boundary is crossed and no secret is handled) |

### Findings

- **PR-001 to PR-003, BLOCKER, fixed.** The maintainer's answers to E1 - E3 are recorded in plan.md and the test plan, and carried by FR-019, FR-020, and O32 - O34.
- **PR-004, BLOCKER, fixed.** The obligations cite the agreed scope's criteria, and `wfctl scope check` prints no `✗` line.
- **PR-005 to PR-008, PR-010, MAJOR, fixed.** Fixed by TR-001 - TR-004 and the inventory's `types` and `conflict` fields.
- **PR-013 to PR-019, MAJOR, open.** Carry TR-006, TR-007, TR-009 - TR-012: guide text checks are loose, the coherence grading names no failing reply or pass rule (TR-009 decides with the maintainer), no case grades a reply written from the new guide, C31 misses closing-keyword forms and commit messages, and nothing checks the PR body's outstanding-integrations table.
- **PR-025, MAJOR, open.** The `asks` ratchet doesn't handle a `main` with no inventory, and drops the `why` explanation FR-011 allows.
- **PR-026, MAJOR, open.** The organization, depth, and clarity text has no source in the spec folder.
- **PR-009, PR-011, PR-012, PR-015, PR-020 to PR-024, PR-027 to PR-030, MINOR, open.** Recorded in the report.

## Review 2026-12-21T01:41Z

- Verdict: satisfied
- Reviewed: plan.md 56489c0d8b781ce7862f97d7332e4039060c4e4d, spec.md 42b1c7dcfd38426982a9ca1645cb5ed0f3d387a7, .specify/memory/constitution.md absent, design.md 278b1744b7509da23cba1e2bf06647ac745f6dd6, research.md 97c65020b63db974c416cdad094253f95d225594, data-model.md 5771f74fd09a664301d889bcf850aa04809f857c, quickstart.md ace2cdc07f74f7fa2bab9a2fdaa23d2fb479e03b, contracts/asking-inventory.md 495bfae0908baac2b467b55b250bec3d20585294, contracts/narrative-coherence.md e34ac5494f0dcd22a82cd31464cacf7d0519d4cb, contracts/information-prioritization.md 36ebbf9237b221164f83b62737003ce8324add5b, test-plan.md (planned part) 3e9c9999cc7755c477bb3046a8fb78546c6a93af, testing-review.md 2e6027bab3f9eaf0e4a4ab79980eff0a9b868512, agreed-scope.md fd4312b2188b0b83603c014039abf79e68a3b1c7, plan-review.plan.md 93d1fcf6f75fcdcc370348bb29b41d7e3cfe142a (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 3 · MINOR 20 · Fixed since the earlier review: 8
- Detail: /home/pfms/wfctl-specs/1181-decision-communication/plan-review.md
- Reason: changed-input
- From fixes: 1

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-037, PR-011, PR-029, PR-039) |
| Architecture and boundaries | Outstanding (PR-012, PR-027) |
| Adversarial implementation and verification | Outstanding (PR-036, PR-038, PR-028, PR-030, PR-040) |
| Testing adequacy | Outstanding (PR-009, PR-015, PR-020 to PR-024, PR-031 to PR-035) |
| Security and reliability | Deferred (the change edits agent guidance and a test; no trust boundary moves) |

### Findings

- **PR-013, PR-014, PR-016 to PR-019, PR-025, PR-026, MAJOR, fixed.** The test plan's rewritten C13, C24, C26, C27, and C31 close the carried TR findings, the `asks` ratchet handles a `main` with no inventory, and plan.md § Guide source text holds the guide's sources.
- **PR-036, MAJOR, open.** The prioritization contract merges the maintainer's text with the agent's draft, adds examples, item 6, and the evaluation paragraph, and calls the moved coherence step "unchanged" although it gained a clause. The final wording has no recorded yes.
- **PR-037, MAJOR, open.** FR-022, SC-007, and C33 grade "from the opening alone", which narrows the maintainer's "without scanning the entire response" and conflicts with coherence step 7 and organization §6, which put decisions at the end.
- **PR-038, MAJOR, open.** No requirement or case grades a reply for mixing unrelated maintenance into the decision, although SC-007 names that as Reply 02's failure.
- **PR-039, MINOR, open.** Caused by the PR-025 fix: O24 and C21 still state the new-entry rule without the restored `why` exception.
- **PR-009, PR-011, PR-012, PR-015, PR-020 to PR-024, PR-027 to PR-035, PR-040, MINOR, open.** Recorded in the report.

## Sign-off 2026-12-21T02:50Z

- Signed off: plan.md c50e87a8d22cdf198f14b10c264579591326abdb
- Reason: Round 3 found no blocker. Its three major and 20 minor findings were fixed as the reviewers suggested, and the maintainer approved the final prioritization and coherence wording as written. The fixes changed no approved section and added no policy. The one design call, handing an exception to a new owner, was accepted with each owning issue verified in PR review. A fourth round would only re-read approved text, and analyze cross-checks the plan against tasks.
- Reviewed copy: compared

## Review 2026-12-21T03:47Z

- Verdict: satisfied
- Reviewed: plan.md c50e87a8d22cdf198f14b10c264579591326abdb, spec.md 080145f1fb1448ada66eadbbdc8fccdee561b25a, .specify/memory/constitution.md absent, design.md 8f3a7028c954f9195fd95754d014c6fbe08f57cc, research.md 26c9ebef1d23c487887db4a165f140a49d31f8bd, data-model.md c68291b2182bd34d700e5764e4e055a5594094c8, quickstart.md ace2cdc07f74f7fa2bab9a2fdaa23d2fb479e03b, contracts/asking-inventory.md 120545802f4b0129639241799e0cf97f7da655a6, contracts/narrative-coherence.md 1a98a144bc7145fb9181b56d61d8d3a986b55233, contracts/information-prioritization.md 965ce34d9523afbcccc6be7f0d9a8f077c212fa3, test-plan.md (planned part) 3499c4232457699314e77b2206800d6a3c3982c2, testing-review.md 175e98b940ca6f021204a51d4460f3c6473a3068, agreed-scope.md fd4312b2188b0b83603c014039abf79e68a3b1c7, docs/architecture/shared-communication-standard.md 35cacb2d71cc4536111fe06fee2fea0bbf268320, docs/architecture/a-rule-is-expressed-as-a-check.md 81e9a7d67301935f73a6e3b97c9b06284310879f, docs/architecture/vendor-upstream-skills.md b2d02b2055d7b000b20c64d09668f7d1bae030d0, docs/architecture/agent-facts-stay-per-context.md 58d81f68e00a8bc29d8b2edabb4eb9c85a2caf7c, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, plan-review.plan.md 56489c0d8b781ce7862f97d7332e4039060c4e4d (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 1 · MINOR 3 · Fixed since the earlier review: 23
- Detail: /home/pfms/wfctl-specs/1181-decision-communication/plan-review.md
- Reason: asked

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-044) |
| Architecture and boundaries | Resolved (PR-012, PR-027 fixed) |
| Adversarial implementation and verification | Outstanding (PR-043) |
| Testing adequacy | Outstanding (PR-041, PR-042) |
| Security and reliability | Deferred (the change edits agent guidance and a test; no trust boundary moves) |

### Findings

- **PR-036, PR-037, PR-038, MAJOR, fixed.** The maintainer approved the final prioritization and coherence wording, FR-022, SC-007, and C33 grade "without scanning the entire response", and the failure lists grade unrelated maintenance interrupting the decision.
- **PR-009, PR-011, PR-012, PR-015, PR-020 to PR-024, PR-027 to PR-035, PR-039, PR-040, MINOR, fixed.** Fixed by the consolidated MINOR pass the maintainer authorized.
- **PR-044, MAJOR, open.** The `Repeats: PR-004` family (PR-004, PR-029, PR-039) has three fixed findings and plan.md has no reassessment. Stands because the method asks for one at that count. It names no verification gap, and this round found no new stale cross-reference.
- **PR-041, MINOR, open.** Carries TR-023: C6 doesn't show that an exception keeping its key with a changed issue passes.
- **PR-042, MINOR, open.** Carries TR-024: P6 says the check has no fallback, though a readable `main` with no inventory accepts every exception.
- **PR-043, MINOR, open.** C33 reads the "opening paragraph", where FR-022 and O36 say "the opening".
