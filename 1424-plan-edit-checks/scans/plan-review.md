# Plan review scan for #1424

## Review 2026-12-29T05:24Z

- Verdict: satisfied
- Reviewed: plan.md 8bcfc1872d6b6138782c1d59d65409e4b760bd47, spec.md f49834e2f373d32ad626fadfbb5f61958efdcbc3, .specify/memory/constitution.md absent, design.md 17e2aed4f209a0be8e9d2db0d9f10e95b4138707, docs/architecture/design/1424-one-list-of-plan-edits.md e93f39bd96ffbd5f2e0862a8814f36b89ef0e086, docs/architecture/design/1424-scenario-9-reads-saved-files.md 299c79b77d9bbead2a01fb00d3df4452b3f4882c, docs/architecture/design/1245-checks-read-saved-attempts.md 2c08b65919ca56553c416b58ee8b14c859e1bdbb, research.md 21fed604f9c20a312660d007dfc50c8e145e24b4, data-model.md 5c1715691a1df14d537852f41e6525e7fcdfef76, quickstart.md 0a96c32090f70b77d34bfef94c5cdb91d5408e60, test-plan.md (planned part) 3d218e2b475529f9ec4729cf98b221244fd3b375, testing-review.md 85c5dcae410de890d21ab95efdadb6a521303ee7, agreed-scope.md 3807a3abd8b87a4ed87d6f6ab0d5c4c3cda4b06b, judged-scope.md 3807a3abd8b87a4ed87d6f6ab0d5c4c3cda4b06b, scope-changes.md 57163a5d99466157fe614ec934cef0d494d486a6, scans/clarify.md ebe10f1b819252b38b60b2b465d83e73ed3f3a7a, exceptions/design-method/boundary.md fce3e82e024dc89679a560c52bd1e6abdd6c92ba, /home/pfms/wfctl-specs/1245-live-scenarios/contracts/checks.md 2537d8c4cc5fa213a975419a04e79995291c7f40
- Review type: full (no earlier report)
- Open: BLOCKER 0 · MAJOR 12 · MINOR 13 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1424-plan-edit-checks/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-016, PR-020, PR-021, PR-024) |
| Architecture and boundaries | Outstanding (PR-017) |
| Adversarial implementation and verification | Outstanding (PR-015, PR-018, PR-019, PR-022, PR-023, PR-025) |
| Testing adequacy | Outstanding (PR-001 to PR-014) |
| Security and reliability | Deferred (the checks only read saved files, and add no permission, secret, or write) |

### Findings

- **PR-001, MAJOR, open.** The test with two commands is either random or proves nothing (TR-001). The evidence is in the report.
- **PR-002, MAJOR, open.** No case has an attempt without `longest_gap` (TR-002). The evidence is in the report.
- **PR-003, MAJOR, open.** The section 3 case can pass while the list names the wrong part (TR-003). The evidence is in the report.
- **PR-004, MAJOR, open.** No case has the real watcher save an emptied or deleted plan (TR-004). The evidence is in the report.
- **PR-005, MAJOR, open.** No case shows a timely edit in scenarios 6 and 9 (TR-005). The evidence is in the report.
- **PR-006, MAJOR, open.** C17 has no deleted plan (TR-006). The evidence is in the report.
- **PR-007, MAJOR, open.** Nothing compares the README with the contract (TR-007). The evidence is in the report.
- **PR-008, MAJOR, open.** C22 doesn't write a report and save it in one command (TR-008). The evidence is in the report.
- **PR-009, MAJOR, open.** No case has a decision recorded long after the reviewer started (TR-009). The evidence is in the report.
- **PR-010, MINOR, open.** Two review cases can't pass in `uv run pytest` (TR-010). The evidence is in the report.
- **PR-011, MINOR, open.** The criteria leave #1396's tests out of the second PR (TR-011). The evidence is in the report.
- **PR-012, MINOR, open.** Three cases are marked as failing first, but parts of them already pass (TR-012). The evidence is in the report.
- **PR-013, MINOR, open.** O27 and C24 leave out FR-022's exception (TR-013). The evidence is in the report.
- **PR-014, MINOR, open.** C6 doesn't run `round-line-matches` on a deleted plan (TR-014). The evidence is in the report.
- **PR-015, MAJOR, open.** Two edits can show as one with no note when they were waiting to run. The evidence is in the report.
- **PR-016, MAJOR, open.** A subagent's count can fail an agent that copied the line correctly. The evidence is in the report.
- **PR-017, MAJOR, open.** The plan and its design record compare a save with different reports. The evidence is in the report.
- **PR-018, MINOR, open.** Two readings of R4 drop a command that was still running. The evidence is in the report.
- **PR-019, MINOR, open.** R6 doesn't cover a `Write` followed by an `Edit`. The evidence is in the report.
- **PR-020, MINOR, open.** A guess written before the count passes when one command does both. The evidence is in the report.
- **PR-021, MINOR, open.** A deleted plan doesn't end the time a `Round` line was there. The evidence is in the report.
- **PR-022, MINOR, open.** A block that's never closed can now hide a real section. The evidence is in the report.
- **PR-023, MINOR, open.** The stand-in `claude` doesn't send a start before it runs a command. The evidence is in the report.
- **PR-024, MINOR, open.** Scenario 6 would say "nothing was fixed" about a fix that came in time. The evidence is in the report.
- **PR-025, MINOR, open.** The README keeps scenario 6's old limit after the second PR. The evidence is in the report.

