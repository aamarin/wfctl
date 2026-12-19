# Clarify scan

## Session 2026-12-18

- Verdict: satisfied
- Scanned: spec.md
- Asked: 3 · Answered: 3 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/434-briefing-length/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Resolved |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Deferred |
| Terminology & Consistency | Clear |
| Completion Signals | Resolved |
| Misc / Placeholders | Clear |

### Findings

- **Functional Scope & Behavior** — the spec didn't say whether this delivery
  has to show that decisions survive a restart and a compaction, which #434's
  acceptance criterion 4 asks for.
  Q: Does this delivery verify restart and compaction recovery? → A: No; #1209
  and #682 own those checks, and this delivery edits #1209's criterion.
  Basis: #1209's body records the maintainer's 2026-12-15 decision to track the
  restart check separately, and #434's body and the 2026-12-14 clarifications
  moved compaction to #682. Answered unattended under auto-approve.
  Decided against **B, run a restart walkthrough here**: the restart hook types
  into a terminal pane and Claude Code asks a person to trust a new folder, so
  an agent can't run it, and #1209 already holds it.
  Decided against **C, drop criterion 4**: the maintainer kept it on the issue,
  and only the maintainer changes the scope.
- **Completion Signals** — the spec didn't say whether the PR closes #434.
  Q: Does this delivery close #434? → A: No; the PR refers to it.
  Basis: #434's "Delivery status (2026-12-15)" says to keep the issue open until
  the remaining agreed behavior is verified or the maintainer changes the
  scope, and criterion 4 waits on #1209.
  Decided against **A, close #434 once C8 and C9 pass**: it would close the
  issue while criterion 4 is still unverified, which the issue rules out.
- **Interaction & UX Flow** and **Edge Cases & Failure Handling** — FR-002 named
  the briefing but not the "Ask" route, where the handoff's first action is
  offered as the default and could itself be an open question.
  Q: Does "asked once" cover the "Ask" route? → A: Yes; FR-002 now holds on
  every route.
  Basis: the issue's pass condition 2 says the outstanding question appears
  once, with no exception by route.
  Decided against **B, leave the Ask route as it is**: it asks "What are we
  working on today?" and offers the open question as the default, so the user
  meets two questions, which is the repeat the issue reports.

### Outstanding

None.

### Deferred

- **Constraints & Tradeoffs** — the live walkthroughs (test plan C8, C9) run
  agent sessions, which cost tokens. The handoff sets a small token budget, and
  the #1207 session asked before its paid runs, so the user approves that cost. Implement is where the runs happen, so the approval is
  asked there, with the number of runs and an estimate.
