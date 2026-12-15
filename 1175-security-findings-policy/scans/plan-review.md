# Plan review scan for #1175

## Review 2026-12-15T15:50Z

- Verdict: unsatisfied
- Reviewed: plan.md 7aa187b5b70234f690884783e93f67c791581f4d, spec.md ef0a20730bb534781f53272d0f0cbbbbfbe1ff15, .specify/memory/constitution.md absent, design.md 1c139979f35f7a31f67869f33e6c647356eb37f2, research.md 56aea0b0d00a78e116624b20f76f9f6e8d1a6732, data-model.md f9debc990c9d47da8183ff0fcca9885600a75dd3, quickstart.md e33e0d3d3025c77c1cf5b7a80675757d7246d4d2, contracts/cli.md a39d2c7c4970dd05ae51e7a8900b1edb59e1fe0c, test-plan.md b81a9bf1506543e31e5513d7db20a26469d02142, testing-review.md cb64a78e2a92d2c84c870b2c187ac1a67da9300d, docs/architecture/review-report-sync-opt-in.md b70ebd8830ef8e8b7cc133b506aa0835e2a8050b, docs/architecture/security-findings-filing-opt-in.md c14d918494607cb213abb31a2d20b0fb259afb91, docs/architecture/state-commit-needs-own-repo.md 419b3f7d32af97324f61f2fafe2769ff7c0eb879, docs/architecture/finding-records-beside-reports.md bfa1aa83df44ba69853f61570b8b6918e81b8784, docs/architecture/design/1175-review-folders-value.md 13441f8a7da21535a355cefefaee3d9080a18e0e, docs/architecture/design/1175-one-release-check.md d751bf82b9769a1d629a8585666e374ae1b4f71d
- Review type: full (first review)
- Open: BLOCKER 4 · MAJOR 14 · MINOR 7 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1175-security-findings-policy/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-002, PR-007, PR-009) |
| Architecture and boundaries | Outstanding (PR-005) |
| Adversarial implementation and verification | Outstanding (PR-003, PR-004, PR-006, PR-008, PR-010) |
| Testing adequacy | Outstanding (PR-011 to PR-025, carried from TR-001 to TR-015) |
| Security and reliability | Outstanding (PR-001, PR-004, PR-005) |

### Findings

- **PR-001, BLOCKER, open.** `data-model.md` §Sensitive path covers only numbered run folders. Stands because reviewer scratch files beside them, and reports directly under `reviews/`, would be pushed.
- **PR-002, MAJOR, open.** An edited old report stops every later push. Stands on the evidence in the report.
- **PR-003, MAJOR, open.** The copy can overwrite a newer report or restore a deleted one. Stands on the evidence in the report.
- **PR-004, MAJOR, open.** A run number can point at reports from a different run. Stands on the evidence in the report.
- **PR-005, MAJOR, open.** Two clones with the same folder name count as one project. Stands on the evidence in the report.
- **PR-006, MAJOR, open.** The first check doesn't say which remote it asks about. Stands on the evidence in the report.
- **PR-007, MAJOR, open.** Reviewer skills still look for `run.json` in the reports folder. Stands on the evidence in the report.
- **PR-008, MINOR, open.** `trunk_allows` can't give the reasons the store needs. Stands on the evidence in the report.
- **PR-009, MINOR, open.** Two constraints contradict the store run the plan describes. Stands on the evidence in the report.
- **PR-010, MINOR, open.** The stopped push message has no project to name in a pinned state dir. Stands on the evidence in the report.
- **PR-011, BLOCKER, open.** `test-plan.md` §Assumptions replaces GitHub's answer in every test. Stands because no case runs the real lookup.
- **PR-012, BLOCKER, open.** `test-plan.md` C9, C10, C14, C15, C22, and C29 don't set the other conditions. Stands because a refused remote makes each one pass.
- **PR-013, BLOCKER, open.** `spec.md` User Story 4, scenario 2 has no obligation. Stands because no case stores a held finding.
- **PR-014, MAJOR, open.** Agent sign-off reads reports, and neither C5 nor C32 covers it (TR-004). Stands on the evidence in the report.
- **PR-015, MAJOR, open.** The walkthrough never runs the changed finding skill (TR-005). Stands on the evidence in the report.
- **PR-016, MAJOR, open.** Two messages and their exit codes have no check (TR-006). Stands on the evidence in the report.
- **PR-017, MAJOR, open.** No case has reports and sync off while checking that GitHub isn't called (TR-007). Stands on the evidence in the report.
- **PR-018, MAJOR, open.** The unpushed commit check is never tested on a first push (TR-008). Stands on the evidence in the report.
- **PR-019, MAJOR, open.** The address cleaning case covers one form, away from the printed line (TR-009). Stands on the evidence in the report.
- **PR-020, MAJOR, open.** `wfctl review hold` has only its success case (TR-010). Stands on the evidence in the report.
- **PR-021, MAJOR, open.** C10 covers two of the protections FR-007 asks for (TR-011). Stands on the evidence in the report.
- **PR-022, MINOR, open.** C7 doesn't check the review files that should still sync (TR-012). Stands on the evidence in the report.
- **PR-023, MINOR, open.** C21 doesn't check whose reports are counted (TR-013). Stands on the evidence in the report.
- **PR-024, MINOR, open.** C13 changes only GitHub's answer (TR-014). Stands on the evidence in the report.
- **PR-025, MINOR, open.** The Inputs table leaves out a record this change amends (TR-015). Stands on the evidence in the report.

## Review 2026-12-15T15:59Z

