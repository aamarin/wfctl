# Plan review scan for #1057

## Review 2026-12-08T17:23Z

- Verdict: unsatisfied
- Reviewed: plan.md 6764a1fca1d3132744aa5a1f21ce750fdc870d03, spec.md 007db8c2b18910761bc21aa6b0ec138660283bde, .specify/memory/constitution.md absent, design.md 9e573148e27cdb4124438e76b80f5e3b2c8c8374, docs/architecture/design/1057-issue-guidance-loads-by-type.md d60ac5c4c92ea3bedd9dace39d948312d7bdd152, docs/architecture/design/1057-drawing-choice-shared-reference.md 5febd936db194a27ef3b7ed4a6ceb3930afbbc7d, docs/architecture/backend-tracker-searches-issues.md bc754e02a485b47620c5c1a44f88d003bab9f03d, docs/architecture/security-findings-filing-opt-in.md ed921590803fb6daf0baee03c816057778234bce, research.md 4bb22490f2609505276976999d61f8596c2c9ffa, data-model.md e1447bcf2855249f19b391cbc47549a1da1fd303, quickstart.md 91dd13085000b07bf52cccf7523621ff999e8eda, contracts/cli.md b09ab34f22ac54548a239d1841d8f90b5a6b85e2, contracts/tracker-search-verb.md d1138bfbed3e018ec57ae7806e2abb0a95646fdb, contracts/skill-files.md f4c31d91b5167feba2113270e83fdb8e273f2566, test-plan.md 18a07e4d7485d782f76e1007c782fde7f246751b, scans/clarify.md afd1a85f040ef5ff4adbbe680c9cd8ab6b647980
- Review type: full (no plan copy from an earlier review)
- Open: BLOCKER 1 · MAJOR 3 · MINOR 8 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1057-writing-an-issue-skill/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-001, PR-007) |
| Requirements and traceability | Outstanding (PR-002, PR-003, PR-007) |
| Architecture and boundaries | Outstanding (PR-004, PR-005, PR-009) |
| Adversarial implementation and verification | Outstanding (PR-006, PR-008, PR-012) |
| Security and reliability | Outstanding (PR-001, PR-010, PR-011) |

### Findings

- **PR-001, BLOCKER, open.** Under auto-approve, a security finding whose search finds a covering issue is posted as a comment with nothing gating it. Stands because the filing flow in `data-model.md` runs the duplicate branch before the security check, `--security` is a usage error on every verb but `create`, and the record's threat model doesn't list the comment path.
- **PR-002, MAJOR, open.** Decompose's attended flow is defined three ways across `design.md` state 4, `research.md` R8, and `contracts/skill-files.md`. Stands because none of them says whether decompose searches or asks per draft.
- **PR-003, MAJOR, open.** FR-024's "Changes since filing" on a direction-changing comment has no file or trigger in the skill. Stands because C23 tests only the asked-to-update half.
- **PR-004, MAJOR, open.** `speckit.analyze.md` and `speckit.decompose.md` grant `wfctl issue create` but not `wfctl issue search`, `wfctl auto-approve`, or `wfctl issue comment`. Stands because research R9 doesn't consider command grants, and `speckit.decompose.md` isn't in the changed-files list.
- **PR-005, MINOR, open.** `trunk_security_findings` lands in `_review.py`, the evidence context, which the record's `governs` and the branch's boundary answer don't name.
- **PR-006, MINOR, open.** Nothing says where a search enforces `{query}` at run time, since `_REQUIRED` is read only by `_check_section`.
- **PR-007, MINOR, open.** Three departures from FR-001 and FR-003 aren't labelled: keeping the first `limit` lines and dropping blanks, allowing `{me}`, and requiring `{query}`.
- **PR-008, MINOR, open.** `_GITHUB_TRACKER_FILES` in `cli.py` isn't named, so C6 passes even if the script is never added.
- **PR-009, MINOR, open.** More places cite "Choosing a drawing" than the five the plan counts: the repository's own PR template and three more lines in `opening-a-change`.
- **PR-010, MINOR, open.** `review_trunk` also returns no source for a clone that doesn't fetch every branch, and the refusal's remedy doesn't fix that case.
- **PR-011, MINOR, open.** The GitHub script drops only `repo:`, `org:`, and `user:`, so `is:pr` and `state:` words can narrow the search and give a false `none`.
- **PR-012, MINOR, open.** FR-018's seven sections, FR-019's type-only loading, and the agent's report for five of SC-002's outcomes have no observation in the test plan.

