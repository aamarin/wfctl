# Plan review scan for #1121

## Review 2026-12-15T15:42Z

- Verdict: unsatisfied
- Reviewed: plan.md 0d72c2d66d656fad15695844927efbb94dd4d713, spec.md c6fed0fb63ccc887d93cc1fd370d86649f545c40, design.md 4446d85f87a69b4e9739061e00f19c88cec61abd, research.md a749258ab90bc8ad69e3975f8ba87ba547759527, data-model.md 867946acebaf463ee9112f1b1d26616d2e3f44fc, quickstart.md 852647edcf31109b12e8f8f6eb3b15360f0ce1da, contracts/removal-output.md a3d4624c37390b3f5877a6e2b7437ddb5aa40c7d, test-plan.md 0f5c4952bdc0e0da96b53ea00cfb400d5e26363b, testing-review.md 091cabf0e553406614460cc05ec15ffd67ef6ec5, checklists/requirements.md 05064703c2407be5893f41c41a9a46cb65b3ea07, exceptions/session-continuity/brainstorm.software-design.md a101672cc9dd53b44e70169ad2f4f62dbefd4e07, docs/architecture/review-commits-kept-in-bundle.md 540d475ca32f3f75f5d3b26a95f481d5a0f00cbe, docs/architecture/design/1121-bundle-built-in-scratch-repo.md 0a7aa1ebc110e49cf8cd8dd35db0bca580321959, docs/architecture/state-commit-needs-own-repo.md aa49659b8bd5ca1488c9864092a98a4c3bf75c65, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, .specify/memory/constitution.md absent
- Review type: full (no earlier report)
- Open: BLOCKER 2 · MAJOR 7 · MINOR 5 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1121-keep-review-commits/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-010) |
| Requirements and traceability | Outstanding (PR-010) |
| Architecture and boundaries | Outstanding (PR-014) |
| Adversarial implementation and verification | Outstanding (PR-011, PR-012, PR-013) |
| Testing adequacy | Outstanding (PR-001 to PR-009) |
| Security and reliability | Outstanding (PR-001, PR-010, PR-012) |

### Findings

- **PR-001, BLOCKER, open.** TR-001, an old bundle can be pushed when a removal writes no new one. Stands on the evidence in the report.
- **PR-002, MAJOR, open.** TR-002, C8 doesn't cover a new bundle that lacks an expected head. Stands on the evidence in the report.
- **PR-003, MAJOR, open.** TR-003, C3 doesn't check the list when every head is on `main`. Stands on the evidence in the report.
- **PR-004, MAJOR, open.** TR-004, no case checks that the source repository gets no push. Stands on the evidence in the report.
- **PR-005, MAJOR, open.** TR-005, no case checks that the temporary repository is deleted. Stands on the evidence in the report.
- **PR-006, MAJOR, open.** TR-006, C27 covers one of the four things the docs have to say. Stands on the evidence in the report.
- **PR-007, MINOR, open.** TR-007, C17 doesn't check the timeout's reason or printed line. Stands on the evidence in the report.
- **PR-008, MINOR, open.** TR-008, C21 doesn't run with an inherited `GIT_DIR`. Stands on the evidence in the report.
- **PR-009, MINOR, open.** TR-009, C16 has no record that is valid JSON but not an object. Stands on the evidence in the report.
- **PR-010, BLOCKER, open.** The plan doesn't say what happens when the old bundle can't be protected. Stands on the evidence in the report.
- **PR-011, MAJOR, open.** A removal on a second machine overwrites the first one's list. Stands on the evidence in the report.
- **PR-012, MAJOR, open.** A stopped bundle write leaves a lock that blocks every later one. Stands on the evidence in the report.
- **PR-013, MINOR, open.** `git bundle verify` doesn't read the commits in the bundle. Stands on the evidence in the report.
- **PR-014, MINOR, open.** `trunk_refs()` doesn't go through the one Git helper. Stands on the evidence in the report.

## Review 2026-12-15T15:50Z

- Verdict: unsatisfied
- Reviewed: plan.md a66512b07692452d2d451988015952280e442a97, spec.md c6fed0fb63ccc887d93cc1fd370d86649f545c40, design.md 4446d85f87a69b4e9739061e00f19c88cec61abd, research.md a749258ab90bc8ad69e3975f8ba87ba547759527, data-model.md 867946acebaf463ee9112f1b1d26616d2e3f44fc, quickstart.md 852647edcf31109b12e8f8f6eb3b15360f0ce1da, contracts/removal-output.md a3d4624c37390b3f5877a6e2b7437ddb5aa40c7d, test-plan.md 6b6014543195ac754efa733950de2bb6a185a1c7, testing-review.md ec18532f53845355ce11b1a1b5caf48b2482e03f, checklists/requirements.md 05064703c2407be5893f41c41a9a46cb65b3ea07, exceptions/session-continuity/brainstorm.software-design.md a101672cc9dd53b44e70169ad2f4f62dbefd4e07, docs/architecture/review-commits-kept-in-bundle.md 540d475ca32f3f75f5d3b26a95f481d5a0f00cbe, docs/architecture/design/1121-bundle-built-in-scratch-repo.md 0a7aa1ebc110e49cf8cd8dd35db0bca580321959, docs/architecture/state-commit-needs-own-repo.md aa49659b8bd5ca1488c9864092a98a4c3bf75c65, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, .specify/memory/constitution.md absent, plan-review.plan.md 0d72c2d66d656fad15695844927efbb94dd4d713 (base)
- Review type: re-review
- Open: BLOCKER 2 · MAJOR 3 · MINOR 7 · Fixed since the earlier review: 11
- Detail: /home/pfms/wfctl-specs/1121-keep-review-commits/plan-review.md
- Reason: correction

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-021, PR-022) |
| Requirements and traceability | Outstanding (PR-019, PR-020) |
| Architecture and boundaries | Outstanding (PR-023) |
| Adversarial implementation and verification | Outstanding (PR-017) |
| Testing adequacy | Outstanding (PR-007, PR-008, PR-009, PR-015, PR-016, PR-017, PR-018) |
| Security and reliability | Outstanding (PR-015, PR-019, PR-020) |

### Findings

- **PR-001, BLOCKER, fixed.** TR-001, an old bundle can be pushed when a removal writes no new one. Fixed by the revised plan or test plan.
- **PR-002, MAJOR, fixed.** TR-002, C8 doesn't cover a new bundle that lacks an expected head. Fixed by the revised plan or test plan.
- **PR-003, MAJOR, fixed.** TR-003, C3 doesn't check the list when every head is on `main`. Fixed by the revised plan or test plan.
- **PR-004, MAJOR, fixed.** TR-004, no case checks that the source repository gets no push. Fixed by the revised plan or test plan.
- **PR-005, MAJOR, fixed.** TR-005, no case checks that the temporary repository is deleted. Fixed by the revised plan or test plan.
- **PR-006, MAJOR, fixed.** TR-006, C27 covers one of the four things the docs have to say. Fixed by the revised plan or test plan.
- **PR-007, MINOR, open.** TR-007, C17 doesn't check the timeout's reason or printed line. Stands on the evidence in the report.
- **PR-008, MINOR, open.** TR-008, C21 doesn't run with an inherited `GIT_DIR`. Stands on the evidence in the report.
- **PR-009, MINOR, open.** TR-009, C16 has no record that is valid JSON but not an object. Stands on the evidence in the report.
- **PR-010, BLOCKER, fixed.** The plan doesn't say what happens when the old bundle can't be protected. Fixed by the revised plan or test plan.
- **PR-011, MAJOR, fixed.** A removal on a second machine overwrites the first one's list. Fixed by the revised plan or test plan.
- **PR-012, MAJOR, fixed.** A stopped bundle write leaves a lock that blocks every later one. Fixed by the revised plan or test plan.
- **PR-013, MINOR, fixed.** `git bundle verify` doesn't read the commits in the bundle. Fixed by the revised plan or test plan.
- **PR-014, MINOR, fixed.** `trunk_refs()` doesn't go through the one Git helper. Fixed by the revised plan or test plan.
- **PR-015, MAJOR, open.** TR-010, no case covers a failed check before the state store. Stands on the evidence in the report.
- **PR-016, MAJOR, open.** TR-011, C40 doesn't show that the list recovers. Stands on the evidence in the report.
- **PR-017, MAJOR, open.** TR-012, no case starts with a damaged list. Stands on the evidence in the report.
- **PR-018, MINOR, open.** TR-013, no case checks the line printed for `bundle-elsewhere`. Stands on the evidence in the report.
- **PR-019, BLOCKER, open.** `wfctl store state` can still push an unprotected bundle. Stands on the evidence in the report.
- **PR-020, BLOCKER, open.** The store still runs when Git can't answer and the bundle is another branch's. Stands on the evidence in the report.
- **PR-021, MINOR, open.** `spec.md` doesn't state the exception to FR-016. Stands on the evidence in the report.
- **PR-022, MINOR, open.** Other planning text still describes the earlier plan. Stands on the evidence in the report.
- **PR-023, MINOR, open.** The accepted design record still describes the earlier build steps. Stands on the evidence in the report.

