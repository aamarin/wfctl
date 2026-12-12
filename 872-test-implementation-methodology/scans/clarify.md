# Clarify scan

## Session 2026-12-04

- Verdict: satisfied
- Scanned: spec.md
- Asked: 5 · Answered: 5 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/872-test-implementation-methodology/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Resolved |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Deferred |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Resolved |
| Terminology & Consistency | Resolved |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Functional Scope & Behavior**: the spec didn't say whether the gap analysis reads the changed code or the whole repository.
  Q: Which coverage does the gap analysis read? → A: The changed code; the repository-wide figure is CI's.
  Basis: #623's completion table ("Prefer branch and changed-code diagnostics"), and `testing-policy.md`, which reports coverage in CI without a threshold.
  Decided against **B, the whole repository**: an agent reading the repository-wide figure would add tests to unrelated code to move a number, which the issue rules out ("without duplicating tests or chasing a percentage").
  Decided against **C, both, with the repository figure as a check**: it brings back the percentage the methodology dropped, by another route.
- **Constraints & Tradeoffs**: line or branch coverage wasn't stated.
  Q: Line or branch coverage? → A: Branch where the tool supports it, line otherwise, and the row says which.
  Basis: #623's completion table prefers branch diagnostics, and consuming repositories' tools differ, which the issue names ("tooling differences").
  Decided against **B, line coverage only**: it misses the untaken side of a decision on a line that ran, which is the gap the analysis exists to find.
  Decided against **C, branch coverage required**: some repositories' tools have none, and the guidance would then fail in them.
- **Terminology & Consistency**: the issue names unit, integration, system, and end-to-end, and the plan contract has four different levels.
  Q: Which test levels can a case name? → A: The plan contract's four, with "system" recorded as `end-to-end`.
  Basis: `plan-contract.md`'s `Level` field, which #877 shipped; a second vocabulary would split the plan and its evidence.
  Decided against **B, add `system` to the contract**: it changes #877's contract for a distinction no wfctl case has needed, and the craft reference can still describe system tests.
- **Domain & Data Model**: the spec required a failing commit for "each new case", which a test of preserved behavior can't meet.
  Q: Which cases need a failing commit? → A: Every new case for added or fixed behavior; a case for preserved behavior says why it can't fail before.
  Basis: `testing-policy.md` ("A change that alters behavior commits a failing test before the code that makes it pass"), which covers altered behavior only.
  Decided against **B, every new case**: it would force a contrived failure for a characterization test, and the evidence would then be false.
  Decided against **C, only cases marked `Fails before`**: the plan marks regressions only, and a new feature's cases would then need no evidence, which the policy does require.
- **Edge Cases & Failure Handling**: the spec didn't say when the section is written, and a restarted session needs to know what was done.
  Q: When does the agent write the `Implementation` section? → A: Row by row as each test is committed, complete before the completion record.
  Basis: the implement wrapper's completion record section, which closes the step against the tree at that point, and AGENTS.md's note that a pane can restart mid-session.
  Decided against **B, once at the end**: a restart partway loses which tests already have failing commits.

### Deferred

- **Non-Functional Quality Attributes**: execution time and parallel safety. #942 owns parallel runs, and the craft reference only asks for tests that are independent of order and shared state. Plan has nothing more to decide here.
