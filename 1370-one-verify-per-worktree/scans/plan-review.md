# Plan review scan for #1370

## Review 2026-12-23T14:59Z

- Verdict: satisfied
- Reviewed: plan.md ecfa5ffa0523084f741c82070ff7783500455999, spec.md 3a8c06d663d26c47e51682c452763bed79a6f4ee, design.md 79e46b8dab090f6b35c5d4949663be9066f795f0, docs/architecture/one-verify-per-worktree.md 26da4c727e1cf42591df1e57758878110430e0b9, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, research.md 8c6d7e6df7623282e18f7e803f971e1e839e215f, data-model.md 234c3b1bcdaab7030315a468dda3aa975f0a2361, contracts/messages.md 9c883b2975664f0ffa6e0d55ce9a66f9c32a5c18, quickstart.md c038bf084537557ae4f8f9f3decfa65316076027, agreed-scope.md a2ff245819f452dae066629df0d92869ed735dba, test-plan.md (planned part) ad648be5f89e795ef6459466e2b2fe2926c63097, testing-review.md f0bb8016781e3d3aee150c17d7dc712a3ac7e151, .specify/memory/constitution.md absent
- Review type: full (first review)
- Open: BLOCKER 0 · MAJOR 7 · MINOR 4 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1370-one-verify-per-worktree/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Clear |
| Architecture and boundaries | Outstanding (PR-009) |
| Adversarial implementation and verification | Outstanding (PR-009, PR-010, PR-011) |
| Testing adequacy | Outstanding (PR-001 to PR-008) |
| Security and reliability | Clear |

### Findings

- **PR-001, MAJOR, open.** Carries TR-001. Stands because C2 never checks the kind and record path when a light run came first.
- **PR-002, MAJOR, open.** Carries TR-002. Stands because no case covers a reused process ID, a null start time, or a new holder on the second try.
- **PR-003, MAJOR, open.** Carries TR-003. Stands because O17 and C16 cover only a background verify, and the agreed scope covers any background command.
- **PR-004, MAJOR, open.** Carries TR-004. Stands because C18 and C19 don't show a fault run refusing a held lock or freeing its own.
- **PR-005, MAJOR, open.** Carries TR-005. Stands because C5 is marked as failing before the change, and its behavior already holds today.
- **PR-006, MAJOR, open.** Carries TR-006. Stands because no obligation covers escaping text read from the lock file.
- **PR-007, MINOR, open.** Carries TR-007. Stands because the test plan doesn't say how C3 fails on an assertion.
- **PR-008, MINOR, open.** Carries TR-008. Stands because SC-004 names the warning, and no obligation covers it.
- **PR-009, MAJOR, open.** Stands because the restarted session runs the installed wfctl, which doesn't have the lock.
- **PR-010, MINOR, open.** Stands because the restart exercise can pass without the agent seeing the refusal.
- **PR-011, MINOR, open.** Stands because a failed write can leave a killed run's details in the lock file, so the refusal describes the wrong run.

## Review 2026-12-23T15:23Z

- Verdict: satisfied
- Reviewed: plan.md cfe2b0cb79689d474f337d2f8b67209ff0a97c41, spec.md 3a8c06d663d26c47e51682c452763bed79a6f4ee, design.md 79e46b8dab090f6b35c5d4949663be9066f795f0, docs/architecture/one-verify-per-worktree.md 26da4c727e1cf42591df1e57758878110430e0b9, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, research.md 8c6d7e6df7623282e18f7e803f971e1e839e215f, data-model.md 234c3b1bcdaab7030315a468dda3aa975f0a2361, contracts/messages.md 9c883b2975664f0ffa6e0d55ce9a66f9c32a5c18, quickstart.md 2008a1a175db2b70012861281e624038abf4d1a8, agreed-scope.md a2ff245819f452dae066629df0d92869ed735dba, test-plan.md (planned part) 2252378a960a48ca5b0abf97f27907c6c520c73a, testing-review.md 39321a5ea5fd9f3afe723f6a54a02f93301e7303, .specify/memory/constitution.md absent, plan-review.plan.md ecfa5ffa0523084f741c82070ff7783500455999 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 3 · Fixed since the earlier review: 11
- Detail: /home/pfms/wfctl-specs/1370-one-verify-per-worktree/plan-review.md
- Reason: correction
- From fixes: 0

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Clear |
| Architecture and boundaries | Resolved (PR-009 fixed) |
| Adversarial implementation and verification | Outstanding (PR-014) |
| Testing adequacy | Outstanding (PR-012, PR-013) |
| Security and reliability | Clear |

### Findings

- **PR-012, MINOR, open.** Carries TR-009. Stands because the test plan doesn't say how a second verify's command ends before the change, so five cases could hang instead of failing on an assertion.
- **PR-013, MINOR, open.** Carries TR-010. Stands because C13 needs a child of the command to survive, and the test plan doesn't say so.
- **PR-014, MINOR, open.** Stands because the killed verify check in `quickstart.md` runs bare `wfctl`, which can be the installed copy without the lock.
- **PR-001, MAJOR, fixed.** Fixed because C1 checks the kind, commit, start time, and record path in all four pairings.
- **PR-002, MAJOR, fixed.** Fixed because C20 covers a reused process ID, a null start time, and a new holder on the second try.
- **PR-003, MAJOR, fixed.** Fixed because O17 and C16 cover any background command.
- **PR-004, MAJOR, fixed.** Fixed because C21 and C22 show the refusal and the release.
- **PR-005, MAJOR, fixed.** Fixed because C5's `Fails before` is blank, and C5 runs against a deliberately wrong lock.
- **PR-006, MAJOR, fixed.** Fixed because O21 and C20 cover square brackets and a control character.
- **PR-007, MINOR, fixed.** Fixed because C3 asserts that the message printed before it checks the wording.
- **PR-008, MINOR, fixed.** Fixed because O4 cites SC-004, and C3 covers the warning.
- **PR-009, MAJOR, fixed.** Fixed because `quickstart.md` puts this branch's wfctl first on `PATH` and checks it.
- **PR-010, MINOR, fixed.** Fixed because the exercise runs `/full-verify` while the first run is still going.
- **PR-011, MINOR, fixed.** Fixed because `plan.md §Taking the lock` empties the file before it writes the details.
