# Clarify scan for #1212

## Session 2026-12-15

- Verdict: satisfied
- Scanned: spec.md
- Asked: 0 · Answered: 0 · Outstanding: 0 · Deferred: 2
- Detail: /home/pfms/wfctl-specs/1212-isolate-shared-state/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Deferred |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Deferred |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Resolved |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

No question was put to the user. The accepted records settle both findings.

- **Functional Scope & Behavior**: FR-002 kept all state from reaching another
  branch, and FR-006 called a reused name a different branch. Read together, a
  new branch would also lose the old handoff and history, which no record decides.
  Q: Does a reused name also lose the old handoff, events, and review history? → A: No, only the two approvals.
  Basis: `approvals-carry-branch-id.md` limits the ID to auto-approve and a
  sign-off's extra rounds. Under Considered, it turns down naming the state folder
  after the ID, since that moves every branch's state to fix two values.
  No options offered — short answer.
- **Terminology & Consistency**: FR-010 said a sign-off covers its commits without
  an ID, and FR-016 said one at the top of a shared folder counts for no branch.
  Q: Does a sign-off at the top of the folder still cover its commits? → A: No.
  Basis: `state-folder-per-branch.md` says old state never grants anything, and
  that the user signs off again after upgrading.
  No options offered — short answer.

### Deferred

- **Non-Functional Quality Attributes**: how much time the branch ID lookup may
  add to the Stop hook. The design record times it before and after the change, so
  the plan sets the limit.
- **Edge Cases & Failure Handling**: what happens when two worktrees write to
  git's settings at the same moment. FR-011 covers a failed save, and the plan
  decides whether to retry first.
