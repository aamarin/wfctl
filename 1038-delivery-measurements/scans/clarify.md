# Clarify scan

## Session 2026-12-21

- Verdict: satisfied
- Scanned: spec.md
- Asked: 1 · Answered: 1 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/1038-delivery-measurements/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Resolved |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Clear |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Deferred |

### Findings

- **Domain & Data Model**: FR-014 kept rework and review performance under the same ownership marks, but didn't say whether the ownership block gives a range for dispositions, and the first test plan draft assumed one.
  Q: Does the ownership block give a possible range for dispositions as well as for reviews, rounds, and findings? → A: No. Confirmed disposition counts leave out unknown rounds, and the findings range covers what those rounds might add.
  Basis: derived from `design.md`, "What the summary says", which lists ranges for reviews, rounds, and findings only. The maintainer wasn't asked, since the design settles it.
  Decided against **B, a range for each disposition**: it adds a field nobody decided, and the findings range already bounds the unknown rounds.
  Decided against **C, counting an unknown round's dispositions as confirmed when the round's findings were applied on this branch**: an applied finding is a timing or commit signal, which the accepted record says never confirms a round.

### Outstanding

None.

### Deferred

- **Misc / Placeholders**: the ownership block's field names and the reason codes for an unknown are plan-level choices. The plan step names them, and the spec fixes only `unknown-ownership`.
