## Session 2026-12-13

- Verdict: satisfied
- Scanned: spec.md
- Asked: 1 · Answered: 1 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/354-stale-handoff-warning/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Resolved |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Clear |
| Constraints & Tradeoffs | Deferred |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Interaction & UX Flow**: the spec names `wfctl start` as the place the warning prints, and doesn't say whether `wfctl status --session`, which start-session also runs, prints it too.
  Q: Does `wfctl status --session` also print the stale-handoff warning? → A: No, only `wfctl start` (option A).
  Basis: design.md, Recommended Direction, and the existing In Flight check in `wfctl start`. Start-session's step 7 reports every `⚠` that `wfctl start` prints, so the warning already reaches the user. Nobody answered, so the recommendation was taken.
  Decided against **B, both commands print it**: the user would see the same warning twice in one startup report, which #434 is trying to shorten.
  Decided against **C, only `status --session` prints it**: it would split the check from the In Flight check beside it, and `status --session` runs only inside start-session, while `wfctl start` also runs on its own.

### Outstanding

None.

### Deferred

- **Constraints & Tradeoffs**: the hash function and exactly how the restart's section is stripped (from its heading line to the end of the file) are plan-level choices. Plan settles them.