## Review 2026-12-15T15:58Z

- Verdict: satisfied
- Reviewed: plan.md 4aa9d3a5d258fe17e5889f580e631df779315cd9, spec.md c6fed0fb63ccc887d93cc1fd370d86649f545c40, design.md 4446d85f87a69b4e9739061e00f19c88cec61abd, research.md a749258ab90bc8ad69e3975f8ba87ba547759527, data-model.md 867946acebaf463ee9112f1b1d26616d2e3f44fc, quickstart.md 852647edcf31109b12e8f8f6eb3b15360f0ce1da, contracts/removal-output.md a3d4624c37390b3f5877a6e2b7437ddb5aa40c7d, test-plan.md c4f7544781753687b83c496d5bcf1a8af4402502, testing-review.md 8531e05d05b25135757816418cda4cf84acef927, checklists/requirements.md 05064703c2407be5893f41c41a9a46cb65b3ea07, exceptions/session-continuity/brainstorm.software-design.md a101672cc9dd53b44e70169ad2f4f62dbefd4e07, docs/architecture/review-commits-kept-in-bundle.md 540d475ca32f3f75f5d3b26a95f481d5a0f00cbe, docs/architecture/design/1121-bundle-built-in-scratch-repo.md 0a7aa1ebc110e49cf8cd8dd35db0bca580321959, docs/architecture/state-commit-needs-own-repo.md aa49659b8bd5ca1488c9864092a98a4c3bf75c65, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, .specify/memory/constitution.md absent, plan-review.plan.md a66512b07692452d2d451988015952280e442a97 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 4 · MINOR 11 · Fixed since the earlier review: 6
- Detail: /home/pfms/wfctl-specs/1121-keep-review-commits/plan-review.md
- Reason: correction

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-021, PR-022) |
| Requirements and traceability | Outstanding (PR-030) |
| Architecture and boundaries | Outstanding (PR-030) |
| Adversarial implementation and verification | Outstanding (PR-031, PR-032) |
| Testing adequacy | Outstanding (PR-007, PR-008, PR-009, PR-018, PR-024 to PR-028) |
| Security and reliability | Outstanding (PR-029, PR-031) |

### Findings

- **PR-001, BLOCKER, fixed.** TR-001, an old bundle can be pushed when a removal writes no new one. Fixed by the revised plan or test plan.
- **PR-002, MAJOR, fixed.** TR-002, C8 doesn't cover a new bundle that lacks an expected head. Fixed by the revised plan or test plan.
- **PR-003, MAJOR, fixed.** TR-003, C3 doesn't check the list when every head is on `main`. Fixed by the revised plan or test plan.
- **PR-004, MAJOR, fixed.** TR-004, no case checks that the source repository gets no push. Fixed by the revised plan or test plan.
- **PR-005, MAJOR, fixed.** TR-005, no case checks that the temporary repository is deleted. Fixed by the revised plan or test plan.
- **PR-006, MAJOR, fixed.** TR-006, C27 covers one of the four things the docs have to say. Fixed by the revised plan or test plan.
- **PR-007, MINOR, open.** TR-007, C17 doesn't check the timeout's reason or printed line. Stands on the evidence in the report.
- **PR-008, MINOR, open.** TR-008, C21 doesn't run with an inherited `GIT_DIR`. Stands on the evidence in the report.
- **PR-009, MINOR, open.** TR-009, C16 has no record that is valid JSON but not an object. Stands on the evidence in the report.
- **PR-010, BLOCKER, fixed.** The plan doesn't say what happens when the old bundle can't be protected. Fixed by the revised plan or test plan.
- **PR-011, MAJOR, fixed.** A removal on a second machine overwrites the first one's list. Fixed by the revised plan or test plan.
- **PR-012, MAJOR, fixed.** A stopped bundle write leaves a lock that blocks every later one. Fixed by the revised plan or test plan.
- **PR-013, MINOR, fixed.** `git bundle verify` doesn't read the commits in the bundle. Fixed by the revised plan or test plan.
- **PR-014, MINOR, fixed.** `trunk_refs()` doesn't go through the one Git helper. Fixed by the revised plan or test plan.
- **PR-015, MAJOR, fixed.** TR-010, no case covers a failed check before the state store. Fixed by the revised plan or test plan.
- **PR-016, MAJOR, fixed.** TR-011, C40 doesn't show that the list recovers. Fixed by the revised plan or test plan.
- **PR-017, MAJOR, fixed.** TR-012, no case starts with a damaged list. Fixed by the revised plan or test plan.
- **PR-018, MINOR, open.** TR-013, no case checks the line printed for `bundle-elsewhere`. Stands on the evidence in the report.
- **PR-019, BLOCKER, fixed.** `wfctl store state` can still push an unprotected bundle. Fixed by the revised plan or test plan.
- **PR-020, BLOCKER, fixed.** The store still runs when Git can't answer and the bundle is another branch's. Fixed by the revised plan or test plan.
- **PR-021, MINOR, open.** `spec.md` doesn't state the exception to FR-016. Stands on the evidence in the report.
- **PR-022, MINOR, open.** Other planning text still describes the earlier plan. Stands on the evidence in the report.
- **PR-023, MINOR, fixed.** The accepted design record still describes the earlier build steps. Fixed by the revised plan or test plan.
- **PR-024, MAJOR, open.** TR-014, no case fails while the new bundle replaces an old one. Stands on the evidence in the report.
- **PR-025, MAJOR, open.** TR-015, C44 has no head that makes wfctl read the damaged list. Stands on the evidence in the report.
- **PR-026, MINOR, open.** TR-016, no case covers a folder the check can't search. Stands on the evidence in the report.
- **PR-027, MINOR, open.** TR-017, no case checks which skipped-store warning prints. Stands on the evidence in the report.
- **PR-028, MINOR, open.** TR-018, no case leaves a partial bundle copy unprotected. Stands on the evidence in the report.
- **PR-029, MAJOR, open.** The gate reads an empty list as a yes, and the list can be empty for another reason. Stands on the evidence in the report.
- **PR-030, MAJOR, open.** The gate also runs on repositories the store never commits to. Stands on the evidence in the report.
- **PR-031, MINOR, open.** A tracked bundle isn't always one someone added on purpose. Stands on the evidence in the report.
- **PR-032, MINOR, open.** The test that guards the gate reads only `cli.py`. Stands on the evidence in the report.

## Review 2026-12-15T16:14Z

- Verdict: satisfied
- Reviewed: plan.md a225aa746b4ea42926669de7f21e5754050025a7, spec.md c6fed0fb63ccc887d93cc1fd370d86649f545c40, design.md 4446d85f87a69b4e9739061e00f19c88cec61abd, research.md a749258ab90bc8ad69e3975f8ba87ba547759527, data-model.md 867946acebaf463ee9112f1b1d26616d2e3f44fc, quickstart.md 852647edcf31109b12e8f8f6eb3b15360f0ce1da, contracts/removal-output.md a3d4624c37390b3f5877a6e2b7437ddb5aa40c7d, test-plan.md 7686561478584a15b75ec29d5e2c238516a24c1a, testing-review.md f94c65430b932971999edf54fdf2aac5bf1900ad, checklists/requirements.md 05064703c2407be5893f41c41a9a46cb65b3ea07, exceptions/session-continuity/brainstorm.software-design.md a101672cc9dd53b44e70169ad2f4f62dbefd4e07, docs/architecture/review-commits-kept-in-bundle.md 540d475ca32f3f75f5d3b26a95f481d5a0f00cbe, docs/architecture/design/1121-bundle-built-in-scratch-repo.md 6f8817cf25bc130e5772516c40a3d576621dae10, docs/architecture/state-commit-needs-own-repo.md aa49659b8bd5ca1488c9864092a98a4c3bf75c65, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, .specify/memory/constitution.md absent, plan-review.plan.md 4aa9d3a5d258fe17e5889f580e631df779315cd9 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 2 · MINOR 11 · Fixed since the earlier review: 9
- Detail: /home/pfms/wfctl-specs/1121-keep-review-commits/plan-review.md
- Reason: asked

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Resolved (PR-021 and PR-022 fixed) |
| Requirements and traceability | Outstanding (PR-039) |
| Architecture and boundaries | Outstanding (PR-033, PR-035) |
| Adversarial implementation and verification | Outstanding (PR-038) |
| Testing adequacy | Outstanding (PR-007, PR-008, PR-009, PR-018, PR-027, PR-028, PR-033 to PR-037) |
| Security and reliability | Outstanding (PR-033) |

