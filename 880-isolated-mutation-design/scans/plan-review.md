# Plan review scan for #880

## Review 2026-12-06T19:22Z

- Verdict: satisfied
- Reviewed: plan.md 32e04e838d1f48cf5d20800a928e41508d843b34, spec.md b3424f37dca6894a6b522c5b227c173efd2b5db6, .specify/memory/constitution.md absent, design.md 744adf281f5e44d422eea650152879ddd6ce37fd, docs/architecture/design/880-fault-copy-is-shared-clone.md ec8aefb3d8b1d1babba2bdfd5a157e3c29d48d52, docs/architecture/fault-outcome-from-test-report.md b90fe9cf2a71491527006a90df5a4b4b4980b157, docs/architecture/review-commands-from-trunk.md 77b7d956c380586da3628c528124d538660d62aa, docs/architecture/wfctl-runs-the-verification.md 737e16e5908bbf17a961af5a8099e731a9707f8e, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, docs/architecture/contexts-are-packages.md ea2417c58f3a66d5876039016768e3656040a9c4, docs/architecture/a-rule-is-expressed-as-a-check.md 81e9a7d67301935f73a6e3b97c9b06284310879f, research.md f7a6563ed7f4a64780e6c19b71e63a14ad91f529, data-model.md 42dd1974aa46453abdded1a8e4e2fdd41a628b50, contracts/cli.md aeaab0ff6ac057b39e77d0a802d27157c64db148, quickstart.md 11f63fe846d8f466ad79cab69bae2c2f9686f622, test-plan.md ee5d75c4e2c0ede5111eec2de287e4a1deb7df8e, scans/clarify.md 2b948ccc5bf410d0e88360e84b566c4c9b065d6e
- Review type: full (no earlier report)
- Open: BLOCKER 0 · MAJOR 6 · MINOR 7 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/880-isolated-mutation-design/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-004) |
| Requirements and traceability | Outstanding (PR-006, PR-007) |
| Architecture and boundaries | Outstanding (PR-001) |
| Adversarial implementation and verification | Outstanding (PR-002, PR-005, PR-009, PR-010, PR-011, PR-012) |
| Security and reliability | Outstanding (PR-003, PR-008, PR-013) |

### Findings

- **PR-001, MAJOR, open.** The plan doesn't say how the copy is reset between faults, and the level-3 record's `git clean -fdx -e <venv>` names a venv the `faults` key has no field for. Stands because rebuilding the venv per fault breaks SC-004 and hard-coding `.venv` ties wfctl to Python.
- **PR-002, MAJOR, open.** No artifact says where the JUnit report is written or that it's fresh per run. Stands because a stale baseline report could be read for a fault that writes none, reading as `survived`.
- **PR-003, MAJOR, open.** `start_new_session=True` takes the test command out of wfctl's process group, and the lock holds only wfctl's PID. Stands because a killed wfctl leaves the test command running unbounded while the next run re-clones under it.
- **PR-004, MINOR, open.** The copy's path is `faults/work/<run>/` in the level-3 record and `faults/work/` in data-model.md and research R1.
- **PR-005, MAJOR, open.** The plan doesn't state the `git apply` strip level, and `mutmut show` writes bare paths with function-relative hunks. Stands because a replayed mutant fails under `-p1` and the replay FR-017 documents is unverified.
- **PR-006, MAJOR, open.** SC-005 says a fault can be rerun from the record alone, and the record stores only the patch's path and hash.
- **PR-007, MINOR, open.** A probe has no baseline, so a test already failing in its selection reads as a candidate finding.
- **PR-008, MINOR, open.** Taking over a stale lock isn't atomic, and PID reuse can make a stale lock look live with no command to clear it.
- **PR-009, MINOR, open.** R9's scratch-clone walkthrough reads `origin/main` before local `main`, so C21 and C24 would hit the missing-key refusal.
- **PR-010, MINOR, open.** The contract has no refusal line for a trunk that can't be found or a trunk `wfctl.json` that isn't valid JSON.
- **PR-011, MINOR, open.** The test plan has no case for the branch-differs warning, a probe recorded `invalid` or `inconclusive` from its run, a missing report with exit 0, or an unreadable patch file.
- **PR-012, MINOR, open.** The test ID is undefined, since pytest's report has `classname` and `name` and no file path.
- **PR-013, MINOR, open.** The unchanged-tests rule covers only the test patterns, so a fault can edit test configuration such as `pyproject.toml`'s pytest section.

