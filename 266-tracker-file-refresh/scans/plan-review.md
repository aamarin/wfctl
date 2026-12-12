# Plan review scan for #266

## Review 2026-12-08T20:38Z

- Verdict: unsatisfied
- Reviewed: plan.md 21b93a1e15dbdb525f504ec847041945c05151e2, spec.md 86ed31be5af5941683de8b453043e787bfd1621b, .specify/memory/constitution.md absent, design.md 788df702a9a9cab01d624370c3c6fcd01dc88794, docs/architecture/design/266-backend-dir-placeholder.md 1b37fed645346f2dcb00700b40a7df02622e1049, docs/architecture/design/266-github-copies-retired.md db93c57526a9518cf12b215d7a57a83f107d0c11, docs/architecture/github-backend-is-built-in.md 85e3e2ab6465312895af86f28b17e137a17e7ade, docs/architecture/deletion-follows-recorded-files.md a6e185379f41b0e5b462eb91c28a04f6c21522d9, research.md bb69254bf14b0cade6be8e4b15cfde15d2857268, data-model.md 2df1dd6e6b5db3f9fddd5a68143907df01e74fa5, quickstart.md 1e656f762081f2426e7a2b81b6a0e923025352c4, contracts/cli.md bb50a883a8cd07b0224ae9fa0cffee1afd7c9f77, test-plan.md 446259afa0f640d23d0f956e0c58277243f0696c
- Review type: full (no earlier report)
- Open: BLOCKER 1 · MAJOR 4 · MINOR 10 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/266-tracker-file-refresh/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-010) |
| Requirements and traceability | Outstanding (PR-005, PR-011, PR-013) |
| Architecture and boundaries | Outstanding (PR-004, PR-014) |
| Adversarial implementation and verification | Outstanding (PR-001, PR-002, PR-003, PR-006, PR-007, PR-008, PR-009, PR-012) |
| Security and reliability | Outstanding (PR-015) |

### Findings

- **PR-001, BLOCKER, open.** In the answered edge case the retirement restores the original to the path and keeps a `retired` item for that same path, and `uninstall-skills` removes whatever is at a recorded path before moving the backup in, so it deletes the original. Stands because data-model.md rule 5 assumes the path is empty.
- **PR-002, MAJOR, open.** Comparing against the current built-in copy sends every real upgrade down the "differs" branch, since three of the files change in this release, so every repository gets backups and `retired` records of wfctl's own stale files, which `deletion-follows-recorded-files` (2026-10-08 amendment) decided against. Stands because no artifact distinguishes a past release's bytes from an edit.
- **PR-003, MAJOR, open.** The board ⚠ line goes to stderr, and `_run_write` prints stderr only on a non-zero exit, so `wfctl issue start` never shows it. Stands because C15 tests the script alone.
- **PR-004, MAJOR, open.** Several test fixtures configure a stub backend named `github`, which the reserved name would bypass, running real `gh`. Stands because the plan names no seam for tests to point the built-in backend elsewhere.
- **PR-005, MAJOR, open.** No case runs the retirement under `--prune`. Stands because the test plan covers only the bare install.
- **PR-006, MINOR, open.** Two scripts are committed 100644 while FR-015 says every script is executable.
- **PR-007, MINOR, open.** A recorded path that is itself a symlink is removed by today's prune path, not left alone, and the kept item's fate is unstated.
- **PR-008, MINOR, open.** research.md §4's steps never delete an unchanged copy.
- **PR-009, MINOR, open.** The doctor notice's "no item records it" condition hides it for the restored original, and its behavior on a non-GitHub repository is unstated.
- **PR-010, MINOR, open.** The `Tracker: github (…)` line the contract changes doesn't exist in that form, and the removal line is spelled two ways.
- **PR-011, MINOR, open.** FR-016's list misses `opening-a-change/SKILL.md` and help text naming `.agents/trackers/<name>.json`, and C18 checks only two of the listed texts.
- **PR-012, MINOR, open.** A second `--jq` pass needs a standalone `jq` or a second API call.
- **PR-013, MINOR, open.** No case runs `wfctl tracker-check github` against the built-in copy.
- **PR-014, MINOR, open.** The plan doesn't name the new lazy export `cli.py` needs from `tracker`.
- **PR-015, MINOR, open.** Committed recorded copies would be deleted as tracked files, and a crash before the manifest save leaves unrecorded backups.