## Review 2026-12-08T17:42Z

- Verdict: satisfied
- Reviewed: plan.md 21f3cf7d11b6f0be04b7ab31dead12ed50f58fb2, spec.md c88dc1293f189067bfc6a66a3ad4f50809806a3f, .specify/memory/constitution.md absent, design.md ae6e944d80e8365aff7325ef00623f6f82fe65ab, docs/architecture/design/1057-issue-guidance-loads-by-type.md d60ac5c4c92ea3bedd9dace39d948312d7bdd152, docs/architecture/design/1057-drawing-choice-shared-reference.md 5febd936db194a27ef3b7ed4a6ceb3930afbbc7d, docs/architecture/backend-tracker-searches-issues.md bc754e02a485b47620c5c1a44f88d003bab9f03d, docs/architecture/security-findings-filing-opt-in.md 79bcdb67a815aa6fd5b587bec13595aaff65bebe, docs/architecture/drawings/security-findings-filing-opt-in-data-flow.svg 7c8ceb51a9518697f450ebb5a7eef402a2407330, research.md e27144edb11cf03d929f1c9192596507a8e8ba27, data-model.md a6199b114b5390ed2a2879675e824baaee889ed7, quickstart.md 91dd13085000b07bf52cccf7523621ff999e8eda, contracts/cli.md 8fcbcee5d64ecd9c38753e2e7670c062e590d07e, contracts/tracker-search-verb.md d1138bfbed3e018ec57ae7806e2abb0a95646fdb, contracts/skill-files.md 3fc31badfbb6a0dcc07c279a534133cb2cd15eb3, test-plan.md a6fa6519bf3352fa1acd3defc9ff0526406310be, scans/clarify.md afd1a85f040ef5ff4adbbe680c9cd8ab6b647980, exceptions/evidence-and-derivation/boundary.md 56740ffd76748e19f449aed73640e4ea7977ea0b, plan-review.plan.md 6764a1fca1d3132744aa5a1f21ce750fdc870d03 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 1 · MINOR 10 · Fixed since the earlier review: 6
- Detail: /home/pfms/wfctl-specs/1057-writing-an-issue-skill/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-007, PR-013, PR-015, PR-017; PR-002 and PR-003 fixed) |
| Architecture and boundaries | Outstanding (PR-005, PR-009; PR-004 fixed) |
| Adversarial implementation and verification | Outstanding (PR-006, PR-013, PR-016; PR-008 and PR-012 fixed) |
| Security and reliability | Outstanding (PR-010, PR-011, PR-014, PR-017; PR-001 fixed) |

### Findings

- **PR-001, BLOCKER, fixed.** Fixed by `data-model.md` Filing outcome, which decides a security finding before the duplicate step, and `contracts/cli.md`, which puts `--security` on `create`, `comment`, and `edit`, with I5 in the record's threat model.
- **PR-002, MAJOR, fixed.** Fixed by `research.md` R8, which runs the whole skill in decompose as user-requested and doesn't read the parent or the plan's other issues as duplicates.
- **PR-003, MAJOR, fixed.** Fixed by `contracts/skill-files.md`, which puts the FR-024 rule in `SKILL.md` and adds a comment trigger to the description, with C40 and C41.
- **PR-004, MAJOR, fixed.** Fixed by `research.md` R9, which lists the grants for analyze, decompose, and end-session, with C45.
- **PR-008, MINOR, fixed.** Fixed by C6, which names the script and checks `_GITHUB_TRACKER_FILES`.
- **PR-012, MINOR, fixed.** Fixed by C42, C43, and C24's reference-file note.
- **PR-013, MAJOR, open.** Nothing says what decompose writes in a delivery-plan row the skill didn't file: a duplicate it commented on, a duplicate the user chose not to file, or a held security finding. Stands because Step 7 fills only created keys and `wfctl status` keeps decompose unfinished while a row has no key.
- **PR-014, MINOR, open.** The comment section passes `--security` on the FR-024 edit but doesn't say so for the comment itself.
- **PR-015, MINOR, open.** Create-only wording remains in the record's Direct baseline, the I4 explanation, the drawing's I4 label, and `plan.md`'s tree comment for `contracts/cli.md`.
- **PR-016, MINOR, open.** No case runs `comment --security` or `edit --security` with the trunk on, so a gate that always refuses them passes.
- **PR-017, MINOR, open.** The `fanning-out-code-review` row says it files a security finding with `--security`, but that skill files only at the round cap, which never files one.
- **PR-005, PR-006, PR-007, PR-009, PR-010, PR-011, MINOR, open.** Unchanged from the earlier review.