### Findings

- **PR-001, BLOCKER, fixed.** TR-001, an old bundle can be pushed when a removal writes no new one. Fixed by the revised plan, test plan, or design record.
- **PR-002, MAJOR, fixed.** TR-002, C8 doesn't cover a new bundle that lacks an expected head. Fixed by the revised plan, test plan, or design record.
- **PR-003, MAJOR, fixed.** TR-003, C3 doesn't check the list when every head is on `main`. Fixed by the revised plan, test plan, or design record.
- **PR-004, MAJOR, fixed.** TR-004, no case checks that the source repository gets no push. Fixed by the revised plan, test plan, or design record.
- **PR-005, MAJOR, fixed.** TR-005, no case checks that the temporary repository is deleted. Fixed by the revised plan, test plan, or design record.
- **PR-006, MAJOR, fixed.** TR-006, C27 covers one of the four things the docs have to say. Fixed by the revised plan, test plan, or design record.
- **PR-007, MINOR, open.** TR-007, C17 doesn't check the timeout's reason or printed line. Stands on the evidence in the report, which also says why it can wait.
- **PR-008, MINOR, open.** TR-008, C21 doesn't run with an inherited `GIT_DIR`. Stands on the evidence in the report, which also says why it can wait.
- **PR-009, MINOR, open.** TR-009, C16 has no record that is valid JSON but not an object. Stands on the evidence in the report, which also says why it can wait.
- **PR-010, BLOCKER, fixed.** The plan doesn't say what happens when the old bundle can't be protected. Fixed by the revised plan, test plan, or design record.
- **PR-011, MAJOR, fixed.** A removal on a second machine overwrites the first one's list. Fixed by the revised plan, test plan, or design record.
- **PR-012, MAJOR, fixed.** A stopped bundle write leaves a lock that blocks every later one. Fixed by the revised plan, test plan, or design record.
- **PR-013, MINOR, fixed.** `git bundle verify` doesn't read the commits in the bundle. Fixed by the revised plan, test plan, or design record.
- **PR-014, MINOR, fixed.** `trunk_refs()` doesn't go through the one Git helper. Fixed by the revised plan, test plan, or design record.
- **PR-015, MAJOR, fixed.** TR-010, no case covers a failed check before the state store. Fixed by the revised plan, test plan, or design record.
- **PR-016, MAJOR, fixed.** TR-011, C40 doesn't show that the list recovers. Fixed by the revised plan, test plan, or design record.
- **PR-017, MAJOR, fixed.** TR-012, no case starts with a damaged list. Fixed by the revised plan, test plan, or design record.
- **PR-018, MINOR, open.** TR-013, no case checks the line printed for `bundle-elsewhere`. Stands on the evidence in the report, which also says why it can wait.
- **PR-019, BLOCKER, fixed.** `wfctl store state` can still push an unprotected bundle. Fixed by the revised plan, test plan, or design record.
- **PR-020, BLOCKER, fixed.** The store still runs when Git can't answer and the bundle is another branch's. Fixed by the revised plan, test plan, or design record.
- **PR-021, MINOR, fixed.** `spec.md` doesn't state the exception to FR-016. Fixed by the revised plan, test plan, or design record.
- **PR-022, MINOR, fixed.** Other planning text still describes the earlier plan. Fixed by the revised plan, test plan, or design record.
- **PR-023, MINOR, fixed.** The accepted design record still describes the earlier build steps. Fixed by the revised plan, test plan, or design record.
- **PR-024, MAJOR, fixed.** TR-014, no case fails while the new bundle replaces an old one. Fixed by the revised plan, test plan, or design record.
- **PR-025, MAJOR, fixed.** TR-015, C44 has no head that makes wfctl read the damaged list. Fixed by the revised plan, test plan, or design record.
- **PR-026, MINOR, fixed.** TR-016, no case covers a folder the check can't search. Fixed by the revised plan, test plan, or design record.
- **PR-027, MINOR, open.** TR-017, no case checks which skipped-store warning prints. Stands on the evidence in the report, which also says why it can wait.
- **PR-028, MINOR, open.** TR-018, no case leaves a partial bundle copy unprotected. Stands on the evidence in the report, which also says why it can wait.
- **PR-029, MAJOR, fixed.** The gate reads an empty list as a yes, and the list can be empty for another reason. Fixed by the revised plan, test plan, or design record.
- **PR-030, MAJOR, fixed.** The gate also runs on repositories the store never commits to. Fixed by the revised plan, test plan, or design record.
- **PR-031, MINOR, fixed.** A tracked bundle isn't always one someone added on purpose. Fixed by the revised plan, test plan, or design record.
- **PR-032, MINOR, fixed.** The test that guards the gate reads only `cli.py`. Fixed by the revised plan, test plan, or design record.
- **PR-033, MAJOR, open.** TR-019, nothing shows that the gate finds the repository the store commits in. Stands on the evidence in the report.
- **PR-034, MAJOR, open.** TR-020, C46 passes even if the gate searches a repository wfctl doesn't own. Stands on the evidence in the report.
- **PR-035, MINOR, open.** TR-021, the gate's folder search has no time limit. Stands on the evidence in the report, which also says why it can wait.
- **PR-036, MINOR, open.** TR-022, no case has a folder the search can't read. Stands on the evidence in the report, which also says why it can wait.
- **PR-037, MINOR, open.** TR-023, no case has a list wfctl can't read as text. Stands on the evidence in the report, which also says why it can wait.
- **PR-038, MINOR, open.** The plan doesn't say that `git check-ignore` exits 1 for a normal answer. Stands on the evidence in the report, which also says why it can wait.
- **PR-039, MINOR, open.** The docs step leaves out the change to `wfctl store state`. Stands on the evidence in the report, which also says why it can wait.

## Review 2026-12-15T16:35Z

- Verdict: satisfied
- Reviewed: plan.md 4f9947b6b5e75d78b0190b0b012fc084cb0f131b, spec.md c6fed0fb63ccc887d93cc1fd370d86649f545c40, design.md 4446d85f87a69b4e9739061e00f19c88cec61abd, research.md a749258ab90bc8ad69e3975f8ba87ba547759527, data-model.md 867946acebaf463ee9112f1b1d26616d2e3f44fc, quickstart.md 852647edcf31109b12e8f8f6eb3b15360f0ce1da, contracts/removal-output.md a3d4624c37390b3f5877a6e2b7437ddb5aa40c7d, test-plan.md 408ee3bc8971c1cfb6327b7c6600a941b0f51e56, testing-review.md 6b2d58ef09bc00aef6768fd3ac37209558dfb1cc, checklists/requirements.md 05064703c2407be5893f41c41a9a46cb65b3ea07, exceptions/session-continuity/brainstorm.software-design.md a101672cc9dd53b44e70169ad2f4f62dbefd4e07, docs/architecture/review-commits-kept-in-bundle.md d951bb648ecdc84fe48b179e614292c46a04051d, docs/architecture/drawings/review-commits-kept-in-bundle-data-flow.svg e132a96740ecc76ba31d3e682049c7298d41cd44, docs/architecture/design/1121-bundle-built-in-scratch-repo.md 6f8817cf25bc130e5772516c40a3d576621dae10, docs/architecture/state-commit-needs-own-repo.md 426cdeae7d6924f662a2ab716ddf862b76be7dbb, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, .specify/memory/constitution.md absent, plan-review.plan.md a225aa746b4ea42926669de7f21e5754050025a7 (base)
- Review type: re-review (targeted at keeping bundles out of the state store, as the maintainer asked)
- Open: BLOCKER 0 · MAJOR 2 · MINOR 17 · Fixed since the earlier review: 8
- Detail: /home/pfms/wfctl-specs/1121-keep-review-commits/plan-review.md
- Reason: asked
- From fixes: 4

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-047) |
| Requirements and traceability | Outstanding (PR-048) |
| Architecture and boundaries | Outstanding (PR-049, PR-053) |
| Adversarial implementation and verification | Outstanding (PR-046, PR-050, PR-051, PR-052) |
| Testing adequacy | Outstanding (PR-007, PR-008, PR-009, PR-018, PR-037, PR-040 to PR-046) |
| Security and reliability | Outstanding (PR-040, PR-050) |

