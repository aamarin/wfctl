# Plan review scan for #982

## Review 2026-12-06T01:15Z

- Verdict: satisfied
- Reviewed: plan.md 7934613f91577d5ceeec85dd7f034996c4d9f622, spec.md bb0f140f1b4cd43e71172cc78fbd6a1d37899a75, .specify/memory/constitution.md absent, design.md ab78db1c6fc52079e4e856126b3402a8e79ba5cd, docs/architecture/design/982-state-store-shares-git-basics.md b8cf446f2566501442f8565906db5d7d07f4894c, docs/architecture/state-commit-needs-own-repo.md aa49659b8bd5ca1488c9864092a98a4c3bf75c65, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, research.md c1b052c822ea6d9a2185d5a991d00d3341ef9f77, data-model.md f27e05bd37d977d7083c29afd19ef614f79f8b14, quickstart.md 75aa8ec3d2a7a4bd45762b45659504b80c0b14e1, contracts/cli.md 1c3c97973168c3dd49935414192532c4938f0a35, test-plan.md 6f4f64705e5f8f3d5d933c756ca52c494cf68222, scans/clarify.md bbf28d3ec16c0a3da185ee766981a70d681716c8, checklists/requirements.md a8cbe15a7de5e84948fe6c9052fd1f72ea5cbd81
- Review type: full (no earlier report and no plan copy)
- Open: BLOCKER 0 · MAJOR 2 · MINOR 11 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/982-store-state/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-009) |
| Requirements and traceability | Outstanding (PR-001, PR-005, PR-006) |
| Architecture and boundaries | Outstanding (PR-007, PR-008) |
| Adversarial implementation and verification | Outstanding (PR-002, PR-003, PR-004, PR-010, PR-011, PR-012) |
| Security and reliability | Outstanding (PR-013) |

### Findings

- **PR-001, MAJOR, open.** `spec.md §FR-004` has no correct line for four
  runs that commit nothing this time: no upstream with unpushed commits, an
  offline fetch with nothing to send, and an earlier commit whose push fails
  or conflicts. Stands because `research.md §R3` steps 7 - 8 print
  `up_to_date` or "committed 0 files" there.
- **PR-002, MAJOR, open.** A rebase can stop without a conflict, such as "cannot
  rebase: You have unstaged changes" when a live session writes a tracked file
  during the fetch. Stands because `research.md §R3` maps it to
  `commit_failed` after a commit that worked, and doesn't abort or check the
  abort.
- **PR-003, MINOR, open.** `spec.md §SC-004` bounds the removal at 60 seconds,
  and the plan bounds each network call, which allows 120 seconds in the state
  store alone. No case observes the bound.
- **PR-004, MINOR, open.** `research.md §R3` steps 1 and 7 read any git failure
  as absence, so a "dubious ownership" error prints `not_repo`, and a clone of
  an empty remote prints `no_upstream` and never pushes.
- **PR-005, MINOR, open.** `research.md §R3` gives `push_failed` for a lock met
  by the fetch or push, and `data-model.md` gives `busy`.
- **PR-006, MINOR, open.** `resolve_branch` returns a short sha on a detached
  `HEAD`, so the commit message would name the sha, not `no branch`
  (`spec.md §FR-013`). C29 tests only the helper.
- **PR-007, MINOR, open.** `research.md §R5` leaves the removal helper's catch
  scope unstated, and each obvious choice breaks something: `Exception` lets
  `SystemExit` reach the catch-all, and `BaseException` swallows the test
  guard's `pytest.fail`.
- **PR-008, MINOR, open.** `research.md §R3` leaves three git details to the
  implementer: `--git-path` output is relative to the `-C` folder, how the
  remote and branch are read from the upstream, and the private `_remote_url`
  lookup.
- **PR-009, MINOR, open.** The rename list in `plan.md` and `research.md §R2`
  misses references: five in `tests/test_spec_store.py`, the marker
  description, the conftest docstring, and the guard message's hint.
- **PR-010, MINOR, open.** C13 in `test-plan.md` can't run as written, since the
  conftest guard refuses an http URL before git runs, and it doesn't cover the
  ssh host-key prompt.
