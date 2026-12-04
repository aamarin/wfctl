# Plan review scan for #890

## Review 2026-12-04T21:11Z

- Verdict: satisfied
- Reviewed: plan.md c499c0bd6bd87ec067f06093fe14d6168dd22c5d, spec.md 91496da8629763a341cc4ec715c0adb1c703bc51, .specify/memory/constitution.md absent, design.md 71c48b4959d3a8259253892f439a430734deca63, research.md 230b3a71f8da2009957a2124e8bebcc385eacd7f, data-model.md c9a066aa073a0257bb643e0eeb78f515c38865ec, quickstart.md 26b36b3ccfff50ecc8c45771c43a0a01fde09e9d, contracts/cli.md d742d42b9b6e95ee3661bf9e4868a492ad654089, test-plan.md 2fee40df4004427d39abeaaba9071b1217d2fa51, docs/architecture/records-hold-testing-policy.md 6ba1d02ce4b0464ca34d6211769f565cc96872f7, docs/architecture/a-rule-is-expressed-as-a-check.md 81e9a7d67301935f73a6e3b97c9b06284310879f, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, wfctl/agents/skills/testing-strategy/SKILL.md d1e742c9bb6f44264af60b7fac3bfef0e77c8b7e
- Review type: full (no plan copy from an earlier review)
- Open: BLOCKER 0 · MAJOR 1 · MINOR 5 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/890-doctor-testing-policy-shape/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-006) |
| Requirements and traceability | Outstanding (PR-003, PR-004, PR-005) |
| Architecture and boundaries | Outstanding (PR-002) |
| Adversarial implementation and verification | Outstanding (PR-001) |
| Security and reliability | Deferred (no trust boundary is touched; the check reads files and writes nothing) |

### Findings

- **PR-001, MAJOR, open.** The design promises a test holding the skill's section 10 against the code's keys and headings, and C10 runs only well-shaped records, so the test helpers stay a second definition of the shape that already reads headings differently.
- **PR-002, MINOR, open.** `cli.py` reading `POLICY_PREFIX` needs it exported from `wfctl/arch/__init__.py`, and C17 names no test file.
- **PR-003, MINOR, open.** FR-011, case-insensitive headings, the redraw path, and SC-001 have no case, and O4 traces issue rule 4 to the opposite case.
- **PR-004, MINOR, open.** The design gate holding a branch with a malformed proposed policy is in research.md only, with no requirement and no case on the gate.
- **PR-005, MINOR, open.** The accepted-record fix says to supersede, while an amended record on the re-accept path can be fixed in place.
- **PR-006, MINOR, open.** Quickstart step 3 and the contract's example leave out the `## Log` and drawing blockers the described record also gets.

## Review 2026-12-04T21:16Z

- Verdict: unsatisfied
- Reviewed: plan.md d68f933c13ede9c88472fd88c5c6cf5f2f3e1712, spec.md 9885602ec36924189fbf129dc81e2fc4bf8800d3, .specify/memory/constitution.md absent, design.md 71c48b4959d3a8259253892f439a430734deca63, research.md 230b3a71f8da2009957a2124e8bebcc385eacd7f, data-model.md 044cc2a87fe27a408cb0fdc59fcab1fff99dbd69, quickstart.md 6a2d1f35c29a05224067f934da4982597904faca, contracts/cli.md 0274c967cf7a54b302f58a2dc8db34f3486df487, test-plan.md 44e5be4c48ba651989d8122f0c123516418db326, docs/architecture/records-hold-testing-policy.md 6ba1d02ce4b0464ca34d6211769f565cc96872f7, docs/architecture/a-rule-is-expressed-as-a-check.md 81e9a7d67301935f73a6e3b97c9b06284310879f, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, wfctl/agents/skills/testing-strategy/SKILL.md d1e742c9bb6f44264af60b7fac3bfef0e77c8b7e, wfctl/agents/skills/testing-strategy/policy-record-template.md 936736faa881154e9cf4d77807a6a3348c1b1266, plan-review.plan.md c499c0bd6bd87ec067f06093fe14d6168dd22c5d (base)
- Review type: re-review
- Open: BLOCKER 1 · MAJOR 0 · MINOR 2 · Fixed since the earlier review: 6
- Detail: /home/pfms/wfctl-specs/890-doctor-testing-policy-shape/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-009) |
| Requirements and traceability | Resolved (PR-003, PR-004, PR-005 fixed) |
| Architecture and boundaries | Outstanding (PR-007; PR-002 fixed) |
| Adversarial implementation and verification | Outstanding (PR-008; PR-001 fixed) |
| Security and reliability | Deferred (no trust boundary is touched; the check reads files and writes nothing) |

### Findings

- **PR-007, BLOCKER, open.** `spec.md` FR-007 and `data-model.md` tell a person to amend an accepted policy and accept it again, while `records-hold-testing-policy`, `design.md`, and sections 6 and 12 of the skill say an accepted policy is only superseded. Stands because doctor and the skill would give different fixes for the same record.
- **PR-008, MINOR, open.** C10 could pass without checking anything if the skeleton's name became the slug, and C18 doesn't say which part of section 10 it reads keys from.
- **PR-009, MINOR, open.** Quickstart step 2 expects two warnings, but a drawing whose labels aren't in the record's text adds more.
- **PR-001 to PR-006, fixed.** By FR-013, O19, C10, and C18; the plan's export list and test files; C19 to C21; FR-012; the spec's fix wording; and the quickstart's drawing and Log.

## Review 2026-12-04T21:21Z

- Verdict: satisfied
- Reviewed: plan.md d68f933c13ede9c88472fd88c5c6cf5f2f3e1712, spec.md 471339f76144c6be49a20be8976ad2f5ab03100a, data-model.md c9a066aa073a0257bb643e0eeb78f515c38865ec, quickstart.md 256341f5ed57768e24e2e05743a3a52e7fe24d7d, test-plan.md (changed since the earlier review), .specify/memory/constitution.md absent, and the other inputs at the identities the earlier review recorded; plan-review.plan.md d68f933c13ede9c88472fd88c5c6cf5f2f3e1712 (base)
- Review type: re-review (empty plan diff; changed inputs re-read in full)
- Open: BLOCKER 0 · MAJOR 0 · MINOR 1 · Fixed since the earlier review: 3
- Detail: /home/pfms/wfctl-specs/890-doctor-testing-policy-shape/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Resolved (PR-009 fixed) |
| Requirements and traceability | Clear |
| Architecture and boundaries | Resolved (PR-007 fixed) |
| Adversarial implementation and verification | Outstanding (PR-010; PR-008 fixed) |
| Security and reliability | Deferred (no trust boundary is touched; the check reads files and writes nothing) |

### Findings

- **PR-007, BLOCKER, fixed.** Fixed by spec.md FR-007 and data-model.md, which now give an accepted record only the supersede fix, matching `records-hold-testing-policy` and the skill.
- **PR-008, MINOR, fixed.** Fixed by C10 and C18's wording, which say the helper fixes the slug and status and which clause of section 10 C18 reads.
- **PR-009, MINOR, fixed.** Fixed by quickstart step 1, which says the drawing's labels appear in the record's text.
- **PR-010, MINOR, open.** C18 said one empty record gets all four section problems, which no single record can. Stands until the wording says two records, as the committed test does.