## Review 2026-12-06T19:30Z

- Verdict: satisfied
- Reviewed: plan.md 16680661bb2c295e4a459cdf5595233e62e37c0a, spec.md b3424f37dca6894a6b522c5b227c173efd2b5db6, .specify/memory/constitution.md absent, design.md 744adf281f5e44d422eea650152879ddd6ce37fd, docs/architecture/design/880-fault-copy-is-shared-clone.md 393ab54c43f0051c4bc86ffaea1f8e23ed8aa5e2, docs/architecture/fault-outcome-from-test-report.md b90fe9cf2a71491527006a90df5a4b4b4980b157, docs/architecture/review-commands-from-trunk.md 77b7d956c380586da3628c528124d538660d62aa, docs/architecture/wfctl-runs-the-verification.md 737e16e5908bbf17a961af5a8099e731a9707f8e, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, docs/architecture/contexts-are-packages.md ea2417c58f3a66d5876039016768e3656040a9c4, docs/architecture/a-rule-is-expressed-as-a-check.md 81e9a7d67301935f73a6e3b97c9b06284310879f, research.md aec79c665c2b8cec2c9b712930801478f4c159cb, data-model.md c6217914e8840e0f6723baf1d8c6c75ad6d77f45, contracts/cli.md ab0af857c5befc77cc92717b6adec97b88198fa4, quickstart.md 636e5b583e8c3f02e941573e68465a32af14504e, test-plan.md 20e62de04b1ffd6d96424a25a98b4b18045aa601, scans/clarify.md 2b948ccc5bf410d0e88360e84b566c4c9b065d6e, plan-review.plan.md 32e04e838d1f48cf5d20800a928e41508d843b34 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 3 · MINOR 5 · Fixed since the earlier review: 12
- Detail: /home/pfms/wfctl-specs/880-isolated-mutation-design/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-020; PR-004 fixed) |
| Requirements and traceability | Outstanding (PR-015, PR-018, PR-019; PR-006, PR-007 fixed) |
| Architecture and boundaries | Resolved (PR-001 fixed) |
| Adversarial implementation and verification | Outstanding (PR-014; PR-002, PR-005, PR-009, PR-010, PR-011, PR-012 fixed) |
| Security and reliability | Outstanding (PR-008, PR-016, PR-017; PR-003, PR-013 fixed) |

### Findings

- **PR-014, MAJOR, open.** The reset keeps ignored files, so `__pycache__` survives between faults. Stands because CPython accepts a `.pyc` whose whole-second mtime and size match, so a same-size mutant restored within a second runs the previous fault's bytecode.
- **PR-015, MAJOR, open.** A run stopped by a signal deletes its lock in `finally` without writing `inconclusive` for the faults it reserved. Stands because those faults then vanish from `fault list`, against FR-009 and US2 scenario 1, and nothing says how the next ID is chosen.
- **PR-016, MAJOR, open.** After a hard kill, the next run sends SIGKILL to the lock's `child_pgid` with no check that the group is still the one wfctl started. Stands because a group ID can be reused by an unrelated process group after a reboot.
- **PR-008, MINOR, open.** The PID-reuse half is fixed, and the rename takeover is still a race. Stands because `os.rename` moves whatever sits at `run.lock`, including a lock another run has just written.
- **PR-017, MINOR, open.** The liveness check compares `ps -o lstart=` output. Stands because that text depends on locale and time zone.
- **PR-018, MINOR, open.** Probe classification is left as "the same rules", which assume a baseline. Stands because a probe that ran no test would record `passed`, and an added test that errors has no stated outcome.
- **PR-019, MINOR, open.** The plan's order of work and test file list stop at C28. Stands because C29 to C41 aren't placed, and the test plan's level notes omit C31, C32, C34, C38, C40, and C41.
- **PR-020, MINOR, open.** Contract refusal 7's example text doesn't match the reason `_read_config_at` returns.
- **PR-001 to PR-007 and PR-009 to PR-013, fixed.** Fixed by research R1 to R12, data-model.md, contracts/cli.md, quickstart.md, test-plan.md, and the level-3 record, as the plan's findings table lists.

