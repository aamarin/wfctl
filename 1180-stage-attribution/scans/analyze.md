# Analyze scan for #1180

## Session 2026-12-14

- Verdict: satisfied
- Scanned: spec.md, plan.md, tasks.md — all three present and read
- Findings: 4 · Critical: 0 · Acted on: 0 · Accepted: 4
- Detail: /home/pfms/wfctl-specs/1180-stage-attribution/checklists/analysis-report.md

### Coverage

| Pass | Status |
| --- | --- |
| A · Duplication | Clear |
| B · Ambiguity | Clear |
| C · Underspecification | Clear |
| D · Constitution alignment | Deferred (no constitution) |
| E · Coverage gaps | Outstanding (1 MEDIUM) |
| F · Inconsistency | Outstanding (1 MEDIUM, 2 LOW) |
| G · Design-record contradiction | Clear (3 records read) |
| Requirement-to-task coverage | 96% |

### Findings

- **F · Inconsistency, MEDIUM** — FR-006 gives `implementation` to `implement` or a declared step, and plan.md gives it to any step that isn't built in, since the records don't list declared steps.
  → Accepted: the plan settles a case FR-006 leaves open, and editing spec.md now would make the reviewed test plan stale.
    Not filed: an edit to this feature's own spec, owed before the PR opens and listed in the handoff.
- **F · Inconsistency, LOW** — data-model.md's `windows` ends a never-completed run's window at any review start or step event, and plan.md ends it at a same-group run start, a sign-off, or a `start` or `resume`.
  → Accepted: data-model.md is outside the three artifacts this step edits, and T010 and T022 follow the plan.
    Not filed: an edit to this feature's own data model, owed before the PR opens and listed in the handoff.
- **E · Coverage gaps, MEDIUM** — FR-016, the task-count rule, has no task.
  → Accepted: FR-016 is conditional on `step-events-carry-task-counts`, which waits on the maintainer (test plan E1).
    Not filed: it is #1180's own acceptance criterion 1, held for the maintainer.
- **F · Inconsistency, LOW** — tasks T014, T015, T035, and T036 are stricter than the cases C22, C29, C11, and C26 they cite.
  → Accepted: the tasks carry the corrected version of open testing findings TR-027, TR-028, and TR-031, and test-plan.md is outside the three artifacts.
    Not filed: a refinement of this feature's own test plan, owed at its next run.

### Filing

- **The spec, data model, and test plan lag the plan** — F1, F2, F3. Not filed: all three files are this feature's own planning artifacts, corrected on this branch before the PR.
- **Rule 8 waits on the maintainer** — E1. Not filed: tracked as #1180 acceptance criterion 1 and test plan escalation E1.
