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

## Review 2026-12-31T04:27Z

- Verdict: unsatisfied
- Reviewed: plan.md 3991a15ce1026164ad52eca5a772f0ed939e0a27, spec.md 6abe044b1dde12eb5143ef874f6120b6fd49b244, design.md 12e7aaac853c6ddf4f8ba8fccdba8333ddd30322, research.md 874ddbd6ff1a6de44d9217de7ddc8739ab64a754, data-model.md 0d16214918ef06bf374e8fb534c9b2db2fd2c1fe, quickstart.md e22b6980cd6363fdb255da805293e3508d86fad0, agreed-scope.md de7903bad01cfa1988726050fa56fa857591c78a, testing-review.md 17c25feef80a04db4c010de537357547e95ce1e8, contracts/cli.md 6c896a04c20d7d9101c8cef1902cd8d77b1351b8, contracts/scanner.md absent, docs/architecture/scenario-evidence-stays-local.md 202c9234ae9dc44e7f8923e07fe0c1b6da62e424, docs/architecture/scenario-results-from-evidence.md b64e69a55029366b3240bd9123ddebd74f384ec9, docs/architecture/measurements-stay-private.md 0fd242f3eab562c655e4611eadc634a5cb0e2c3a, docs/architecture/design/1432-clean-finished-attempt.md 8fb1da8c1b95e131f4d41532ecd576b52006eaa9, docs/architecture/security-change-needs-threat-model.md 58068e67722e9e3867845671684dc44a966f967d, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, docs/architecture/contexts-are-packages.md ea2417c58f3a66d5876039016768e3656040a9c4, test-plan.md (planned part) fd0cbb852fd7f1963020acb4bfdb98dc7b36ab87, .specify/memory/constitution.md absent, plan-review.plan.md 5941dce89e9574075f8634b716a2972441f4ddb1 (base)
- Review type: re-review
- Open: BLOCKER 5 · MAJOR 16 · MINOR 8 · Fixed since the earlier review: 3
- Detail: /home/pfms/wfctl-specs/1432-scenario-secrets/plan-review.md
- Reason: changed-input
- From fixes: 2

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-055, PR-057, PR-060, PR-063, PR-066) |
| Architecture and boundaries | Outstanding (PR-056, PR-061) |
| Adversarial implementation and verification | Outstanding (PR-058, PR-059, PR-062, PR-064, PR-065) |
| Testing adequacy | Outstanding (PR-025, PR-033, PR-042 to PR-054) |
| Security and reliability | Outstanding (PR-067, PR-068) |

### Findings

- **PR-042, BLOCKER, open.** C22 keeps a test that kills nothing and contradicts C17. Carried from TR-029. Stands because no case in `test-plan.md` shows it yet.
- **PR-043, BLOCKER, open.** No case shows that a report with the evidence here runs today's checks. Carried from TR-030. Stands because no case in `test-plan.md` shows it yet.
- **PR-044, BLOCKER, open.** No case reads a valid record on a machine without the evidence. Carried from TR-031. Stands because no case in `test-plan.md` shows it yet.
- **PR-045, BLOCKER, open.** No case sends a record that changed after it was sent. Carried from TR-032. Stands because no case in `test-plan.md` shows it yet.
- **PR-046, BLOCKER, open.** Nothing covers an attempt with missing evidence. Carried from TR-033. Stands because no case in `test-plan.md` shows it yet.
- **PR-047, MAJOR, open.** C8 doesn't check the message or a failure partway through a run. Carried from TR-034. Stands because no case in `test-plan.md` shows it yet.
- **PR-048, MAJOR, open.** C2 has no check that quotes the secret and doesn't say that the record was sent. Carried from TR-035. Stands because no case in `test-plan.md` shows it yet.
- **PR-049, MAJOR, open.** C2 doesn't show that the runner writes nothing in the state folder. Carried from TR-036. Stands because no case in `test-plan.md` shows it yet.
- **PR-050, MAJOR, open.** C11 leaves out two of the sync's checks. Carried from TR-037. Stands because no case in `test-plan.md` shows it yet.
- **PR-051, MAJOR, open.** C19's expected results contradict design.md. Carried from TR-038. Stands because no case in `test-plan.md` shows it yet.
- **PR-052, MAJOR, open.** C18 and C19 leave out changed evidence in a comparison and the labels. Carried from TR-039. Stands because no case in `test-plan.md` shows it yet.
- **PR-053, MAJOR, open.** No case compares records whose setup or model differs. Carried from TR-040. Stands because no case in `test-plan.md` shows it yet.
- **PR-054, MAJOR, open.** C23 keeps login tests that expect the first design's behavior. Carried from TR-041. Stands because no case in `test-plan.md` shows it yet.
- **PR-055, MAJOR, open.** Old records can't be read once a check or a known failure leaves the code. Stands because the planning files don't settle it yet.
- **PR-056, MAJOR, open.** The record and the steps folder both hold the history, and nothing says which one counts. Stands because the planning files don't settle it yet.
- **PR-057, MAJOR, open.** Deleting evidence as the design says to stops its record from ever being sent. Stands because the planning files don't settle it yet.
- **PR-058, MAJOR, open.** The data model has no form for an attempt that started and never ended. Stands because the planning files don't settle it yet.
- **PR-059, MAJOR, open.** A record that's sent while its run is going can block the finished one. Stands because the planning files don't settle it yet.
- **PR-060, MAJOR, open.** The record leaves out a field that a result depends on. Stands because the planning files don't settle it yet.
- **PR-061, MAJOR, open.** The plan's one new function can't give the lines the command has to print. Stands because the planning files don't settle it yet.
- **PR-062, MAJOR, open.** Two families of repeated findings have no reassessment of their own. Stands because the planning files don't settle it yet.
- **PR-025, PR-033, and PR-063 to PR-068, MINOR, open.** Each one is in the report with its evidence. PR-025 and PR-033 were fixed in the first design's plan, and the new test plan has the same gaps.
- **PR-039, PR-040, and PR-041, fixed.** The redesign replaced the cases and the rule they were about.
- **The other findings from PR-001 to PR-038, fixed.** Unchanged since the last review, or replaced with the first design.

