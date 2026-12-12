# Plan review scan for #878

## Review 2026-12-06T19:09Z

- Verdict: satisfied
- Reviewed: plan.md d02dc298701d8f61d8734d0a3600ab7ca4c72f4e, spec.md e22831b0e31bf2a539fd7b31978ba8ba5a8a0dac, .specify/memory/constitution.md absent, design.md 7ffe73f1f396e41818b20f2125f20bc740b48e4a, docs/architecture/design/878-assessment-names-planned-part.md a24f6c2a68089745dcc697241f705cf9b6f5ee36, docs/architecture/pre-code-testing-review.md 9d28c220edeb3eadcc8ab1b49f53d6fc25ca0d85, research.md 89b99accd98cadb80cf67780335f83211b1867eb, data-model.md 55e944beb1c75233028975ec9e0a064a18e4cc93, quickstart.md 312ac6aa68b35b4b68ce5ba760eb43ee47efe433, contracts/testing-review-report.md 65ba013f7dcfc764e3236982a809e4b5c6033ff2, contracts/assessment-section.md c1158b028501ea063bec07e2ca0caba769985c87, test-plan.md 69e662c14a23cb6df9393da20bb4069ea215c36f, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1
- Review type: full (no earlier report and no plan copy)
- Open: BLOCKER 0 · MAJOR 6 · MINOR 5 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/878-pre-code-testing-review/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-007, PR-009) |
| Architecture and boundaries | Outstanding (PR-001, PR-004) |
| Adversarial implementation and verification | Outstanding (PR-002, PR-003, PR-005, PR-006, PR-008, PR-010, PR-011) |
| Security and reliability | Clear (applied narrowly to the `sed` grant; no finding beyond PR-004) |

### Findings

- **PR-001, MAJOR, open.** The plan's spec-route `Assessment` writer and `Reviewed` line shape differ from both records without saying so. Stands because `plan.md` Phase B item 4 has the `/plan-review` reviewer write it with a `plan.md` id and a `Report` line after `Reviewed`.
- **PR-002, MAJOR, open.** Implement's planned part check leaves its order against implement's own refinement, a pending `Assessment`, and an older `Reviewed: plan.md` line undefined.
- **PR-003, MAJOR, open.** A carried `TR` BLOCKER whose evidence names only `testing-review.md` would route to revise and stall, since §1 routes on a `test-plan.md` citation.
- **PR-004, MAJOR, open.** No grant site is named for the `sed` command on the no-spec route, and the skill's own frontmatter may not apply when a host reads it by path.
- **PR-005, MAJOR, open.** No case runs `/plan-review` on a test plan seeded with a gap, so the spec-route carry rests on an unseeded run.
- **PR-006, MAJOR, open.** C29 as a suite test needs a merge base that CI's checkout doesn't have, and would bind later branches.
- **PR-007, MINOR, open.** FR-019's host statements are missing from Phases B and C, and C5 checks half of O4.
- **PR-008, MINOR, open.** §1's comparison doesn't say the whole-file row stays skipped or what a missing `testing-review.md` means.
- **PR-009, MINOR, open.** Phase A doesn't say on which route the skill writes `Assessment`.
- **PR-010, MINOR, open.** Several branches have no case: User Story 2 scenario 3, FR-005's light and full depths, FR-015's "who decides", and two edge cases.
- **PR-011, MINOR, open.** The `Testing adequacy` row's status is undefined for a testing review that didn't run, and the file count says four where the plan lists five.

## Review 2026-12-06T19:17Z

- Verdict: satisfied
- Reviewed: plan.md e9090c2a67cffb1ea0282c2d0647a3c4542ef2cb, spec.md 326ab7b63f080fdaba40f5b7dd8abb48fa65fa60, .specify/memory/constitution.md absent, design.md 022e4cf201cd400d3c81b77c3c8c180d421ef504, docs/architecture/design/878-assessment-names-planned-part.md a24f6c2a68089745dcc697241f705cf9b6f5ee36, docs/architecture/pre-code-testing-review.md 9d28c220edeb3eadcc8ab1b49f53d6fc25ca0d85, research.md 68ea3bbda76de87f6118816d62c59d135e2accd6, data-model.md ea1ae1f262a96760f80406b1b2381aa9d783ba9b, quickstart.md 312ac6aa68b35b4b68ce5ba760eb43ee47efe433, contracts/testing-review-report.md 65ba013f7dcfc764e3236982a809e4b5c6033ff2, contracts/assessment-section.md c22ea1587ba1df030600cfdcfb57c503f4ff3298, test-plan.md 454aef67e7fcf30cdba00cb830949675bdcbd332, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, plan-review.plan.md d02dc298701d8f61d8734d0a3600ab7ca4c72f4e (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 4 · Fixed since the earlier review: 11
- Detail: /home/pfms/wfctl-specs/878-pre-code-testing-review/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-012, PR-015) |
| Architecture and boundaries | Outstanding (PR-013) |
| Adversarial implementation and verification | Outstanding (PR-012, PR-014, PR-015) |
| Security and reliability | Clear (applied narrowly to the exact `sed` grant; nothing open) |

### Findings

- **PR-001 to PR-011, fixed.** Fixed by the revised `plan.md` Phases A - C, the revised FR-008, and the test plan's new cases C34 - C39.
- **PR-012, MINOR, open.** User Story 1 scenario 2, the first Clarifications bullet, and the plan contract's `/plan-review` step row still describe the first FR-008 answer.
- **PR-013, MINOR, open.** Implement reads whether the `plan-review` pass is `skipped`, and its wrapper has no `wfctl status` grant and the plan names no other read.
- **PR-014, MINOR, open.** The `adequate` branch rests on C15's unseeded run.
- **PR-015, MINOR, open.** Phase C doesn't say what lifts the no-spec stop or how a restarted session knows its one refinement was spent.

