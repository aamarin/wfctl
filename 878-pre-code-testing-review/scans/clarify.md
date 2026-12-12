# Clarify scan for #878

## Session 2026-12-06

- Verdict: satisfied
- Scanned: spec.md
- Asked: 3 · Answered: 3 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/878-pre-code-testing-review/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Resolved |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Deferred (the exact grant for the planned part command is a plan-level choice) |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Functional Scope & Behavior**: the spec said "the reviewer" writes `Assessment` without saying which findings it lists on the spec route, where two reviewers can report a test plan gap.
  Q: On the spec route, which findings does `Assessment` list? → A: each open `TR` finding and each open `PR` finding that cites `test-plan.md` and carries no `TR` ID, written by the `/plan-review` reviewer after both reviews.
  Basis: `commands/plan-review.md` §5.6 already writes `Assessment` from plan review findings that cite the test plan, and a gap either reviewer finds is a gap. Derived unattended.
  Decided against **A** (the open `TR` findings alone): a test plan gap the plan review's verification lens finds would then be missing from `Assessment`.
  Decided against **C** (the plan review method stops reading the test plan): it narrows an existing review, and FR-021 keeps the method as it is.
- **Edge Cases & Failure Handling**: the spec said a no-spec change stops on an open BLOCKER, but not what keeps it stopped after a session restart.
  Q: What keeps the stop in place after a restart? → A: `Assessment` keeps reading `gaps` with the BLOCKER listed, and step 4 doesn't go on while that holds and the planned part still matches.
  Basis: the verdict is already written to the plan on disk, and a restarted session reads the plan at step 4. Derived unattended.
  Decided against **B** (`wfctl report-block`): that command records an outward action the host refused, and a plan finding isn't one.
  Decided against **C** (the planning agent adds the finding to `Escalations`): the planning agent would be writing the reviewer's conclusion into its own plan.
- **Integration & External Dependencies**: the spec didn't say how the testing review counts against the plan review cap.
  Q: Does the testing review spend its own plan review round? → A: no, one `/plan-review` run is one round.
  Basis: `pre-code-testing-review.md` rules out a parallel approval process, and a second cap would be one. Derived unattended.
  Decided against **B** (a separate cap for the testing review): it adds a second limit for one plan.

### Deferred

- **Constraints & Tradeoffs**: which `allowed-tools` grant runs the planned part command without allowing an in-place edit. FR-020 states the requirement, and the plan chooses the grant.
