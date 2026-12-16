# Clarify scan

## Session 2026-12-13

- Verdict: satisfied
- Scanned: spec.md
- Asked: 4 · Answered: 4 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/1167-shared-correction-method/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Resolved |
| Interaction & UX Flow | Resolved |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Resolved |
| Edge Cases & Failure Handling | Deferred |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Domain & Data Model** — the spec named a rule by example only, so two agents could write the same rule two ways and the count would miss.
  Q: What form does a rule name take in a `Corrects` trailer? → A: `<component>/<rule>`, lowercase with hyphens.
  Basis: no answer arrived, so the recommendation stands. It follows the example in `fix-commit-names-corrected-rule.md`, and a fixed shape makes reuse searchable, which that record's Consequences rely on to limit naming drift.
  Decided against **free text with a reuse instruction only**: the record's naming risk is the main limit of the convention, and free text leaves the most room for two names.
  Decided against **a fixed registry of rule names in the skill**: rules are specific to each branch's code, so a shipped list can't name them.
- **Functional Scope & Behavior** — the spec didn't say what happens to the count after a reassessment chooses to continue, so every later fix would trigger again.
  Q: After a reassessment that chooses to continue, when does the next one trigger? → A: The reassessing commit carries `Reassessed: <rule>`, and the count restarts there.
  Basis: no answer arrived, so the recommendation stands. #873's M2 asks for a reassessment before a third correction, and reassessing at every later fix would cost what #873 finding 8 scoped M2 to avoid.
  Decided against **reassess at every correction after the second**: it repeats the same reassessment each fix with no new evidence.
  Decided against **never reassess a rule twice**: a continue decision can be wrong, and two more failed corrections are the evidence that it was.
- **Interaction & UX Flow** — an escalated reassessment with no fix commit after it had nowhere durable to go, since the commit body was its only home.
  Q: Where does a reassessment go when it escalates and no fix commit follows? → A: To the user beside the disposition table, and into `session-summary.md`'s In Flight section.
  Basis: no answer arrived, so the recommendation stands. Issue #1167 says to keep correction history in existing reports and handoffs until #1159 lands.
  Decided against **an empty commit carrying the reassessment**: it adds a commit with no change to the branch history every review group reads, and the review range would then include it.
  Decided against **a comment on the issue**: it publishes a working note to the tracker, and the tracker isn't a source a restarted session reads first.
- **Integration & External Dependencies** — the spec listed plan review as a caller, but plan revisions are files in the spec folder and not commits on the branch.
  Q: Do the trailers and the M2 count apply to plan-review revisions? → A: No. Plan-review revise mode uses checking, materiality, and dispositions only.
  Basis: no answer arrived, so the recommendation stands. Issue #1167 gives plan-review-specific changes to #1039, and the spec folder isn't the branch history the count reads.
  Decided against **a plan-revision ledger in the spec folder**: it's a new store, which #1167 rules out and #1159 owns.
  Decided against **counting plan revisions from `plan-review.md` reports**: that changes plan review's convergence, which #1039 owns.

### Outstanding

None.

### Deferred

- **Edge Cases & Failure Handling** — how a branch already in flight counts fix commits made before the convention. It's escalated as E1 in `test-plan.md` for the maintainer, because no source states the outcome and the agent shouldn't invent it.
