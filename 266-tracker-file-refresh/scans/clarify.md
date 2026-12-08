# Clarify scan: 266-tracker-file-refresh

## Session 2026-12-08

- Verdict: satisfied
- Scanned: spec.md
- Asked: 1 · Answered: 1 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/266-tracker-file-refresh/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Resolved |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Clear |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Deferred |

### Findings

- **Domain & Data Model**: once cleanup backs up an edited copy and drops the file's manifest item, nothing records the backup, so the approved line "restored by wfctl uninstall-skills" would be false.
  Q: What does `uninstall-skills` do with that backup? → A: Cleanup keeps a record of the backup alone, and `uninstall-skills` moves it back to its original path (FR-009).
  Basis: the user chose A at the prompt, matching the recommendation that every other backup in `.wf-skills-backup/` is restorable.
  Decided against **B, an untracked backup**: the approved line would have to change, and the backup would be the one file in `.wf-skills-backup/` that no command restores.
  Decided against **C, deleting the backup on uninstall**: it destroys the repository's edit at the moment the user asks to undo wfctl's changes.
- The edge case of an edited copy whose item also carries an earlier backup was answered at specify (FR-010), so it wasn't asked again. Every other category was read and found Clear.

### Outstanding

None.

### Deferred

- **Misc / Placeholders**: how the backup record is marked so a later install and `doctor` skip it (FR-009) is a manifest field choice, and it belongs to the plan.
