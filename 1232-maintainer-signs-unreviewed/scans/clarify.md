# Clarify scan: 1232-maintainer-signs-unreviewed

## Session 2026-12-18

- Verdict: satisfied
- Scanned: spec.md
- Asked: 2 · Answered: 2 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/1232-maintainer-signs-unreviewed/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Resolved |
| Interaction & UX Flow | Resolved |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Clear |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Deferred |
| Misc / Placeholders | Clear |

### Findings

- **Interaction & UX Flow**: the spec said the removed command "reports an unknown command" without saying whether wfctl writes a message for it.
  Q: What does the agent see when it runs the removed `wfctl review agent-sign-off`? → A: wfctl's ordinary unknown-command error (option A).
  Basis: derived unattended from `maintainer-signs-unreviewed-commits.md` Consequences, which says the agent "gets wfctl's unknown-command error", and from the stale-skills path there, where `wfctl doctor` reports the stale skills at the next session start.
  Decided against **B** (keep a hidden `agent-sign-off` command that exits 1 pointing at `wfctl review sign-off`): it keeps a command name the record removes, and pointing the agent at the maintainer's command invites it to run that command, which the guard refuses in auto mode anyway.
  Decided against **C** (a hint in the top-level unknown-command handler for this one name): it adds code for a name nothing ships anymore, and the record already relies on `doctor` to catch stale skills.
- **Domain & Data Model**: the spec said the agent sign-off file is ignored, but not whether wfctl removes or reports a file an older release left behind.
  Q: What happens to a `reviews/agent-sign-off.json` file an older wfctl left in the state folder? → A: wfctl leaves it in place and ignores it (option A).
  Basis: derived unattended from `maintainer-signs-unreviewed-commits.md` Decision ("all ignore ... the `reviews/agent-sign-off.json` file") and design.md, which lists only readers to remove. No PR was open on 2026-12-18, so few such files exist.
  Decided against **B** (delete the file when wfctl next reads the review state): it adds a write to read paths for a file nothing reads, and deleting state under a removal change is harder to review than ignoring it.
  Decided against **C** (have `wfctl doctor` report the file): doctor's remit is drift between what wfctl installed and what it ships, and a leftover state file is neither.

### Outstanding

None.

### Deferred

- **Completion Signals**: whether the attended cap message already lists the unreviewed commits, which FR-006 and the record's E11 rely on. The plan step checks it against `wfctl review start`'s cap message and adds the list if it's missing, since that is a code reading rather than a question for the maintainer.