### Findings

- **PR-001, BLOCKER, fixed.** TR-001, an old bundle can be pushed when a removal writes no new one. Fixed by the revised plan, test plan, or design record.
- **PR-002, MAJOR, fixed.** TR-002, C8 doesn't cover a new bundle that lacks an expected head. Fixed by the revised plan, test plan, or design record.
- **PR-003, MAJOR, fixed.** TR-003, C3 doesn't check the list when every head is on `main`. Fixed by the revised plan, test plan, or design record.
- **PR-004, MAJOR, fixed.** TR-004, no case checks that the source repository gets no push. Fixed by the revised plan, test plan, or design record.
- **PR-005, MAJOR, fixed.** TR-005, no case checks that the temporary repository is deleted. Fixed by the revised plan, test plan, or design record.
- **PR-006, MAJOR, fixed.** TR-006, C27 covers one of the four things the docs have to say. Fixed by the revised plan, test plan, or design record.
- **PR-007, MINOR, open.** TR-007, C17 doesn't check the timeout's reason or printed line. Stands on the evidence in the report, which also says why it can wait.
- **PR-008, MINOR, open.** TR-008, C21 doesn't run with an inherited `GIT_DIR`. Stands on the evidence in the report, which also says why it can wait.
- **PR-009, MINOR, open.** TR-009, C16 has no record that is valid JSON but not an object. Stands on the evidence in the report, which also says why it can wait.
- **PR-010, BLOCKER, fixed.** The plan doesn't say what happens when the old bundle can't be protected. Fixed by the revised plan, test plan, or design record.
- **PR-011, MAJOR, fixed.** A removal on a second machine overwrites the first one's list. Fixed by the revised plan, test plan, or design record.
- **PR-012, MAJOR, fixed.** A stopped bundle write leaves a lock that blocks every later one. Fixed by the revised plan, test plan, or design record.
- **PR-013, MINOR, fixed.** `git bundle verify` doesn't read the commits in the bundle. Fixed by the revised plan, test plan, or design record.
- **PR-014, MINOR, fixed.** `trunk_refs()` doesn't go through the one Git helper. Fixed by the revised plan, test plan, or design record.
- **PR-015, MAJOR, fixed.** TR-010, no case covers a failed check before the state store. Fixed by the revised plan, test plan, or design record.
- **PR-016, MAJOR, fixed.** TR-011, C40 doesn't show that the list recovers. Fixed by the revised plan, test plan, or design record.
- **PR-017, MAJOR, fixed.** TR-012, no case starts with a damaged list. Fixed by the revised plan, test plan, or design record.
- **PR-018, MINOR, open.** TR-013, no case checks the line printed for `bundle-elsewhere`. Stands on the evidence in the report, which also says why it can wait.
- **PR-019, BLOCKER, fixed.** `wfctl store state` can still push an unprotected bundle. Fixed by the revised plan, test plan, or design record.
- **PR-020, BLOCKER, fixed.** The store still runs when Git can't answer and the bundle is another branch's. Fixed by the revised plan, test plan, or design record.
- **PR-021, MINOR, fixed.** `spec.md` doesn't state the exception to FR-016. Fixed by the revised plan, test plan, or design record.
- **PR-022, MINOR, fixed.** Other planning text still describes the earlier plan. Fixed by the revised plan, test plan, or design record.
- **PR-023, MINOR, fixed.** The accepted design record still describes the earlier build steps. Fixed by the revised plan, test plan, or design record.
- **PR-024, MAJOR, fixed.** TR-014, no case fails while the new bundle replaces an old one. Fixed by the revised plan, test plan, or design record.
- **PR-025, MAJOR, fixed.** TR-015, C44 has no head that makes wfctl read the damaged list. Fixed by the revised plan, test plan, or design record.
- **PR-026, MINOR, fixed.** TR-016, no case covers a folder the check can't search. Fixed by the revised plan, test plan, or design record.
- **PR-027, MINOR, fixed.** TR-017, no case checks which skipped-store warning prints. Fixed by the revised plan, test plan, or design record.
- **PR-028, MINOR, fixed.** TR-018, no case leaves a partial bundle copy unprotected. Fixed by the revised plan, test plan, or design record.
- **PR-029, MAJOR, fixed.** The gate reads an empty list as a yes, and the list can be empty for another reason. Fixed by the revised plan, test plan, or design record.
- **PR-030, MAJOR, fixed.** The gate also runs on repositories the store never commits to. Fixed by the revised plan, test plan, or design record.
- **PR-031, MINOR, fixed.** A tracked bundle isn't always one someone added on purpose. Fixed by the revised plan, test plan, or design record.
- **PR-032, MINOR, fixed.** The test that guards the gate reads only `cli.py`. Fixed by the revised plan, test plan, or design record.
- **PR-033, MAJOR, fixed.** TR-019, nothing shows that the gate finds the repository the store commits in. Fixed by the revised plan, test plan, or design record.
- **PR-034, MAJOR, fixed.** TR-020, C46 passes even if the gate searches a repository wfctl doesn't own. Fixed by the revised plan, test plan, or design record.
- **PR-035, MINOR, fixed.** TR-021, the gate's folder search has no time limit. Fixed by the revised plan, test plan, or design record.
- **PR-036, MINOR, fixed.** TR-022, no case has a folder the search can't read. Fixed by the revised plan, test plan, or design record.
- **PR-037, MINOR, open.** TR-023, no case has a list wfctl can't read as text. Stands on the evidence in the report, which also says why it can wait.
- **PR-038, MINOR, fixed.** The plan doesn't say that `git check-ignore` exits 1 for a normal answer. Fixed by the revised plan, test plan, or design record.
- **PR-039, MINOR, fixed.** The docs step leaves out the change to `wfctl store state`. Fixed by the revised plan, test plan, or design record.
- **PR-040, MAJOR, open.** TR-024, a rebase can delete a tracked bundle, and no case shows it. Stands on the evidence in the report.
- **PR-041, MINOR, open.** TR-025, C50 doesn't say that the upstream has moved. Stands on the evidence in the report, which also says why it can wait.
- **PR-042, MINOR, open.** TR-026, no case has a bundle as the only change. Stands on the evidence in the report, which also says why it can wait.
- **PR-043, MINOR, open.** TR-027, C52 doesn't cover one push address that differs from the fetch address. Stands on the evidence in the report, which also says why it can wait.
- **PR-044, MINOR, open.** TR-028, C50, C51, and C53 don't give the exit codes of a refusal. Stands on the evidence in the report, which also says why it can wait.
- **PR-045, MINOR, open.** TR-029, no case says that the state folder is itself the repository. Stands on the evidence in the report, which also says why it can wait.
- **PR-046, MINOR, open.** TR-030, no case has the comparison before a rebase fail. Stands on the evidence in the report, which also says why it can wait.
- **PR-047, MAJOR, open.** The PR-030 family now has three fixed findings and no reassessment. Stands on the evidence in the report.
- **PR-048, MINOR, open.** Two other planning files still describe the earlier store. Stands on the evidence in the report, which also says why it can wait.
- **PR-049, MINOR, open.** The threat model says it doesn't stop a bundle added on purpose, and I9 says it does. Stands on the evidence in the report, which also says why it can wait.
- **PR-050, MINOR, open.** An upstream file at the bundle's folder path deletes the bundle. Stands on the evidence in the report, which also says why it can wait.
- **PR-051, MINOR, open.** A file name that isn't UTF-8 can stop a store that has no bundle. Stands on the evidence in the report, which also says why it can wait.
- **PR-052, MINOR, open.** A common Git setting can stop every store after a bundle is upstream. Stands on the evidence in the report, which also says why it can wait.
- **PR-053, MINOR, open.** The shared listing helper doesn't return what #1175 needs. Stands on the evidence in the report, which also says why it can wait.

## Review 2026-12-15T16:52Z

