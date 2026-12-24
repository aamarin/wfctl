# Clarify scan: #1370

## Session 2026-12-23

- Verdict: satisfied
- Scanned: spec.md
- Asked: 0 · Answered: 0 · Outstanding: 0 · Deferred: 0
- Detail: /home/pfms/wfctl-specs/1370-one-verify-per-worktree/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Clear |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- No question met the bar. All ten categories were read and found Clear.
- **Edge Cases & Failure Handling**: two cases weren't in the design, and the accepted record settles both, so neither was asked.
  - Ctrl-C ends `wfctl` while a command survives. The record says the lock stays held until the commands wfctl started end, and that only a run that ends normally releases it. FR-005 covers it.
  - The first run finishes while the second is checking it. The record reserves the stopped message for a killed run. FR-012 covers it.
- **Terminology & Consistency**: issue #1370 says the result "will be recorded", and FR-004 forbids that promise. The maintainer's later instruction decides it, and the spec's Assumptions say so.