- Verdict: unsatisfied
- Reviewed: plan.md 7171faa0f4f2cbcfbcdaec6d6df81bf2f3694c27, spec.md ef0a20730bb534781f53272d0f0cbbbbfbe1ff15, .specify/memory/constitution.md absent, design.md 1c139979f35f7a31f67869f33e6c647356eb37f2, research.md 56aea0b0d00a78e116624b20f76f9f6e8d1a6732, data-model.md f9debc990c9d47da8183ff0fcca9885600a75dd3, quickstart.md e33e0d3d3025c77c1cf5b7a80675757d7246d4d2, contracts/cli.md a39d2c7c4970dd05ae51e7a8900b1edb59e1fe0c, test-plan.md a26a60626cd5cc23afde08da8400f9fdd02bb3fd, testing-review.md 239c88d9cee07bd179689981f59e1f235879bf96, docs/architecture/review-report-sync-opt-in.md b70ebd8830ef8e8b7cc133b506aa0835e2a8050b, docs/architecture/security-findings-filing-opt-in.md c14d918494607cb213abb31a2d20b0fb259afb91, docs/architecture/state-commit-needs-own-repo.md 419b3f7d32af97324f61f2fafe2769ff7c0eb879, docs/architecture/finding-records-beside-reports.md bfa1aa83df44ba69853f61570b8b6918e81b8784, docs/architecture/design/1175-review-folders-value.md 13441f8a7da21535a355cefefaee3d9080a18e0e, docs/architecture/design/1175-one-release-check.md d751bf82b9769a1d629a8585666e374ae1b4f71d, plan-review.plan.md 7aa187b5b70234f690884783e93f67c791581f4d (base)
- Review type: re-review
- Open: BLOCKER 2 · MAJOR 5 · MINOR 17 · Fixed since the earlier review: 19
- Detail: /home/pfms/wfctl-specs/1175-security-findings-policy/plan-review.md
- Reason: correction

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-040, PR-043) |
| Architecture and boundaries | Outstanding (PR-041) |
| Adversarial implementation and verification | Outstanding (PR-003, PR-008, PR-010, PR-037, PR-038, PR-039) |
| Testing adequacy | Outstanding (PR-023 to PR-036 that are open, carried from the testing review) |
| Security and reliability | Outstanding (PR-026, PR-042) |

### Findings

- **PR-001, BLOCKER, fixed.** Some of a reviewer's files don't count as sensitive and can still be pushed. Fixed by the edits to `plan.md` and `test-plan.md` after the first review.
- **PR-002, MAJOR, fixed.** An edited old report stops every later push. Fixed by the edits to `plan.md` and `test-plan.md` after the first review.
- **PR-003, MAJOR, open.** The copy can overwrite a newer report or restore a deleted one. Stands on the evidence in the report.
- **PR-004, MAJOR, fixed.** A run number can point at reports from a different run. Fixed by the edits to `plan.md` and `test-plan.md` after the first review.
- **PR-005, MAJOR, fixed.** Two clones with the same folder name count as one project. Fixed by the edits to `plan.md` and `test-plan.md` after the first review.
- **PR-006, MAJOR, fixed.** The first check doesn't say which remote it asks about. Fixed by the edits to `plan.md` and `test-plan.md` after the first review.
- **PR-007, MAJOR, fixed.** Reviewer skills still look for `run.json` in the reports folder. Fixed by the edits to `plan.md` and `test-plan.md` after the first review.
- **PR-008, MINOR, open.** `trunk_allows` can't give the reasons the store needs. Stands on the evidence in the report.
- **PR-009, MINOR, fixed.** Two constraints contradict the store run the plan describes. Fixed by the edits to `plan.md` and `test-plan.md` after the first review.
- **PR-010, MINOR, open.** The stopped push message has no project to name in a pinned state dir. Stands on the evidence in the report.
- **PR-011, BLOCKER, fixed.** No case runs the real GitHub lookup (TR-001). Fixed by the edits to `plan.md` and `test-plan.md` after the first review.
- **PR-012, BLOCKER, fixed.** The setting and project cases can pass because the remote is refused (TR-002). Fixed by the edits to `plan.md` and `test-plan.md` after the first review.
- **PR-013, BLOCKER, fixed.** No case shows a held finding staying local when the store runs (TR-003). Fixed by the edits to `plan.md` and `test-plan.md` after the first review.
- **PR-014, MAJOR, fixed.** Agent sign-off reads reports, and neither C5 nor C32 covers it (TR-004). Fixed by the edits to `plan.md` and `test-plan.md` after the first review.
- **PR-015, MAJOR, fixed.** The walkthrough never runs the changed finding skill (TR-005). Fixed by the edits to `plan.md` and `test-plan.md` after the first review.
- **PR-016, MAJOR, fixed.** Two messages and their exit codes have no check (TR-006). Fixed by the edits to `plan.md` and `test-plan.md` after the first review.
- **PR-017, MAJOR, fixed.** No case has reports and sync off while checking that GitHub isn't called (TR-007). Fixed by the edits to `plan.md` and `test-plan.md` after the first review.
- **PR-018, MAJOR, fixed.** The unpushed commit check is never tested on a first push (TR-008). Fixed by the edits to `plan.md` and `test-plan.md` after the first review.
- **PR-019, MAJOR, fixed.** The address cleaning case covers one form, away from the printed line (TR-009). Fixed by the edits to `plan.md` and `test-plan.md` after the first review.
- **PR-020, MAJOR, fixed.** `wfctl review hold` has only its success case (TR-010). Fixed by the edits to `plan.md` and `test-plan.md` after the first review.
- **PR-021, MAJOR, fixed.** C10 covers two of the protections FR-007 asks for (TR-011). Fixed by the edits to `plan.md` and `test-plan.md` after the first review.
- **PR-022, MINOR, fixed.** C7 doesn't check the review files that should still sync (TR-012). Fixed by the edits to `plan.md` and `test-plan.md` after the first review.
- **PR-023, MINOR, open.** C21 doesn't check whose reports are counted (TR-013). Stands on the evidence in the report.
- **PR-024, MINOR, open.** C13 changes only GitHub's answer (TR-014). Stands on the evidence in the report.
- **PR-025, MINOR, open.** The Inputs table leaves out a record this change amends (TR-015). Stands on the evidence in the report.
- **PR-026, BLOCKER, open.** The plan leaves one case of FR-010 unprotected, and nobody has accepted it (TR-016). Stands on the evidence in the report.
- **PR-027, MAJOR, open.** C44 has no case where the checkout file lets reports through (TR-017). Stands on the evidence in the report.
- **PR-028, MAJOR, open.** C41 doesn't check that the store clears its mark on an edited report (TR-018). Stands on the evidence in the report.
- **PR-029, MAJOR, open.** No case rewrites an older run's finding record (TR-019). Stands on the evidence in the report.
- **PR-030, MAJOR, open.** C42 doesn't say whether the older private copy was ever sent (TR-020). Stands on the evidence in the report.
- **PR-031, MINOR, open.** C43 checks run numbers in one direction (TR-021). Stands on the evidence in the report.
- **PR-032, MINOR, open.** C40 has no near miss of a file name that can sync (TR-022). Stands on the evidence in the report.
- **PR-033, MINOR, open.** C20's command run would fail on the test guard (TR-023). Stands on the evidence in the report.
- **PR-034, MINOR, open.** No case checks what the store prints for a setting that's off, or the wording for sync (TR-024). Stands on the evidence in the report.
- **PR-035, MINOR, open.** No case sends a held finding with sync on (TR-025). Stands on the evidence in the report.
- **PR-036, MINOR, open.** Three cases name an obligation that doesn't list them (TR-026). Stands on the evidence in the report.
- **PR-037, BLOCKER, open.** Undoing a stopped rebase deletes the edit to a report. Stands on the evidence in the report.
- **PR-038, MINOR, open.** A store that is killed leaves its mark on a report. Stands on the evidence in the report.
- **PR-039, MINOR, open.** The history check doesn't name the git options it needs. Stands on the evidence in the report.
- **PR-040, MINOR, open.** Two new messages have no wording, and replaced rules remain. Stands on the evidence in the report.
- **PR-041, MINOR, open.** A moved checkout stops its branches from syncing. Stands on the evidence in the report.
- **PR-042, MINOR, open.** The case left for the maintainer is wider than the plan says. Stands on the evidence in the report.
- **PR-043, MINOR, open.** Reports that were already sent still cause a GitHub check. Stands on the evidence in the report.