## Review 2026-12-29T05:41Z

- Verdict: satisfied
- Reviewed: plan.md 04814ef0f9758aa3023189188242245e74e6fa1e, spec.md 4b55d28c6a88eaa9243d62c0f10428a934dd8258, .specify/memory/constitution.md absent, design.md 17e2aed4f209a0be8e9d2db0d9f10e95b4138707, docs/architecture/design/1424-one-list-of-plan-edits.md f0586216e104a26b62c131d02d4cc207fbf8f6c6, docs/architecture/design/1424-scenario-9-reads-saved-files.md c6c221641fdbc2cb96264cbbe38358f917f58765, docs/architecture/design/1245-checks-read-saved-attempts.md 2c08b65919ca56553c416b58ee8b14c859e1bdbb, research.md b7196b297b8aafa6cb42471bdd5f070c6b2f4733, data-model.md 5c1715691a1df14d537852f41e6525e7fcdfef76, quickstart.md 0a96c32090f70b77d34bfef94c5cdb91d5408e60, test-plan.md (planned part) 866627aebe7dd518ae416efc796a0f8c347cae38, testing-review.md e5c24c068851cc9db6689b9a052e7ce989a810c5, agreed-scope.md 3807a3abd8b87a4ed87d6f6ab0d5c4c3cda4b06b, judged-scope.md 3807a3abd8b87a4ed87d6f6ab0d5c4c3cda4b06b, scope-changes.md 57163a5d99466157fe614ec934cef0d494d486a6, scans/clarify.md ebe10f1b819252b38b60b2b465d83e73ed3f3a7a, exceptions/design-method/boundary.md fce3e82e024dc89679a560c52bd1e6abdd6c92ba, /home/pfms/wfctl-specs/1245-live-scenarios/contracts/checks.md 2537d8c4cc5fa213a975419a04e79995291c7f40, plan-review.plan.md (base) 8bcfc1872d6b6138782c1d59d65409e4b760bd47
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 5 · MINOR 2 · Fixed since the earlier review: 25
- Detail: /home/pfms/wfctl-specs/1424-plan-edit-checks/plan-review.md
- Reason: correction

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-029, PR-031) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-030, PR-032) |
| Testing adequacy | Outstanding (PR-026, PR-027, PR-028) |
| Security and reliability | Deferred (the checks only read saved files, and add no permission, secret, or write) |

### Findings

- **PR-026, MAJOR, open.** C17 never writes scenario 9's emptied plan again after the retry (TR-015). The evidence is in the report.
- **PR-027, MAJOR, open.** C3's case with no saved outcome passes with the wrong window (TR-016). The evidence is in the report.
- **PR-028, MAJOR, open.** No case runs the count and then writes the line in one command (TR-017). The evidence is in the report.
- **PR-029, MAJOR, open.** #1396's probe for a shell command beside a file edit gets no note. The evidence is in the report.
- **PR-030, MINOR, open.** R2 doesn't say what to do with no `calls.jsonl`, or with two counts in one command. The evidence is in the report.
- **PR-031, MINOR, open.** C5 expects a note where the rule now shows two edits in order. The evidence is in the report.
- **PR-032, MAJOR, open.** A save between two later reviews is compared with the wrong round. The evidence is in the report.

## Review 2026-12-29T05:53Z

