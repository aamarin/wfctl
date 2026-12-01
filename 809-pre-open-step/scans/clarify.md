# Clarify scan: 809-pre-open-step

## Session 2026-11-30

- Verdict: satisfied
- Scanned: spec.md
- Asked: 3 · Answered: 3 · Outstanding: 0 · Deferred: 1
- Detail: /Users/andremarin/Development/wfctl-specs/809-pre-open-step/spec.md § Clarifications

Auto-approve was on, and the user told the session to answer the gates under it
and carry on. Each answer below is the recommendation step 4 computed, with its
basis.

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Resolved |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Deferred |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Resolved |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Terminology & Consistency, Domain & Data Model** — the spec used "result"
  for both the pre-open result file and each item in it.
  Q: What is one item a pre-open check finds called? → A: A problem, with a
  kind of "to fix" or "needs a person"; the file stays the pre-open result.
  Basis: the domain page reserves "record" and "verdict", and `check-body`
  already calls its own output lines findings.
  Decided against **finding**: it collides with `check-body`'s findings, which
  report on the PR body, so one word would name two outputs side by side.
  Decided against **result**: it keeps the collision the question was about.
- **Edge Cases & Failure Handling** — a pre-open result taken before wfctl
  shipped a new check would still read done.
  Q: When wfctl ships a check an existing pre-open result didn't run, does the
  step still read done? → A: No; the pre-open result names each check that
  ran, and the step reads stale when the shipped list holds one it doesn't
  name.
  Basis: User Story 5, with #810 and #811 each adding a check.
  Decided against **leave it done until the next commit**: a branch checked
  before an upgrade could open its PR without the new check ever running, and
  the step exists to stop that.
  Decided against **a version number for the check list**: it reads the same
  fact less directly, and someone has to remember to bump it on every added
  check.
- **Functional Scope & Behavior** — the spec didn't say whether a branch that
  recorded "no spec" gets the step.
  Q: Does the step apply to a branch that recorded "no spec"? → A: Yes, the
  same as `review`.
  Basis: `679-no-spec-skips-spec-rows.md` keeps `review` out of the skipped
  rows, and the guard runs the record checks on every branch.
  Decided against **skip it on a "no spec" branch**: those branches still go
  through review fixes, and the guard still refuses on the same checks, so
  skipping it only moves the refusal back to `gh pr create`.

### Outstanding

None.

### Deferred

- **Non-Functional Quality Attributes** — no time budget for `wfctl pre-open`.
  The two shipped checks are the git reads the guard already runs under its
  own timeout, so the plan sets the timeout, and #810 measures its script.
