# Plan review scan for #1190

## Review 2026-12-15T17:40Z

- Verdict: unsatisfied
- Reviewed: plan.md 226257387e7fa9c3b7c3f12e4dfc430c1484dc96, spec.md 6d7b9b38b3b45a2cb9020049daae3d6664732400, design.md f7bd837206b549cee0cd4a88d53c00054ad3626b, research.md 9a26cb9b399fabea2244ffa8b63440d0187a01e7, data-model.md b1d6a715e2aaf8f210ed1555e599a62be6093664, quickstart.md faa46397cd025f73588f9ec7e9a895cafba22edb, contracts/check-security-findings.md e5406017bcc2a15e5d1813dcdd3b8a75c1fcf25a, contracts/command-text.md fd5706ae80522a8eb8b2fc815f011aefa98f4c34, contracts/corrections-plan.md f627309b6a18366bbcdc94b29beb0fa0ab54f1dd, test-plan.md 2e64e752bb21409a40856cb244e6bcc7895fd786, testing-review.md aa719a8f7dde34ba1d42054df181e91c15fcf024, docs/architecture/design/1190-plan-files-security-exception.md 49efdea519a472b352868d1a6f5a6105d789fe7e, docs/architecture/plan-corrections-from-round-records.md 5d7527967f6cfa3ff66dd9cd196baa72463fe244, docs/architecture/design/1039-plan-repeats-counted-from-report.md b5ba42056bfc23b40cefa6f2424c72f9098db143, docs/architecture/plan-edit-requires-new-review.md f3de99cf11f873dde766ca89c014ceaa77b942b4, docs/architecture/security-findings-filing-opt-in.md 53554bee95f033b36018fd58ea88b6cdbb56f215, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, .specify/memory/constitution.md absent
- Review type: full (no earlier report)
- Open: BLOCKER 3 · MAJOR 15 · MINOR 4 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1190-plan-review-gaps/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-022) |
| Requirements and traceability | Outstanding (PR-015, PR-021) |
| Architecture and boundaries | Outstanding (PR-018, PR-019) |
| Adversarial implementation and verification | Outstanding (PR-016, PR-017, PR-020) |
| Testing adequacy | Outstanding (PR-001 to PR-014) |
| Security and reliability | Clear |

### Findings

- **PR-001, BLOCKER, open.** A missing or unreadable scan file has no case (TR-001). Stands because `test-plan.md` has no case or criterion for it yet.
- **PR-002, BLOCKER, open.** Several changed instructions are never exercised live (TR-002). Stands because `test-plan.md` has no case or criterion for it yet.
- **PR-003, BLOCKER, open.** No case checks the instruction to write the Round line (TR-003). Stands because `test-plan.md` has no case or criterion for it yet.
- **PR-004, MAJOR, open.** Unrelated and repeated reassessments have no case (TR-004). Stands because `test-plan.md` has no case or criterion for it yet.
- **PR-005, MAJOR, open.** The command's output for an unknown count is untested (TR-005). Stands because `test-plan.md` has no case or criterion for it yet.
- **PR-006, MAJOR, open.** Dispositions that aren't corrections are untested (TR-006). Stands because `test-plan.md` has no case or criterion for it yet.
- **PR-007, MAJOR, open.** An unrecorded first review is untested (TR-007). Stands because `test-plan.md` has no case or criterion for it yet.
- **PR-008, MAJOR, open.** A round recorded in the same minute as its review is untested (TR-008). Stands because `test-plan.md` has no case or criterion for it yet.
- **PR-009, MAJOR, open.** A section the scan mode writes reads as an unrecorded review (TR-009). Stands because `test-plan.md` has no case or criterion for it yet.
- **PR-010, MAJOR, open.** Valid forms of the Repeats line are untested (TR-010). Stands because `test-plan.md` has no case or criterion for it yet.
- **PR-011, MAJOR, open.** Two cases can pass before the code exists (TR-011). Stands because `test-plan.md` has no case or criterion for it yet.
- **PR-012, MAJOR, open.** Only one reader of the Waits on line is covered (TR-012). Stands because `test-plan.md` has no case or criterion for it yet.
- **PR-013, MAJOR, open.** The Edit grant for /speckit.tasks has no case (TR-013). Stands because `test-plan.md` has no case or criterion for it yet.
- **PR-014, MINOR, open.** The completion criteria leave out required checks (TR-014). Stands because `test-plan.md` has no case or criterion for it yet.
- **PR-015, MAJOR, open.** A BLOCKER that cites only the test plan is fixed with no count or reassessment. Stands because `/plan-review` section 4 fixes such a BLOCKER before the reviewers start, and the plan adds the count to section 3 only.
- **PR-016, MAJOR, open.** Nothing makes an unknown count known after the maintainer answers. Stands because the contract never says to write a `Round` line after the maintainer answers an unknown count.
- **PR-017, MAJOR, open.** Fixes from before a reassessment still count when they share its round. Stands because a fix made earlier in the named round still counts after the reassessment, so the count can stay at 2.
- **PR-018, MAJOR, open.** The reviewer's own family count is left behind when the count moves. Stands because the skill's own check still needs a count, and the skill can't name wfctl.
- **PR-019, MAJOR, open.** The code is written before the maintainer accepts the records behind it. Stands because `plan.md` Part B step 5 accepts the records after the work they govern.
- **PR-020, MINOR, open.** Part A leaves /speckit.tasks pointing at a rule it can't follow. Stands because Part A drops a grant the rule still uses until Part B.
- **PR-021, MINOR, open.** The plan doesn't say who settles the C36 condition, or when. Stands because nothing says when the maintainer is asked about C36.
- **PR-022, MINOR, open.** The plan counts 8 shipped text files and lists 7. Stands because `plan.md` counts 8 shipped text files and lists 7.

