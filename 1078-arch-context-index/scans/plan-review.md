# Plan review scan for #1078

## Review 2026-12-13T20:23Z

- Verdict: unsatisfied
- Reviewed: plan.md 0919957b8bb66286c8a530f5780bfdbcbe44dd89, spec.md a56d443a4d525dab2263baaafd9195bf8419892c, .specify/memory/constitution.md absent, design.md b8920c0744a4480ade5300cf10b6ad04777295e2, research.md ef5448641071b883809c70fc267cfb2b5a8e0842, data-model.md f39f6f20d1f8b20486fe3e7916ca336d62c0f8bb, quickstart.md 42478db3478c21636ea15295a15646810366e521, contracts/arch-context-index.md 9f9abd95580892b7ea072d333482f0722a76109a, test-plan.md a307e3d70e2452a60ddddb7d10b240cab4337168, testing-review.md 6bedad48542a7d3d0f281202da856a51bb510aba, docs/architecture/session-start-loads-record-index.md 614790a091c35bac9baaeb5aa4179e8a6a648693, docs/architecture/branch-contexts-select-records.md 06dd5c4d9c75c78add625ea1a7ec738b5b37c17c
- Review type: full (no earlier report and no plan copy)
- Open: BLOCKER 1 · MAJOR 6 · MINOR 4 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1078-arch-context-index/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Clear |
| Architecture and boundaries | Outstanding (PR-009) |
| Adversarial implementation and verification | Outstanding (PR-010, PR-011) |
| Testing adequacy | Outstanding (PR-001 to PR-008, carried from TR-001 to TR-008) |
| Security and reliability | Deferred (the feature reads local files and prints text; no trust boundary is touched) |

### Findings

- **PR-001, BLOCKER, open.** TR-001: no case runs `install-skills` and reads the installed `start-session` step 2, which the testing policy requires for a change under `wfctl/agents/`. Stands because the test plan's P11 row cites a walkthrough no case provides.
- **PR-002, MAJOR, open.** TR-002: the order of entries within each group has no obligation or case.
- **PR-003, MAJOR, open.** TR-003: O2 and C1 don't pin the entry's exact shape from the contract.
- **PR-004, MAJOR, open.** TR-004: the "no accepted records" edge case has no `--index` case.
- **PR-005, MAJOR, open.** TR-005: a `governs` field mixing a listed and an unknown context, and an empty `governs:`, have no case.
- **PR-006, MAJOR, open.** TR-006: O13 doesn't state SC-001's threshold.
- **PR-007, MINOR, open.** TR-007: the P1 row says no other check matches text, but C1 and C5 do.
- **PR-008, MINOR, open.** TR-008: a `# ` line inside a fence has no case.
- **PR-009, MAJOR, open.** The plan doesn't say where the command gets the domain page's name list. Under `--all`, `select` receives no names, so passing that through would print every record in full. Stands because `plan.md` names no source for the names.
- **PR-010, MINOR, open.** SC-001's 14,000 target leaves about 250 characters over the measured 13,744, which excludes the lead lines.
- **PR-011, MINOR, open.** The plan doesn't fix how the second lead line wraps or whether entry values are escaped for rich markup.

## Review 2026-12-13T20:28Z

- Verdict: satisfied
- Reviewed: plan.md ce9e658866686df8b279d3810f48a6e108c6425b, plan-review.plan.md 0919957b8bb66286c8a530f5780bfdbcbe44dd89 (base), spec.md a56d443a4d525dab2263baaafd9195bf8419892c, .specify/memory/constitution.md absent, design.md b8920c0744a4480ade5300cf10b6ad04777295e2, research.md ef5448641071b883809c70fc267cfb2b5a8e0842, data-model.md f39f6f20d1f8b20486fe3e7916ca336d62c0f8bb, quickstart.md 42478db3478c21636ea15295a15646810366e521, contracts/arch-context-index.md 9f9abd95580892b7ea072d333482f0722a76109a, test-plan.md eb7c9235ca1068800d9aa99c9ff16cd84d693a14, testing-review.md d041b4e4aa6894ce5eea8cdec9a815c46799cc09, docs/architecture/session-start-loads-record-index.md 614790a091c35bac9baaeb5aa4179e8a6a648693, docs/architecture/branch-contexts-select-records.md 06dd5c4d9c75c78add625ea1a7ec738b5b37c17c
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 6 · MINOR 3 · Fixed since the earlier review: 3
- Detail: /home/pfms/wfctl-specs/1078-arch-context-index/plan-review.md
- Reason: correction
- From fixes: 1

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Clear |
| Architecture and boundaries | Resolved (PR-009 fixed) |
| Adversarial implementation and verification | Outstanding (PR-010) |
| Testing adequacy | Outstanding (PR-002 to PR-008 and PR-012, carried from TR-002 to TR-009) |
| Security and reliability | Deferred (the feature reads local files and prints text; no trust boundary is touched) |

### Findings

- **PR-001, BLOCKER, fixed.** Fixed by O17 and C13 in `test-plan.md`, the `install-skills` walkthrough of `start-session` step 2.
- **PR-009, MAJOR, fixed.** Fixed by `plan.md` § Structure Decision, which says the command reads `_arch.names(root)` itself.
- **PR-011, MINOR, fixed.** Fixed by `plan.md` § Structure Decision, which names `escape` and `soft_wrap=True`.
- **PR-002 to PR-006, MAJOR, open.** TR-002 to TR-006, unchanged: entry order, entry shape, no records, mixed or empty `governs`, and the SC-001 threshold have no case.
- **PR-012, MAJOR, open.** TR-009: escaping and the one-line second lead line have no case. Stands because the fix for PR-011 added plan text no case covers.
- **PR-007, PR-008, PR-010, MINOR, open.** Unchanged from the earlier review.
