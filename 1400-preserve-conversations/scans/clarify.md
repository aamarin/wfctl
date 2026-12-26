# Clarify scan: Preserve agent conversations

## Session 2026-12-26

- Verdict: satisfied
- Scanned: spec.md
- Asked: 2 · Answered: 2 · Outstanding: 0 · Deferred: 1
- Detail: spec.md § Clarifications

The maintainer also settled four points in the same reply without being asked. They're listed under Findings.

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Resolved |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Resolved |
| Integration & External Dependencies | Deferred |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Resolved |
| Terminology & Consistency | Clear |
| Completion Signals | Resolved |
| Misc / Placeholders | Clear |

### Findings

- **Functional Scope & Behavior** — nothing said whether a Codex or Copilot session stops a removal.
  Q: Should an unsupported CLI's session stop a worktree removal? → A: No, it gets one short warning.
  Basis: the maintainer's reply on 2026-12-26.
  Decided against **stopping the removal**: wfctl can't save those conversations, so the user would have to accept a loss every time.
- **Edge Cases & Failure Handling** — "still being written" was judged only by whether the file grew during the save, which misses an open session that's idle.
  Q: What has to be true before a removal deletes a conversation inside the worktree? → A: The session has ended and its final copy passed the check, or the user accepted the loss.
  Basis: the maintainer's reply on 2026-12-26, and Claude Code's documentation for `claude agents --json`.
  No options offered — short answer.
- **Domain & Data Model** — the policy and each CLI's facts weren't separated.
  Q: Who decides the result of a removal? → A: One shared policy, from three facts each integration reports.
  Basis: the maintainer's reply on 2026-12-26.
  No options offered — short answer.
- **Constraints & Tradeoffs** — the default retention was provisional.
  Q: What's the default? → A: 90 days, configurable, revisited through #1038.
  Basis: the maintainer's reply on 2026-12-26, with the evidence's limits in `evidence-requirements.md`.
  No options offered — short answer.
- **Completion Signals** — no issue tracked the second-machine criteria.
  Q: Which work covers them? → A: #1406, and #1400 stays open until its own criteria are met.
  Basis: the maintainer's reply on 2026-12-26.
  No options offered — short answer.
- **Edge Cases & Failure Handling** — nothing said how a removal treats a session with no CLI recorded.
  Q: Does it stop the removal? → A: No, it warns and shows as Unknown.
  Basis: `removal-keeps-last-evidence` applies the rule only to a session wfctl recorded as a supported CLI. The agent chose this, and the maintainer accepted the record with it.
  No options offered — short answer.
- **Non-Functional Quality Attributes** — nothing said how much time saving may add to a session start (E4).
  Q: What's the limit? → A: At most 2 seconds, as an upper bound and not a target. What's left stays listed and is retried, and the removal and state deletion checks don't change.
  Basis: the maintainer's reply on 2026-12-26.
  No options offered — short answer.

### Deferred

- **Integration & External Dependencies** — what Bob Shell reports about location, activity, and exports. Only the paid live check can answer it (E2), and the policy treats each one as Unknown until then.