## Review 2026-12-15T18:29Z

- Verdict: satisfied
- Reviewed: plan.md 885acd42298429bf385eb81c1244c7c590bb41d2, spec.md 8f78fddb3fb97a30adc56f25246f3535b2a46517, design.md f7bd837206b549cee0cd4a88d53c00054ad3626b, research.md b131c272409f5d99051dbf9613f795d02244abad, data-model.md 261f3f8bfd9109e541758650ba14f033ec1ab3c0, quickstart.md faa46397cd025f73588f9ec7e9a895cafba22edb, contracts/check-security-findings.md e5406017bcc2a15e5d1813dcdd3b8a75c1fcf25a, contracts/command-text.md 1021dcddbddb5285a75061cb8acc5b2633851fab, contracts/corrections-plan.md f457215b96ef1914233d10810291acb64184631d, test-plan.md 1b12126fa372e3d05c6715064bcd83b66adb0188, testing-review.md 1baf456efcc4f2104a71edac7ab139e71bc9cb8d, docs/architecture/plan-corrections-from-round-records.md b94229e7efece75dc41950bdab9227a9fe8e7212, docs/architecture/design/1190-plan-files-security-exception.md e008d5e8b886ea3169826aedec211d7c00fc80b9, docs/architecture/design/1039-plan-repeats-counted-from-report.md dc3e333147c7ef43e85247ca196d100f52d4ac20, docs/architecture/plan-edit-requires-new-review.md f3de99cf11f873dde766ca89c014ceaa77b942b4, docs/architecture/security-findings-filing-opt-in.md 53554bee95f033b36018fd58ea88b6cdbb56f215, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, .specify/memory/constitution.md absent, plan-review.plan.md 226257387e7fa9c3b7c3f12e4dfc430c1484dc96 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 8 · MINOR 4 · Fixed since the earlier review: 21
- Detail: /home/pfms/wfctl-specs/1190-plan-review-gaps/plan-review.md
- Reason: correction
- From fixes: 0

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-033) |
| Requirements and traceability | Resolved (PR-015, PR-021 fixed) |
| Architecture and boundaries | Outstanding (PR-031) |
| Adversarial implementation and verification | Outstanding (PR-030, PR-032) |
| Testing adequacy | Outstanding (PR-009, PR-023 to PR-029) |
| Security and reliability | Clear |

### Findings

