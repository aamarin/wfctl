# Plan review scan for #354

## Review 2026-12-13T20:27Z

- Verdict: satisfied
- Reviewed: plan.md 2132492cc50d2ad5064a26ee52f1aee9f69e2280, spec.md 0435e5f105e999ac4dbe0e21cce243045754bb85, .specify/memory/constitution.md absent, design.md c64689af2450e2b174764e6e62ff114d33e9fc6a, docs/architecture/design/354-end-records-the-handoff-hash.md e2d3b4f6c7b6c7aba177d6db949439029c9ba4f2, research.md d669df811f3387242c736cef799337d87886d67a, data-model.md 8e024f7b463d7c1bb19e646026b7899eaeb12c40, quickstart.md f447e074add4b52197e98c5b064baa065e90c006, contracts/cli.md bbcb2513a244b2f5f64ed6c5ff9307592216a9a5, test-plan.md e99449475bdccc2431be5ffe87431a0dce123f19, testing-review.md 31d26475537a812cb7ef2247c04b16eb59d95233
- Review type: full (no plan copy from an earlier review)
- Open: BLOCKER 0 · MAJOR 5 · MINOR 8 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/354-stale-handoff-warning/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-012, PR-013) |
| Architecture and boundaries | Outstanding (PR-010) |
| Adversarial implementation and verification | Outstanding (PR-011) |
| Testing adequacy | Outstanding (PR-001 to PR-009) |
| Security and reliability | Deferred (no trust boundary is touched; the change adds a warning and two event fields) |

### Findings

- **PR-001 to PR-005, MAJOR, open.** Carried from TR-001 to TR-005: no case pins FR-004's wording or the line's order, C13 doesn't run `/start-session`, no case has two stops on this branch, C6 covers only a missing hash, and C14 doesn't pin `end`'s whole output. Each stands on the test-plan.md rows the testing review cites.
- **PR-006 to PR-009, MINOR, open.** Carried from TR-006 to TR-009: C3 needs a `notify-action` event after the stop, the Policy sentence overstates which cases fail first, starting logs are unstated, and no reused case shows the amend is unchanged.
- **PR-010, MINOR, open.** `plan.md` § Structure Decision has `_restart.py` import the heading from `_session.py` with no placement, and a module-level import would load more on every hook run.
- **PR-011, MINOR, open.** `design.md`'s three assumptions to validate aren't recorded as checked in the plan.
- **PR-012, MINOR, open.** An empty handoff has no stated reading in `data-model.md`.
- **PR-013, MINOR, open.** A second `end` over an unfilled scaffold records `summary_written` false, so the stale line prints beside the In Flight warning, against design.md state 4.

## Review 2026-12-13T20:34Z

- Verdict: satisfied
- Reviewed: plan.md e704ffd359882c9d9b1084dae3f2512e308ec686, spec.md 068131ce564a4a9492b7c4de4e76bb6e6c0eed01, .specify/memory/constitution.md absent, design.md c64689af2450e2b174764e6e62ff114d33e9fc6a, docs/architecture/design/354-end-records-the-handoff-hash.md e2d3b4f6c7b6c7aba177d6db949439029c9ba4f2, research.md d669df811f3387242c736cef799337d87886d67a, data-model.md 3779a6ad2457a30d6691932b89a17f649e03a566, quickstart.md f5438f2b0c03736bfe5e1b8a59517a2b22c3f98f, contracts/cli.md bbcb2513a244b2f5f64ed6c5ff9307592216a9a5, test-plan.md 6d4b465efe77fe400f79ba18870adabebac60460, testing-review.md 318382bf55b9ace597839bb3587f4dbeebe7db99, plan-review.plan.md 2132492cc50d2ad5064a26ee52f1aee9f69e2280 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 0 · Fixed since the earlier review: 13
- Detail: /home/pfms/wfctl-specs/354-stale-handoff-warning/plan-review.md
- Reason: correction
- From fixes: 0

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Resolved (PR-012, PR-013 fixed) |
| Architecture and boundaries | Resolved (PR-010 fixed) |
| Adversarial implementation and verification | Resolved (PR-011 fixed) |
| Testing adequacy | Resolved (PR-001 to PR-009 fixed) |
| Security and reliability | Deferred (no trust boundary is touched; the change adds a warning and two event fields) |

### Findings

- **PR-001 to PR-009, fixed.** Fixed by the refined test plan, which testing-review.md now rates adequate with TR-001 to TR-011 fixed.
- **PR-010, MINOR, fixed.** Fixed by `plan.md` § Structure Decision, which puts the import inside `amend_summary_for_late_events`.
- **PR-011, MINOR, fixed.** Fixed by `plan.md` § Assumptions checked.
- **PR-012, MINOR, fixed.** Fixed by `data-model.md` § Staleness condition 5, FR-005, and US2 scenario 5.
- **PR-013, MINOR, fixed.** Fixed by `data-model.md` § Staleness condition 6, FR-005, and US2 scenario 6.