- Verdict: satisfied
- Reviewed: plan.md f938d8f68cf9c45b656f87cfb25f0dda0f753e9d, spec.md c6fed0fb63ccc887d93cc1fd370d86649f545c40, design.md 4446d85f87a69b4e9739061e00f19c88cec61abd, research.md a749258ab90bc8ad69e3975f8ba87ba547759527, data-model.md 867946acebaf463ee9112f1b1d26616d2e3f44fc, quickstart.md 852647edcf31109b12e8f8f6eb3b15360f0ce1da, contracts/removal-output.md a3d4624c37390b3f5877a6e2b7437ddb5aa40c7d, test-plan.md 0b38645fbfa9d7b86d4e842cb390bb8f1bd8da8d, testing-review.md 8f07dac053c8e2fba7d2d037cf9dab77120113d0, checklists/requirements.md 05064703c2407be5893f41c41a9a46cb65b3ea07, exceptions/session-continuity/brainstorm.software-design.md a101672cc9dd53b44e70169ad2f4f62dbefd4e07, docs/architecture/review-commits-kept-in-bundle.md 4ed88e17d549a964e6a0d6377d32e80396f8a015, docs/architecture/drawings/review-commits-kept-in-bundle-data-flow.svg e132a96740ecc76ba31d3e682049c7298d41cd44, docs/architecture/design/1121-bundle-built-in-scratch-repo.md 6f8817cf25bc130e5772516c40a3d576621dae10, docs/architecture/state-commit-needs-own-repo.md 426cdeae7d6924f662a2ab716ddf862b76be7dbb, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, .specify/memory/constitution.md absent, plan-review.plan.md 4f9947b6b5e75d78b0190b0b012fc084cb0f131b (base)
- Review type: re-review (limited to the fixes made after the last review, as the maintainer asked)
- Open: BLOCKER 0 · MAJOR 1 · MINOR 10 · Fixed since the earlier review: 14
- Detail: /home/pfms/wfctl-specs/1121-keep-review-commits/plan-review.md
- Reason: correction

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Resolved (PR-047 fixed) |
| Requirements and traceability | Resolved (PR-048 fixed) |
| Architecture and boundaries | Outstanding (PR-057) |
| Adversarial implementation and verification | Outstanding (PR-058, PR-059) |
| Testing adequacy | Outstanding (PR-007, PR-008, PR-009, PR-018, PR-037, PR-054, PR-055, PR-056) |
| Security and reliability | Outstanding (PR-054, PR-059) |

### Findings

- **PR-001, BLOCKER, fixed.** TR-001, an old bundle can be pushed when a removal writes no new one. Fixed by the revised plan, test plan, or design record.
- **PR-002, MAJOR, fixed.** TR-002, C8 doesn't cover a new bundle that lacks an expected head. Fixed by the revised plan, test plan, or design record.
- **PR-003, MAJOR, fixed.** TR-003, C3 doesn't check the list when every head is on `main`. Fixed by the revised plan, test plan, or design record.
- **PR-004, MAJOR, fixed.** TR-004, no case checks that the source repository gets no push. Fixed by the revised plan, test plan, or design record.
- **PR-005, MAJOR, fixed.** TR-005, no case checks that the temporary repository is deleted. Fixed by the revised plan, test plan, or design record.
- **PR-006, MAJOR, fixed.** TR-006, C27 covers one of the four things the docs have to say. Fixed by the revised plan, test plan, or design record.
- **PR-007, MINOR, open.** TR-007, C17 doesn't check the timeout's reason or printed line. Stands on the evidence in the report, which also says why it can wait.
- **PR-008, MINOR, open.** TR-008, C21 doesn't run with an inherited `GIT_DIR`. Stands on the evidence in the report, which also says why it can wait.
- **PR-009, MINOR, open.** TR-009, C16 has no record that is valid JSON but not an object. Stands on the evidence in the report, which also says why it can wait.
- **PR-010, BLOCKER, fixed.** The plan doesn't say what happens when the old bundle can't be protected. Fixed by the revised plan, test plan, or design record.
- **PR-011, MAJOR, fixed.** A removal on a second machine overwrites the first one's list. Fixed by the revised plan, test plan, or design record.
- **PR-012, MAJOR, fixed.** A stopped bundle write leaves a lock that blocks every later one. Fixed by the revised plan, test plan, or design record.
- **PR-013, MINOR, fixed.** `git bundle verify` doesn't read the commits in the bundle. Fixed by the revised plan, test plan, or design record.
- **PR-014, MINOR, fixed.** `trunk_refs()` doesn't go through the one Git helper. Fixed by the revised plan, test plan, or design record.
- **PR-015, MAJOR, fixed.** TR-010, no case covers a failed check before the state store. Fixed by the revised plan, test plan, or design record.
- **PR-016, MAJOR, fixed.** TR-011, C40 doesn't show that the list recovers. Fixed by the revised plan, test plan, or design record.
- **PR-017, MAJOR, fixed.** TR-012, no case starts with a damaged list. Fixed by the revised plan, test plan, or design record.
- **PR-018, MINOR, open.** TR-013, no case checks the line printed for `bundle-elsewhere`. Stands on the evidence in the report, which also says why it can wait.
- **PR-019, BLOCKER, fixed.** `wfctl store state` can still push an unprotected bundle. Fixed by the revised plan, test plan, or design record.
- **PR-020, BLOCKER, fixed.** The store still runs when Git can't answer and the bundle is another branch's. Fixed by the revised plan, test plan, or design record.
- **PR-021, MINOR, fixed.** `spec.md` doesn't state the exception to FR-016. Fixed by the revised plan, test plan, or design record.
- **PR-022, MINOR, fixed.** Other planning text still describes the earlier plan. Fixed by the revised plan, test plan, or design record.
- **PR-023, MINOR, fixed.** The accepted design record still describes the earlier build steps. Fixed by the revised plan, test plan, or design record.
- **PR-024, MAJOR, fixed.** TR-014, no case fails while the new bundle replaces an old one. Fixed by the revised plan, test plan, or design record.
- **PR-025, MAJOR, fixed.** TR-015, C44 has no head that makes wfctl read the damaged list. Fixed by the revised plan, test plan, or design record.
- **PR-026, MINOR, fixed.** TR-016, no case covers a folder the check can't search. Fixed by the revised plan, test plan, or design record.
- **PR-027, MINOR, fixed.** TR-017, no case checks which skipped-store warning prints. Fixed by the revised plan, test plan, or design record.
- **PR-028, MINOR, fixed.** TR-018, no case leaves a partial bundle copy unprotected. Fixed by the revised plan, test plan, or design record.
- **PR-029, MAJOR, fixed.** The gate reads an empty list as a yes, and the list can be empty for another reason. Fixed by the revised plan, test plan, or design record.
- **PR-030, MAJOR, fixed.** The gate also runs on repositories the store never commits to. Fixed by the revised plan, test plan, or design record.
- **PR-031, MINOR, fixed.** A tracked bundle isn't always one someone added on purpose. Fixed by the revised plan, test plan, or design record.
- **PR-032, MINOR, fixed.** The test that guards the gate reads only `cli.py`. Fixed by the revised plan, test plan, or design record.
- **PR-033, MAJOR, fixed.** TR-019, nothing shows that the gate finds the repository the store commits in. Fixed by the revised plan, test plan, or design record.
- **PR-034, MAJOR, fixed.** TR-020, C46 passes even if the gate searches a repository wfctl doesn't own. Fixed by the revised plan, test plan, or design record.
- **PR-035, MINOR, fixed.** TR-021, the gate's folder search has no time limit. Fixed by the revised plan, test plan, or design record.
- **PR-036, MINOR, fixed.** TR-022, no case has a folder the search can't read. Fixed by the revised plan, test plan, or design record.
- **PR-037, MINOR, open.** TR-023, no case has a list wfctl can't read as text. Stands on the evidence in the report, which also says why it can wait.
- **PR-038, MINOR, fixed.** The plan doesn't say that `git check-ignore` exits 1 for a normal answer. Fixed by the revised plan, test plan, or design record.
- **PR-039, MINOR, fixed.** The docs step leaves out the change to `wfctl store state`. Fixed by the revised plan, test plan, or design record.
- **PR-040, MAJOR, fixed.** TR-024, a rebase can delete a tracked bundle, and no case shows it. Fixed by the revised plan, test plan, or design record.
- **PR-041, MINOR, fixed.** TR-025, C50 doesn't say that the upstream has moved. Fixed by the revised plan, test plan, or design record.
- **PR-042, MINOR, fixed.** TR-026, no case has a bundle as the only change. Fixed by the revised plan, test plan, or design record.
- **PR-043, MINOR, fixed.** TR-027, C52 doesn't cover one push address that differs from the fetch address. Fixed by the revised plan, test plan, or design record.
- **PR-044, MINOR, fixed.** TR-028, C50, C51, and C53 don't give the exit codes of a refusal. Fixed by the revised plan, test plan, or design record.
- **PR-045, MINOR, fixed.** TR-029, no case says that the state folder is itself the repository. Fixed by the revised plan, test plan, or design record.
- **PR-046, MINOR, fixed.** TR-030, no case has the comparison before a rebase fail. Fixed by the revised plan, test plan, or design record.
- **PR-047, MAJOR, fixed.** The PR-030 family now has three fixed findings and no reassessment. Fixed by the revised plan, test plan, or design record.
- **PR-048, MINOR, fixed.** Two other planning files still describe the earlier store. Fixed by the revised plan, test plan, or design record.
- **PR-049, MINOR, fixed.** The threat model says it doesn't stop a bundle added on purpose, and I9 says it does. Fixed by the revised plan, test plan, or design record.
- **PR-050, MINOR, fixed.** An upstream file at the bundle's folder path deletes the bundle. Fixed by the revised plan, test plan, or design record.
- **PR-051, MINOR, fixed.** A file name that isn't UTF-8 can stop a store that has no bundle. Fixed by the revised plan, test plan, or design record.
- **PR-052, MINOR, fixed.** A common Git setting can stop every store after a bundle is upstream. Fixed by the revised plan, test plan, or design record.
- **PR-053, MINOR, fixed.** The shared listing helper doesn't return what #1175 needs. Fixed by the revised plan, test plan, or design record.
- **PR-054, MAJOR, open.** TR-031, no case has a committed bundle on a first push. Stands on the evidence in the report.
- **PR-055, MINOR, open.** TR-032, no case has an unpushed file name that isn't UTF-8. Stands on the evidence in the report, which also says why it can wait.
- **PR-056, MINOR, open.** TR-033, O47 lists C53, but C53 doesn't name O47. Stands on the evidence in the report, which also says why it can wait.
- **PR-057, MINOR, open.** The listing command doesn't print the commit the helper has to return. Stands on the evidence in the report, which also says why it can wait.
- **PR-058, MINOR, open.** The comparison before a rebase still can't read a name that isn't UTF-8. Stands on the evidence in the report, which also says why it can wait.
- **PR-059, MINOR, open.** An upstream folder at the bundle's own path still deletes the bundle. Stands on the evidence in the report, which also says why it can wait.