- **PR-011, MINOR, open.** C20 covers four of the six exit-1 outcomes, no hook
  case asserts the not-a-repo line, C16 has no `MERGE_HEAD` row, and C30 - C32
  have no place in the plan's structure.
- **PR-012, MINOR, open.** `research.md §R4` is wrong that git's message avoids
  a stale lock: git fails on a stale lock too, so it reads as busy forever, and
  FR-012's line drops git's hint to remove the file.
- **PR-013, MINOR, open.** Saved untracked files go to the remote with no size
  limit, so one file over 100MB blocks every later push, and an untracked
  secret would be pushed. The spec authorizes this, so the review names it as a
  risk.

## Review 2026-12-06T01:28Z

- Verdict: satisfied
- Reviewed: plan.md b46a0ccceb23151aa656bc63ca2d4a870f242afb, spec.md d36d3265191c233dbb1c4f6a3bee7f70e5663c54, .specify/memory/constitution.md absent, design.md ab78db1c6fc52079e4e856126b3402a8e79ba5cd, docs/architecture/design/982-state-store-shares-git-basics.md b8cf446f2566501442f8565906db5d7d07f4894c, docs/architecture/state-commit-needs-own-repo.md aa49659b8bd5ca1488c9864092a98a4c3bf75c65, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, research.md 760987eea8612aa44ec1e5afa264d784b86fa242, data-model.md 7bb82353ceb43a3ca5564863da1cf9bab09d1df4, quickstart.md 75aa8ec3d2a7a4bd45762b45659504b80c0b14e1, contracts/cli.md 1c3c97973168c3dd49935414192532c4938f0a35, test-plan.md 79719aa43316fad625bfe55931e70c7cc2d6df2a, scans/clarify.md bbf28d3ec16c0a3da185ee766981a70d681716c8, checklists/requirements.md a8cbe15a7de5e84948fe6c9052fd1f72ea5cbd81, tasks.md fa594101c736a291c3c13c4bc27cc81faa319ef9, plan-review.plan.md 7934613f91577d5ceeec85dd7f034996c4d9f622 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 6 · Fixed since the earlier review: 13
- Detail: /home/pfms/wfctl-specs/982-store-state/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-019) |
| Requirements and traceability | Outstanding (PR-014, PR-017, PR-018; PR-001, PR-005, PR-006 fixed) |
| Architecture and boundaries | Resolved (PR-007, PR-008 fixed) |
| Adversarial implementation and verification | Outstanding (PR-015, PR-016; PR-002, PR-003, PR-004, PR-010, PR-011, PR-012 fixed) |
| Security and reliability | Resolved (PR-013 fixed) |

### Findings

- **PR-001 to PR-013, fixed.** Fixed by the spec, research, data model, and
  test plan edits made after the first review. PR-009 was confirmed against
  the code with grep.
- **PR-014, MINOR, open.** `research.md §R3` step 7 asks whether anything is
  unpushed before step 8 defines the count, so with no upstream the count, the
  `up_to_date` line's `<upstream>`, and an unborn `HEAD` are undefined.
- **PR-015, MINOR, open.** No case reaches the failed-abort line: in C35's
  scenario git refuses the rebase before starting it, so there's nothing to
  abort. FR-005 doesn't say what the conflict line reads when the abort fails.
- **PR-016, MINOR, open.** The "not a git repository" and lock-message matches
  in `research.md §R3` and §R4 run without `LC_ALL=C`, so a translated git
  reads every non-repository state dir as "couldn't commit".
- **PR-017, MINOR, open.** A failure after the commit, such as `remote
  get-url`, is read as `commit_failed` and prints "couldn't commit" though the
  commit exists.
- **PR-018, MINOR, open.** `contracts/cli.md` wasn't updated for the second
  busy line, the unpushed form, or the failed-abort text.
- **PR-019, MINOR, open.** Three stale references remain: the plan's structure
  comments list only C1 - C29, C33 says "four references", and C12 names a
  "couldn't-reach line" FR-004 no longer has.
