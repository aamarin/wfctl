# Plan review scan for #1287

## Review 2026-12-18T02:35Z

- Verdict: unsatisfied
- Reviewed: plan.md 99ecb3e330bbb5e90186fb0fab5940d0a8114a73, spec.md a53a5e91245671b0e2fa7721994c58e7fc0c80b9, .specify/memory/constitution.md absent, design.md f2672c33d5013c8002578f8f86fc45a0fb7c0a18, research.md 71d02f0e77c3044dc3c0330fe0e92e7fa161264a, data-model.md 542f81996448931cea9b81094785a9ae12f626a2, quickstart.md 59350e2a8af0b6bba6e1e394d4318126da88466d, contracts/cleanup-cli.md e3cfb676e3a54624dc399c26da628d0096f6e73d, contracts/worktree-remove-hook.md c52c87ce7ee4929be1a8fdbdc41f0133ee295999, docs/architecture/merged-worktree-read-from-git.md 73464adeeb970129d9ab36d40f852e5355a2fc36, docs/architecture/removal-hook-measures-branch.md 7ee8f3e10e4531bfef1ae29cf9dad0db1355f42a, docs/architecture/design/1287-cleanup-saves-before-removal.md 9ff2fb27065a42f3ab14b753a260371b9fdf9673, test-plan.md (planned part) 9a4ce1a577e43eb23c0ae4d6f49c7d8322c4bfd0, testing-review.md d760f890124b5ebe72d0a4b0205564ec2415c4ee
- Review type: full (first review)
- Open: BLOCKER 2 · MAJOR 13 · MINOR 5 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1287-workspace-cleanup/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-007) |
| Requirements and traceability | Outstanding (PR-001) |
| Architecture and boundaries | Outstanding (PR-002, PR-003, PR-009) |
| Adversarial implementation and verification | Outstanding (PR-004, PR-005, PR-006, PR-008) |
| Testing adequacy | Outstanding (PR-010 - PR-020) |
| Security and reliability | Outstanding (PR-004) |

### Findings

- **PR-001, BLOCKER, open.** `research.md` R1 reads a branch with commits after its merge as "not merged", so `spec.md` FR-003 and US1 AS2 can't be met. Stands because the reachability test fails for any tip with later commits.
- **PR-010, BLOCKER, open.** Carried from TR-001: O20 has no case that reaches a list with nothing to remove.
- **PR-002 - PR-005, MAJOR, open.** The spec store called from the main checkout, the hook measuring unenrolled branches, the hook's measurement under the cleanup's timeout, and the installed-wfctl rule for another directory. Each stands on the evidence in the report.
- **PR-011 - PR-019, MAJOR, open.** Carried from TR-002 - TR-010.
- **PR-006 - PR-009 and PR-020, MINOR, open.** Recorded in the report.

## Review 2026-12-18T02:44Z

- Verdict: satisfied
- Reviewed: plan.md 46f90167f5359a2aa2d7a78b5bc57997ba3763cb, spec.md a53a5e91245671b0e2fa7721994c58e7fc0c80b9, .specify/memory/constitution.md absent, design.md f2672c33d5013c8002578f8f86fc45a0fb7c0a18, research.md 71d02f0e77c3044dc3c0330fe0e92e7fa161264a, data-model.md 542f81996448931cea9b81094785a9ae12f626a2, quickstart.md 59350e2a8af0b6bba6e1e394d4318126da88466d, contracts/cleanup-cli.md e3cfb676e3a54624dc399c26da628d0096f6e73d, contracts/worktree-remove-hook.md c52c87ce7ee4929be1a8fdbdc41f0133ee295999, docs/architecture/merged-worktree-read-from-git.md 73464adeeb970129d9ab36d40f852e5355a2fc36, docs/architecture/removal-hook-measures-branch.md 7ee8f3e10e4531bfef1ae29cf9dad0db1355f42a, docs/architecture/design/1287-cleanup-saves-before-removal.md 9ff2fb27065a42f3ab14b753a260371b9fdf9673, test-plan.md (planned part) 22e82986d644e2df7f5a6839d13ef551402a31ce, testing-review.md 43804ed45a125dc6dd84320ea3230eaaa13925a9, plan-review.plan.md 99ecb3e330bbb5e90186fb0fab5940d0a8114a73 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 10 · Fixed since the earlier review: 16
- Detail: /home/pfms/wfctl-specs/1287-workspace-cleanup/plan-review.md
- Reason: correction
- From fixes: 2

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-007, MINOR) |
| Requirements and traceability | Resolved (PR-001 fixed) |
| Architecture and boundaries | Outstanding (PR-009, PR-025, MINOR) |
| Adversarial implementation and verification | Outstanding (PR-006, PR-024, PR-026, MINOR) |
| Testing adequacy | Outstanding (PR-020 - PR-023, MINOR) |
| Security and reliability | Resolved (PR-004 fixed) |