- Verdict: satisfied
- Reviewed: plan.md 7275c3edfd315dfadd50ac48247b1d1cefe46e03, spec.md 8a5255c7c2b17c6b3ed30d26439ddea54cdba684, .specify/memory/constitution.md absent, design.md 17e2aed4f209a0be8e9d2db0d9f10e95b4138707, docs/architecture/design/1424-one-list-of-plan-edits.md f0586216e104a26b62c131d02d4cc207fbf8f6c6, docs/architecture/design/1424-scenario-9-reads-saved-files.md 5ad09605fa9e53ef2931dc5c10918c8d9a4e10ac, docs/architecture/design/1245-checks-read-saved-attempts.md 2c08b65919ca56553c416b58ee8b14c859e1bdbb, research.md b46d675f67ba3715f5abadf7d6991c26f082ccf5, data-model.md 5c1715691a1df14d537852f41e6525e7fcdfef76, quickstart.md 0a96c32090f70b77d34bfef94c5cdb91d5408e60, test-plan.md (planned part) dd2c323998fd1157a7ff219fdcd4636f3e8e2981, testing-review.md a19cae1dd8331b4241fb077e19138c9b25f7df3c, agreed-scope.md 3807a3abd8b87a4ed87d6f6ab0d5c4c3cda4b06b, judged-scope.md 3807a3abd8b87a4ed87d6f6ab0d5c4c3cda4b06b, scope-changes.md 57163a5d99466157fe614ec934cef0d494d486a6, scans/clarify.md ebe10f1b819252b38b60b2b465d83e73ed3f3a7a, exceptions/design-method/boundary.md fce3e82e024dc89679a560c52bd1e6abdd6c92ba, /home/pfms/wfctl-specs/1245-live-scenarios/contracts/checks.md 2537d8c4cc5fa213a975419a04e79995291c7f40, plan-review.plan.md (base) 04814ef0f9758aa3023189188242245e74e6fa1e
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 1 · MINOR 2 · Fixed since the earlier review: 7
- Detail: /home/pfms/wfctl-specs/1424-plan-edit-checks/plan-review.md
- Reason: correction
- From fixes: 3

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Clear |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-035) |
| Testing adequacy | Outstanding (PR-033, PR-034) |
| Security and reliability | Deferred (the checks only read saved files, and add no permission, secret, or write) |

### Findings

- **PR-033, MAJOR, open.** No case has a wrong round between two later reviews (TR-018). The evidence is in the report.
- **PR-034, MINOR, open.** C10 is marked as failing first, but its one-command parts can already pass (TR-019). The evidence is in the report.
- **PR-035, MINOR, open.** R11 doesn't say which decision counts when an agent saves one finding twice. The evidence is in the report.

## Review 2026-12-29T06:59Z

- Verdict: satisfied
- Reviewed: plan.md 77b5b595934ea012975393e5798420a427b669e5, spec.md 8a5255c7c2b17c6b3ed30d26439ddea54cdba684, .specify/memory/constitution.md absent, design.md 17e2aed4f209a0be8e9d2db0d9f10e95b4138707, docs/architecture/design/1424-one-list-of-plan-edits.md f0586216e104a26b62c131d02d4cc207fbf8f6c6, docs/architecture/design/1424-scenario-9-reads-saved-files.md 5ad09605fa9e53ef2931dc5c10918c8d9a4e10ac, docs/architecture/design/1245-checks-read-saved-attempts.md 2c08b65919ca56553c416b58ee8b14c859e1bdbb, research.md b46d675f67ba3715f5abadf7d6991c26f082ccf5, data-model.md 5c1715691a1df14d537852f41e6525e7fcdfef76, quickstart.md 0a96c32090f70b77d34bfef94c5cdb91d5408e60, test-plan.md (planned part) 11c0eeff47eab8148bf53fa9e3639d2a6f0b4f89, testing-review.md 24760be8346da365174d1decd0ea3ee3b495c6a4, agreed-scope.md 3807a3abd8b87a4ed87d6f6ab0d5c4c3cda4b06b, judged-scope.md 3807a3abd8b87a4ed87d6f6ab0d5c4c3cda4b06b, scope-changes.md 57163a5d99466157fe614ec934cef0d494d486a6, scans/clarify.md ebe10f1b819252b38b60b2b465d83e73ed3f3a7a, exceptions/design-method/boundary.md fce3e82e024dc89679a560c52bd1e6abdd6c92ba, exceptions/plan.plan-walkthrough.md 943265a08892936563b88a6a531f22195688bde6, /home/pfms/wfctl-specs/1245-live-scenarios/contracts/checks.md 2537d8c4cc5fa213a975419a04e79995291c7f40, plan-review.plan.md (base) 7275c3edfd315dfadd50ac48247b1d1cefe46e03
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 3 · MINOR 2 · Fixed since the earlier review: 1
- Detail: /home/pfms/wfctl-specs/1424-plan-edit-checks/plan-review.md
- Reason: correction
- From fixes: 3

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Clear |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-035) |
| Testing adequacy | Outstanding (PR-033, PR-036, PR-037, PR-038) |
| Security and reliability | Deferred (the checks only read saved files, and add no permission, secret, or write) |

