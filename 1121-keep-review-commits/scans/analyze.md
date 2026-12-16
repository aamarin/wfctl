# Analyze scan for #1121

## Session 2026-12-15

- Verdict: satisfied
- Scanned: spec.md, plan.md, tasks.md — all three present and read
- Findings: 5 · Critical: 0 · Acted on: 5 · Accepted: 0
- Detail: /home/pfms/wfctl-specs/1121-keep-review-commits/checklists/analysis-report.md

### Coverage

| Pass | Status |
| --- | --- |
| A · Duplication | Clear |
| B · Ambiguity | Clear |
| C · Underspecification | Resolved (1 MEDIUM, 1 LOW, tasks fixed) |
| D · Constitution alignment | Clear (no constitution) |
| E · Coverage gaps | Clear |
| F · Inconsistency | Resolved (1 HIGH, 2 MEDIUM, tasks fixed) |
| G · Design-record contradiction | Clear (1 record read) |
| Requirement-to-task coverage | 100% |

### Findings

- **F · Inconsistency, HIGH** — The tasks added `is_review_bundle` in either merge order. The plan ships it with #1175 if this branch merges first, since nothing here would call it.
  → Fixed: T026 and T027 now add it only if #1175 has merged. Decided against adding it anyway: it would be an export no code calls.
- **F · Inconsistency, MEDIUM** — The plan's constraints say not to edit `_state_store.py`, and its section on keeping bundles outside the state repository gives one line there to the branch that merges second.
  → Fixed: T027 says that line is the only change to the store. Decided against editing `plan.md`: an edit there owes another full plan review, which the maintainer ruled out, and the plan's later section already settles it.
- **F · Inconsistency, MEDIUM** — The plan says the writer function also takes the file's name. The one #1175 built takes only the folder.
  → Fixed: T004 names the difference. In a throwaway repository, Git refused a folder that holds a tracked file, as the plan requires. Decided against changing the shared function: both give the same answer.
- **C · Underspecification, MEDIUM** — Several tasks were verified with cases that also read the list, which T015 writes.
  → Fixed: Each task now names what it can verify, and T015 runs the rest. T015 also says to hold the lock until the list is written. Decided against merging the four tasks: smaller steps are easier to review.
- **C · Underspecification, LOW** — The task didn't say whether the cases call the module or the removal hook, which changes in T016.
  → Fixed: The cases call `keep_review_heads`, and C1 also runs through the hook. Decided against running every case through the hook: that would leave every case failing until T016.

### Filing

Nothing to file.

### Deferred

None.