## Review 2026-12-15T16:11Z

- Verdict: unsatisfied
- Reviewed: plan.md adba4f3217ae8f855cac1f24ddced0d28618a7fc, spec.md ef0a20730bb534781f53272d0f0cbbbbfbe1ff15, .specify/memory/constitution.md absent, design.md 1c139979f35f7a31f67869f33e6c647356eb37f2, research.md 56aea0b0d00a78e116624b20f76f9f6e8d1a6732, data-model.md f9debc990c9d47da8183ff0fcca9885600a75dd3, quickstart.md e33e0d3d3025c77c1cf5b7a80675757d7246d4d2, contracts/cli.md a39d2c7c4970dd05ae51e7a8900b1edb59e1fe0c, test-plan.md 3a97ed32616bc8881aa3999e416bcb8eaf1b4764, testing-review.md 05ca38b059683ec303958371a33d0e9db5352ca6, docs/architecture/review-report-sync-opt-in.md b70ebd8830ef8e8b7cc133b506aa0835e2a8050b, docs/architecture/security-findings-filing-opt-in.md c14d918494607cb213abb31a2d20b0fb259afb91, docs/architecture/state-commit-needs-own-repo.md 419b3f7d32af97324f61f2fafe2769ff7c0eb879, docs/architecture/finding-records-beside-reports.md bfa1aa83df44ba69853f61570b8b6918e81b8784, docs/architecture/design/1175-review-folders-value.md 13441f8a7da21535a355cefefaee3d9080a18e0e, docs/architecture/design/1175-one-release-check.md d751bf82b9769a1d629a8585666e374ae1b4f71d, plan-review.plan.md 7171faa0f4f2cbcfbcdaec6d6df81bf2f3694c27 (base)
- Review type: re-review
- Open: BLOCKER 1 · MAJOR 4 · MINOR 14 · Fixed since the earlier review: 14
- Detail: /home/pfms/wfctl-specs/1175-security-findings-policy/plan-review.md
- Reason: correction
- From fixes: 6

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-040, PR-051) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-049, PR-050, PR-052) |
| Testing adequacy | Outstanding (PR-023, PR-024, PR-025, PR-031, PR-032, PR-033, PR-034, PR-035, PR-036, PR-044, PR-045, PR-046, PR-047, PR-048) |
| Security and reliability | Outstanding (PR-044) |

### Findings