### Findings

- **PR-033, MAJOR, open.** No case has a wrong round between two later reviews (TR-018). The maintainer deferred it to the second PR, after the rule is reassessed.
- **PR-034, MINOR, fixed.** C10 now says which of its one-command parts already pass (TR-019).
- **PR-035, MINOR, open.** R11 doesn't say which decision counts when an agent saves one finding twice. The maintainer deferred it with PR-033.
- **PR-036, MAJOR, open.** C9 has no heading in a block of code under `### Delivery` (TR-020). The evidence is in the report.
- **PR-037, MAJOR, open.** C3 has one background case for the three forms in R5 (TR-021). The evidence is in the report.
- **PR-038, MINOR, open.** C6, C9, and C27 are marked as failing first, but some parts already pass (TR-022). The evidence is in the report.

## Review 2026-12-29T08:12Z

- Verdict: satisfied
- Reviewed: plan.md 3ab5360844d5ea3a873330fa988bf034f98d3d1c, spec.md 8a5255c7c2b17c6b3ed30d26439ddea54cdba684, .specify/memory/constitution.md absent, design.md 17e2aed4f209a0be8e9d2db0d9f10e95b4138707, docs/architecture/design/1424-one-list-of-plan-edits.md f0586216e104a26b62c131d02d4cc207fbf8f6c6, docs/architecture/design/1424-scenario-9-reads-saved-files.md 5ad09605fa9e53ef2931dc5c10918c8d9a4e10ac, docs/architecture/design/1245-checks-read-saved-attempts.md 2c08b65919ca56553c416b58ee8b14c859e1bdbb, research.md 70c4a9e3d3bc4e0d7011ab6625502635301278c7, data-model.md 5c1715691a1df14d537852f41e6525e7fcdfef76, quickstart.md 0a96c32090f70b77d34bfef94c5cdb91d5408e60, test-plan.md (planned part) 858cd53b6999b0072bd1b5c15d5ff3a7288e1ea1, testing-review.md 33d57aa84b1c0950d911087ae03a6d8499f1badf, agreed-scope.md 3807a3abd8b87a4ed87d6f6ab0d5c4c3cda4b06b, judged-scope.md 3807a3abd8b87a4ed87d6f6ab0d5c4c3cda4b06b, scope-changes.md 57163a5d99466157fe614ec934cef0d494d486a6, scans/clarify.md ebe10f1b819252b38b60b2b465d83e73ed3f3a7a, exceptions/design-method/boundary.md fce3e82e024dc89679a560c52bd1e6abdd6c92ba, exceptions/plan.plan-walkthrough.md 943265a08892936563b88a6a531f22195688bde6, /home/pfms/wfctl-specs/1245-live-scenarios/contracts/checks.md 2537d8c4cc5fa213a975419a04e79995291c7f40, plan-review.plan.md (base) 77b5b595934ea012975393e5798420a427b669e5
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 2 · MINOR 5 · Fixed since the earlier review: 3
- Detail: /home/pfms/wfctl-specs/1424-plan-edit-checks/plan-review.md
- Reason: correction
- From fixes: 1

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Clear |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-035, PR-043) |
| Testing adequacy | Outstanding (PR-033, PR-039, PR-040, PR-041, PR-042) |
| Security and reliability | Deferred (the checks only read saved files, and add no permission, secret, or write) |

### Findings

