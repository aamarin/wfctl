# Clarify scan: 1278-acceptance-trace

## Session 2026-12-18

- Verdict: satisfied
- Scanned: spec.md
- Asked: 3 · Answered: 3 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/1278-acceptance-trace/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Resolved |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Resolved |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Deferred |

### Findings

- **Domain & Data Model**: the spec didn't say how coverage treats a test plan whose issue row is the older `issue #<n>` form.
  Q: What does the coverage check do with such a plan? → A: It counts coverage against the agreed scope and skips the identity comparison.
  Basis: derived, unattended run. The plan contract in `test-planning/references/plan-contract.md` (Inputs) tells a plan written before `agreed-scope.md` existed to keep its `issue #<n>` row and not add a second one.
  Decided against **B, report the plan as written against an earlier scope**: the contract forbids the edit `/test-planning` would then have to make, so the check would send the agent to a step that can't clear it.
  Decided against **C, skip coverage for such a plan**: a plan that predates the agreed scope still names criteria, and skipping it hides exactly the gap the check exists for.
- **Integration & External Dependencies**: the spec didn't say whether the stale walkthrough check counts uncommitted edits.
  Q: Does the check count them? → A: No, it compares the `ran at` commit with HEAD only.
  Basis: derived, unattended run. `wfctl/evidence/_pre_open.py` `run_checks` records `dirty` in `pre-open.json`, and the step already treats a result recorded on a dirty tree as stale.
  Decided against **B, include the working tree in the diff**: it reports a second time what pre-open's dirty flag already reports, and an edit the agent is about to commit would flag every walkthrough.
- **Edge Cases & Failure Handling**: the spec didn't say what happens when a `ran at` value isn't a commit git can resolve.
  Q: What does the stale check report? → A: The row is stale, as not in the branch's history.
  Basis: derived, unattended run. Failure family P2 in `test-planning/references/techniques-and-families.md`: a missing input must not read as success.
  Decided against **B, skip the row**: an unreadable commit would then leave the walkthrough reading as current.
  Decided against **C, fail the whole check with an error**: one malformed row would hide every other row's result.

### Outstanding

None.

### Deferred

- **Misc / Placeholders**: the phrase `check-body` looks for in the PR body for a criterion waiting on the maintainer isn't named in the spec. The plan names it, since it is the problem's `subject` field and a choice of wording rather than of behavior.
