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

## Session 2026-12-16

- Verdict: satisfied
- Scanned: spec.md
- Asked: 0 · Answered: 0 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/1181-behavior-first-decisions/spec.md § Clarifications

The maintainer asked for the spec to match the behavior they had already approved. The scan compared it with the branch at 740d7010 and asked no new question. The earlier spec is in history/round-9/.

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Resolved |
| Non-Functional Quality Attributes | Resolved |
| Integration & External Dependencies | Resolved |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Deferred: #1246 decides which questions a PR waits for |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Interaction & UX Flow** — the spec didn't say what an agent does with a question the current work doesn't depend on.
  → Added to FR-005 and as FR-021.
  Basis: the maintainer approved the wording on 2026-12-16.
  Decided against **leaving it only in the issue**: the spec would still describe different behavior from the rules.
- **Non-Functional Quality Attributes** — the spec didn't say that a question put off is checked for a security finding.
  → Added to FR-021. Basis: the security review of this branch, fixed at 04fe68e0.
  Decided against **a second copy of the check in the rules**: `writing-an-issue` already has it.
- **Functional Scope & Behavior** — the spec left out the two corrections made after the evaluation, for the round limit message and the unattended clarify run.
  → Added as FR-022 and FR-023. Basis: the maintainer approved both on 2026-12-15.
  Decided against **leaving them in evaluation-corrections.md**: that file is a draft for approval, not a requirement.
- **Integration & External Dependencies** — FR-016 bars editing files other issues are changing, and the round limit message is code #1207 also changes.
  → FR-016 now names it as the approved exception.
  Decided against **removing FR-016's limit**: it still holds for every other file.
- **Edge Cases & Failure Handling** — the spec didn't say what happens when wfctl can't list the unreviewed commits.
  → Added to FR-022. Basis: the code review of this branch, fixed at 3d3f0a41.
  Decided against **refusing to ask the question**: the user still has to decide.
- **Constraints & Tradeoffs** — FR-020 keeps every stop a step has, and FR-021 says some questions can wait. For a PR, no source says which one wins.
  → Deferred to #1246, which the maintainer gave that decision on 2026-12-16.
  Decided against **settling it here**: it changes `opening-a-change`, which FR-016 leaves to #1183.