## Review 2026-12-15T17:34Z

- Verdict: satisfied
- Reviewed: plan.md c5d13d3f8b8feeb677a48ae304de4a22bb05a7b5, spec.md 112fffab7c74d69aef1c01a6be96b1856bdbcde5, design.md 63d717400b98c8e9502bf18294f57ed5ae926867, research.md ac60999b7429fc9768a763cbcd248955eb268c6d, data-model.md b906a04257106495ff6b9015db371107941e5f6b, quickstart.md 852647edcf31109b12e8f8f6eb3b15360f0ce1da, contracts/removal-output.md 98ad40203fdf5327e2af316e4420cbe540cd1df0, test-plan.md 1dd385f6e2213227546770ce10d07439e2c7c72e, testing-review.md 26bc7d8af1f1db56218980792640e3800c3df119, checklists/requirements.md 05064703c2407be5893f41c41a9a46cb65b3ea07, exceptions/session-continuity/brainstorm.software-design.md a101672cc9dd53b44e70169ad2f4f62dbefd4e07, docs/architecture/review-commits-kept-in-bundle.md 4ed88e17d549a964e6a0d6377d32e80396f8a015, docs/architecture/drawings/review-commits-kept-in-bundle-data-flow.svg e132a96740ecc76ba31d3e682049c7298d41cd44, docs/architecture/design/1121-bundle-built-in-scratch-repo.md 6f8817cf25bc130e5772516c40a3d576621dae10, docs/architecture/state-commit-needs-own-repo.md 426cdeae7d6924f662a2ab716ddf862b76be7dbb, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, .specify/memory/constitution.md absent, plan-review.plan.md f938d8f68cf9c45b656f87cfb25f0dda0f753e9d (base)
- Review type: re-review (limited to the edits made since the last review, as the maintainer asked)
- Open: BLOCKER 0 · MAJOR 2 · MINOR 5 · Fixed since the earlier review: 7
- Detail: /home/pfms/wfctl-specs/1121-keep-review-commits/plan-review.md
- Reason: correction

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-060, PR-061, PR-062) |
| Requirements and traceability | Outstanding (PR-061) |
| Architecture and boundaries | Resolved (PR-057 fixed) |
| Adversarial implementation and verification | Outstanding (PR-060, PR-062) |
| Testing adequacy | Outstanding (PR-007, PR-008, PR-009, PR-037, PR-060) |
| Security and reliability | Outstanding (PR-060) |

### Findings