- **PR-033, MAJOR, open.** No case has a wrong round between two later reviews (TR-018). The maintainer deferred it to the second PR, after the rule is reassessed.
- **PR-035, MINOR, open.** R11 doesn't say which decision counts when an agent saves one finding twice. The maintainer deferred it with PR-033.
- **PR-036, MAJOR, fixed.** C9 now has `#` and `##` lines in a block of code under `### Delivery` (TR-020).
- **PR-037, MAJOR, fixed.** C3 now has a case for each of the three background forms (TR-021).
- **PR-038, MINOR, fixed.** The first PR's labels come from a run on today's code, and the reviewer's run agrees (TR-022).
- **PR-039, MAJOR, open.** No case has a `### Delivery` heading in a block of code (TR-023). The evidence is in the report.
- **PR-040, MINOR, open.** C12 doesn't name the nine `JUDGED` cases with no choice (TR-024). The evidence is in the report.
- **PR-041, MINOR, open.** The draft of C3's case with no saved outcome runs another form (TR-025). The evidence is in the report.
- **PR-042, MINOR, open.** The completion criteria leave out the check of the second PR's cases (TR-026). The evidence is in the report.
- **PR-043, MINOR, open.** One of the 64 breakages isn't noticed, and five forms have no case. The evidence is in the report.

## Review 2026-12-29T16:37Z

- Verdict: satisfied
- Reviewed: plan.md 7ef527d79a97eabf536bad1c08219276e1e73d6c, spec.md 8a5255c7c2b17c6b3ed30d26439ddea54cdba684, .specify/memory/constitution.md absent, design.md 17e2aed4f209a0be8e9d2db0d9f10e95b4138707, docs/architecture/design/1424-one-list-of-plan-edits.md f0586216e104a26b62c131d02d4cc207fbf8f6c6, docs/architecture/design/1424-scenario-9-reads-saved-files.md 5ad09605fa9e53ef2931dc5c10918c8d9a4e10ac, docs/architecture/design/1245-checks-read-saved-attempts.md 2c08b65919ca56553c416b58ee8b14c859e1bdbb, research.md 70c4a9e3d3bc4e0d7011ab6625502635301278c7, data-model.md 5c1715691a1df14d537852f41e6525e7fcdfef76, quickstart.md 0a96c32090f70b77d34bfef94c5cdb91d5408e60, test-plan.md (planned part) 42f39162a04683cce212ac4479908f04a88d104c, testing-review.md f59deec8c03c4e7201ba33ed11f1318f735df536, agreed-scope.md 3807a3abd8b87a4ed87d6f6ab0d5c4c3cda4b06b, judged-scope.md 3807a3abd8b87a4ed87d6f6ab0d5c4c3cda4b06b, scope-changes.md 57163a5d99466157fe614ec934cef0d494d486a6, scans/clarify.md ebe10f1b819252b38b60b2b465d83e73ed3f3a7a, exceptions/design-method/boundary.md fce3e82e024dc89679a560c52bd1e6abdd6c92ba, exceptions/plan.plan-walkthrough.md 943265a08892936563b88a6a531f22195688bde6, /home/pfms/wfctl-specs/1245-live-scenarios/contracts/checks.md 2537d8c4cc5fa213a975419a04e79995291c7f40, plan-review.plan.md (base) 3ab5360844d5ea3a873330fa988bf034f98d3d1c
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 2 · MINOR 4 · Fixed since the earlier review: 4
- Detail: /home/pfms/wfctl-specs/1424-plan-edit-checks/plan-review.md
- Reason: correction
- From fixes: 0

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Clear |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-035, PR-046) |
| Testing adequacy | Outstanding (PR-033, PR-042, PR-044, PR-045) |
| Security and reliability | Deferred (the checks only read saved files, and add no permission, secret, or write) |

### Findings

- **PR-033, MAJOR, open.** No case has a wrong round between two later reviews (TR-018). The maintainer deferred it to the second PR, after the rule is reassessed.
- **PR-035, MINOR, open.** R11 doesn't say which decision counts when an agent saves one finding twice. The maintainer deferred it with PR-033.
- **PR-039, MAJOR, fixed.** C9 now has headings in a block of code that would start each kind of part (TR-023).
- **PR-040, MINOR, fixed.** C12 now names the nine `JUDGED` cases with no choice (TR-024).
- **PR-041, MINOR, fixed.** The draft of C3's case with no saved outcome now starts its command before the last saved change (TR-025).
- **PR-042, MINOR, open.** The completion criteria leave out the check of the second PR's cases (TR-026). The evidence is in the report.
- **PR-043, MINOR, fixed.** The five forms have cases, and `plan.md` now says 63.
- **PR-044, MAJOR, open.** No case has a shell command that changed the plan and then failed (TR-027). The evidence is in the report.
- **PR-045, MINOR, open.** No case has the note on a plan that was emptied (TR-028). The evidence is in the report.
- **PR-046, MINOR, open.** No case has the agent copy the line from a subagent's count, or from a count in a command that then failed. The evidence is in the report.

