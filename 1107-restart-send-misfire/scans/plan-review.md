# Plan review scan for #1107

## Review 2026-12-09T21:19Z

- Verdict: satisfied
- Reviewed: plan.md f49d97c8b1ae6e640d4cb2ee91e5ab3bae8716e7, spec.md 53975baff3bbf6b45284984e2991662c105065fc, .specify/memory/constitution.md absent, design.md 30fc795e93875b871cb7c4ed8e2179cea5114f41, docs/architecture/design/1107-restart-checks-end-refusal-first.md 85b7d52d7a4606afa765a9bb1e34482c166cba84, docs/architecture/a-client-attaches-to-a-runtime-it-never-owns.md 4bd8efaf6796023d86609379dfc74735db86ae1b, research.md 8776f5df1e9139b9d7efa66d929f5a3f26a37f85, data-model.md e8f7a31a790b3b87961ddd1e54865b6e5a74be84, quickstart.md 533ec73af0045169f314432213ce606b335d70e1, contracts/restart-notices.md 68292328543f45700b10f60a3a8cce953aec2adf, test-plan.md 3ca2586370df752bcf8cc26cb146eebacf7a4914, testing-review.md 585251bcd8f5e066832c1cff413f70943f14bd15
- Review type: full (no earlier report and no plan copy)
- Open: BLOCKER 0 · MAJOR 8 · MINOR 5 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1107-restart-send-misfire/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-012) |
| Architecture and boundaries | Outstanding (PR-010) |
| Adversarial implementation and verification | Outstanding (PR-011, PR-013) |
| Testing adequacy | Outstanding (PR-001 to PR-009) |
| Security and reliability | Deferred (no trust boundary is touched; the change only declines to send, and `wfctl end` keeps its own refusal) |

### Findings

- **PR-001 to PR-008, MAJOR, open.** These carry TR-001 to TR-008 from
  `testing-review.md`. They stand because the cases named in `test-plan.md`
  don't yet show the outcome each obligation states. For example, C4 compares
  the predicate with itself, and C7 has no expected delivery until C8 runs.
- **PR-009, MINOR, open.** Carries TR-009, and adds
  `tests/test_restart_hook_cli.py` line 340, which still asserts the old `hold`
  string.
- **PR-010, MINOR, open.** The plan's file list leaves out `docs/reference.md`'s
  Stop hook row and `_restart.py`'s docstring about allowed imports.
- **PR-011, MINOR, open.** The plan doesn't say where `end_cmd` gets the holder
  relation, which risks losing today's early exit for `none`.
- **PR-012, MINOR, open.** `design.md` says #1107 closes without User Story 2,
  and the spec's clarification says it is only referenced. The plan follows the
  spec.
- **PR-013, MINOR, open.** If the identity is present but stale, the hook reads
  `other` and holds. The record's fail-safe claim covers only an absent
  identity.

## Review 2026-12-09T21:25Z

- Verdict: satisfied
- Reviewed: plan.md cecbff1c0264d6a7d30009e89e1a82f6ba505352, spec.md 53975baff3bbf6b45284984e2991662c105065fc, .specify/memory/constitution.md absent, design.md 30fc795e93875b871cb7c4ed8e2179cea5114f41, docs/architecture/design/1107-restart-checks-end-refusal-first.md 997597596082b6131066caf6311ba5bfac042645, docs/architecture/a-client-attaches-to-a-runtime-it-never-owns.md 4bd8efaf6796023d86609379dfc74735db86ae1b, research.md 8776f5df1e9139b9d7efa66d929f5a3f26a37f85, data-model.md e8f7a31a790b3b87961ddd1e54865b6e5a74be84, quickstart.md 533ec73af0045169f314432213ce606b335d70e1, contracts/restart-notices.md 68292328543f45700b10f60a3a8cce953aec2adf, test-plan.md b9e34be578241555738791c9a7715d10c6c9f5e5, testing-review.md 16bb21e5cb2f829be84f0adc8b928f6800fea535, plan-review.plan.md f49d97c8b1ae6e640d4cb2ee91e5ab3bae8716e7 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 1 · MINOR 5 · Fixed since the earlier review: 11
- Detail: /home/pfms/wfctl-specs/1107-restart-send-misfire/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-012) |
| Architecture and boundaries | Resolved (PR-010 fixed) |
| Adversarial implementation and verification | Outstanding (PR-013; PR-011 fixed) |
| Testing adequacy | Outstanding (PR-014 to PR-017; PR-001 to PR-009 fixed) |
| Security and reliability | Deferred (no trust boundary is touched; the change only declines to send, and `wfctl end` keeps its own refusal) |

### Findings

- **PR-001 to PR-009, fixed.** Fixed by the refined `test-plan.md`, since the
  testing review marks TR-001 to TR-009 fixed.
- **PR-010, MINOR, fixed.** Fixed by `plan.md` § Source Code, which lists
  `docs/reference.md` and the `_restart.py` docstring.
- **PR-011, MINOR, fixed.** Fixed by `plan.md`, which keeps `end_cmd`'s early
  `session_started` exit before `end_refuses`.
- **PR-012, MINOR, open.** `design.md` still says #1107 closes without User
  Story 2, where the spec says the PR references it.
- **PR-013, MINOR, open.** The record cites C9 for the stale-identity bet, and
  C9 can't tell a stale identity from a correct one.
- **PR-014, MAJOR, open.** Carries TR-010. `run_hook` returns before any notice
  when the branch has no state folder, and no source says what that case shows.
- **PR-015, MINOR, open.** Carries TR-011. C7 is marked as failing before the
  change, but its assertions pass on today's sender.
- **PR-016, MINOR, open.** Carries TR-012. O13's exception list leaves out the
  hook's `git rev-parse` call.
- **PR-017, MINOR, open.** Carries TR-013. C4 has no row for a recorded holder
  with no identity.
