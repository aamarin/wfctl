# Clarify scan

## Session 2026-12-03

- Verdict: satisfied
- Scanned: spec.md
- Asked: 2 · Answered: 2 · Outstanding: 0 · Deferred: 1
- Detail: /Users/andremarin/Development/wfctl-specs/945-final-review-group/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Resolved |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Deferred |

### Findings

- **Edge Cases & Failure Handling**: the spec didn't say what lets the other groups start when the first group can't run, such as when the CodeRabbit CLI isn't installed or its hourly limit is used up.
  Q: What releases the refusal in `review start` when the first group can't run? → A: A person's sign-off on a branch commit, which also counts as the first group's one review.
  Basis: the user chose it in the specify session.
  Decided against **removing the `when` key from the trunk**: it takes a merge to the trunk to unblock one branch.
  Decided against **skipping the wait when the first group can't run**: it hands the agent a way around the order, since the agent can leave the first group unable to run.
- **Interaction & UX Flow**: `AGENTS.md` says `security` and `code` always run first, which contradicts a first group.
  Q: Where does the first group sit in the run order? → A: At the front, ahead of `security` and `code` (option A).
  Basis: the user chose A after seeing both orders drawn.
  Decided against **B, `security` and `code` keep the front**: the agent would follow the list, meet the refusal on `security`, and have to start the first group out of order, which ends in the same order after a wasted step.

### Deferred

- **Misc / Placeholders**: the exact wording of the `check config` findings for a second first group and for a bad `when` value is left to the plan, since it doesn't change behavior or tests beyond what FR-002 states.