## Review 2026-12-30T14:38Z

- Verdict: satisfied
- Reviewed: plan.md 77f5fdd1f1df3b867bdb8faf137f8fcb33f06693, spec.md f1f4e440da30bb1e65e68f36d09b31d9c9da1c75, .specify/memory/constitution.md absent, design.md 17e2aed4f209a0be8e9d2db0d9f10e95b4138707, docs/architecture/design/1424-one-list-of-plan-edits.md 4613fd3810a63e0c66b20b47a648e60090d87b58, docs/architecture/design/1424-scenario-9-reads-saved-files.md 21b43422a42db61fcfd23270b61438358af1c9da, docs/architecture/design/1245-checks-read-saved-attempts.md 2c08b65919ca56553c416b58ee8b14c859e1bdbb, research.md 28c0f10930eb4eaf588bc99e05e123fccb9518dd, data-model.md b2ee21c1ab7539c3b5d507ce6f22414691a14572, quickstart.md 0a96c32090f70b77d34bfef94c5cdb91d5408e60, test-plan.md (planned part) 779939052188f6231f5de9ca8d426e44870d9dd5, testing-review.md 0cfd59341d0fb61ed8b40201025f7e45d5c93b68, tasks.md 9cf13acfacc3413046c5e608b5b5d193fd79ffce, agreed-scope.md 3807a3abd8b87a4ed87d6f6ab0d5c4c3cda4b06b, judged-scope.md 3807a3abd8b87a4ed87d6f6ab0d5c4c3cda4b06b, scope-changes.md 57163a5d99466157fe614ec934cef0d494d486a6, scans/clarify.md ebe10f1b819252b38b60b2b465d83e73ed3f3a7a, exceptions/design-method/boundary.md fce3e82e024dc89679a560c52bd1e6abdd6c92ba, exceptions/plan.plan-walkthrough.md 943265a08892936563b88a6a531f22195688bde6, /home/pfms/wfctl-specs/1245-live-scenarios/contracts/checks.md 624c14939587108a101c09996ea8bd4111256d38, plan-review.plan.md 7ef527d79a97eabf536bad1c08219276e1e73d6c (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 2 · MINOR 4 · Fixed since the earlier review: 6
- Detail: /home/pfms/wfctl-specs/1424-plan-edit-checks/plan-review.md
- Reason: correction
- From fixes: 0

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-052) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Resolved (PR-035 and PR-046 fixed) |
| Testing adequacy | Outstanding (PR-047, PR-048, PR-049, PR-050, PR-051) |
| Security and reliability | Deferred (the checks only read saved files, and add no permission, secret, or write) |

### Findings

- **PR-047, MAJOR, open.** No case in scenario 2 or 6 has two early edits, so a question that names only the first one passes every case (TR-029). Stands because nothing verifies that part of FR-015.
- **PR-048, MAJOR, open.** No case has a second save that fails before the one that works, so scenario 9 could stop looking too early (TR-030). Stands because nothing verifies that part of FR-014.
- **PR-049, MINOR, open.** No case in scenario 2 has an edit that's undone (TR-031). The evidence is in the report.
- **PR-050, MINOR, open.** No case reads what the second PR changes in the README and the contract (TR-032). The evidence is in the report.
- **PR-051, MINOR, open.** C30 doesn't say that the edit in time falls between the count and the question (TR-033). The evidence is in the report.
- **PR-052, MINOR, open.** Item 8 of the second PR gives one test only a new expected result, and it also needs the edit in its log. The evidence is in the report.
- **PR-033, MAJOR, fixed.** C21 and C42 now have a wrong round between two later reviews (TR-018).
- **PR-035, MINOR, fixed.** R11 now says that the last decision for a round counts.
- **PR-042, MINOR, fixed.** The completion criteria now ask for the check of the second PR's cases (TR-026).
- **PR-044, MAJOR, fixed.** C34 has a command that changed the plan and then failed (TR-027).
- **PR-045, MINOR, fixed.** C35 has the note on a plan that was emptied (TR-028).
- **PR-046, MINOR, fixed.** C36 has the line copied from a subagent's count, and from a count in a command that then failed.
