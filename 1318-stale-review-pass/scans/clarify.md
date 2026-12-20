## Session 2026-12-19

- Verdict: satisfied
- Scanned: spec.md
- Asked: 0 · Answered: 0 · Outstanding: 0 · Deferred: 0
- Detail: /home/pfms/wfctl-specs/1318-stale-review-pass/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Resolved |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Resolved |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Edge Cases & Failure Handling** (also Terminology & Consistency, since "newest main commit" named one commit) — FR-004 assumed one merge base between the head and `origin/<default branch>`, and a head that carries another merged branch can have two.
  Q: Which merge base must the rules commit contain? → A: All of them (`git merge-base --all`).
  Basis: the accepted record's E3, which requires a run with rules older than the head's `main` to fail. Decided by the agent as a routine call within that record.
  Decided against **the one commit `git merge-base` prints**: it picks one of several, so obsolete rules could pass.
  Decided against **first-parent history of `origin/<default branch>`**: it adds history walking to find what checking every merge base already covers.
- **Integration & External Dependencies** — the up-to-date rule also covers release PRs, and AGENTS.md's amend-and-force-push step would then amend the update merge instead of the release commit.
  Q: What do the docs say about editing release text? → A: Amend before updating the branch.
  Basis: `.github/scripts/tag_release.py` reads the body of the release commit, found by its subject with `--no-merges`. Decided by the agent.
  Decided against **changing the release script**: the script already finds the right commit, so only the doc step is wrong.