## Review 2026-12-08T20:48Z

- Verdict: satisfied
- Reviewed: plan.md 73a851103ad0d655fa1d1f9f42e0eadb929f6125, spec.md 17ae3e14093e001955ea4307ee8f9e36209323cf, .specify/memory/constitution.md absent, design.md 788df702a9a9cab01d624370c3c6fcd01dc88794, docs/architecture/design/266-backend-dir-placeholder.md 1b37fed645346f2dcb00700b40a7df02622e1049, docs/architecture/design/266-github-copies-retired.md b6e610634aea19cf59aac9eb7837df45ec2bd7ec, docs/architecture/github-backend-is-built-in.md 4bd779cc69f753ad5aba25a728efa5c59b9adb99, docs/architecture/deletion-follows-recorded-files.md a6e185379f41b0e5b462eb91c28a04f6c21522d9, research.md eb717869e1675ab391bf57d0e4d2cda94387d0e0, data-model.md af37ff726222814bcead7f263fd9992c75f4e8b8, quickstart.md 1e656f762081f2426e7a2b81b6a0e923025352c4, contracts/cli.md 0a19c51ad1aaa5360ebfac0e1e022c98cf7a85d2, test-plan.md 362cde5c7c646f0b8a742d01e62f7c551b2d4d05, plan-review.plan.md 21b93a1e15dbdb525f504ec847041945c05151e2 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 1 · MINOR 9 · Fixed since the earlier review: 13
- Detail: /home/pfms/wfctl-specs/266-tracker-file-refresh/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-019) |
| Requirements and traceability | Outstanding (PR-011, PR-018) |
| Architecture and boundaries | Outstanding (PR-020) |
| Adversarial implementation and verification | Outstanding (PR-007, PR-016, PR-017, PR-021, PR-022) |
| Security and reliability | Resolved (PR-015 fixed) |

### Findings

- **PR-001, BLOCKER, fixed.** Fixed by FR-009, data-model rule 5, and research §4 Uninstall: uninstall leaves an occupied path and its backup alone and warns; C19 runs it.
- **PR-002, MAJOR, fixed.** Fixed by comparing against every committed blob id (FR-009, the revised record, research §4).
- **PR-003, MAJOR, fixed.** Fixed by moving the ⚠ line to stdout (research §5), checked through dispatch by C26.
- **PR-004, MAJOR, fixed.** Fixed by the `stub_github_backend` fixture over the six named test files (research §6).
- **PR-005, MAJOR, fixed.** Fixed by O26 and C24.
- **PR-006, PR-008, PR-009, PR-010, PR-012, PR-013, PR-014, PR-015, MINOR, fixed.** Fixed as the report details.
- **PR-016, MAJOR, open.** C23 rebuilds the shipped-versions set from `git log`, and CI's `test` job checks out one commit, so the case can't run there. Stands because no artifact gives C23 the history it needs.
- **PR-007, MINOR, open.** An item below a symlink is "kept unchanged" with no statement of where it goes, so it's either marked orphaned or lost.
- **PR-011, MINOR, open.** C18's grep misses the `--tracker <name>` text and the help text, which no contract names.
- **PR-017, MINOR, open.** C23 includes the new path's history, which never shipped as a copy and would fail on every later backend fix.
- **PR-018, MINOR, open.** About ten existing tests depend on the removed install branches, and the plan names two.
- **PR-019, MINOR, open.** design.md still describes the comparison against the built-in copy in four places.
- **PR-020, MINOR, open.** The lazy re-export caches its first value, so a monkeypatched `_tracker.builtin_backend_dir` can leak or be missed.
- **PR-021, MINOR, open.** The NOCOL line's position relative to the closed-issue exit and the `--only-from` guard is unstated.
- **PR-022, MINOR, open.** The doctor notice's "rename it to a custom backend" advice points at a config whose scripts the retirement deleted.
