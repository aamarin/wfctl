# Plan review scan for #1232

## Review 2026-12-18T15:38Z

- Verdict: unsatisfied
- Reviewed: plan.md 9cfe71bfa55cc547e2a7b2c18cbdff21f8fd8ceb, spec.md 38d99a8679010d1c06f747f7f5973002a2860ffe, .specify/memory/constitution.md absent, design.md 2deb267de65229e388a92a835ed234d4e8aa0f58, docs/architecture/maintainer-signs-unreviewed-commits.md b762459fae86d6e025904f2d950d921929d87be9, research.md 9672da9d9dfee871f35246c6f965e1feb3d6a9f0, data-model.md b779aaf0aa639958455745380f65d9801f35b2c4, contracts/cli.md cb1e004f8209922013a6e60fe3d4566439d20c54, quickstart.md 26feaa0588d3a96af156ff953ffe3d3f3136876f, test-plan.md (planned part) 8b424c14c035f97a78284dbdca31ce982f720abb, testing-review.md cb2faed9fc51b3c468c780ac6dc41c8efabce1b6
- Review type: full (first review)
- Open: BLOCKER 1 · MAJOR 4 · MINOR 9 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1232-maintainer-signs-unreviewed/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-008, PR-012, PR-014) |
| Architecture and boundaries | Outstanding (PR-010, PR-013) |
| Adversarial implementation and verification | Outstanding (PR-009, PR-011) |
| Testing adequacy | Outstanding (PR-001 to PR-007, carried from TR-001 to TR-007) |
| Security and reliability | Clear |

### Findings

- **PR-001, BLOCKER, open.** O17 names case C23, but the C23 row sits in the Obligations table and § Cases ends at C22 (TR-001). Stands because no case shows O17.
- **PR-002, MAJOR, open.** Reused cases C11 and C13 can't pass unchanged once the removed fields and the deleted test file's helpers go (TR-002).
- **PR-003, MAJOR, open.** No case shows the stop when every owing group is capped and a last report has a blocker (TR-003).
- **PR-008, MAJOR, open.** `plan.md` §2 and `research.md` R2 let a group with rounds left run past a capped group's blocker, which changes a decision the issue lists as unchanged.
- **PR-009, MAJOR, open.** The guard reads an agent note only through the state file, so C5 and C6 don't fail before the change as written.
- **PR-004 to PR-007, PR-010 to PR-014, MINOR, open.** Gaps in case detail, removal lists, and spec-to-test-plan agreement, listed in the report.

## Review 2026-12-18T15:46Z

- Verdict: satisfied
- Reviewed: plan.md 3ff928d4612e3aced79176586a0e74bbbcb83c51, spec.md 38d99a8679010d1c06f747f7f5973002a2860ffe, .specify/memory/constitution.md absent, design.md 2deb267de65229e388a92a835ed234d4e8aa0f58, docs/architecture/maintainer-signs-unreviewed-commits.md b762459fae86d6e025904f2d950d921929d87be9, research.md 0d4dcf1505ecb8c2b1c3e2c4c051261dac2794e2, data-model.md f40e9cf208b7bbe82e28f682e3ea2b29fcf56668, contracts/cli.md cb1e004f8209922013a6e60fe3d4566439d20c54, quickstart.md 26feaa0588d3a96af156ff953ffe3d3f3136876f, test-plan.md (planned part) c5a54db1bb64a9b2556eb620b72f3f66759dfcee, testing-review.md 667eba73c807eea1ea359012363e020831607cdd, plan-review.plan.md 9cfe71bfa55cc547e2a7b2c18cbdff21f8fd8ceb (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 2 · Fixed since the earlier review: 13
- Detail: /home/pfms/wfctl-specs/1232-maintainer-signs-unreviewed/plan-review.md
- Reason: correction
- From fixes: 1

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-014) |
| Architecture and boundaries | Resolved (PR-010, PR-013 fixed) |
| Adversarial implementation and verification | Outstanding (PR-015) |
| Testing adequacy | Resolved (PR-001 to PR-007 fixed) |
| Security and reliability | Clear |

### Findings

- **PR-014, MINOR, open.** `spec.md § Validation Strategy` lists failing-first and reused cases that disagree with `test-plan.md § Cases`. Stands because the revision may not edit the spec.
- **PR-015, MINOR, open.** `plan.md §3` doesn't say the `review start` cap line gates on `rounds_left_first` in the mixed state, and the kept line still mentions the agent signing off.
- **PR-001 to PR-013, fixed.** Fixed by the edits to `plan.md` §1 - §3, §6, §7, `research.md` R2, `data-model.md`, and `test-plan.md` cases C5, C6, C8, C9, C11, C13, C15, C22 - C26.

## Review 2026-12-18T15:50Z

- Verdict: satisfied
- Reviewed: plan.md 3ff928d4612e3aced79176586a0e74bbbcb83c51, spec.md b73ab5d75a06e9169b04889928d526e3446a2b04, .specify/memory/constitution.md absent, design.md 2deb267de65229e388a92a835ed234d4e8aa0f58, docs/architecture/maintainer-signs-unreviewed-commits.md b762459fae86d6e025904f2d950d921929d87be9, research.md 0d4dcf1505ecb8c2b1c3e2c4c051261dac2794e2, data-model.md f40e9cf208b7bbe82e28f682e3ea2b29fcf56668, contracts/cli.md cb1e004f8209922013a6e60fe3d4566439d20c54, quickstart.md 26feaa0588d3a96af156ff953ffe3d3f3136876f, test-plan.md (planned part) eea80ae81e46131515762ca15293d944fe7cee74, testing-review.md 03a29a664e5fed10d3d67b3d7b486e98e119fcdd, plan-review.plan.md 3ff928d4612e3aced79176586a0e74bbbcb83c51 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 1 · Fixed since the earlier review: 1
- Detail: /home/pfms/wfctl-specs/1232-maintainer-signs-unreviewed/plan-review.md
- Reason: changed-input
- From fixes: 0

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Resolved (PR-014 fixed) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-015) |
| Testing adequacy | Clear |
| Security and reliability | Clear |

### Findings

- **PR-015, MINOR, open.** `plan.md §3` and `contracts/cli.md` don't name the conditions that gate the `review start` cap line in the mixed state. Stands because the plan text is unchanged; tasks.md T019 gates the line on `rounds_left_first` and drops the sentence about the agent signing off.
- **PR-014, MINOR, fixed.** Fixed by `spec.md § Validation Strategy`, which now defers to the test plan's Cases table.