## Review 2026-12-08T17:57Z

- Verdict: satisfied
- Reviewed: plan.md 4572e213ab1e453a700edd43f3e3f33d6b4437d6, spec.md c88dc1293f189067bfc6a66a3ad4f50809806a3f, .specify/memory/constitution.md absent, design.md ae6e944d80e8365aff7325ef00623f6f82fe65ab, docs/architecture/design/1057-issue-guidance-loads-by-type.md d60ac5c4c92ea3bedd9dace39d948312d7bdd152, docs/architecture/design/1057-drawing-choice-shared-reference.md 5febd936db194a27ef3b7ed4a6ceb3930afbbc7d, docs/architecture/backend-tracker-searches-issues.md bc754e02a485b47620c5c1a44f88d003bab9f03d, docs/architecture/security-findings-filing-opt-in.md fd23d85599a163db221089ea9bc233d888a12a6d, docs/architecture/drawings/security-findings-filing-opt-in-data-flow.svg 7dd9527254149fd2b7388b74732e24b8bebaa423, research.md 55a06344f3ee3374e10c14870c83a2487ea3d12c, data-model.md a6199b114b5390ed2a2879675e824baaee889ed7, quickstart.md 91dd13085000b07bf52cccf7523621ff999e8eda, contracts/cli.md 8fcbcee5d64ecd9c38753e2e7670c062e590d07e, contracts/tracker-search-verb.md d1138bfbed3e018ec57ae7806e2abb0a95646fdb, contracts/skill-files.md 01d22cf23d3ec939846ec9d398865feb9743826d, test-plan.md e238187807b9b541bcd16cf2d04ac111f9056d55, scans/clarify.md afd1a85f040ef5ff4adbbe680c9cd8ab6b647980, exceptions/evidence-and-derivation/boundary.md 56740ffd76748e19f449aed73640e4ea7977ea0b, plan-review.plan.md 21f3cf7d11b6f0be04b7ab31dead12ed50f58fb2 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 8 · Fixed since the earlier review: 5
- Detail: /home/pfms/wfctl-specs/1057-writing-an-issue-skill/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-007; PR-013, PR-015, PR-017 fixed) |
| Architecture and boundaries | Outstanding (PR-005, PR-009) |
| Adversarial implementation and verification | Outstanding (PR-006, PR-018, PR-019; PR-013, PR-016 fixed) |
| Security and reliability | Outstanding (PR-010, PR-011, PR-019; PR-014, PR-017 fixed) |

### Findings