### Findings

- **PR-001, PR-002, PR-003, PR-004, PR-005, BLOCKER and MAJOR, fixed.** Fixed by `plan.md` § Revisions after plan review round 1.
- **PR-008, MINOR, fixed.** Fixed by test-plan case C25.
- **PR-010 - PR-019, BLOCKER and MAJOR, fixed.** Fixed by the refined test plan; the testing review marks TR-001 - TR-010 fixed.
- **PR-006, PR-007, PR-009, PR-020 - PR-026, MINOR, open.** Each stands on its evidence in the report. PR-025 and PR-026 repeat PR-002 and PR-004 at MINOR: the spec folder's resolving root and a timed-out removal left running.

## Review 2026-12-18T02:51Z

- Verdict: satisfied
- Reviewed: plan.md 2a7843dc80857e65b4443e0645b44f198a2dc6ae, spec.md 142f0cfeb65ab3c3fd5959fef4aeeb8210b3ed5b, .specify/memory/constitution.md absent, design.md f2672c33d5013c8002578f8f86fc45a0fb7c0a18, research.md 71d02f0e77c3044dc3c0330fe0e92e7fa161264a, data-model.md 542f81996448931cea9b81094785a9ae12f626a2, quickstart.md 59350e2a8af0b6bba6e1e394d4318126da88466d, contracts/cleanup-cli.md e3cfb676e3a54624dc399c26da628d0096f6e73d, contracts/worktree-remove-hook.md c52c87ce7ee4929be1a8fdbdc41f0133ee295999, docs/architecture/merged-worktree-read-from-git.md 73464adeeb970129d9ab36d40f852e5355a2fc36, docs/architecture/removal-hook-measures-branch.md 7ee8f3e10e4531bfef1ae29cf9dad0db1355f42a, docs/architecture/design/1287-cleanup-saves-before-removal.md 9ff2fb27065a42f3ab14b753a260371b9fdf9673, test-plan.md (planned part) 083712e751fd687622bc6cf4ac7a25bd27ddab2f, testing-review.md c2c6b28b35ebb6ece97ac4722f23c35e29b03a26, plan-review.plan.md 46f90167f5359a2aa2d7a78b5bc57997ba3763cb (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 1 · MINOR 10 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1287-workspace-cleanup/plan-review.md
- Reason: correction
- From fixes: 1

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-007, PR-027, MINOR) |
| Requirements and traceability | Outstanding (PR-009, MINOR) |
| Architecture and boundaries | Outstanding (PR-025, MINOR) |
| Adversarial implementation and verification | Outstanding (PR-006, PR-024, PR-026, MINOR) |
| Testing adequacy | Outstanding (PR-022 MAJOR; PR-020, PR-021, PR-023 MINOR) |
| Security and reliability | Resolved (PR-004 fixed) |

### Findings

- **PR-022, MAJOR, open.** Carried from TR-013: cases C5, C6, and C24 don't say the fixture's issue has no `measure` label, so a hook that skips unlabeled branches would still pass, and C2 has no back-merge branch.
- **PR-003, MAJOR, fixed.** Still fixed: the plan now measures every branch, as `removal-hook-measures-branch.md` decides.
- **PR-006, PR-007, PR-009, PR-020, PR-021, PR-023 - PR-027, MINOR, open.** Each stands on its evidence in the report.

## Review 2026-12-18T02:54Z