- **PR-001, BLOCKER, fixed.** Some of a reviewer's files don't count as sensitive and can still be pushed. Fixed. Every path under a `reviews/` folder is now sensitive unless it's one of six exact paths, and one function covers the copy, the staging, and the check before the push.
- **PR-002, MAJOR, fixed.** An edited old report stops every later push. Fixed. wfctl no longer edits the copy in the state dir, and the store can rebase over an edited report when nothing conflicts. A throwaway repository confirmed the rebase. PR-037 describes what happens when the rebase stops.
- **PR-003, MAJOR, fixed.** The copy can overwrite a newer report or restore a deleted one. Fixed. The store never copies a report to a path the state repository's history has held. When both machines add the same path before either one fetches, the rebase stops on a conflict instead, as PR-050 describes.
- **PR-004, MAJOR, fixed.** A run number can point at reports from a different run. Fixed. `review start` takes the next number after the highest in either folder and refuses a private run folder that exists. The round count and the blocker check in `_review.py` read a list of runs, so a gap in the numbers doesn't change them.
- **PR-005, MAJOR, fixed.** Two clones with the same folder name count as one project. Fixed. The `.checkouts` file keeps a shared branch folder local. The case the plan leaves open is PR-026.
- **PR-006, MAJOR, fixed.** The first check doesn't say which remote it asks about. Fixed. The remote is found first, and no address means not confirmed. The values it needs are in git config before the commit, so `store_state` can read them earlier.
- **PR-007, MAJOR, fixed.** Reviewer skills still look for `run.json` in the reports folder. Fixed. The table lists every shipped skill that reads `run.json` from the reports folder, and both places in `writing-an-issue`.
- **PR-008, MINOR, fixed.** `trunk_allows` can't give the reasons the store needs. Fixed. A detached HEAD and the trunk's own checkout count as off unless the trunk sets the key to `true`.
- **PR-009, MINOR, fixed.** Two constraints contradict the store run the plan describes. Fixed. The limit is now two checks with one call per push address, and `plan.md §How it works` 1 states what happens when the answer changes after a rebase.
- **PR-010, MINOR, fixed.** The stopped push message has no project to name in a pinned state dir. Fixed. The message lists each commit that stopped the push and says wfctl can't tell which checkout wrote its reports, so it needs no project name.
- **PR-011, BLOCKER, fixed.** No case runs the real GitHub lookup (TR-001). Fixed. C35 runs the real lookup with a fake `gh` and checks the answers, the arguments, and the timeout. plan.md § The GitHub lookup says where store tests supply the answer, and the completion criteria ask for a live check of a private and a public repository.
- **PR-012, BLOCKER, fixed.** The setting and project cases can pass because the remote is refused (TR-002). Fixed. C9, C10, C14, C15, C22, and C29 now set the lookup's answer to private, and C14 and C15 set sync on. C9, C10, and C29 have a control that sends the reports, and C14 and C15 check that the current project's copied reports are in the commit. C17 is the control for C22.
- **PR-013, BLOCKER, fixed.** No case shows a held finding staying local when the store runs (TR-003). Fixed. O31 traces User Story 4, scenario 2, and C39 covers a held finding in the private folder, one staged in the state repository, and one in an unpushed commit.
- **PR-014, MAJOR, fixed.** Agent sign-off reads reports, and neither C5 nor C32 covers it (TR-004). Fixed. C5 and C6 cover `review agent-sign-off` and `review start` at the round cap. C32 also refuses a glob under `reviews/` and a report name joined onto a run's folder.
- **PR-015, MAJOR, fixed.** The walkthrough never runs the changed finding skill (TR-005). Fixed. C27 follows the finding skill with a refused security finding, with plain details and with details the worktree guard blocks, and checks `held-findings/` and the scratch file.
- **PR-016, MAJOR, fixed.** Two messages and their exit codes have no check (TR-006). Fixed. O7 and O13 now state the printed line and the exit code, and C9 and C16 check both.
- **PR-017, MAJOR, fixed.** No case has reports and sync off while checking that GitHub isn't called (TR-007). Fixed. C7 and C8 have reports in the private folder and fail if the lookup is called. C17 checks that it ran twice for one address.
- **PR-018, MAJOR, fixed.** The unpushed commit check is never tested on a first push (TR-008). Fixed. C37 covers a first push whose root commit holds a report with `log.showRoot=false`, a merge commit, and a rename.
- **PR-019, MAJOR, fixed.** The address cleaning case covers one form, away from the printed line (TR-009). Fixed. C20 covers four address forms and checks the whole output of `wfctl store state`. How that run gets past the test guard is TR-023.
- **PR-020, MAJOR, fixed.** `wfctl review hold` has only its success case (TR-010). Fixed. C36 covers an empty title and empty details, and C4 names the four commands that write.
- **PR-021, MAJOR, fixed.** C10 covers two of the protections FR-007 asks for (TR-011). Fixed. C10 adds the main branch's own checkout, a detached HEAD, a narrow fetch, and a branch whose `trunk` key names a local branch.
- **PR-022, MINOR, fixed.** C7 doesn't check the review files that should still sync (TR-012). Fixed. C40 checks that `run.json`, `sign-off.json`, and `last-reviewed.json` reach the upstream.
- **PR-023, MINOR, open.** C21 doesn't check whose reports are counted (TR-013). Stands because: C21 doesn't check whose reports are counted.
- **PR-024, MINOR, open.** C13 changes only GitHub's answer (TR-014). Stands because: C13 changes only GitHub's answer.
- **PR-025, MINOR, open.** The Inputs table leaves out a record this change amends (TR-015). Stands because: The Inputs table leaves out a record this change amends.
- **PR-026, BLOCKER, fixed.** The plan leaves one case of FR-010 unprotected, and nobody has accepted it (TR-016). Fixed. The store pushes a commit that holds reports only if its trailer carries the current checkout's ID, so a commit from an older wfctl stops the push. C46 covers it, and no accepted risk is needed.
- **PR-027, MAJOR, fixed.** C44 has no case where the checkout file lets reports through (TR-017). Fixed. The ID is in the shared Git folder, so every worktree of a checkout has the same one. C44 covers another worktree, a moved checkout, and a missing `.checkouts` file.
- **PR-028, MAJOR, fixed.** C41 doesn't check that the store clears its mark on an edited report (TR-018). Fixed. The store no longer sets a mark. C41 checks the content, `git status`, and the saved copy after each way the rebase can end.
- **PR-029, MAJOR, fixed.** No case rewrites an older run's finding record (TR-019). Fixed. C45 rewrites an older run's record and checks the private copy, the state dir's copy, and the readers.
- **PR-030, MAJOR, fixed.** C42 doesn't say whether the older private copy was ever sent (TR-020). Fixed. Whether the older copy was sent no longer matters, and C42 covers both.
- **PR-031, MINOR, open.** C43 checks run numbers in one direction (TR-021). Stands because: C43 checks run numbers in one direction.
- **PR-032, MINOR, open.** C40 has no near miss of a file name that can sync (TR-022). Stands because: C40 has no near miss of a file name that can sync.
- **PR-033, MINOR, open.** C20's command run would fail on the test guard (TR-023). Stands because: C20's command run would fail on the test guard.
- **PR-034, MINOR, open.** No case checks what the store prints for a setting that's off, or the wording for sync (TR-024). Stands because: No case checks what the store prints for a setting that's off, or the wording for sync.
- **PR-035, MINOR, open.** No case sends a held finding with sync on (TR-025). Stands because: No case sends a held finding with sync on.
- **PR-036, MINOR, open.** Three cases name an obligation that doesn't list them (TR-026). Stands because: Three cases name an obligation that doesn't list them.
- **PR-037, BLOCKER, fixed.** Undoing a stopped rebase deletes the edit to a report. Fixed. The store saves the edit, undoes the rebase, and then restores the edit. A throwaway repository confirmed that this order keeps it. PR-049 covers a rebase that can't be undone.
- **PR-038, MINOR, fixed.** A store that is killed leaves its mark on a report. Fixed. The store sets no mark. After a store is killed, the next one restores the saved copy, and C47 covers that. PR-049 covers the order of that restore.
- **PR-039, MINOR, fixed.** The history check doesn't name the git options it needs. Fixed. The plan gives the full command and treats a repository with no commits as an empty history. The command found a deleted file in a throwaway repository.
- **PR-040, MINOR, open.** Two new messages have no wording, and replaced rules remain. Stands because: The two messages now have wording in the plan, and the order of precedence is clear. However, the planning files still state the old rules. The steps of one store run are split between the plan and a file that the plan partly replaces.
- **PR-041, MINOR, fixed.** A moved checkout stops its branches from syncing. Fixed. The ID moves with the checkout, and the line names the `.checkouts` file and what to delete.
- **PR-042, MINOR, fixed.** The case left for the maintainer is wider than the plan says. Fixed. A commit made after the upgrade carries the ID of the checkout that made it, so the other checkout's store stops on it.
- **PR-043, MINOR, fixed.** Reports that were already sent still cause a GitHub check. Fixed. The history check now comes before the release check. PR-047 covers the missing case.
- **PR-044, BLOCKER, open.** No case stops an earlier commit because of the setting or GitHub's answer alone (TR-027). Stands because: No case stops an earlier commit because of the setting or GitHub's answer alone. C16 can pass because its commit has no trailer.
- **PR-045, MAJOR, open.** C30 passes only when project B has no reports of its own (TR-028). Stands because: C30 passes only when project B has no reports of its own. If B also allows sync and has a report, B's store commits it before it stops on A's commit. A's store then stops on B's commit, and B's stops on A's.
- **PR-046, MAJOR, open.** No case has a merge that brings in reports the upstream already holds (TR-029). Stands because: No case has a merge that brings in reports the upstream already holds. R3's command counts those reports as unpushed. The merge has no trailer, so the store stops on it.
- **PR-047, MINOR, open.** No case runs the store after every report was sent (TR-030). Stands because: No case runs the store after every report was sent.
- **PR-048, MINOR, open.** The P5 row leaves out the trailer and the checkout file (TR-031). Stands because: The P5 row leaves out the trailer and the checkout file.
- **PR-049, MAJOR, open.** Restoring an edit while a rebase is stopped lets the undo delete it. Stands because: The plan covers a rebase the store can undo. It doesn't cover one that's still stopped when the edit is restored, which can happen when the undo fails or the store is killed partway through the rebase. In both cases, the saved copy is deleted after the restore, and the undo then resets the report.
- **PR-050, MAJOR, open.** Held findings from two machines can get the same number. Stands because: Each machine counts from its own private folder, so a laptop and a codespace on one branch both save a held finding as 001. If the second machine has already fetched the first one's, its finding is never sent, and the store says it "changed after" it was sent. If it hasn't fetched, the store commits the file and the rebase stops on a conflict.
- **PR-051, MINOR, open.** The spec and the stopped push message still say the owning project can push an older commit. Stands because: The plan's rule is the safer one, and it's stated clearly. However, for a commit with no trailer, project B's store sends the user to project A, whose store stops on the same commit.
- **PR-052, MINOR, open.** The line about changed reports can be wrong, and it never clears. Stands because: The plan doesn't say how the store finds these reports. If it compares the private copy with the state repository's, the line also counts an older copy that was never sent, where the state repository has the newer version. A report the user deleted could count too.

