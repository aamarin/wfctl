# Clarify scan: 810-pre-open-import-check

## Session 2026-12-04

- Verdict: satisfied
- Scanned: spec.md
- Asked: 2 · Answered: 2 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/810-pre-open-import-check/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Resolved |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Deferred |

### Findings

- **Non-Functional Quality Attributes** — the spec gave no limit on how long
  one run of the import check may take, and the step's existing 5-second
  `TIMEOUT` would apply by default.
  Q: How long may one run of the import check take? → A: 60 seconds, the
  timeout `approve-imports` already uses, and a timeout records an error.
  Basis: the rule check walks the whole tree (0.55s here), and the 5-second
  value is tuned for the guard's single git calls. Taken from the
  recommendation, since nobody answered.
  Decided against **5 seconds, the step's `TIMEOUT`**: a slower machine could
  time out on a check that would pass, and the step would block on an error.
  Decided against **no timeout**: a hung script would hang `wfctl pre-open`
  with no message, which is worse than an error the user can read.
- **Edge Cases & Failure Handling** — FR-005 covered a non-zero exit from the
  `--json` pass, not an exit 0 whose output can't be read.
  Q: What does pre-open do with unreadable `--json` output? → A: It records
  an error naming `import-approval`.
  Basis: FR-005 already treats a pass that can't list the additions as an
  error, and reading it as "no additions" would turn a failure into nothing
  found. Taken from the suggestion, since nobody answered.
  No options offered — short answer.

### Outstanding

None.

### Deferred

- **Misc / Placeholders** — the trunk's script and the branch's script can
  disagree on the domain page's format, so the trunk's copy can fail to parse
  the branch's page. That reads as an `import-rules` problem, the same as CI's
  `review` job reports it, and the wording the agent sees is the plan's to
  check against a real case, not the spec's.
