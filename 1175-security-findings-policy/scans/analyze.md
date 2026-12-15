# Analyze scan: #1175

## Session 2026-12-15

- Verdict: satisfied
- Scanned: spec.md, plan.md, tasks.md — all three present and read
- Findings: 5 · Critical: 0 · Acted on: 5 · Accepted: 0
- Detail: /home/pfms/wfctl-specs/1175-security-findings-policy/checklists/analysis-report.md

### Coverage

| Pass | Status |
| --- | --- |
| A · Duplication | Clear |
| B · Ambiguity | Clear |
| C · Underspecification | Resolved (1 LOW, fixed) |
| D · Constitution alignment | Clear (no constitution, and the plan's gates pass) |
| E · Coverage gaps | Resolved (2 MEDIUM, fixed) |
| F · Inconsistency | Resolved (1 HIGH and 1 MEDIUM, fixed) |
| G · Design-record contradiction | Clear (3 records read) |
| Requirement-to-task coverage | 100% |

### Findings

- **F, HIGH** — The task list said the plan always wins, while its own points on PR-069 and PR-070 differ from the plan.
  → Fixed: the four points in the introduction of tasks.md win over the plan. Decided against editing plan.md: the maintainer asked not to repeat the whole plan review, and an edit there makes it stale.
- **F, MEDIUM** — plan.md and data-model.md state the folder check, the list of sensitive files, and the parts shared with #1121 as they were before the two branches agreed on changes.
  → Fixed: points 3 and 4 in tasks.md state the new rules, and C70 tests the folder check. Decided against editing the planning files, for the same reason.
- **E, MEDIUM** — The last gate left out `wfctl doctor`.
  → Fixed: T046 runs it.
- **E, MEDIUM** — Some tasks named a case that passes only after a later task.
  → Fixed: T005 and T012 name what they can pass, and each phase's gate needs all of its cases. Decided against moving the cases to later tasks: their tests have to be committed failing first.
- **C, LOW** — The line for an address that refuses a push had no wording, and C70 needs a fixed file name.
  → Fixed: T023 and T039 say what to do.

Design records: 3 listed in design.md
  docs/architecture/design/1175-review-folders-value.md
  docs/architecture/design/1175-one-release-check.md (superseded)
  docs/architecture/design/1175-reports-join-after-push.md
