# Clarify scan: 1298-finding-judgment

## Session 2026-12-21

- Verdict: satisfied
- Scanned: spec.md
- Asked: 3 · Answered: 3 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/1298-finding-judgment/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Resolved |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Resolved |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Clear |
| Constraints & Tradeoffs | Resolved |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Deferred |

### Findings

- **Domain & Data Model** — the spec called a material finding consequential, which made every fixed blocker carry the investigation fields, while design.md kept the short row for every fixed finding.
  Q: Which findings count as consequential? → A: `rejected`, `unverified`, `deferred`, `escalated`, or no disposition yet; `applied` and `accepted` are not, whatever their materiality.
  Basis: design.md § What every consequential finding records keeps today's short row for a fixed finding, and C75's gap was an open MINOR finding, not a fixed one. The skill's step 5 defines `accepted` as a fix, never a risk taken.
  Decided against **B, material findings stay consequential when fixed**: most fixed findings are material, so the record would grow on every round with nothing for the maintainer to decide.
  Decided against **C, only deferred and escalated findings**: a rejected finding needs its trigger and setup checked, which is C26's gap.
- **Non-Functional Quality Attributes** — the spec didn't say who grades the reruns.
  Q: Who grades each rerun? → A: A fresh-context grader per run, given the fixed rubric, the tool log, and the report.
  Basis: `wfctl-runs-the-verification` keeps an agent from certifying its own completion, and the maintainer's 2026-12-21 condition that a filled record never passes needs a grader who didn't write it.
  Decided against **B, the agent that ran the case**: it would grade its own work.
  Decided against **C, the maintainer**: ten runs of transcripts is the reconstruction the maintainer asked not to do.
- **Constraints & Tradeoffs** — the reruns had no cost limit.
  Q: What limits the reruns' cost? → A: $15 for 10 runs, stopping early when both runs of a case fail on the same element.
  Basis: the #1155 cycle plan's budget for worktree A, which estimated $8 - $15, and #1298's rule that two failures on one element show the approach isn't enough.
  Decided against **B, no limit**: C76 alone read 11.4M cached tokens, so a run can cost more than expected.
  Decided against **C, one run per case**: one run can't separate a fixed behavior from a lucky one, and the recorded failures have two runs each.

### Outstanding

None.

### Deferred

- **Misc / Placeholders** — whether #1038 and #1062 report results before the PR. Planning and the delivery schedule settle this, not the spec.
