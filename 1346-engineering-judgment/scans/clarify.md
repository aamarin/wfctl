# Clarify scan: Change the advice after a reassessment fails

## Session 2026-12-23

- Verdict: satisfied
- Scanned: spec.md
- Asked: 1 · Answered: 1 · Outstanding: 0 · Deferred: 0
- Detail: ../spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Resolved |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Resolved |
| Terminology & Consistency | Resolved |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Functional Scope & Behavior** — the draft said what the agent tells the maintainer after a failed reassessment, but not when it has to stop.
  Q: Should the agent stop and ask the maintainer after the first correction that fails following a reassessment? → A: The agent always reports the failure immediately. It stops and asks under five conditions (FR-013), and can make one further correction when four conditions all hold (FR-014).
  Basis: the maintainer's answer in the session on 2026-12-23.
  Decided against **stopping at every first failure**: it would interrupt the maintainer for a small failure the agent can explain and check.
  Decided against **asking only at the second failure**: the maintainer would hear about a failed approach one correction late.

- **Interaction & UX Flow** — the draft didn't say how the agent communicates a failed correction. The scan missed this gap, and the maintainer raised it after the first answer.
  Q: How should the agent communicate a failed correction? → A: With a short progress update when it goes on alone, and a decision brief when it needs the maintainer (FR-019 to FR-023).
  Basis: the maintainer's direction in the session on 2026-12-23.
  No options offered — short answer.

These readings fill gaps in the first answer. The agent chose them, and the maintainer can overrule any of them:

1. A correction fails when it doesn't settle its finding or when it causes another material defect. Without the first half, the further correction could never apply, since a new material defect always stops the agent.
2. If a failure fits neither list, the agent asks.
3. If the further correction fails, the agent asks, and another reassessment doesn't give it a second one.
4. The agent notes the failure in the handoff, so a restarted session doesn't take a second further correction.

The draft also said the maintainer had ruled out any required stop. The maintainer ruled out a mandatory review stage, checklist, and model call, so FR-011 and the design now say that instead.
