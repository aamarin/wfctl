# Plan review scan for #1432

## Review 2026-12-30T02:10Z

- Verdict: unsatisfied
- Reviewed: plan.md 8af69cc1455fbf4b88ffd633c4e9b4687c4ec890, spec.md 81c9a9909c4f0b03f0ab43a45b70b992408a0a12, design.md 07bde76cbefa00084479006c91e01c41a1ac8ce0, research.md 4f92feb46cc3866d0b41495c767f6e82d0ea00fe, data-model.md a72bc92218543a7812053b1f840aa1d45bc9130a, quickstart.md eb8c08dc606502a8adb1c6ef07eb03300f49e4f2, contracts/cli.md 4b880025a484ea92d41f45db4bde5b85a4d17710, contracts/scanner.md 2a6952d1093ba3f6faf8ac12eca7798fcc31b6b6, testing-review.md 4a3040a2389a8a477aea8bd2e0000805ff38aec7, agreed-scope.md 67a231ed9993a697341627f2d819186fc938c97f, docs/architecture/scenario-secrets-removed-first.md 3cb20fd005b1ebcd8834d1daabe8034a6a2b2495, docs/architecture/scenario-results-kept-with-state.md 83732571760678a0c170becda2e9be3ad8bcd755, docs/architecture/design/1432-clean-finished-attempt.md 3f9f02054179a6e8a5ca035a1295e4a9f8a2197d, test-plan.md (planned part) d2989c4f78ec2a7f4bfc89a0446a024ef9ad2d4d, .specify/memory/constitution.md absent
- Review type: full (no earlier report)
- Open: BLOCKER 5 · MAJOR 11 · MINOR 10 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1432-scenario-secrets/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-001, PR-008) |
| Architecture and boundaries | Outstanding (PR-003) |
| Adversarial implementation and verification | Outstanding (PR-002, PR-004, PR-005, PR-006, PR-010) |
| Testing adequacy | Outstanding (PR-011 to PR-026) |
| Security and reliability | Outstanding (PR-001, PR-007, PR-009) |

### Findings

- **PR-001, BLOCKER, open.** The runner cuts text before the removal, so part of a secret can be stored. FR-004 needs every known secret removed, and the plan searches only for whole values after the runner has shortened the text.
- **PR-002, MAJOR, open.** The plan doesn't say what happens when an attempt breaks while its sessions run. Step 3 runs the paid sessions, and the plan gives no outcome for a failure there.
- **PR-011, BLOCKER, open.** The kill case passes with a session that has no child program. Stands because the test plan has no case that would fail for it, and Part 5 keeps the option that causes it.
- **PR-012, BLOCKER, open.** No case watches the state folder between the end of a session and the second search. Stands because the test plan has no case that would fail for it.
- **PR-013, BLOCKER, open.** No case has the second search find a secret. Stands because the test plan has no case that would fail for it.
- **PR-014, BLOCKER, open.** No case shows that the GitHub login and the refresh token are removed. Stands because the test plan has no case that would fail for it.
- **PR-015, MAJOR, open.** Several cases don't say which search has to find the secret. Stands because the test plan has no case that would fail for it.
- **PR-016, MAJOR, open.** The removal cases skip four places and don't check that the attempt was stored. Stands because the test plan has no case that would fail for it.
- **PR-017, MAJOR, open.** C4's forms can all be the same text. Stands because the test plan has no case that would fail for it.
- **PR-018, MAJOR, open.** No case tests the 8-character limit. Stands because the test plan has no case that would fail for it.
- **PR-019, MAJOR, open.** C12 doesn't match how the search runs. Stands because the test plan has no case that would fail for it.
- **PR-020, MAJOR, open.** No case checks the reason or the message for an attempt that isn't stored. Stands because the test plan has no case that would fail for it.
- **PR-021, MAJOR, open.** Three obligations have only unit cases. Stands because the test plan has no case that would fail for it.
- **PR-022, MAJOR, open.** C24 doesn't test two addresses on one remote. Stands because the test plan has no case that would fail for it.
- **PR-023, MAJOR, open.** C16 and C34 don't check that the message leaves the value out. Stands because the test plan has no case that would fail for it.
- **PR-024, MAJOR, open.** C1 doesn't show that a session gets only the listed variables. Stands because the test plan has no case that would fail for it.
- **PR-003 to PR-010, PR-025, and PR-026, MINOR, open.** Each one is in the report with its evidence. They stand because no fix has been made yet.

## Review 2026-12-30T02:22Z

