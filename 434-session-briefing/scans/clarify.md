# Clarify scan: 434-session-briefing

## Session 2026-12-14

- Verdict: satisfied
- Scanned: spec.md
- Asked: 1 · Answered: 1 · Outstanding: 0 · Deferred: 2
- Detail: /home/pfms/wfctl-specs/434-session-briefing/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Deferred |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Deferred |
| Edge Cases & Failure Handling | Clear |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Functional Scope & Behavior** — the spec followed the design's
  recommendation for a stale handoff, and #1172 leaves the choice open.
  Q: When the handoff hasn't changed since the last stop, does the session
  check its first action against the commits since the stale session started,
  or always ask with that action as the default? → A: A, check, and ask only
  when the agent can't tell.
  Basis: no answer arrived during the run, so the recommendation step 4
  rendered was taken. It rests on the accepted record
  `session-report-names-start-route` and on `design.md`: the stale case is
  mostly an automatic restart with nobody at the prompt, where a question stops
  the run until someone returns, and under auto-approve the auto-continue hook
  can send the agent on and skip the question. The maintainer still holds the
  choice under #1172 and can overrule it at the PR; only the two check rows of
  the route table change.
  Decided against **B (always ask, with the quoted action as the default)**:
  it never acts on an old handoff, but it stops an unattended restart until
  someone returns, and the check route still asks when the agent can't tell.
  Decided against **C (start on the quoted action and only mention the
  warning)**: it repeats the failure #1172 exists to fix, since the session
  can redo committed work.

### Outstanding

None.

### Deferred

- **Domain & Data Model** — the exact names of the `notices` kinds and the
  fields of the `start` key are a contract detail for plan's `contracts/`,
  since the spec fixes what each one holds and not its spelling.
- **Integration & External Dependencies** — whether the auto-continue Stop hook
  lets an ask in the check route end the turn is checked at plan against
  `_auto_continue.py`'s order, since it changes no requirement, only whether
  the ask holds unattended.
