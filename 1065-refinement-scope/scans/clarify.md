# Clarify scan

## Session 2026-12-09

- Verdict: satisfied
- Scanned: spec.md
- Asked: 2 · Answered: 2 · Outstanding: 0 · Deferred: 0
- Detail: /home/pfms/wfctl-specs/1065-refinement-scope/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Resolved |
| Misc / Placeholders | Clear |

### Findings

- **Edge Cases & Failure Handling**: the spec didn't say what happens when a caller names an ID that isn't open in the report, such as a finding a later review marked fixed.
  Q: When the caller names an ID the planning agent can't find open in the report, what does the agent do? → A: It says so and fixes nothing for that ID, and never falls back to fixing every open finding.
  Basis: answered by the agent under auto-approve, with no person asked. FR-003 already says silence never means "fix everything", and failure family P2 (a missing input read as success) applies. A fallback to every open finding is the behavior this change removes.
  Decided against **B (fix every open BLOCKER citing the test plan instead)**: it puts a selection rule back in the planning agent, which the record `refinement-fixes-named-findings` moves to the caller.
  Decided against **C (stop the refinement)**: one stale ID would block the named BLOCKERs that are still open, and the next review reports a missed fix anyway.
- **Completion Signals**: SC-001 asked for byte-identical text, but didn't say whether the unrelated findings could cite the same text as the BLOCKER, where FR-004 allows a change.
  Q: In the walkthroughs for SC-001, do the MAJOR and MINOR findings cite different text from the BLOCKER? → A: Yes, separate obligations. The overlapping case is covered by FR-004 in the skill text.
  Basis: answered by the agent under auto-approve, with no person asked. SC-001 has to be checkable, and FR-004 permits changing shared text, so an overlapping fixture would make SC-001 fail on correct behavior.
  Decided against **B (an overlapping fixture as a second walkthrough)**: its expected outcome is "the next review decides", which a walkthrough of the planning agent alone can't observe.