## Review 2026-12-06T19:42Z

- Verdict: satisfied
- Reviewed: plan.md 1e657f6bf3b8c96773ea24c130017363e8da93c4, spec.md b3424f37dca6894a6b522c5b227c173efd2b5db6, .specify/memory/constitution.md absent, design.md 744adf281f5e44d422eea650152879ddd6ce37fd, docs/architecture/design/880-fault-copy-is-shared-clone.md 393ab54c43f0051c4bc86ffaea1f8e23ed8aa5e2, docs/architecture/fault-outcome-from-test-report.md b90fe9cf2a71491527006a90df5a4b4b4980b157, docs/architecture/review-commands-from-trunk.md 77b7d956c380586da3628c528124d538660d62aa, docs/architecture/wfctl-runs-the-verification.md 737e16e5908bbf17a961af5a8099e731a9707f8e, docs/architecture/testing-policy.md 2bd8277a1e642a19b5527aa39453c201d38ba3f1, docs/architecture/contexts-are-packages.md ea2417c58f3a66d5876039016768e3656040a9c4, docs/architecture/a-rule-is-expressed-as-a-check.md 81e9a7d67301935f73a6e3b97c9b06284310879f, research.md fcfc72698a410111f58c0963c39b07d75a359dc9, data-model.md 65aa7b112531b62316fc2ec700575889d08b5dd7, contracts/cli.md 4729385751a44ab66bb20d2c55863474594b4fa9, quickstart.md 636e5b583e8c3f02e941573e68465a32af14504e, test-plan.md eb1456071789d2a4e43f699fe67794a332c94aee, scans/clarify.md 2b948ccc5bf410d0e88360e84b566c4c9b065d6e, plan-review.plan.md 16680661bb2c295e4a459cdf5595233e62e37c0a (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 2 · MINOR 6 · Fixed since the earlier review: 8
- Detail: /home/pfms/wfctl-specs/880-isolated-mutation-design/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-028; PR-020 fixed) |
| Requirements and traceability | Outstanding (PR-022; PR-015, PR-018, PR-019 fixed) |
| Architecture and boundaries | Outstanding (PR-027) |
| Adversarial implementation and verification | Outstanding (PR-021, PR-024, PR-025; PR-014 fixed) |
| Security and reliability | Outstanding (PR-023, PR-026; PR-008, PR-016, PR-017 fixed) |

### Findings

- **PR-021, MAJOR, open.** R10's mtime clock starts at copy time and ignores the wall clock. Stands because build outputs made during the baseline carry later mtimes, so `make` or `cargo` sees a fault's source as older than its output and skips the rebuild.
- **PR-022, MAJOR, open.** After a hard kill, the next run writes `inconclusive` records from lock content that has no test selection, patch, or command. Stands because the read-back rule lists a record missing a field as unreadable, against FR-011, SC-005, and US2 scenario 1.
- **PR-023, MINOR, open.** Reservations can still be lost: the `finally` empties the lock unconditionally, the rewrite has a truncate-then-write window, unparseable leftover content is unhandled, and the next-ID rule ignores `F<n>.patch`.
- **PR-024, MINOR, open.** When a leftover leader has exited, nothing carries its group ID and copy forward, the `⚠` text isn't in the contract, C34 expects a `⚠` R5 doesn't print, and a command that exits before `ps` runs is unhandled.
- **PR-025, MINOR, open.** C16 still describes PID-based liveness, and C10 doesn't name SIGKILL.
- **PR-026, MINOR, open.** `fault list`'s brief shared lock can make a starting run refuse and name an empty holder, and a refusing run reads the content unlocked.
- **PR-027, MINOR, open.** The level-2 record still runs a `mutmut show` diff and gives probes "the same rules", and the level-3 record still describes liveness by process existence and has no mtime step.
- **PR-028, MINOR, open.** Small inconsistencies: data-model.md's `run.lock` lifetime and a stray table header, C24 and C25 unplaced, the `C1 - C19` file range, `fcntl` missing from Technical Context, and quickstart's probe selecting a whole test file.
- **PR-008, PR-014 to PR-020, fixed.** Fixed by research R5, R6, R10, and R12, contracts/cli.md, plan.md's order of work, and test-plan.md O30 to O33, as the plan's second findings table lists.