## Review 2026-12-15T16:30Z

- Verdict: unsatisfied
- Reviewed: plan.md b51da81d56f3429c5c1c9d20101dfe765df644c8, spec.md 8d60ac38909bbc2d18eb0c6b5e25eaafa49a192e, .specify/memory/constitution.md absent, design.md 2c95e8ba33c599b3be2cb8025aea5441178e50a1, research.md 56aea0b0d00a78e116624b20f76f9f6e8d1a6732, data-model.md f9debc990c9d47da8183ff0fcca9885600a75dd3, quickstart.md e33e0d3d3025c77c1cf5b7a80675757d7246d4d2, contracts/cli.md a39d2c7c4970dd05ae51e7a8900b1edb59e1fe0c, test-plan.md a0434b59ff521a8b15c341d1950ce613966b9a23, testing-review.md a95b7e09c0482bed97f398529fcc7f330d5433f6, docs/architecture/review-report-sync-opt-in.md b70ebd8830ef8e8b7cc133b506aa0835e2a8050b, docs/architecture/security-findings-filing-opt-in.md c14d918494607cb213abb31a2d20b0fb259afb91, docs/architecture/state-commit-needs-own-repo.md 419b3f7d32af97324f61f2fafe2769ff7c0eb879, docs/architecture/finding-records-beside-reports.md bfa1aa83df44ba69853f61570b8b6918e81b8784, docs/architecture/design/1175-review-folders-value.md 13441f8a7da21535a355cefefaee3d9080a18e0e, docs/architecture/design/1175-one-release-check.md d751bf82b9769a1d629a8585666e374ae1b4f71d, docs/architecture/design/1175-reports-join-after-push.md d1083c65c7e8ea1f64b73326f41d2364e3423371, plan-review.plan.md adba4f3217ae8f855cac1f24ddced0d28618a7fc (base)
- Review type: re-review
- Open: BLOCKER 1 · MAJOR 9 · MINOR 10 · Fixed since the earlier review: 10
- Detail: /home/pfms/wfctl-specs/1175-security-findings-policy/plan-review.md
- Reason: correction
- From fixes: 5

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-040) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-062, PR-063) |
| Testing adequacy | Outstanding (PR-023, PR-024, PR-025, PR-031, PR-032, PR-033, PR-034, PR-036, PR-053, PR-054, PR-055, PR-056, PR-057, PR-058, PR-059, PR-060) |
| Security and reliability | Outstanding (PR-061) |

### Findings

