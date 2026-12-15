# Clarify scan: #1175

## Session 2026-12-15

- Verdict: satisfied
- Scanned: spec.md
- Asked: 4 · Answered: 4 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/1175-security-findings-policy/spec.md § Clarifications

The agent answered all four questions, since the maintainer asked it to settle routine engineering choices without them.

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Resolved |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Deferred |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Edge Cases & Failure Handling** — FR-011 kept every report change out of a commit, including a deletion.
  Q: What does the store do when the user deletes an old report? → A: It commits the deletion, and a commit that only deletes reports doesn't count as holding them.
  Basis: a deletion sends no report. In a throwaway repository, git refused to rebase while the deletion was uncommitted, and the same rebase worked once it was committed.
  Decided against **leaving the deletion uncommitted**: every later push fails once the remote moves.
  Decided against **stopping the push on any commit that names a report**: a user cleaning up old reports would be blocked for it.
- **Functional Scope & Behavior** — the spec didn't say what happens outside any project.
  Q: What happens when the store runs outside any project? → A: No project allows sync, so reports stay local.
  Basis: FR-006, which treats an unreadable setting as no.
  Decided against **working out the project from each report's path**: the folder name doesn't say which clone holds that project's main branch.
- **Functional Scope & Behavior** — one project's unpushed report stops another project's store, with no way forward named.
  Q: What does the user do then? → A: The message names the project, and that project's own store can push the commit.
  Basis: FR-010 and FR-012.
  Decided against **checking every project's setting from one store run**: the store would need each project's clone, and the accepted record limits a store to its own project.
- **Interaction & UX Flow** — FR-017 didn't say how often the line about old reports prints.
  Q: How often? → A: On each `wfctl store state` run while sync is off and the repository still tracks this project's reports.
  Basis: `review-report-sync-opt-in` and `session-state-is-re-derived`.
  Decided against **once**: wfctl would have to save that it already told the user.

### Deferred

- **Integration & External Dependencies** — whether a Claude and a Codex reviewer can write to the private folder. It needs a test run, not an answer, so the plan step does it before choosing the file layout.
