# Analyze scan: 1232-maintainer-signs-unreviewed

## Session 2026-12-18

- Verdict: satisfied
- Scanned: spec.md, plan.md, tasks.md — all three present and read
- Findings: 4 · Critical: 0 · Acted on: 4 · Accepted: 0
- Detail: /home/pfms/wfctl-specs/1232-maintainer-signs-unreviewed/checklists/analysis-report.md

### Coverage

| Pass | Status |
| --- | --- |
| A · Duplication | Clear |
| B · Ambiguity | Clear |
| C · Underspecification | Resolved (2 LOW, tasks fixed) |
| D · Constitution alignment | Clear (no constitution file; plan's substituted gates read) |
| E · Coverage gaps | Clear |
| F · Inconsistency | Resolved (1 MEDIUM, 1 HIGH, both fixed) |
| G · Design-record contradiction | Clear (design.md lists none) |
| Requirement-to-task coverage | 100% |

### Findings

- **F, MEDIUM**: spec.md's Validation Strategy listed failing-first and reused cases that disagreed with test-plan.md's Cases table.
  → Fixed: spec.md now points at the test plan's Cases table as the one list of cases and what each must show. Decided against copying the corrected lists into the spec: two lists would drift again, which is how this finding arose.
- **F, HIGH**: the F1 fix changed spec.md, so test-plan.md's spec.md Inputs row no longer matched.
  → Fixed: the row was recomputed to b73ab5d. No obligation changed, since the edit touched only how the spec names the case list.
- **C, LOW**: T005 left C7's test file open between two choices.
  → Fixed: T005 names tests/test_review_cli.py, which holds the other `check reviews` tests.
- **C, LOW**: T011 named no file for C4, and Phase 3's verification glob tests/test_auto_continue*.py matched nothing.
  → Fixed: both name tests/test_hook_auto_continue.py.

### Filing

None. Every finding was fixed.