- **PR-001, BLOCKER, fixed.** Some of a reviewer's files don't count as sensitive and can still be pushed. Fixed. Every path under a `reviews/` folder is now sensitive unless it's one of six exact paths, and one function covers the copy, the staging, and the check before the push.
- **PR-002, MAJOR, fixed.** An edited old report stops every later push. Fixed. wfctl no longer edits the copy in the state dir, and the store can rebase over an edited report when nothing conflicts. A throwaway repository confirmed the rebase. PR-037 describes what happens when the rebase stops.
- **PR-003, MAJOR, fixed.** The copy can overwrite a newer report or restore a deleted one. Fixed. The store never copies a report to a path the state repository's history has held. When both machines add the same path before either one fetches, the rebase stops on a conflict instead, as PR-050 describes.
- **PR-004, MAJOR, fixed.** A run number can point at reports from a different run. Fixed. `review start` takes the next number after the highest in either folder and refuses a private run folder that exists. The round count and the blocker check in `_review.py` read a list of runs, so a gap in the numbers doesn't change them.
- **PR-005, MAJOR, fixed.** Two clones with the same folder name count as one project. Fixed. The `.checkouts` file keeps a shared branch folder local. The case the plan leaves open is PR-026.
- **PR-006, MAJOR, fixed.** The first check doesn't say which remote it asks about. Fixed. The remote is found first, and no address means not confirmed. The values it needs are in git config before the commit, so `store_state` can read them earlier.
- **PR-007, MAJOR, fixed.** Reviewer skills still look for `run.json` in the reports folder. Fixed. The table lists every shipped skill that reads `run.json` from the reports folder, and both places in `writing-an-issue`.
- **PR-008, MINOR, fixed.** `trunk_allows` can't give the reasons the store needs. Fixed. A detached HEAD and the trunk's own checkout count as off unless the trunk sets the key to `true`.
- **PR-009, MINOR, fixed.** Two constraints contradict the store run the plan describes. Fixed. The limit is now two checks with one call per push address. The check on unpushed commits runs before the rebase and needs no answer from GitHub.
- **PR-010, MINOR, fixed.** The stopped push message has no project to name in a pinned state dir. Fixed. In a pinned state dir, the message names the commit in place of the project.
- **PR-011, BLOCKER, fixed.** No case runs the real GitHub lookup (TR-001). Fixed. C35 runs the real lookup with a fake `gh` and checks the answers, the arguments, and the timeout. plan.md § The GitHub lookup says where store tests supply the answer, and the completion criteria ask for a live check of a private and a public repository.
- **PR-012, BLOCKER, fixed.** The setting and project cases can pass because the remote is refused (TR-002). Fixed. C9, C10, C14, C15, C22, and C29 now set the lookup's answer to private, and C14 and C15 set sync on. C9, C10, and C29 have a control that sends the reports, and C14 and C15 check that the current project's copied reports are in the commit. C17 is the control for C22.
- **PR-013, BLOCKER, fixed.** No case shows a held finding staying local when the store runs (TR-003). Fixed. O31 traces User Story 4, scenario 2, and C39 covers a held finding in the private folder, one staged in the state repository, and one in an unpushed commit.
- **PR-014, MAJOR, fixed.** Agent sign-off reads reports, and neither C5 nor C32 covers it (TR-004). Fixed. C5 and C6 cover `review agent-sign-off` and `review start` at the round cap. C32 also refuses a glob under `reviews/` and a report name joined onto a run's folder.
- **PR-015, MAJOR, fixed.** The walkthrough never runs the changed finding skill (TR-005). Fixed. C27 follows the finding skill with a refused security finding, with plain details and with details the worktree guard blocks, and checks `held-findings/` and the scratch file.
- **PR-016, MAJOR, fixed.** Two messages and their exit codes have no check (TR-006). Fixed. O7 and O13 now state the printed line and the exit code, and C9 and C16 check both.
- **PR-017, MAJOR, fixed.** No case has reports and sync off while checking that GitHub isn't called (TR-007). Fixed. C7 and C8 have reports in the private folder and fail if the lookup is called. C17 checks that it ran twice for one address.
- **PR-018, MAJOR, fixed.** The unpushed commit check is never tested on a first push (TR-008). Fixed. C37 covers a first push whose root commit holds a report with `log.showRoot=false`, a merge commit, and a rename.
- **PR-019, MAJOR, fixed.** The address cleaning case covers one form, away from the printed line (TR-009). Fixed. C20 covers four address forms and checks the whole output of `wfctl store state`. How that run gets past the test guard is TR-023.
- **PR-020, MAJOR, fixed.** `wfctl review hold` has only its success case (TR-010). Fixed. C36 covers an empty title and empty details, and C4 names the four commands that write.
- **PR-021, MAJOR, fixed.** C10 covers two of the protections FR-007 asks for (TR-011). Fixed. C10 adds the main branch's own checkout, a detached HEAD, a narrow fetch, and a branch whose `trunk` key names a local branch.
- **PR-022, MINOR, fixed.** C7 doesn't check the review files that should still sync (TR-012). Fixed. C40 checks that `run.json`, `sign-off.json`, and `last-reviewed.json` reach the upstream.
- **PR-023, MAJOR, open.** C21 doesn't check whose reports are counted (TR-013). Stands because: C21 doesn't check whose reports are counted.
- **PR-024, MAJOR, open.** C13 changes only GitHub's answer (TR-014). Stands because: C13 changes only GitHub's answer.
- **PR-025, MINOR, open.** The Inputs table leaves out a record this change amends (TR-015). Stands because: The Inputs table leaves out a record this change amends.
- **PR-026, BLOCKER, fixed.** The plan leaves one case of FR-010 unprotected, and nobody has accepted it (TR-016). Fixed. The store stops on every unpushed commit that holds a report, so a commit from an older wfctl is never pushed. C16 covers it, and no accepted risk is needed.
- **PR-027, MAJOR, fixed.** C44 has no case where the checkout file lets reports through (TR-017). Fixed. The ID is in the shared Git folder, so every worktree of a checkout has the same one. C44 covers another worktree, a moved checkout, and a missing `.checkouts` file.
- **PR-028, MAJOR, fixed.** C41 doesn't check that the store clears its mark on an edited report (TR-018). Fixed. The store no longer sets a mark. C41 checks the content, `git status`, and the saved copy after each way the rebase can end.
- **PR-029, MAJOR, fixed.** No case rewrites an older run's finding record (TR-019). Fixed. C45 rewrites an older run's record and checks the private copy, the state dir's copy, and the readers.
- **PR-030, MAJOR, fixed.** C42 doesn't say whether the older private copy was ever sent (TR-020). Fixed. Whether the older copy was sent no longer matters, and C42 covers both.
- **PR-031, MAJOR, open.** C43 checks run numbers in one direction (TR-021). Stands because: C43 checks run numbers in one direction.
- **PR-032, MINOR, open.** C40 has no near miss of a file name that can sync (TR-022). Stands because: C40 has no near miss of a file name that can sync.
- **PR-033, MINOR, open.** C20's command run would fail on the test guard (TR-023). Stands because: C20's command run would fail on the test guard.
- **PR-034, MINOR, open.** No case checks what the store prints for a setting that's off, or the wording for sync (TR-024). Stands because: No case checks what the store prints for a setting that's off, or the wording for sync.
- **PR-035, MINOR, fixed.** No case sends a held finding with sync on (TR-025). Fixed. C54 sends a held finding from each of two machines with sync on, and checks that both reach the upstream.
- **PR-036, MINOR, open.** Three cases name an obligation that doesn't list them (TR-026). Stands because: Two references between obligations and cases go one way. The gaps for C17 and C40 are fixed.
- **PR-037, BLOCKER, fixed.** Undoing a stopped rebase deletes the edit to a report. Fixed. The store saves the edit, undoes the rebase, and then restores the edit. A throwaway repository confirmed that this order keeps it. PR-049 covers a rebase that can't be undone.
- **PR-038, MINOR, fixed.** A store that is killed leaves its mark on a report. Fixed. The store sets no mark. After a store is killed, the next one restores the saved copy, and C47 covers that. PR-049 covers the order of that restore.
- **PR-039, MINOR, fixed.** The history check doesn't name the git options it needs. Fixed. The plan gives the full command and treats a repository with no commits as an empty history. The command found a deleted file in a throwaway repository.
- **PR-040, MINOR, open.** Two new messages have no wording, and replaced rules remain. Stands because: The plan now holds every rule an implementer needs. The other files still state the old ones.
- **PR-041, MINOR, fixed.** A moved checkout stops its branches from syncing. Fixed. The ID moves with the checkout, and the line names the `.checkouts` file and what to delete.
- **PR-042, MINOR, fixed.** The case left for the maintainer is wider than the plan says. Fixed. The store stops on every unpushed commit that holds a report, whichever checkout made it.
- **PR-043, MINOR, fixed.** Reports that were already sent still cause a GitHub check. Fixed. The store looks for reports to send before it asks for a release, and C49 covers it.
- **PR-044, BLOCKER, fixed.** No case stops an earlier commit because of the setting or GitHub's answer alone (TR-027). Fixed. The store stops on every unpushed commit that adds or changes a report, whatever the setting or GitHub answers. C16 checks that in three runs and fails if the lookup is called.
- **PR-045, MAJOR, fixed.** C30 passes only when project B has no reports of its own (TR-028). Fixed. A failed push leaves no report commit on the branch, so neither project can stop the other. C50 covers two projects that both have reports.
- **PR-046, MAJOR, fixed.** No case has a merge that brings in reports the upstream already holds (TR-029). Fixed. The check uses `-c` in place of `-m`, and C48 merges an upstream that holds a report. A throwaway repository gave the same result in the third review.
- **PR-047, MINOR, fixed.** No case runs the store after every report was sent (TR-030). Fixed. Step 3 stops before any network call when there is nothing to send, and C49 covers it.
- **PR-048, MINOR, fixed.** The P5 row leaves out the trailer and the checkout file (TR-031). Fixed. The plan no longer uses a trailer. The P5 row names the `.checkouts` file and says the trunk and GitHub still decide.
- **PR-049, MAJOR, fixed.** Restoring an edit while a rebase is stopped lets the undo delete it. Fixed. The store restores the edit only when no rebase is in progress, and the next store checks for unfinished work first. C51 covers a failed undo and a killed store. PR-058 covers a second edit to the same report.
- **PR-050, MAJOR, fixed.** Held findings from two machines can get the same number. Fixed. Each name has a random part, so two machines can't choose the same one. Step 7 also checks the history again after the fetch, and C54 covers two machines. PR-053 covers the missing test of step 7.
- **PR-051, MINOR, fixed.** The spec and the stopped push message still say the owning project can push an older commit. Fixed. The clarification in `spec.md` and the new message both say the user decides what to do with the commit. Neither one sends the user to another project.
- **PR-052, MINOR, fixed.** The line about changed reports can be wrong, and it never clears. Fixed. The store compares the two copies and skips deleted reports, and the line no longer says which version is newer. C42 checks all three.
- **PR-053, MAJOR, open.** No case has the fetch bring in a report at a path the store is about to send (TR-032). Stands because: No case has the fetch bring in a report at a path the store is about to send.
- **PR-054, MAJOR, open.** No case has two push addresses where only one accepts the report commit (TR-033). Stands because: No case has two push addresses where only one accepts the report commit.
- **PR-055, MAJOR, open.** No case checks the user's index after a report commit that wasn't pushed (TR-034). Stands because: No case checks the user's index after a report commit that wasn't pushed.
- **PR-056, MAJOR, open.** No case puts a file in the private folder that the store has to leave out (TR-035). Stands because: No case puts a file in the private folder that the store has to leave out.
- **PR-057, MAJOR, open.** No case has an unpushed report in a pinned state dir (TR-036). Stands because: No case has an unpushed report in a pinned state dir.
- **PR-058, MAJOR, open.** C47 doesn't say whether the store with a new edit also has to rebase (TR-037). Stands because: C47 doesn't say whether the store with a new edit also has to rebase.
- **PR-059, MINOR, open.** Signing the report commit has no obligation or case (TR-038). Stands because: Signing the report commit has no obligation or case.
- **PR-060, MINOR, open.** C52 doesn't say whether the line with the count prints (TR-039). Stands because: C52 doesn't say whether the line with the count prints.
- **PR-061, BLOCKER, open.** A push address that differs from the fetch address can receive old reports. Stands because: The check finds what the fetch address lacks, but a push sends each address everything that address lacks. If the state repository's history holds old reports, a new push address receives all of them. This happens with sync off, and also when GitHub says the new address is public, since step 8 then pushes the branch anyway.
- **PR-062, MINOR, open.** A user's git settings can hide a report from the two history commands. Stands because: With signatures shown, the first file of each signed commit can't be read as a plain status or path. A replace ref hides a report that the push still sends.
- **PR-063, MINOR, open.** A store during a review can send a half-written report for good. Stands because: If the user removes one worktree while another is in review, the store can send a report or `findings.json` before it's finished. The finished version is then never sent.