- Verdict: unsatisfied
- Reviewed: plan.md 76d198ae6b50d90b71e0843ffed7eccc0c8d2e37, spec.md 81c9a9909c4f0b03f0ab43a45b70b992408a0a12, design.md 07bde76cbefa00084479006c91e01c41a1ac8ce0, research.md 4f92feb46cc3866d0b41495c767f6e82d0ea00fe, data-model.md a72bc92218543a7812053b1f840aa1d45bc9130a, quickstart.md eb8c08dc606502a8adb1c6ef07eb03300f49e4f2, contracts/cli.md 4b880025a484ea92d41f45db4bde5b85a4d17710, contracts/scanner.md 2a6952d1093ba3f6faf8ac12eca7798fcc31b6b6, testing-review.md cf1e22578afa76bf52fe9039cf4f7c5afc19c12b, agreed-scope.md 67a231ed9993a697341627f2d819186fc938c97f, docs/architecture/scenario-secrets-removed-first.md 3cb20fd005b1ebcd8834d1daabe8034a6a2b2495, docs/architecture/scenario-results-kept-with-state.md 83732571760678a0c170becda2e9be3ad8bcd755, docs/architecture/design/1432-clean-finished-attempt.md 3f9f02054179a6e8a5ca035a1295e4a9f8a2197d, test-plan.md (planned part) 69f3bde871622e11ef85a7f66ef2a1eaba4ff527, .specify/memory/constitution.md absent, plan-review.plan.md 8af69cc1455fbf4b88ffd633c4e9b4687c4ec890 (base)
- Review type: re-review
- Open: BLOCKER 1 · MAJOR 6 · MINOR 4 · Fixed since the earlier review: 26
- Detail: /home/pfms/wfctl-specs/1432-scenario-secrets/plan-review.md
- Reason: correction
- From fixes: 0

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-037) |
| Architecture and boundaries | Outstanding (PR-036) |
| Adversarial implementation and verification | Resolved (PR-002 to PR-006 and PR-010 fixed) |
| Testing adequacy | Outstanding (PR-027 to PR-035) |
| Security and reliability | Outstanding (PR-027) |

### Findings

- **PR-027, BLOCKER, open.** A cut piece of a login can be stored, and nobody has decided whether that's allowed. It waits on the maintainer.
- **PR-028, MAJOR, open.** C7 can pass without the second read of the logins. Stands because the test plan doesn't say what the values look like.
- **PR-029, MAJOR, open.** C44 leaves out other logins in the same two files. Stands because no case has one.
- **PR-030, MAJOR, open.** No case puts a token in the repository's Git settings. Stands because no case has one there.
- **PR-031, MAJOR, open.** No case has a secret in a file under `objects/` that Git doesn't list. The fix for PR-007 caused part of it.
- **PR-032, MAJOR, open.** No case shows that the messages of one session share a home folder. The fix for PR-008 caused it.
- **PR-036, MAJOR, open.** The plan discards a finished session when the next one can't be set up, and the accepted record keeps it. The fix for PR-002 caused it.
- **PR-033, PR-034, PR-035, and PR-037, MINOR, open.** Each one is in the report with its evidence. Earlier fixes caused all four.
- **PR-001 to PR-026, fixed.** `plan.md` and `test-plan.md` now cover each one, as the report says.

## Review 2026-12-30T03:49Z

- Verdict: unsatisfied
- Reviewed: plan.md 60994d18318ed027c3613849b8e0a3baf95a4af3, spec.md 6f809f4aed4af5ad5a3a9606dc22017eb8b18992, design.md 07bde76cbefa00084479006c91e01c41a1ac8ce0, research.md 4f92feb46cc3866d0b41495c767f6e82d0ea00fe, data-model.md a72bc92218543a7812053b1f840aa1d45bc9130a, quickstart.md eb8c08dc606502a8adb1c6ef07eb03300f49e4f2, contracts/cli.md 4b880025a484ea92d41f45db4bde5b85a4d17710, contracts/scanner.md 2a6952d1093ba3f6faf8ac12eca7798fcc31b6b6, testing-review.md 3874b3892401894c8d9fe10cde06ce1e27a82700, agreed-scope.md 46a9d5ae3f732c6a61482fe9062ca3afacf81e01, docs/architecture/scenario-secrets-removed-first.md 3cb20fd005b1ebcd8834d1daabe8034a6a2b2495, docs/architecture/scenario-results-kept-with-state.md 83732571760678a0c170becda2e9be3ad8bcd755, docs/architecture/design/1432-clean-finished-attempt.md 3f9f02054179a6e8a5ca035a1295e4a9f8a2197d, test-plan.md (planned part) f270a88f2f614a870cdc6c4e3faf01b9e4599ef8, .specify/memory/constitution.md absent, plan-review.plan.md 76d198ae6b50d90b71e0843ffed7eccc0c8d2e37 (base)
- Review type: re-review
- Open: BLOCKER 1 · MAJOR 0 · MINOR 2 · Fixed since the earlier review: 11
- Detail: /home/pfms/wfctl-specs/1432-scenario-secrets/plan-review.md
- Reason: correction
- From fixes: 7

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Resolved (PR-037 fixed) |
| Architecture and boundaries | Resolved (PR-036 fixed) |
| Adversarial implementation and verification | Outstanding (PR-040) |
| Testing adequacy | Outstanding (PR-038, PR-039) |
| Security and reliability | Outstanding (PR-038) |

