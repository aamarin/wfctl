# Clarify scan: review panel minimum

## Session 2026-12-30

- Verdict: satisfied
- Scanned: spec.md
- Asked: 0 · Answered: 0 · Outstanding: 0 · Deferred: 0
- Detail: /home/pfms/wfctl-specs/1488-review-panel-minimum/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Functional Scope & Behavior**: the spec could be read as saying the hash proves what a reviewer did.
  Q: Does the saved copy show that reviewers followed the rubric? → A: No. It shows the instructions the run was given.
  Basis: the maintainer said so in chat on 2026-12-30, before this scan.
  No options offered — short answer.
- **Edge Cases & Failure Handling**: the record covers a rubric that differs, and doesn't say what a missing one means.
  Q: What happens when the worktree has no copy of the rubric? → A: It counts as different, with the warning.
  Basis: the record's rule that `review start` warns when the worktree's rubric differs. One rule needs no special case.
  Decided against **no warning**: a branch that deletes a rubric would then print less than a branch that edits it.
  Decided against **refusing**: the trusted copy is still there, so the review can run as intended.
- **Edge Cases & Failure Handling**: the record says a missing required reviewer stops the review, and doesn't say which message comes first.
  Q: Does it matter when nothing is left to review, or at the round limit? → A: No. Today's message prints.
  Basis: no run would start in either case, and a sign-off is already the answer at the limit.
  Decided against **checking the program first**: a group with nothing to review would fail for a reason that doesn't affect it.

- **Edge Cases & Failure Handling**: the record doesn't say what a branch gets when its `wfctl.json` leaves out a group `main` lists.
  Q: What runs? → A: `main`'s panel. wfctl warns and records it only if the branch removed the group.
  Basis: the maintainer decided this in chat on 2026-12-30, after the agent first proposed no warning in either case.
  Decided against **wfctl's default plus what's missing**: a branch cut before `main` added a model would be warned about a request it never made.

No question met the bar for asking the maintainer. The last three answers began as the agent's. The maintainer approved the first two on 2026-12-30 and changed the third.