- **PR-009, MAJOR, open.** `spec.md §FR-004` makes the count unknown only when a review has no saved round, and this review has one. Stands because no case covers it, and nobody is named as accepting the limit. Its deferral to #1228 doesn't change its status.
- **PR-023, MAJOR, open.** C45 doesn't check the unknown line, the corrections found, or what is missing, as `spec.md §FR-005` requires.
- **PR-024, MAJOR, open.** `contracts/corrections-plan.md §Output` has wfctl print the `Round` line, and no obligation or case checks it.
- **PR-025, MAJOR, open.** C10 leaves out two reassessments that name one round, and one with no `Round` line.
- **PR-026, MAJOR, open.** C40 covers only an unrecorded review, and `data-model.md` rule 5.2 states no exception for a round before the baseline.
- **PR-027, MAJOR, open.** C20 checks the grants, and nothing checks that any exit other than 0 keeps the rule on.
- **PR-028, MAJOR, open.** O27 rests on a text check, with no live run of that route.
- **PR-029, MAJOR, open.** No case shows that the manual count is gone from `/plan-review`, and the 1039 record has no `Inputs` row.
- **PR-030, MINOR, open.** `research.md §R3` says one answer ends the unknown count, and `data-model.md` rule 5.1 can keep it unknown after that.
- **PR-031, MINOR, open.** A baseline gets the count past an unreadable round, but #1182's recorder still refuses while the file is there.
- **PR-032, MINOR, open.** `contracts/command-text.md` doesn't say what happens when a reassessment comes due after the user has answered the table.
- **PR-033, MINOR, open.** `quickstart.md` step 5 leaves out C47.
- **PR-001 to PR-008 and PR-010 to PR-022, fixed.** The report names what fixed each one.

## Review 2026-12-15T18:55Z

- Verdict: unsatisfied
- Reviewed: plan.md d55f89c92c6337974b8e947e4df7ba1f2d9f1aee, spec.md 6c5a8dc24cbd8990df7f57728109dadcdb562c5c, design.md f7bd837206b549cee0cd4a88d53c00054ad3626b, research.md d4336a9ddfcb382575f2e96f35b972ed1ac3f648, data-model.md b581617249e69c278e4938d5e6e650af859bb6cd, quickstart.md 6626d25b8286c1eae01ef614e7cafb5d4cdfaee5, contracts/check-security-findings.md e5406017bcc2a15e5d1813dcdd3b8a75c1fcf25a, contracts/command-text.md e26d25adbf2ae04232c8de2026d9e01de935961d, contracts/corrections-plan.md f457215b96ef1914233d10810291acb64184631d, test-plan.md 6b786a49a4218735817467d429154af31ca0edd4, testing-review.md b5454fbf23acab9de9a57d277e71a0a967c4ee52, docs/architecture/plan-corrections-from-round-records.md b94229e7efece75dc41950bdab9227a9fe8e7212, docs/architecture/design/1190-plan-files-security-exception.md e008d5e8b886ea3169826aedec211d7c00fc80b9, docs/architecture/design/1039-plan-repeats-counted-from-report.md dc3e333147c7ef43e85247ca196d100f52d4ac20, docs/architecture/plan-edit-requires-new-review.md f3de99cf11f873dde766ca89c014ceaa77b942b4, docs/architecture/security-findings-filing-opt-in.md 53554bee95f033b36018fd58ea88b6cdbb56f215, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, .specify/memory/constitution.md absent, plan-review.plan.md 885acd42298429bf385eb81c1244c7c590bb41d2 (base)
- Review type: re-review
- Open: BLOCKER 1 · MAJOR 6 · MINOR 4 · Fixed since the earlier review: 12
- Detail: /home/pfms/wfctl-specs/1190-plan-review-gaps/plan-review.md
- Reason: correction

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Resolved (PR-022, PR-033 fixed) |
| Requirements and traceability | Resolved (PR-015, PR-021 fixed) |
| Architecture and boundaries | Resolved (PR-018, PR-019, PR-031 fixed) |
| Adversarial implementation and verification | Outstanding (PR-043, PR-044) |
| Testing adequacy | Outstanding (PR-034 to PR-042) |
| Security and reliability | Clear |

### Findings

- **PR-034, BLOCKER, open.** No case corrects the same finding in two rounds. Code that counts each ID once passes every case, against `spec.md §FR-003`.
- **PR-035, MAJOR, open.** No case has the baseline's own round file present and unreadable.
- **PR-036, MAJOR, open.** No case puts an unrecorded review between a round without the family and the first round that lists it.
- **PR-037, MAJOR, open.** C45 doesn't check which round the printed `Round` line names for an unknown count.
- **PR-038, MAJOR, open.** C40 leaves out an unreadable scan file or heading time, and `data-model.md` rule 5.1 and `spec.md` disagree on one from before the baseline.
- **PR-039, MAJOR, open.** No case has a count above 2, and `spec.md §FR-006` says 2 or more.
- **PR-040, MAJOR, open.** Two rules in `contracts/command-text.md` have no obligation or case.
- **PR-041, MINOR, open.** C7 doesn't name two malformed values that #1182's reader accepts.
- **PR-042, MINOR, open.** C46 says the total lists corrections, and the contract prints a number.
- **PR-043, MINOR, open.** `data-model.md` rule 5.4 doesn't say whether an older reassessment that names a lost round still matters after a newer one.
- **PR-044, MINOR, open.** Nothing says to include the decisions already made when a lost latest round is recorded again.
- **PR-001 to PR-033, fixed.** The report names what fixed each one.

