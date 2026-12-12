# Clarify scan: 1090-issue-svg-attach

## Session 2026-12-09

- Verdict: satisfied
- Scanned: spec.md
- Asked: 3 · Answered: 3 · Outstanding: 0 · Deferred: 2
- Detail: /home/pfms/wfctl-specs/1090-issue-svg-attach/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Resolved |
| Non-Functional Quality Attributes | Deferred |
| Integration & External Dependencies | Resolved |
| Edge Cases & Failure Handling | Clear |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Integration & External Dependencies**: "an image type the tracker renders" named no types, so the check in FR-003 couldn't be tested.
  Q: Which file types can be attached? → A: SVG, PNG, GIF, and JPEG; video is refused.
  Basis: GitHub's attachment docs list these four image types, `gh help issue create` says video has no alt text, and FR-003 requires alt text. Derived unattended.
  Decided against **A: SVG only**: the issue is about SVG, but a screenshot is a legitimate drawing in an issue, and the check would refuse it with no reason the tracker shares.
  Decided against **C: everything gh accepts, video included**: video can't carry alt text, so it fails FR-003 by construction.
- **Functional Scope & Behavior**: the spec didn't say whether one command attaches one drawing or several.
  Q: How many drawings does one command attach? → A: One, with more attached by a second `wfctl issue attach`.
  Basis: `design.md` states every command with one file, and the issue format has one Visualization section. Derived unattended.
  Decided against **B: a repeatable `--attach '<file>#<alt>'`, as `gh` spells it**: it adds a second way to give alt text that breaks on a `#` in the path, and per-file partial outcomes for a case the issue format rarely needs.
  Decided against **C: repeatable `--attach` and `--alt`, paired by position**: an order slip pairs each drawing with the other's alt text and nothing reports it.
- **Interaction & UX Flow**: FR-008's retry needs the body with the local reference, and the spec didn't say where it comes from.
  Q: Does the agent have to pass the body file to `attach`? → A: No, `--body-file` is optional, and wfctl reads the current body without it.
  Basis: a session restarted after a failed attach may no longer have the body file, and the issue body still holds the reference. Derived unattended.
  Decided against **A: always required**: a restarted session without the file couldn't retry.
  Decided against **C: never taken, always read from the tracker**: `edit --attach` already has the new body in hand, and reading the old one back is a race with the edit.

### Outstanding

None.

### Deferred

- **Non-Functional Quality Attributes**: how long an upload may run before wfctl reports `timeout`. Plan sets the value from the backend's existing timeouts, since it's a tuning choice and no reader of the spec decides it.
- **Integration & External Dependencies**: where wfctl writes the temporary body file so the body's relative reference resolves. This is an implementation detail for plan.