## Review 2026-12-15T17:42Z

- Verdict: satisfied
- Reviewed: plan.md a0dc228804a6becd1066ffe75e31a3dcce5c0b41, spec.md 9e3c9f5f3e5d6ae8e001943cf202a93f99157b54, .specify/memory/constitution.md absent, design.md 728894c562c5e22e039d9d11147fb0b82927faa7, research.md 56aea0b0d00a78e116624b20f76f9f6e8d1a6732, data-model.md f9debc990c9d47da8183ff0fcca9885600a75dd3, quickstart.md e33e0d3d3025c77c1cf5b7a80675757d7246d4d2, contracts/cli.md a39d2c7c4970dd05ae51e7a8900b1edb59e1fe0c, test-plan.md 3ee80d8c62ec7ab76246e327232cb01fc21780d8, testing-review.md 2d6e224296773b07051169dc6f46b455eed86eb3, docs/architecture/review-report-single-destination.md f4bd8153252bbb239a938454f0a0bd4b30832a9a, docs/architecture/review-report-sync-opt-in.md b70ebd8830ef8e8b7cc133b506aa0835e2a8050b, docs/architecture/security-findings-filing-opt-in.md f45b41c766d23c870564850c157ad86be41d582a, docs/architecture/state-commit-needs-own-repo.md 3372ae121d0cef8253f090406b26f1ac9efc28d4, docs/architecture/finding-records-beside-reports.md bfa1aa83df44ba69853f61570b8b6918e81b8784, docs/architecture/design/1175-review-folders-value.md 13441f8a7da21535a355cefefaee3d9080a18e0e, docs/architecture/design/1175-one-release-check.md d751bf82b9769a1d629a8585666e374ae1b4f71d, docs/architecture/design/1175-reports-join-after-push.md cda0bc7e384cd390dfb7d941edf55c060808d7a6, plan-review.plan.md b51da81d56f3429c5c1c9d20101dfe765df644c8 (base)
- Review type: re-review, limited to the maintainer's decision on one push address
- Open: BLOCKER 0 · MAJOR 1 · MINOR 4 · Fixed since the earlier review: 19
- Detail: /home/pfms/wfctl-specs/1175-security-findings-policy/plan-review.md
- Reason: changed-input

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-040) |
| Requirements and traceability | Outstanding (PR-040, PR-067) |
| Architecture and boundaries | Outstanding (PR-066) |
| Adversarial implementation and verification | Outstanding (PR-064, PR-065) |
| Testing adequacy | Resolved (TR-040 to TR-056 fixed) |
| Security and reliability | Outstanding (PR-064) |

