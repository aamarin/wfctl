# Clarify scan: 891-accept-marks-superseded

## Session 2026-12-01

- Verdict: satisfied
- Scanned: spec.md
- Asked: 2 · Answered: 2 · Outstanding: 0 · Deferred: 1
- Detail: /workspaces/wfctl-specs/891-accept-marks-superseded/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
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

- **Domain & Data Model** — story 2 refused an accepted `old` with no `status`
  line, but `parse_record` reads a missing, unknown, or unreadable status as an
  empty one, so that record can never also be accepted and the scenario was
  unreachable.
  Q: What does the accept do when `old`'s status can't be read? → A: It refuses
  with nothing written and prints `supersedes 'old', which has no status wfctl
  can read`.
  Basis: `parse_record` in `wfctl/arch/_records.py` collapses all three cases to
  `status=""`, so one message names what wfctl can tell, and refusing keeps the
  two records from disagreeing.
  Decided against **Leave `old` alone with an ℹ line**: a record wfctl can't read
  may still be the decision in force, so accepting the revision beside it leaves
  two in force with nothing marking either.
  Decided against **Refuse only a missing status line**: wfctl can't tell a
  missing line from an unknown value or an unreadable file once the record is
  parsed, so the narrower rule needs a second parser.
- **Functional Scope & Behavior** — the spec didn't say what happens when `old`
  is accepted but amended and waiting to be accepted again.
  Q: What does the accept do then? → A: It marks `old` superseded like any
  accepted record.
  Basis: `old`'s status is `accepted`, so it's in force, and the revision
  replaces it whether or not the amendment was agreed. `needs_reaccept` reads
  only the last `Log` line, so it's false once the superseded line is appended.
  Decided against **Refuse until `old` is accepted again**: the maintainer would
  have to agree to an amendment of a record they're about to replace.
  Decided against **Leave `old` alone with an ℹ line**: both records would stay
  in force, which is the problem #891 fixes.

### Outstanding

None.

### Deferred

- **Misc / Placeholders** — the order of the supersedes refusals among the
  revision's other refusals under the `✗ new cannot be accepted yet.` header.
  It's output layout with no behavior attached, so plan settles it.
