## Session 2026-12-18

- Verdict: satisfied
- Scanned: spec.md
- Asked: 2 · Answered: 2 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/1287-workspace-cleanup/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Resolved |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Resolved |
| Edge Cases & Failure Handling | Clear |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Deferred |

### Findings

- **Interaction & UX Flow** — the spec didn't say which worktrees the removal acts on after the user confirms, and the list can change between the listing and the removal, such as an agent starting work.
  Q: Which worktrees does the removal act on once the user confirms? → A: Only the confirmed handles, each checked again before removal (option A).
  Basis: derived under auto-approve from issue #1287's constraint that a worktree with a working agent stays, and from the skill asking once for the list it showed (design.md, Level 1). Nobody answered; the recommendation was taken.
  Decided against **B** (check again and remove every worktree that now qualifies): it could remove a worktree the user was never shown, so the single confirmation wouldn't cover it.
  Decided against **C** (remove the confirmed list without checking again): a worktree whose agent started working after the listing would be removed, which the issue rules out.
- **Integration & External Dependencies** — the spec said a failed spec push keeps the worktree, but not what happens when the spec folder has nowhere to push, such as one that isn't its own Git repository.
  Q: What counts as stored when the layout has nowhere to push? → A: The store's own "nothing to push" answer counts as stored.
  Basis: derived under auto-approve from `wfctl store specs --help`, which exits 0 "when its layout has nowhere to push", and from the removal hook, which already saves such a folder with the unsaved work. Nobody answered; the suggestion was taken.
  No options offered — short answer.

### Outstanding

None.

### Deferred

- **Misc / Placeholders** — the assumption that `workmux remove` needs no prompt with no terminal attached stays in Assumptions. It belongs to the plan's first walkthrough, since only a run of the real tool settles it.
