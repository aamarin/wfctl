## Session 2026-12-01

- Verdict: satisfied
- Scanned: spec.md
- Asked: 4 · Answered: 4 · Outstanding: 0 · Deferred: 0
- Detail: /workspaces/wfctl-specs/877-test-planning/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Resolved |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Resolved |
| Misc / Placeholders | Clear |

### Findings

- **Edge Cases & Failure Handling**: FR-013 said decompose assigns every
  obligation, and nothing said what happens when no sub-feature delivers one.
  Q: What does decompose do with an obligation that no sub-feature delivers?
  → A: Decompose stops and lists it under `Escalations`, and the maintainer
  decides.
  Basis: Nobody answered, so this is the recommended option. SC-005 requires
  every obligation to be assigned, and `test-plan-in-spec-folder.md` says the
  agent shouldn't supply what no source states. The edge cases and FR-013 now
  say so.
  Decided against **B, assign it to the last sub-feature**: the obligation
  would look delivered while the decomposition left its scope out.
  Decided against **C, leave it unassigned with a warning**: SC-005 would fail,
  and a warning doesn't stop the work.
- **Domain & Data Model**: FR-004 allowed an "accepted risk" disposition with
  who accepted it, but didn't say who may accept.
  Q: Who may give an obligation the "accepted risk" disposition?
  → A: Only a person, named in the row with where they accepted it.
  Basis: Nobody answered, so this is the recommended option.
  `testing-policy.md` says the agent shouldn't judge its own exemption claim,
  since it would be grading its own work, and the same reason applies to a
  risk. FR-004 and the edge cases now say so.
  Decided against **B, the planning agent with a reason**: the agent would
  approve the gap in its own plan.
  Decided against **C, the assessor**: the assessor is plan review, another
  agent, and accepting a risk is a decision the maintainer makes.
- **Functional Scope & Behavior**: FR-002 recorded the depth but didn't say how
  it's chosen.
  Q: How is the plan's depth chosen?
  → A: The testing policy's exemption decides an exemption claim, the spec
  route gets a full plan, and the no-spec route gets a light one. A plan may go
  deeper, but never shallower.
  Basis: Nobody answered, so this is the recommended option. The three cases in
  `design.md` map onto the two routes, and `testing-policy.md`'s Exemptions
  section names the only case with no behavioral test. FR-002 now says so.
  Decided against **B, the agent judges the risk freely**: two runs could pick
  different depths for the same change, and nobody could check either one.
  Decided against **C, always a full plan**: a typo fix would carry an empty
  full plan, which #877's "proportionate obligations" rules out.
- **Completion Signals**: FR-012 added two analyze findings with no severity,
  and analyze sorts its report by severity.
  Q: At what severity does analyze report the two new findings?
  → A: HIGH for both.
  Basis: Nobody answered, so this is the recommended option. Analyze's table
  puts "implementation task missing verification path" at HIGH, which is what
  an obligation with no task is. A mismatched input stops implement anyway, so
  CRITICAL adds nothing. FR-012 now says so.
  Decided against **B, CRITICAL for both**: analyze keeps CRITICAL for a
  missing core artifact or a constitution violation, and neither finding is
  one.
  Decided against **C, MEDIUM for the input mismatch**: implement stops on the
  mismatch, so a MEDIUM rating would understate it.

Every other category was read and found Clear. `wfctl issue view 877` printed
the same blob id on two runs, so the issue's identity is stable when nobody
edits the issue.

### Outstanding

None.

### Deferred

None.