## Review 2026-12-06T20:02Z

- Verdict: unsatisfied
- Reviewed: plan.md e9090c2a67cffb1ea0282c2d0647a3c4542ef2cb, spec.md 17f147c57c40af72ca9a93f5d475c7aaa1b36e13, .specify/memory/constitution.md absent, design.md 022e4cf201cd400d3c81b77c3c8c180d421ef504, docs/architecture/design/878-assessment-names-planned-part.md a24f6c2a68089745dcc697241f705cf9b6f5ee36, docs/architecture/pre-code-testing-review.md 9d28c220edeb3eadcc8ab1b49f53d6fc25ca0d85, research.md 68ea3bbda76de87f6118816d62c59d135e2accd6, data-model.md ea1ae1f262a96760f80406b1b2381aa9d783ba9b, quickstart.md 70fd0c57d81284a68dd61d22f8f3a919d46d68b4, contracts/testing-review-report.md 65ba013f7dcfc764e3236982a809e4b5c6033ff2, contracts/assessment-section.md c22ea1587ba1df030600cfdcfb57c503f4ff3298, test-plan.md c740780114a363353506d1024c7c7c0677eec0ec, testing-review.md 0d3b926005a22cf1de677f6133dd637361e3404d, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, plan-review.plan.md e9090c2a67cffb1ea0282c2d0647a3c4542ef2cb (base)
- Review type: re-review
- Open: BLOCKER 2 · MAJOR 8 · MINOR 8 · Fixed since the earlier review: 2
- Detail: /home/pfms/wfctl-specs/878-pre-code-testing-review/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-015, PR-031) |
| Architecture and boundaries | Resolved (PR-013 fixed) |
| Adversarial implementation and verification | Outstanding (PR-014) |
| Testing adequacy | Outstanding (PR-016 to PR-030) |
| Security and reliability | Clear |

### Findings

- **PR-012 and PR-013, MINOR, fixed.** Fixed by the revised spec scenario 2 and Clarifications bullet, the contract's step table, and cases C30, C38, and C41.
- **PR-016, BLOCKER, open.** Carries TR-001: no case shows either host starting the reviewer in a fresh context.
- **PR-017, BLOCKER, open.** Carries TR-002: C23 never checks that the reviewer reports a contradiction with `exceptions/spec.md`.
- **PR-018 to PR-025, MAJOR, open.** Carry TR-003 to TR-010, which are gaps in the walkthrough seeds, the planned part command's other headings, and C42 and C43's blank `Fails before`.
- **PR-014, PR-015, PR-026 to PR-031, MINOR, open.** The `adequate` branch through `/plan-review`, what lifts the no-spec stop, TR-011 to TR-015, and quickstart step 2's byte-identical claim.

## Review 2026-12-06T20:16Z

- Verdict: satisfied
- Reviewed: plan.md e9090c2a67cffb1ea0282c2d0647a3c4542ef2cb, spec.md 17f147c57c40af72ca9a93f5d475c7aaa1b36e13, .specify/memory/constitution.md absent, design.md 022e4cf201cd400d3c81b77c3c8c180d421ef504, docs/architecture/design/878-assessment-names-planned-part.md a24f6c2a68089745dcc697241f705cf9b6f5ee36, docs/architecture/pre-code-testing-review.md 9d28c220edeb3eadcc8ab1b49f53d6fc25ca0d85, research.md 68ea3bbda76de87f6118816d62c59d135e2accd6, data-model.md ea1ae1f262a96760f80406b1b2381aa9d783ba9b, quickstart.md 70fd0c57d81284a68dd61d22f8f3a919d46d68b4, contracts/testing-review-report.md 65ba013f7dcfc764e3236982a809e4b5c6033ff2, contracts/assessment-section.md c22ea1587ba1df030600cfdcfb57c503f4ff3298, test-plan.md 2cec54c120a03779f22a1a019b6a31bf03483419, testing-review.md f67899f571eff530f9a23c4fed59c12446466bb2, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, plan-review.plan.md e9090c2a67cffb1ea0282c2d0647a3c4542ef2cb (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 4 · MINOR 5 · Fixed since the earlier review: 13
- Detail: /home/pfms/wfctl-specs/878-pre-code-testing-review/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-015, PR-031) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-014, PR-035) |
| Testing adequacy | Outstanding (PR-020, PR-025, PR-032, PR-033, PR-034) |
| Security and reliability | Clear (applied narrowly to the exact `sed` grant; nothing open) |

### Findings

- **PR-016 to PR-019, PR-021 to PR-024, PR-026 to PR-030, fixed.** Fixed by the test plan's new cases C44 to C53, `yes` under `Fails before` on C42 to C47, and the source and family edits for TR-012 to TR-015.
- **PR-020, PR-025, PR-032, PR-033, MAJOR, open.** Carry TR-005, TR-010, TR-016, and TR-017: no observed step 4 stop with a BLOCKER open, C14 and C17 counting less than SC-001 and SC-004 state, C49 not naming the BLOCKER priority, and C46 showing a family rather than an obligation.
- **PR-014, PR-015, PR-031, PR-034, PR-035, MINOR, open.** The `adequate` branch through `/plan-review`, what lifts the no-spec stop, quickstart step 2's byte-identical claim, TR-018's one-way references, and a CRLF test plan never matching its recorded identity.
