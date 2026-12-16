# Clarify scan

## Session 2026-12-15

- Verdict: satisfied
- Scanned: spec.md
- Asked: 3 · Answered: 3 · Outstanding: 0 · Deferred: 0
- Detail: /home/pfms/wfctl-specs/1181-behavior-first-decisions/spec.md § Clarifications

Auto-approve was on and nobody was asked in the conversation. The agent took its own recommendation for each question, and the basis is given below.

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Resolved |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Clear |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Resolved |
| Completion Signals | Resolved |
| Misc / Placeholders | Clear |

### Findings

- **Interaction & UX Flow** — FR-002 tells the agent to ask, but an unattended run stops only for the reasons on wfctl's list.
  Q: Under auto-approve, do the rules change when a run stops for the user? → A: No. The calling step still says whether the run stops.
  Basis: `docs/architecture/autonomous-run-stop-condition.md` gives wfctl the list of stops, and the /speckit.clarify wrapper already says what happens when nobody answers.
  Decided against **stopping on every question the rules give the user**: it would add a stop that isn't on wfctl's list.
  Decided against **never stopping under auto-approve**: it would pass approvals that the same record holds for a person.
- **Completion Signals** — FR-019 didn't say how many sessions each case runs.
  Q: How many sessions does each evaluation case run? → A: One with the rules and one without, and two more with the rules for a case that fails.
  Basis: design.md asks for a comparison on the same cases and sets no count. The maintainer wants the smallest action that is enough.
  Decided against **one session each and no repeats**: a failed case couldn't be told apart from one unusual answer.
  Decided against **three sessions for every case**: it triples the cost, including for cases that pass.
- **Terminology & Consistency** — the issue says "maintainer" and the shipped skills mostly say "user".
  Q: What does the shipped text call the person who decides? → A: The user.
  Basis: `start-session`, `speckit-orchestrate`, and `architecture-decisions` use "the user".
  No options offered — short answer.