### Findings

- **PR-064, MAJOR, open.** A push address added after step 5 checks the list gets the old reports, since `git push <remote>` reads the list again and steps 7, 8, and 11 don't.
- **PR-065, MINOR, open.** Step 11 doesn't say what happens if the address holds a commit this machine doesn't have, or if the second push is refused too.
- **PR-066, MINOR, open.** The delivery order doesn't wait for the maintainer to accept the new threat model.
- **PR-067, MINOR, open.** `spec.md` SC-003 doesn't allow the new refusal with sync off.
- **PR-040, MINOR, open.** `data-model.md`, `research.md`, and `contracts/cli.md` still state the old rules.
- **Fixed:** PR-023, PR-024, PR-025, PR-031 to PR-034, PR-036, and PR-053 to PR-063, by the revisions to `plan.md` and `test-plan.md` since the earlier review.

## Review 2026-12-15T17:45Z

- Verdict: satisfied
- Reviewed: plan.md 0ae8884bf362e396662068e0614fc4f5fe3ff5ed, spec.md 950286f855e07715ef9225afb4c8a6318d7f44e1, research.md 3ec6edce24b22e929941273e4fdd2e889d1be73f, data-model.md 71200f1b5e2490115e65c629574b752941795751, contracts/cli.md de5a1d912fee8c5ff5b43084f45f2fb24809e1e0, test-plan.md 6053e8cd47580d16fa808efae48e3a7007c9d3f7, testing-review.md fc6b9c788dc9b8d6427205d18a2d53a8ee92d735, plan-review.plan.md a0dc228804a6becd1066ffe75e31a3dcce5c0b41 (base), and the unchanged rows of the section above
- Review type: re-review, limited to the fixes for PR-040 and PR-064 to PR-067
- Open: BLOCKER 0 · MAJOR 0 · MINOR 2 · Fixed since the earlier review: 4
- Detail: /home/pfms/wfctl-specs/1175-security-findings-policy/plan-review.md (since replaced by the next review)
- Reason: correction
- From fixes: 2

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-068) |
| Requirements and traceability | Outstanding (PR-068) |
| Architecture and boundaries | Resolved (PR-066 fixed) |
| Adversarial implementation and verification | Outstanding (PR-065) |
| Testing adequacy | Resolved (every TR finding fixed) |
| Security and reliability | Resolved (PR-064 fixed) |

### Findings

- **PR-065, MINOR, open.** Step 11 can read the wrong repository if git rewrites the push address again.
- **PR-068, MINOR, open.** The planning files leave out a release check that changes its answer.
- **Fixed:** PR-040, PR-064, PR-066, and PR-067.

## Review 2026-12-15T17:53Z

- Verdict: satisfied
- Reviewed: plan.md 0dd59e1fba32608fb43730733e89864f341ec140, spec.md 55c002c342d4b222ed05b62ae08bea1b96ad07fb, .specify/memory/constitution.md absent, design.md 2e2bf063f6dd9dc1fd92be56dab72d3485c93407, research.md 3ec6edce24b22e929941273e4fdd2e889d1be73f, data-model.md 4c749365f741e957d0ef106538380d0fdce56aa6, quickstart.md e33e0d3d3025c77c1cf5b7a80675757d7246d4d2, contracts/cli.md 3049fe341a38c660158b61558f4d9c1ea648277f, test-plan.md 1f6d88e61b1f4d0d156a22b92fcd5c690576126d, testing-review.md f3192dc4c6ab5e001e045a29f3574e744caa5c27, docs/architecture/review-report-single-destination.md fa3c9a2a43cd0339a439a83b224a1c8f572233a2, docs/architecture/review-report-sync-opt-in.md b70ebd8830ef8e8b7cc133b506aa0835e2a8050b, docs/architecture/security-findings-filing-opt-in.md f45b41c766d23c870564850c157ad86be41d582a, docs/architecture/state-commit-needs-own-repo.md 3372ae121d0cef8253f090406b26f1ac9efc28d4, docs/architecture/finding-records-beside-reports.md bfa1aa83df44ba69853f61570b8b6918e81b8784, docs/architecture/design/1175-review-folders-value.md 13441f8a7da21535a355cefefaee3d9080a18e0e, docs/architecture/design/1175-one-release-check.md d751bf82b9769a1d629a8585666e374ae1b4f71d, docs/architecture/design/1175-reports-join-after-push.md 30801cac2bbd2d2643d7c086c5b53e126aef8dea, plan-review.plan.md 0ae8884bf362e396662068e0614fc4f5fe3ff5ed (base)
- Review type: re-review, limited to the maintainer's exact-address correction
- Open: BLOCKER 0 · MAJOR 0 · MINOR 2 · Fixed since the earlier review: 2
- Detail: /home/pfms/wfctl-specs/1175-security-findings-policy/plan-review.md
- Reason: correction
- From fixes: 2

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Resolved (PR-068 fixed) |
| Requirements and traceability | Resolved (PR-068 fixed) |
| Architecture and boundaries | Outstanding (PR-070) |
| Adversarial implementation and verification | Outstanding (PR-069, PR-070) |
| Testing adequacy | Resolved (every TR finding fixed) |
| Security and reliability | Clear |

### Findings

- **PR-069, MINOR, open.** With several push addresses, reading the list again before each one can print "nothing was pushed" after the first push worked. No report is involved.
- **PR-070, MINOR, open.** Moving the tracking branch with `git update-ref` can drop a local commit if the tracking branch is the checked-out branch itself.
- **Fixed:** PR-065 and PR-068.
