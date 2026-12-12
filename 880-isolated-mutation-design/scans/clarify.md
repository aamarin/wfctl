# Clarify scan for #880

## Session 2026-12-06

- Verdict: satisfied
- Scanned: spec.md
- Asked: 3 · Answered: 3 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/880-isolated-mutation-design/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Resolved |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Resolved |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Deferred |

### Findings

- **Edge Cases & Failure Handling**: the spec defined `killed` (a failure) and `invalid` (errors and no failure) but not a run with both.
  Q: A fault makes one selected test fail and another error. Which outcome does wfctl record? → A: `killed`.
  Basis: `fault-outcome-from-test-report.md`, Outcomes 1, defines `killed` as "at least one selected test passed without the fault and reported a test failure with it", which a mixed run meets. Nobody was asked; the run was unattended.
  Decided against **B, `invalid`**: an error elsewhere doesn't undo a failed assertion, so the tests did catch the fault.
  Decided against **C, `inconclusive`**: the run finished and produced a report that settles the question.
- **Non-Functional Quality Attributes**: FR-007 named a time limit without saying what it bounds.
  Q: Does the time limit apply to each test run or to the whole batch? → A: To each run, the baseline and each fault separately.
  Basis: the record's Outcomes 4 says "the run timed out", and `design.md`'s level-1 F6 line reports a timeout against one fault. A per-batch limit would turn one slow fault into inconclusive outcomes for faults that never ran. Nobody was asked.
  Decided against **B, per batch**: one slow fault would decide the outcome of the others.
  Decided against **C, both a per-run and a per-batch limit**: a second limit adds a setting nothing in the issue asks for, and the per-run limit already bounds a batch at the number of faults times the limit.
- **Constraints & Tradeoffs**: FR-002 said "uncommitted changes to tracked files", and the scan checked that this is the intended line rather than an oversight.
  Q: Which uncommitted changes make `fault run` refuse? → A: Only changes to tracked files, staged or not.
  Basis: the outcome names a commit, and a tracked file's change would be missing from the copy without the record saying so. The patch files the agent writes are untracked, so refusing untracked files would refuse every ordinary run. Nobody was asked.
  Decided against **B, tracked and untracked files**: it refuses the run whenever the patch file sits in the worktree, and an untracked file isn't in the commit the record names, so the record stays accurate.
  Decided against **C, no check**: a modified tracked file would make the agent believe it tested code the copy doesn't hold.
- **Domain & Data Model**: the scan checked how long outcome records are kept and found it settled without a question. They sit beside `verify.json` and `reviews/` in the state directory, which nothing prunes.
  No question asked; reported Clear.

### Outstanding

None.

### Deferred

- **Misc / Placeholders**: the default for the time limit, and whether the `faults` key requires one, are left to `/speckit.plan`, which designs the key's shape. Neither changes an outcome the spec states.