### Findings

- **PR-038, BLOCKER, open.** The `base64` command breaks a long login over two lines, and the planned search doesn't match it. The accepted threat model names this command as something the search must catch. No earlier fix caused it.
- **PR-039, MINOR, open.** O14 lists C16, but C16's row doesn't list O14. The fix for PR-035 caused it.
- **PR-040, MINOR, open.** The rule for cut logins could treat a web address in Claude's login file as a login. Nobody has shown that the file holds one. The fix for PR-027 caused it.
- **PR-001 to PR-037, fixed.** `plan.md`, `spec.md`, and `test-plan.md` now cover each one, as the report says.

## Review 2026-12-30T13:02Z

- Verdict: satisfied
- Reviewed: plan.md 5941dce89e9574075f8634b716a2972441f4ddb1, spec.md 6f809f4aed4af5ad5a3a9606dc22017eb8b18992, design.md 07bde76cbefa00084479006c91e01c41a1ac8ce0, research.md 4f92feb46cc3866d0b41495c767f6e82d0ea00fe, data-model.md a72bc92218543a7812053b1f840aa1d45bc9130a, quickstart.md eb8c08dc606502a8adb1c6ef07eb03300f49e4f2, contracts/cli.md 4b880025a484ea92d41f45db4bde5b85a4d17710, contracts/scanner.md 2a6952d1093ba3f6faf8ac12eca7798fcc31b6b6, testing-review.md 1d792352a9e9e3c84b8b2bf4b585bb061876c19c, agreed-scope.md 46a9d5ae3f732c6a61482fe9062ca3afacf81e01, docs/architecture/scenario-secrets-removed-first.md 3cb20fd005b1ebcd8834d1daabe8034a6a2b2495, docs/architecture/scenario-results-kept-with-state.md 83732571760678a0c170becda2e9be3ad8bcd755, docs/architecture/design/1432-clean-finished-attempt.md 3f9f02054179a6e8a5ca035a1295e4a9f8a2197d, test-plan.md (planned part) 0a9fed290a34530400f8690a86922411c5ab90ea, .specify/memory/constitution.md absent, plan-review.plan.md 60994d18318ed027c3613849b8e0a3baf95a4af3 (base)
- Review type: re-review, limited by the maintainer to the fix for PR-038
- Open: BLOCKER 0 · MAJOR 1 · MINOR 2 · Fixed since the earlier review: 1
- Detail: /home/pfms/wfctl-specs/1432-scenario-secrets/plan-review.md
- Reason: correction
- From fixes: 2

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Clear |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-040) |
| Testing adequacy | Outstanding (PR-039, PR-041) |
| Security and reliability | Resolved (PR-038 fixed) |

### Findings

- **PR-041, MAJOR, open.** C58 encodes the login from only one starting position and splits it with only newlines. A wrong search could pass every planned case and still miss a login that `env | base64` encodes. Stands because the test plan has no case for the other layouts. The rule in `plan.md` is right.
- **PR-039, MINOR, open.** O14 lists C16, but C16's row doesn't list O14. The fix for PR-035 caused it.
- **PR-040, MINOR, open.** The rule for cut logins could treat a web address in Claude's login file as a login. Nobody has shown that the file holds one. The fix for PR-027 caused it.
- **PR-038, BLOCKER, fixed.** Fixed by `plan.md` Part 1, item 2, which now finds base64 and hexadecimal forms split by line breaks. The testing reviewer's trial found the made-up login in all 1,452 outputs.
- **PR-001 to PR-037, fixed.** Unchanged since the last review.
