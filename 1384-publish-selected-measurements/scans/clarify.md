# Clarify scan

## Session 2026-12-28

- Verdict: satisfied
- Scanned: spec.md
- Asked: 3 · Answered: 3 · Outstanding: 0 · Deferred: 0
- Detail: /home/pfms/wfctl-specs/1384-publish-selected-measurements/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Resolved |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Integration & External Dependencies**: the spec didn't say which commands send a measurement.
  Q: When does wfctl send a measurement to the private repository? → A: At each removal, and through `wfctl store measurements`.
  Basis: `removal-preserves-measurement` names those two. The agent derived this answer, and nobody was asked.
  Decided against **every time wfctl measures**: a review or a session end would then wait on the network, and the next sync sends everything anyway.
- **Functional Scope & Behavior**: currently, measuring creates the spec folder, so a cleanup treats a missing one as a failure.
  Q: What does a removal do when the branch has no spec folder? → A: It saves the measurement, and there's nothing else to store.
  Basis: `removal-preserves-measurement` says every removal measures the branch. The agent derived this answer.
  Decided against **keep the worktree**: `wfctl cleanup` could then never remove a branch with no spec.
- **Edge Cases & Failure Handling**: a worktree with a detached HEAD has no branch name to measure.
  Q: What does a removal do when no branch is checked out? → A: It says so and goes ahead.
  Basis: `wfctl measure` works on a branch, so there was never a measurement to lose. The agent derived this answer.
  Decided against **keep the worktree**: no command could then make the removal pass.