- Verdict: satisfied
- Reviewed: plan.md 2a7843dc80857e65b4443e0645b44f198a2dc6ae, spec.md 142f0cfeb65ab3c3fd5959fef4aeeb8210b3ed5b, .specify/memory/constitution.md absent, design.md f2672c33d5013c8002578f8f86fc45a0fb7c0a18, research.md 71d02f0e77c3044dc3c0330fe0e92e7fa161264a, data-model.md 542f81996448931cea9b81094785a9ae12f626a2, quickstart.md 59350e2a8af0b6bba6e1e394d4318126da88466d, contracts/cleanup-cli.md e3cfb676e3a54624dc399c26da628d0096f6e73d, contracts/worktree-remove-hook.md c52c87ce7ee4929be1a8fdbdc41f0133ee295999, docs/architecture/merged-worktree-read-from-git.md 73464adeeb970129d9ab36d40f852e5355a2fc36, docs/architecture/removal-hook-measures-branch.md 7ee8f3e10e4531bfef1ae29cf9dad0db1355f42a, docs/architecture/design/1287-cleanup-saves-before-removal.md 9ff2fb27065a42f3ab14b753a260371b9fdf9673, test-plan.md (planned part) 9517800ee534c62540e13b06cc8670a797cd67b9, testing-review.md ae4ab56c1289132f52238444cbf78f8fb51f20d0, plan-review.plan.md 2a7843dc80857e65b4443e0645b44f198a2dc6ae (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 10 · Fixed since the earlier review: 1
- Detail: /home/pfms/wfctl-specs/1287-workspace-cleanup/plan-review.md
- Reason: correction
- From fixes: 0

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-007, PR-027, MINOR) |
| Requirements and traceability | Outstanding (PR-009, MINOR) |
| Architecture and boundaries | Outstanding (PR-025, MINOR) |
| Adversarial implementation and verification | Outstanding (PR-006, PR-024, PR-026, MINOR) |
| Testing adequacy | Outstanding (PR-020, PR-021, PR-023, MINOR; PR-022 fixed) |
| Security and reliability | Resolved (PR-004 fixed) |

### Findings

- **PR-022, MAJOR, fixed.** Fixed by test-plan cases C5, C24, and C2, which now use an unlabeled branch and a back-merged branch.
- **PR-006, PR-007, PR-009, PR-020, PR-021, PR-023 - PR-027, MINOR, open.** Each stands on its evidence in the report.

## Review 2026-12-18T21:00Z

- Verdict: satisfied
- Reviewed: plan.md e3c26bb9860177558387e38aee8f0ae0adb41cb2, spec.md 0685d17c4a5acc646f90517d746beeb42e20fa46, .specify/memory/constitution.md absent, design.md 0bb05d4572a09287f39efac7167a792bad0f8791, research.md 1377a96d11bfcd85b5e7cf8e3b1e11ba16743835, data-model.md 542f81996448931cea9b81094785a9ae12f626a2, quickstart.md b8865ace6b60ca836129c149951ff0d31f795217, contracts/cleanup-cli.md 888669facfe8024f94e9f13a97ed9c50a50963dc, contracts/worktree-remove-hook.md c52c87ce7ee4929be1a8fdbdc41f0133ee295999, docs/architecture/merged-worktree-read-from-git.md 73464adeeb970129d9ab36d40f852e5355a2fc36, docs/architecture/removal-hook-measures-branch.md 7ee8f3e10e4531bfef1ae29cf9dad0db1355f42a, docs/architecture/design/1287-cleanup-saves-before-removal.md ae624ed7e881cd06328b28ddffd9104bbd835a2e, test-plan.md (planned part) bbac38aca4c19a1008ace42361c5e3367af8cd38, testing-review.md 39e83df1ed2fe845bf4010d612aedb98c623c37a, plan-review.plan.md 2a7843dc80857e65b4443e0645b44f198a2dc6ae (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 15 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1287-workspace-cleanup/plan-review.md
- Reason: changed-input
- From fixes: 0

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-007, PR-027, MINOR) |
| Requirements and traceability | Outstanding (PR-009, MINOR) |
| Architecture and boundaries | Outstanding (PR-025, PR-031, PR-032, MINOR) |
| Adversarial implementation and verification | Outstanding (PR-006, PR-024, PR-026, PR-030, MINOR) |
| Testing adequacy | Outstanding (PR-020, PR-021, PR-023, PR-028, PR-029, MINOR) |
| Security and reliability | Resolved (PR-004 fixed) |

### Findings

- **PR-028, MINOR, open.** Carried from TR-015: whether a worktree removed with its moved branch kept counts as removed for the exit code, and what the report line says, is unstated. Decides: maintainer.
- **PR-029, MINOR, open.** Carried from TR-016: no case asserts the argv is `remove -k <handle>`, and C13 doesn't show the branch deleted after a real removal.
- **PR-030, MINOR, open.** `data-model.md` RemovalOutcome and contract step 3 have no outcome for a worktree still listed after `-k`, a refused compare-and-delete, or a failed `update-ref`, and the checked sha's source isn't carried by the verdict.
- **PR-031, MINOR, open.** Nothing shows `workmux remove -k` still runs the `pre_remove` hook.
- **PR-032, MINOR, open.** `git update-ref -d` leaves the branch's `.git/config` section and skips the other-worktree check `git branch -d` makes.
- **PR-006, PR-007, PR-009, PR-020, PR-021, PR-023 - PR-027, MINOR, open.** Each stands on its evidence in the report; PR-007, PR-026 and PR-027 updated for the `-k` wording.