## Review 2026-12-31T13:31Z

- Verdict: satisfied
- Reviewed: plan.md 95ee4046de356cd884d920bb997188357037a2bd, spec.md 9ef89fcd4131d3c4015733963b9ec3f584f4fb75, design.md 5981c806ae26db040b605f4554ccb248c2bd96d4, research.md a0d49a18b607aa2fe947533143022c3f4d646836, data-model.md e8084d04362ddf9966afd7b0148969d902b214f8, quickstart.md e22b6980cd6363fdb255da805293e3508d86fad0, agreed-scope.md de7903bad01cfa1988726050fa56fa857591c78a, testing-review.md 0a9ff7fc5398fb8b594ad1f886091656e3ad9539, contracts/cli.md 1f8fe688cb65b49997af9a58a7bc901edae718af, tasks.md 81ccd6eb5c81cc4b5311b9aeb8968e20a5816e57, delivery.md fce68a2b141b8dca3d6bed5e123c2bc785731cc1, docs/architecture/scenario-evidence-stays-local.md 202c9234ae9dc44e7f8923e07fe0c1b6da62e424, docs/architecture/scenario-results-from-evidence.md b64e69a55029366b3240bd9123ddebd74f384ec9, docs/architecture/measurements-stay-private.md 0fd242f3eab562c655e4611eadc634a5cb0e2c3a, docs/architecture/design/1432-clean-finished-attempt.md 8fb1da8c1b95e131f4d41532ecd576b52006eaa9, docs/architecture/design/1245-checks-read-saved-attempts.md 33ddc6eb007d1de28a9f424c6f637507f0cc8c60, docs/architecture/security-change-needs-threat-model.md 58068e67722e9e3867845671684dc44a966f967d, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, docs/architecture/contexts-are-packages.md ea2417c58f3a66d5876039016768e3656040a9c4, test-plan.md (planned part) 499c79bd65cdfbd94e3c4e24626c51406228e7c6, .specify/memory/constitution.md absent, plan-review.plan.md 3991a15ce1026164ad52eca5a772f0ed939e0a27 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 8 · MINOR 5 · Fixed since the earlier review: 29
- Detail: /home/pfms/wfctl-specs/1432-scenario-secrets/plan-review.md
- Reason: correction
- From fixes: 10

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-080) |
| Architecture and boundaries | Outstanding (PR-079) |
| Adversarial implementation and verification | Outstanding (PR-079, PR-081) |
| Testing adequacy | Outstanding (PR-069 to PR-078) |
| Security and reliability | Outstanding (PR-079) |

### Findings

- **PR-069, MAJOR, open.** C22 expects an unknown cost for an attempt that ended. Carried from TR-042. Stands because `test-plan.md` still expects it for a kill during the deletion.
- **PR-070, MAJOR, open.** The reader refuses the record of an attempt with a bad field. Carried from TR-043. Stands because `data-model.md` contradicts `spec.md §FR-009`.
- **PR-071, MAJOR, open.** C19 can pass with code that mixes versions of the checks. Carried from TR-044. Stands because no row says that a run also has a newer version.
- **PR-072, MAJOR, open.** No case has a step's file that's cut off or that the record doesn't name. Carried from TR-045. Stands because C20 covers only a deleted file.
- **PR-073, MAJOR, open.** No case has a variant the reader doesn't know. Carried from TR-046. Stands because C34 has only a check.
- **PR-074, MAJOR, open.** No case checks the plan's line that says where evidence stays. Carried from TR-047. Stands because C36 covers only the repository lines.
- **PR-075, MAJOR, open.** No case compares two records with different Claude Code versions. Carried from TR-048. Stands because C28 leaves the version out.
- **PR-079, MAJOR, open.** A name the reader doesn't know can be dropped from the record, or sent without a check. Stands because the plan covers only what a report does with it.
- **PR-076, PR-077, PR-078, PR-080, and PR-081, MINOR, open.** Each one is in the report with its evidence.
- **PR-025, PR-033, and PR-042 to PR-068, fixed.** The changed planning files close each one, as the report says.
