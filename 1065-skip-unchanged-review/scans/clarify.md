# Clarify scan for #1065

## Session 2026-12-09

- Verdict: unsatisfied
- Scanned: spec.md
- Asked: 2 · Answered: 1 · Outstanding: 1 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/1065-skip-unchanged-review/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Outstanding (who may ask for a review again) |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Deferred (whether a no-run hand back counts toward the auto-continue stall count) |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Resolved |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Terminology & Consistency**: FR-006 said "arguments ask for a review again" without saying how the command tells such a request from other arguments.
  Q: What counts as a request in the arguments to review again? → A: Arguments that ask for the plan to be reviewed again, read for their intent. An argument asking for something else, such as a focus, isn't one.
  Basis: no answer arrived under auto-approve, so the run took the recommendation. The command already tells the agent to consider its arguments, so reading them for intent adds no convention, and it keeps an unrelated argument from spending a round.
  Decided against **A, any non-empty argument**: a focus or a note passed to the command would then spend a round with nothing to review, which is the cost #1065 item 1 removes.
  Decided against **C, one fixed keyword such as `again`**: it adds a word a person has to remember and that no other wfctl command uses, and the intent reading already covers it.

### Outstanding

- **Functional Scope & Behavior**: withdrawn. The question was who may ask for a review again when nothing changed. No accepted record names who may spend a plan review round on unchanged inputs, and the issue says to escalate an unresolved authority decision, so only the maintainer can answer it. It was put to the user in this session, and no answer arrived. The spec holds the current behavior in its Assumptions until the maintainer decides at the PR, and the test plan tracks it as E1.

### Deferred

- **Edge Cases & Failure Handling**: whether a run that reviews nothing and hands back could count as a stall for the auto-continue hook. That depends on what the pipeline reports after the hand back, which the plan step checks against the code.

## Session 2026-12-09 (second)

- Verdict: satisfied
- Scanned: spec.md
- Asked: 1 · Answered: 1 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/1065-skip-unchanged-review/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Deferred (whether a no-run hand back counts toward the auto-continue stall count) |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Resolved |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Functional Scope & Behavior**: the first session withdrew the question of who may ask for a review again when nothing changed.
  Q: Who may ask for a review again when nothing changed? → A: Nobody, for now. The forced review is out of this change, and on a `done` pass with nothing changed the command reviews nothing, whatever its arguments say.
  Basis: the user answered in this session, since they don't need a forced review now.
  Decided against **keeping the request in the arguments**: a restart can copy the request out of a handoff and spend a round, which is the cost #1065 item 1 removes, and only the command's prose would stop it.
  Decided against **naming who may ask**: no accepted record settles it, and the user doesn't need the feature yet, so the decision can wait for an issue of its own.

### Deferred

- **Edge Cases & Failure Handling**: whether a run that reviews nothing and hands back could count as a stall for the auto-continue hook. That depends on what the pipeline reports after the hand back, which the plan step checks against the code.