- **PR-001, BLOCKER, fixed.** TR-001, an old bundle can be pushed when a removal writes no new one. Fixed by the revised plan, test plan, or design record.
- **PR-002, MAJOR, fixed.** TR-002, C8 doesn't cover a new bundle that lacks an expected head. Fixed by the revised plan, test plan, or design record.
- **PR-003, MAJOR, fixed.** TR-003, C3 doesn't check the list when every head is on `main`. Fixed by the revised plan, test plan, or design record.
- **PR-004, MAJOR, fixed.** TR-004, no case checks that the source repository gets no push. Fixed by the revised plan, test plan, or design record.
- **PR-005, MAJOR, fixed.** TR-005, no case checks that the temporary repository is deleted. Fixed by the revised plan, test plan, or design record.
- **PR-006, MAJOR, fixed.** TR-006, C27 covers one of the four things the docs have to say. Fixed by the revised plan, test plan, or design record.
- **PR-007, MINOR, open.** TR-007, C17 doesn't check the timeout's reason or printed line. Stands on the evidence in the report, which also says why it can wait.
- **PR-008, MINOR, open.** TR-008, C21 doesn't run with an inherited `GIT_DIR`. Stands on the evidence in the report, which also says why it can wait.
- **PR-009, MINOR, open.** TR-009, C16 has no record that is valid JSON but not an object. Stands on the evidence in the report, which also says why it can wait.
- **PR-010, BLOCKER, fixed.** The plan doesn't say what happens when the old bundle can't be protected. Fixed by the revised plan, test plan, or design record.
- **PR-011, MAJOR, fixed.** A removal on a second machine overwrites the first one's list. Fixed by the revised plan, test plan, or design record.
- **PR-012, MAJOR, fixed.** A stopped bundle write leaves a lock that blocks every later one. Fixed by the revised plan, test plan, or design record.
- **PR-013, MINOR, fixed.** `git bundle verify` doesn't read the commits in the bundle. Fixed by the revised plan, test plan, or design record.
- **PR-014, MINOR, fixed.** `trunk_refs()` doesn't go through the one Git helper. Fixed by the revised plan, test plan, or design record.
- **PR-015, MAJOR, fixed.** TR-010, no case covers a failed check before the state store. Fixed by the revised plan, test plan, or design record.
- **PR-016, MAJOR, fixed.** TR-011, C40 doesn't show that the list recovers. Fixed by the revised plan, test plan, or design record.
- **PR-017, MAJOR, fixed.** TR-012, no case starts with a damaged list. Fixed by the revised plan, test plan, or design record.
- **PR-018, MINOR, fixed.** TR-013, no case checks the line printed for `bundle-elsewhere`. Fixed by the revised plan, test plan, or design record.
- **PR-019, BLOCKER, fixed.** `wfctl store state` can still push an unprotected bundle. Fixed by the revised plan, test plan, or design record.
- **PR-020, BLOCKER, fixed.** The store still runs when Git can't answer and the bundle is another branch's. Fixed by the revised plan, test plan, or design record.
- **PR-021, MINOR, fixed.** `spec.md` doesn't state the exception to FR-016. Fixed by the revised plan, test plan, or design record.
- **PR-022, MINOR, fixed.** Other planning text still describes the earlier plan. Fixed by the revised plan, test plan, or design record.
- **PR-023, MINOR, fixed.** The accepted design record still describes the earlier build steps. Fixed by the revised plan, test plan, or design record.
- **PR-024, MAJOR, fixed.** TR-014, no case fails while the new bundle replaces an old one. Fixed by the revised plan, test plan, or design record.
- **PR-025, MAJOR, fixed.** TR-015, C44 has no head that makes wfctl read the damaged list. Fixed by the revised plan, test plan, or design record.
- **PR-026, MINOR, fixed.** TR-016, no case covers a folder the check can't search. Fixed by the revised plan, test plan, or design record.
- **PR-027, MINOR, fixed.** TR-017, no case checks which skipped-store warning prints. Fixed by the revised plan, test plan, or design record.
- **PR-028, MINOR, fixed.** TR-018, no case leaves a partial bundle copy unprotected. Fixed by the revised plan, test plan, or design record.
- **PR-029, MAJOR, fixed.** The gate reads an empty list as a yes, and the list can be empty for another reason. Fixed by the revised plan, test plan, or design record.
- **PR-030, MAJOR, fixed.** The gate also runs on repositories the store never commits to. Fixed by the revised plan, test plan, or design record.
- **PR-031, MINOR, fixed.** A tracked bundle isn't always one someone added on purpose. Fixed by the revised plan, test plan, or design record.
- **PR-032, MINOR, fixed.** The test that guards the gate reads only `cli.py`. Fixed by the revised plan, test plan, or design record.
- **PR-033, MAJOR, fixed.** TR-019, nothing shows that the gate finds the repository the store commits in. Fixed by the revised plan, test plan, or design record.
- **PR-034, MAJOR, fixed.** TR-020, C46 passes even if the gate searches a repository wfctl doesn't own. Fixed by the revised plan, test plan, or design record.
- **PR-035, MINOR, fixed.** TR-021, the gate's folder search has no time limit. Fixed by the revised plan, test plan, or design record.
- **PR-036, MINOR, fixed.** TR-022, no case has a folder the search can't read. Fixed by the revised plan, test plan, or design record.
- **PR-037, MINOR, open.** TR-023, no case has a list wfctl can't read as text. Stands on the evidence in the report, which also says why it can wait.
- **PR-038, MINOR, fixed.** The plan doesn't say that `git check-ignore` exits 1 for a normal answer. Fixed by the revised plan, test plan, or design record.
- **PR-039, MINOR, fixed.** The docs step leaves out the change to `wfctl store state`. Fixed by the revised plan, test plan, or design record.
- **PR-040, MAJOR, fixed.** TR-024, a rebase can delete a tracked bundle, and no case shows it. Fixed by the revised plan, test plan, or design record.
- **PR-041, MINOR, fixed.** TR-025, C50 doesn't say that the upstream has moved. Fixed by the revised plan, test plan, or design record.
- **PR-042, MINOR, fixed.** TR-026, no case has a bundle as the only change. Fixed by the revised plan, test plan, or design record.
- **PR-043, MINOR, fixed.** TR-027, C52 doesn't cover one push address that differs from the fetch address. Fixed by the revised plan, test plan, or design record.
- **PR-044, MINOR, fixed.** TR-028, C50, C51, and C53 don't give the exit codes of a refusal. Fixed by the revised plan, test plan, or design record.
- **PR-045, MINOR, fixed.** TR-029, no case says that the state folder is itself the repository. Fixed by the revised plan, test plan, or design record.
- **PR-046, MINOR, fixed.** TR-030, no case has the comparison before a rebase fail. Fixed by the revised plan, test plan, or design record.
- **PR-047, MAJOR, fixed.** The PR-030 family now has three fixed findings and no reassessment. Fixed by the revised plan, test plan, or design record.
- **PR-048, MINOR, fixed.** Two other planning files still describe the earlier store. Fixed by the revised plan, test plan, or design record.
- **PR-049, MINOR, fixed.** The threat model says it doesn't stop a bundle added on purpose, and I9 says it does. Fixed by the revised plan, test plan, or design record.
- **PR-050, MINOR, fixed.** An upstream file at the bundle's folder path deletes the bundle. Fixed by the revised plan, test plan, or design record.
- **PR-051, MINOR, fixed.** A file name that isn't UTF-8 can stop a store that has no bundle. Fixed by the revised plan, test plan, or design record.
- **PR-052, MINOR, fixed.** A common Git setting can stop every store after a bundle is upstream. Fixed by the revised plan, test plan, or design record.
- **PR-053, MINOR, fixed.** The shared listing helper doesn't return what #1175 needs. Fixed by the revised plan, test plan, or design record.
- **PR-054, MAJOR, fixed.** TR-031, no case has a committed bundle on a first push. Fixed by the revised plan, test plan, or design record.
- **PR-055, MINOR, fixed.** TR-032, no case has an unpushed file name that isn't UTF-8. Fixed by the revised plan, test plan, or design record.
- **PR-056, MINOR, fixed.** TR-033, O47 lists C53, but C53 doesn't name O47. Fixed by the revised plan, test plan, or design record.
- **PR-057, MINOR, fixed.** The listing command doesn't print the commit the helper has to return. Fixed by the revised plan, test plan, or design record.
- **PR-058, MINOR, fixed.** The comparison before a rebase still can't read a name that isn't UTF-8. Fixed by the revised plan, test plan, or design record.
- **PR-059, MINOR, fixed.** An upstream folder at the bundle's own path still deletes the bundle. Fixed by the revised plan, test plan, or design record.
- **PR-060, MAJOR, open.** TR-034, the plan describes the `git log` output wrongly for a merge, so a helper written from it can miss a bundle. Stands on the evidence in the report.
- **PR-061, MINOR, open.** The exception in FR-016 doesn't cover a refused rebase. Stands on the evidence in the report, which also says why it can wait.
- **PR-062, MAJOR, open.** The PR-051 family has three fixed findings and no reassessment in plan.md. Stands on the evidence in the report.

## Review 2026-12-15T18:34Z

- Verdict: satisfied
- Reviewed: plan.md 32fbeb261738474ec7335a669fe87687858a6011, spec.md 7c8b36a60d2eefa7eaecaac76823e7ee8a7d5a4a, design.md 68d8989162bba53377b5a4b9d28348d539f39658, research.md aad1f6efb290e676ee3c760fb686ff890a4c9833, data-model.md 3ec1941cc701cf753d421348bb8a366f69c8f90a, quickstart.md 55fe2d64bfa582d58587349a188ba422ad63b54f, contracts/removal-output.md 5fb2e23b7f2272c67af9a7538e7342de450f5e00, test-plan.md 8de5e0d2b4372bbdb2cc47ee5a44c529943c1c73, testing-review.md 1fac3a06f336e8616ea8f93317f0b994a11908f0, checklists/requirements.md 05064703c2407be5893f41c41a9a46cb65b3ea07, exceptions/session-continuity/brainstorm.software-design.md a101672cc9dd53b44e70169ad2f4f62dbefd4e07, docs/architecture/review-commits-kept-in-bundle.md 6855f522f26378c640a56f8fcbaef74cf5f15d27, docs/architecture/drawings/review-commits-kept-in-bundle-data-flow.svg 4e6aca8a49261d5649833442bac39fb9dca66b4a, docs/architecture/design/1121-bundle-built-in-scratch-repo.md 6f8817cf25bc130e5772516c40a3d576621dae10, docs/architecture/state-commit-needs-own-repo.md aa49659b8bd5ca1488c9864092a98a4c3bf75c65, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, .specify/memory/constitution.md absent, plan-review.plan.md c5d13d3f8b8feeb677a48ae304de4a22bb05a7b5 (base)
- Review type: re-review (limited to the five subjects the maintainer named)
- Open: BLOCKER 0 · MAJOR 1 · MINOR 9 · Fixed since the earlier review: 3
- Detail: /home/pfms/wfctl-specs/1121-keep-review-commits/plan-review.md
- Reason: correction

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Resolved (PR-060, PR-061, PR-062 fixed) |
| Requirements and traceability | Outstanding (PR-066) |
| Architecture and boundaries | Outstanding (PR-067) |
| Adversarial implementation and verification | Outstanding (PR-066, PR-068) |
| Testing adequacy | Outstanding (PR-007, PR-008, PR-009, PR-037, PR-063, PR-064, PR-065) |
| Security and reliability | Outstanding (PR-067) |

### Findings

