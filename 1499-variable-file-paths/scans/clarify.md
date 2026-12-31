# Clarify scan for #1499

## Session 2026-12-30

- Verdict: satisfied
- Scanned: spec.md
- Asked: 0 · Answered: 0 · Outstanding: 0 · Deferred: 0
- Detail: /home/pfms/wfctl-specs/1499-variable-file-paths/spec.md § Clarifications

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
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

No question met the bar for asking. Every category above was read, and one was settled from the sources:

- **Edge Cases & Failure Handling** - "fixed file name" didn't say which characters count, so a name with a space or `=` was unclear.
  Q: Which characters can follow the variable? → A: a slash, letters, digits, and `_ . @ % + , : -`. Anything else is treated as it is today.
  Basis: the trial behind the accepted record's figures used this set, so the 26 cleared commands and the forms that stay refused were measured with it. Treating the rest as today can only refuse more, never less.
  Decided against **every character the shell reads as plain text**: it was never measured, and each added character needs its own check in bash and zsh.