## Review 2026-12-15T21:16Z

- Verdict: satisfied
- Reviewed: plan.md 1f58889e24037669c7f42c9b17c311d03b23735a, spec.md 6d7729bbf5af4ae3e12a787303db6b5842df7358, design.md f7bd837206b549cee0cd4a88d53c00054ad3626b, research.md 8c2706778eddba11ff3827f7c65250feadaa754c, data-model.md 2097c4c69370b4e582e89072737dc67b0aa5d28e, quickstart.md 2ccc69a800b62f1cadad99a7bdc0b0b339768533, contracts/check-security-findings.md e5406017bcc2a15e5d1813dcdd3b8a75c1fcf25a, contracts/command-text.md 1bf7f5d222192feedc0a6b460d95c335029f7db8, contracts/corrections-plan.md 9de0b176c54ee5e18c60b759acc20ea7d83fc3b7, test-plan.md 9f753bdc95654c0034c6d063a4fdee5543562bc3, testing-review.md 031a672b4373c51cfa806aab2b41300aa3f2cde7, evidence/property-model/README.md 2882b8793c67a6d6ccc4c3b920fee382271f6409, evidence/property-model/round-5/histories.py 5fe07fd637374602701cafe2c6c9078f9e07fbff, evidence/property-model/round-5/model.py 1472c4252c8ae8e16f09d6b51dd4f4e0c5fabc60, evidence/property-model/round-5/regressions.py 629d832b82a80aada61a64a89cbdd8f92471620e, evidence/property-model/round-5/run.py 68756012860fe6ceaa86c321d2ceda2cd8d4c930, evidence/property-model/round-5/test_props.py 5e8edfdc319b5a7bc90eccb926d3fdd6790a6fa6, docs/architecture/plan-corrections-from-round-records.md dfbe6ec218a79dcbd71a4ca8c032ce0e52684468, docs/architecture/design/1190-plan-files-security-exception.md e008d5e8b886ea3169826aedec211d7c00fc80b9, docs/architecture/design/1039-plan-repeats-counted-from-report.md dc3e333147c7ef43e85247ca196d100f52d4ac20, docs/architecture/plan-edit-requires-new-review.md f3de99cf11f873dde766ca89c014ceaa77b942b4, docs/architecture/security-findings-filing-opt-in.md 53554bee95f033b36018fd58ea88b6cdbb56f215, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, .specify/memory/constitution.md absent, plan-review.plan.md d55f89c92c6337974b8e947e4df7ba1f2d9f1aee (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 1 · Fixed since the earlier review: 11
- Detail: /home/pfms/wfctl-specs/1190-plan-review-gaps/plan-review.md
- Reason: correction
- From fixes: 2

The maintainer limited this review to the changes since the last one and authorized no further testing review. testing-review.md describes an earlier planned part of test-plan.md.

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-049) |
| Requirements and traceability | Clear |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Resolved (PR-043, PR-044 fixed) |
| Testing adequacy | Resolved (PR-034 to PR-042 and PR-045 to PR-048 fixed) |
| Security and reliability | Clear |

### Findings

- **PR-049, MINOR, open.** `quickstart.md` step 2, `plan.md` § Reassessment PR-003 item 4, and `test-plan.md` C45 still describe what a lost round did before the redesign. Stands because `spec.md` FR-004 and `data-model.md` rule 5.2 make the count unknown whenever a round file is lost.
- **PR-034 to PR-044, fixed.** The report names what fixed each one.
- **PR-045 to PR-048, fixed.** These carry TR-037 to TR-040, which the redesign and the wording fixes closed before this review.
- **PR-001 to PR-033, fixed.** Carried with the status they had.

## Review 2026-12-16T00:42Z