- **PR-001, BLOCKER, fixed.** TR-001, an old bundle can be pushed when a removal writes no new one. Fixed by the revised plan, test plan, or design record.
- **PR-002, MAJOR, fixed.** TR-002, C8 doesn't cover a new bundle that lacks an expected head. Fixed by the revised plan, test plan, or design record.
- **PR-003, MAJOR, fixed.** TR-003, C3 doesn't check the list when every head is on `main`. Fixed by the revised plan, test plan, or design record.
- **PR-004, MAJOR, fixed.** TR-004, no case checks that the source repository gets no push. Fixed by the revised plan, test plan, or design record.
- **PR-005, MAJOR, fixed.** TR-005, no case checks that the temporary repository is deleted. Fixed by the revised plan, test plan, or design record.
- **PR-006, MAJOR, fixed.** TR-006, C27 covers one of the four things the docs have to say. Fixed by the revised plan, test plan, or design record.
- **PR-007, MINOR, open.** TR-007, C17 doesn't check the timeout's reason or printed line. Stands on the evidence in the report, which also says why it can wait.
- **PR-008, MINOR, open.** TR-008, C21 doesn't run with an inherited `GIT_DIR`. Stands on the evidence in the report, which also says why it can wait.
- **PR-009, MINOR, open.** TR-009, C16 has no record that is valid JSON but not an object. Stands on the evidence in the report, which also says why it can wait.
- **PR-010, BLOCKER, fixed.** The plan doesn't say what happens when the old bundle can't be protected. Fixed by the revised plan, test plan, or design record.
- **PR-011, MAJOR, fixed.** A removal on a second machine overwrites the first one's list. Fixed by the revised plan, test plan, or design record.
- **PR-012, MAJOR, fixed.** A stopped bundle write leaves a lock that blocks every later one. Fixed by the revised plan, test plan, or design record.
- **PR-013, MINOR, fixed.** `git bundle verify` doesn't read the commits in the bundle. Fixed by the revised plan, test plan, or design record.
- **PR-014, MINOR, fixed.** `trunk_refs()` doesn't go through the one Git helper. Fixed by the revised plan, test plan, or design record.
- **PR-015, MAJOR, fixed.** TR-010, no case covers a failed check before the state store. Fixed by the revised plan, test plan, or design record.
- **PR-016, MAJOR, fixed.** TR-011, C40 doesn't show that the list recovers. Fixed by the revised plan, test plan, or design record.
- **PR-017, MAJOR, fixed.** TR-012, no case starts with a damaged list. Fixed by the revised plan, test plan, or design record.
- **PR-018, MINOR, fixed.** TR-013, no case checks the line printed for `bundle-elsewhere`. Fixed by the revised plan, test plan, or design record.
- **PR-019, BLOCKER, fixed.** `wfctl store state` can still push an unprotected bundle. Fixed by the revised plan, test plan, or design record.
- **PR-020, BLOCKER, fixed.** The store still runs when Git can't answer and the bundle is another branch's. Fixed by the revised plan, test plan, or design record.
- **PR-021, MINOR, fixed.** `spec.md` doesn't state the exception to FR-016. Fixed by the revised plan, test plan, or design record.
- **PR-022, MINOR, fixed.** Other planning text still describes the earlier plan. Fixed by the revised plan, test plan, or design record.
- **PR-023, MINOR, fixed.** The accepted design record still describes the earlier build steps. Fixed by the revised plan, test plan, or design record.
- **PR-024, MAJOR, fixed.** TR-014, no case fails while the new bundle replaces an old one. Fixed by the revised plan, test plan, or design record.
- **PR-025, MAJOR, fixed.** TR-015, C44 has no head that makes wfctl read the damaged list. Fixed by the revised plan, test plan, or design record.
- **PR-026, MINOR, fixed.** TR-016, no case covers a folder the check can't search. Fixed by the revised plan, test plan, or design record.
- **PR-027, MINOR, fixed.** TR-017, no case checks which skipped-store warning prints. Fixed by the revised plan, test plan, or design record.
- **PR-028, MINOR, fixed.** TR-018, no case leaves a partial bundle copy unprotected. Fixed by the revised plan, test plan, or design record.
- **PR-029, MAJOR, fixed.** The gate reads an empty list as a yes, and the list can be empty for another reason. Fixed by the revised plan, test plan, or design record.
- **PR-030, MAJOR, fixed.** The gate also runs on repositories the store never commits to. Fixed by the revised plan, test plan, or design record.
- **PR-031, MINOR, fixed.** A tracked bundle isn't always one someone added on purpose. Fixed by the revised plan, test plan, or design record.
- **PR-032, MINOR, fixed.** The test that guards the gate reads only `cli.py`. Fixed by the revised plan, test plan, or design record.
- **PR-033, MAJOR, fixed.** TR-019, nothing shows that the gate finds the repository the store commits in. Fixed by the revised plan, test plan, or design record.
- **PR-034, MAJOR, fixed.** TR-020, C46 passes even if the gate searches a repository wfctl doesn't own. Fixed by the revised plan, test plan, or design record.
- **PR-035, MINOR, fixed.** TR-021, the gate's folder search has no time limit. Fixed by the revised plan, test plan, or design record.
- **PR-036, MINOR, fixed.** TR-022, no case has a folder the search can't read. Fixed by the revised plan, test plan, or design record.
- **PR-037, MINOR, open.** TR-023, no case has a list wfctl can't read as text. Stands on the evidence in the report, which also says why it can wait.
- **PR-038, MINOR, fixed.** The plan doesn't say that `git check-ignore` exits 1 for a normal answer. Fixed by the revised plan, test plan, or design record.
- **PR-039, MINOR, fixed.** The docs step leaves out the change to `wfctl store state`. Fixed by the revised plan, test plan, or design record.
- **PR-040, MAJOR, fixed.** TR-024, a rebase can delete a tracked bundle, and no case shows it. Fixed by the revised plan, test plan, or design record.
- **PR-041, MINOR, fixed.** TR-025, C50 doesn't say that the upstream has moved. Fixed by the revised plan, test plan, or design record.
- **PR-042, MINOR, fixed.** TR-026, no case has a bundle as the only change. Fixed by the revised plan, test plan, or design record.
- **PR-043, MINOR, fixed.** TR-027, C52 doesn't cover one push address that differs from the fetch address. Fixed by the revised plan, test plan, or design record.
- **PR-044, MINOR, fixed.** TR-028, C50, C51, and C53 don't give the exit codes of a refusal. Fixed by the revised plan, test plan, or design record.
- **PR-045, MINOR, fixed.** TR-029, no case says that the state folder is itself the repository. Fixed by the revised plan, test plan, or design record.
- **PR-046, MINOR, fixed.** TR-030, no case has the comparison before a rebase fail. Fixed by the revised plan, test plan, or design record.
- **PR-047, MAJOR, fixed.** The PR-030 family now has three fixed findings and no reassessment. Fixed by the revised plan, test plan, or design record.
- **PR-048, MINOR, fixed.** Two other planning files still describe the earlier store. Fixed by the revised plan, test plan, or design record.
- **PR-049, MINOR, fixed.** The threat model says it doesn't stop a bundle added on purpose, and I9 says it does. Fixed by the revised plan, test plan, or design record.
- **PR-050, MINOR, fixed.** An upstream file at the bundle's folder path deletes the bundle. Fixed by the revised plan, test plan, or design record.
- **PR-051, MINOR, fixed.** A file name that isn't UTF-8 can stop a store that has no bundle. Fixed by the revised plan, test plan, or design record.
- **PR-052, MINOR, fixed.** A common Git setting can stop every store after a bundle is upstream. Fixed by the revised plan, test plan, or design record.
- **PR-053, MINOR, fixed.** The shared listing helper doesn't return what #1175 needs. Fixed by the revised plan, test plan, or design record.
- **PR-054, MAJOR, fixed.** TR-031, no case has a committed bundle on a first push. Fixed by the revised plan, test plan, or design record.
- **PR-055, MINOR, fixed.** TR-032, no case has an unpushed file name that isn't UTF-8. Fixed by the revised plan, test plan, or design record.
- **PR-056, MINOR, fixed.** TR-033, O47 lists C53, but C53 doesn't name O47. Fixed by the revised plan, test plan, or design record.
- **PR-057, MINOR, fixed.** The listing command doesn't print the commit the helper has to return. Fixed by the revised plan, test plan, or design record.
- **PR-058, MINOR, fixed.** The comparison before a rebase still can't read a name that isn't UTF-8. Fixed by the revised plan, test plan, or design record.
- **PR-059, MINOR, fixed.** An upstream folder at the bundle's own path still deletes the bundle. Fixed by the revised plan, test plan, or design record.
- **PR-060, MAJOR, fixed.** TR-034, the plan describes the `git log` output wrongly for a merge. The store checks it was about are gone.
- **PR-061, MINOR, fixed.** The exception in FR-016 doesn't cover a refused rebase. The store checks it was about are gone, so FR-016 has no exception.
- **PR-062, MAJOR, fixed.** The PR-051 family now has three fixed findings and no reassessment. `plan.md` has the `### PR-051` reassessment.
- **PR-063, MAJOR, open.** TR-040, C64 covers only a bundle that appears during the wait. Stands on the evidence in the report.
- **PR-064, MINOR, open.** TR-041, no case pins the state folder inside the private folder after a bundle is there. Stands on the evidence in the report, which also says why it can wait.
- **PR-065, MINOR, open.** TR-042, the completion criteria need two cases that wait for #1175. Stands on the evidence in the report, which also says why it can wait.
- **PR-066, MINOR, open.** A removal that stops before the lock can list a kept commit as missing. Stands on the evidence in the report, which also says why it can wait.
- **PR-067, MINOR, open.** The folder check's Git call has no rule for inherited variables or a time limit. Stands on the evidence in the report, which also says why it can wait.
- **PR-068, MINOR, open.** A bundle carried over from an unrelated project may no longer restore in its own project. Stands on the evidence in the report, which also says why it can wait.
