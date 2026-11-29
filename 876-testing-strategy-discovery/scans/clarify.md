## Session 2026-11-28

- Verdict: satisfied
- Scanned: spec.md
- Asked: 3 · Answered: 3 · Outstanding: 0 · Deferred: 1
- Detail: /workspaces/wfctl/wt/876-testing-strategy-discovery/specs/876-testing-strategy-discovery/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Deferred |
| Domain & Data Model | Resolved |
| Interaction & UX Flow | Resolved |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Resolved |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Domain & Data Model**: the design assumed an `inherits` field linking an area policy to the repo-wide policy, but a revised repo-wide policy gets a new name, so a field naming the old one goes stale.
  Q: How does an area policy point at the repo-wide policy it builds on? → A: It carries no field. An area policy builds on whichever repo-wide policy is accepted, and a revision of the repo-wide policy lists each accepted area policy whose `## Relaxes` names a rule the revision changes.
  Basis: the maintainer chose it after asking for each option to be explored. The parser reads frontmatter as a plain key-value map and warns on no unknown key, and accepted records aren't edited.
  Decided against **`inherits: <name>`**: wfctl doesn't read or check the field, and every revision of the repo-wide policy would force a superseding record for each area policy just to update the name.
  Decided against **`inherits: testing-policy`**: the `governs` field already marks an area policy, so a fixed label adds nothing wfctl or a reader uses, and nothing checks it.
- **Interaction & UX Flow**: the notes page tracks an interview status for each area, but the spec didn't say which areas the skill offers an interview for.
  Q: After the repo-wide policy is accepted, which areas does the skill offer an interview for? → A: Only areas where the repository shows one of three reasons: a mistake there is hard to undo, it's a safety check, or the repository already treats it as special. The skill names the reason, and the maintainer can name any other area.
  Basis: the maintainer chose it. A fourth reason, bugs that keep coming back, was dropped after the maintainer asked how it would be tracked. Nothing tracks repeat bugs the same way across repositories, and #871 measures that.
  Decided against **Every context**: wfctl has 7 contexts, so a first run means 7 interviews, and most would end with the repo-wide policy applying.
  Decided against **Only on request**: an area that needs stricter rules gets its own policy only if the maintainer thinks to ask.
- **Edge Cases & Failure Handling**: the spec covered a re-run against an accepted policy but not against one still proposed.
  Q: What does the skill do when it runs again before the maintainer has accepted the policy it drafted? → A: It updates the proposed record in place. It re-reads the repository, the draft, and the notes page, keeps the maintainer's earlier answers without asking again, changes only the parts new evidence or answers affect, and says what it changed and why.
  Basis: the maintainer chose the recommended option, then asked that the update review the whole draft rather than rewrite it. wfctl freezes a record's body only once it's accepted, so a proposed record has nothing to supersede.
  Decided against **Start a new record**: two proposed drafts would wait for approval side by side, and the maintainer would reject one by hand.
  Decided against **Refuse**: the maintainer couldn't fix a draft by running the skill again.
- **Integration & External Dependencies**: the spec listed read access to `/workspaces/pfms` as missing. This session can read it, so the assumption was updated and no question was asked.

### Outstanding

None.

### Deferred

- **Functional Scope & Behavior**: who the "independent reviewer" is in wfctl's exemption, a fresh-context review agent or the maintainer. It's the content of wfctl's own policy, which the skill's interview on wfctl decides and the maintainer accepts (User Story 4), so clarify doesn't settle it ahead of that run. It changes what the policy says, not what the skill does, so it doesn't hold the spec.