- Verdict: satisfied
- Reviewed: plan.md cb1d3a71bde4feba21e811197ac87a795badf3bb, spec.md 384e3d2008e6a8cc1c6c68b92f614c32eb573d5f, design.md f7bd837206b549cee0cd4a88d53c00054ad3626b, research.md 8c2706778eddba11ff3827f7c65250feadaa754c, data-model.md 2097c4c69370b4e582e89072737dc67b0aa5d28e, quickstart.md 9e234a8494e9c6860d5de7b5d3c79d301d996ce6, contracts/check-security-findings.md e5406017bcc2a15e5d1813dcdd3b8a75c1fcf25a, contracts/command-text.md f16761ec8af7d296ec21fd390a600fdc163ac867, contracts/corrections-plan.md 9de0b176c54ee5e18c60b759acc20ea7d83fc3b7, test-plan.md (planned part) 872ab47b63e6ccc73e9c5805428d142e30a67ffa, testing-review.md 6203a834a929730d16f6ba5ca7a31847eb5c4f9e, evidence/property-model/README.md 2882b8793c67a6d6ccc4c3b920fee382271f6409, evidence/property-model/round-5/histories.py 5fe07fd637374602701cafe2c6c9078f9e07fbff, evidence/property-model/round-5/model.py 1472c4252c8ae8e16f09d6b51dd4f4e0c5fabc60, evidence/property-model/round-5/regressions.py 629d832b82a80aada61a64a89cbdd8f92471620e, evidence/property-model/round-5/run.py 68756012860fe6ceaa86c321d2ceda2cd8d4c930, evidence/property-model/round-5/test_props.py 5e8edfdc319b5a7bc90eccb926d3fdd6790a6fa6, docs/architecture/plan-corrections-from-round-records.md 04110ea406c8946c3e3dd2d3579f3ddf98d663ca, docs/architecture/design/1190-plan-files-security-exception.md e008d5e8b886ea3169826aedec211d7c00fc80b9, docs/architecture/design/1039-plan-repeats-counted-from-report.md dc3e333147c7ef43e85247ca196d100f52d4ac20, docs/architecture/plan-edit-requires-new-review.md f3de99cf11f873dde766ca89c014ceaa77b942b4, docs/architecture/security-findings-filing-opt-in.md 53554bee95f033b36018fd58ea88b6cdbb56f215, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, .specify/memory/constitution.md absent, plan-review.plan.md 1f58889e24037669c7f42c9b17c311d03b23735a (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 2 · MINOR 4 · Fixed since the earlier review: 1
- Detail: /home/pfms/wfctl-specs/1190-plan-review-gaps/plan-review.md
- Reason: correction

The maintainer limited this review to the four revisions approved on 2026-12-16. The testing review ran first, on planned part 5f486dd8dfdfb1183e65cab389815877b1f480ab, and this review checked the fixes for its three findings.

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Resolved (PR-049 fixed) |
| Requirements and traceability | Outstanding (PR-056) |
| Architecture and boundaries | Outstanding (PR-055) |
| Adversarial implementation and verification | Outstanding (PR-053, PR-054, PR-057, PR-058) |
| Testing adequacy | Resolved (PR-050 to PR-052 fixed) |
| Security and reliability | Deferred (the revisions change no security rule) |

### Findings

- **PR-053, MAJOR, open.** `plan.md` has no reassessment for the PR-029 family, which has five fixed findings.
- **PR-054, MAJOR, open.** A BLOCKER that waits on a person and cites only `test-plan.md` starts another review with nothing changed.
- **PR-055, MINOR, open.** The contract doesn't say that only the invoking session runs the settling step.
- **PR-056, MINOR, open.** The opening-list row says a review adds only maintainer items to `plan.md`.
- **PR-057, MINOR, open.** A refused recording sends the agent to correct a report it may not edit.
- **PR-058, MINOR, open.** The recorder refuses a file identity for a fix in a design record.
- **PR-049 to PR-052, fixed.** The report names what fixed each one.
- **PR-001 to PR-048, fixed.** Carried with the status they had.

## Sign-off 2026-12-16T04:01Z

- Signed off: plan.md d15cfbe425eb0346362c466c902e9529c03e9d1d
- Reason: The maintainer approved the plan on 2026-12-16. The independent reviews left no BLOCKER open. No independent reviewer has read the eight fixes made after the last plan review, but each one follows the reviewer's suggestion or passed a live run.
- Reviewed copy: compared
