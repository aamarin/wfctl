# Clarify scan: #893

## Session 2026-12-01

- Verdict: satisfied
- Scanned: spec.md
- Asked: 2 · Answered: 2 · Outstanding: 0 · Deferred: 1
- Detail: /workspaces/wfctl-specs/893-testing-strategy-outside-wfctl/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Resolved |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Deferred |
| Misc / Placeholders | Clear |

### Findings

- **Domain & Data Model**: the spec said "a reviewer the repository names"
  without saying which evidence counts as naming one.
  Q: Which repository evidence counts as naming a second reviewer? → A: A
  second person in `CODEOWNERS` counts with no confirmation. A review group
  counts only once the maintainer confirms it validates exemption claims, and
  an unattended run never assumes that.
  Basis: unattended run, the recommended option. `CODEOWNERS` names people who
  review each change, so a second person there sees every exemption claim at
  the PR. A review group in `wfctl.json` names what it reviews, which isn't
  necessarily exemption claims, and design.md rejects an agent group as the
  default validator. pfms has neither, so its run takes the maintainer
  fallback either way.
  Decided against **B, only an explicit statement that someone validates
  exemption claims**: no repository the skill has met states that, so every
  run would fall back to the maintainer, including one with a second code
  owner who reviews every PR.
  Decided against **C, any review group in `wfctl.json` counts**: an agent
  group would then confirm another agent's classification with no person
  involved, which design.md's case 3 rejects.
- **Edge Cases & Failure Handling**: the spec said no file outranks another,
  but an accepted record carries a maintainer's agreement, which a README
  doesn't.
  Q: When an accepted record and another file give different answers to the
  same question, does the record win? → A: No. It's a conflict like any other,
  and the maintainer answers it, or it becomes an open decision.
  Basis: unattended run, the recommended option. design.md rejects ranking
  files for case 2, and an accepted record can be out of date the same as any
  other file, since the maintainer may have changed the rule elsewhere without
  writing a superseding record. Asking costs one question per conflict.
  Decided against **B, the accepted record wins and the other file is cited as
  out of date**: a record accepted before a later decision would silently
  override it, and the maintainer would never see the disagreement.

### Outstanding

None.

### Deferred

- **Completion Signals**: SC-001 asks for zero permission prompts in the pfms
  rerun, but this session can't observe another session's prompts. How the
  rerun proves case 4 is a plan question, since it depends on how the rerun is
  started.
