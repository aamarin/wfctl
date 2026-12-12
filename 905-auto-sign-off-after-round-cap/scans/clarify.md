# Clarify scan: 905-auto-sign-off-after-round-cap

## Session 2026-12-04

- Verdict: satisfied
- Scanned: spec.md
- Asked: 2 · Answered: 2 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/905-auto-sign-off-after-round-cap/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Resolved |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Deferred |

### Findings

- **Edge Cases & Failure Handling** — the spec let the local check sign off over an owing group whose latest round never completed, leaving CI to refuse it.
  Q: If an owing group's latest round started and never completed, does the local check sign off? → A: B, it refuses and stops for the user's sign-off.
  Basis: the record's Consequences says the user signs off in this case, and the failed-check list stops the run when the agent has no work left. The user was not asked; this run answered unattended.
  Decided against **A, sign off locally and let CI refuse**: the agent would open a PR whose `review` check fails, and the user would sign off anyway, one step later.
  Decided against **C, tell the agent to rerun the round**: the round already counts against the cap, so `review start` refuses it, and the instruction would lead into that refusal.
- **Integration & External Dependencies** — FR-014 and record R1 ask `check-body` to report a body that doesn't name the filed issues, and wfctl has no record of which issues were filed.
  Q: How does `check-body` know which issues the agent filed? → A: A, it checks the sign-off line and short sha only, and the skill lists the issues beside it.
  Basis: wfctl can't tell a filed issue number from any other, and a list passed to wfctl is the same self-report the body carries. The user was not asked; this run answered unattended.
  Decided against **B, a `--filed` option on `agent-sign-off` recorded in the state file**: wfctl would check a list the agent wrote against a body the agent wrote, which proves nothing more than the body alone.
  Decided against **C, look up the issues on the tracker by title**: a network read in `check-body`, which reads nothing remote today, for a match on titles the agent chose.
- No other category met the bar; the remaining rows were read and found Clear.

### Outstanding

None.

### Deferred

- **Misc / Placeholders** — which `wfctl issue create` flags the review skill uses to file a finding with the repository's template. It belongs to the plan, which reads the tracker config.