- **PR-013, MAJOR, fixed.** Fixed by `research.md` R8, which says what Step 7 writes in the `Issue` cell for an existing issue, a held security finding, and a declined slice, with C12, C46, and C47.
- **PR-014, MINOR, fixed.** Fixed by `contracts/skill-files.md`, whose comment section decides the security question before posting and passes `--security` on the comment and the edit.
- **PR-015, MINOR, fixed.** Fixed by the record's Direct baseline, I4 explanation, and drawing label, and by `plan.md`'s tree comment, which all name the three verbs.
- **PR-016, MINOR, fixed.** Fixed by the record's L2, which names all three verbs, and C32, which runs L2 over each and checks that `edit` writes both fields.
- **PR-017, MINOR, fixed.** Fixed by the `fanning-out-code-review` row, which stops and asks about a security finding and never passes `--security`.
- **PR-018, MINOR, open.** A held or declined row puts a free-text reason in the `Issue` cell. Stands because `delivery_issue_keys` searches the whole cell, so a `#<key>` in the reason claims that issue for this feature.
- **PR-019, MINOR, open.** An `(existing)` key that another delivery plan already claims, or that has its own spec folder, breaks branch resolution with only a `doctor` line to show it. Stands because Step 7 doesn't check whether the key is already claimed.
- **PR-005, PR-006, PR-007, PR-009, PR-010, PR-011, MINOR, open.** Unchanged from the earlier review.

## Review 2026-12-08T18:04Z

- Verdict: satisfied
- Reviewed: plan.md 4572e213ab1e453a700edd43f3e3f33d6b4437d6, spec.md c88dc1293f189067bfc6a66a3ad4f50809806a3f, .specify/memory/constitution.md absent, design.md ae6e944d80e8365aff7325ef00623f6f82fe65ab, docs/architecture/design/1057-issue-guidance-loads-by-type.md d60ac5c4c92ea3bedd9dace39d948312d7bdd152, docs/architecture/design/1057-drawing-choice-shared-reference.md 5febd936db194a27ef3b7ed4a6ceb3930afbbc7d, docs/architecture/backend-tracker-searches-issues.md bc754e02a485b47620c5c1a44f88d003bab9f03d, docs/architecture/security-findings-filing-opt-in.md fd23d85599a163db221089ea9bc233d888a12a6d, docs/architecture/drawings/security-findings-filing-opt-in-data-flow.svg 7dd9527254149fd2b7388b74732e24b8bebaa423, research.md f564b768de353ad82556753bc32db7e82dab0355, data-model.md a6199b114b5390ed2a2879675e824baaee889ed7, quickstart.md 91dd13085000b07bf52cccf7523621ff999e8eda, contracts/cli.md 8fcbcee5d64ecd9c38753e2e7670c062e590d07e, contracts/tracker-search-verb.md d1138bfbed3e018ec57ae7806e2abb0a95646fdb, contracts/skill-files.md 01d22cf23d3ec939846ec9d398865feb9743826d, test-plan.md 1ae8e55cb17fbbebdace97d6f9909169e2935282, scans/clarify.md afd1a85f040ef5ff4adbbe680c9cd8ab6b647980, exceptions/evidence-and-derivation/boundary.md 56740ffd76748e19f449aed73640e4ea7977ea0b, plan-review.plan.md 4572e213ab1e453a700edd43f3e3f33d6b4437d6 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 8 · Fixed since the earlier review: 2
- Detail: /home/pfms/wfctl-specs/1057-writing-an-issue-skill/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-007) |
| Architecture and boundaries | Outstanding (PR-005, PR-009) |
| Adversarial implementation and verification | Outstanding (PR-006, PR-020, PR-021; PR-018 and PR-019 fixed) |
| Security and reliability | Outstanding (PR-010, PR-011; PR-019 fixed) |

### Findings

- **PR-018, MINOR, fixed.** Fixed by `research.md` R8, which puts every reason in the `Closes With` cell, and C47, which checks that a reason naming #812 doesn't claim it.
- **PR-019, MINOR, fixed.** Fixed by `research.md` R8's case 4 and its two reads before an existing key is written, with C46's second pass.
- **PR-020, MINOR, open.** Step 7's first read matches a folder named `<key>-*`, while `resolve_spec_dir` also matches `<key>_*`. Stands because a folder such as `812_x` passes the check, and the slice then drops out while `decompose` reads finished.
- **PR-021, MINOR, open.** No case exercises the first read, where the issue has its own spec folder. Stands because C46 covers only the second read and C12 checks only the text.
- **PR-005, PR-006, PR-007, PR-009, PR-010, PR-011, MINOR, open.** Unchanged from the earlier review.
