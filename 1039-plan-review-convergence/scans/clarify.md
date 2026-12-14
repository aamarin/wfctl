# Clarify scan: plan-review-convergence

## Session 2026-12-14

- Verdict: satisfied
- Scanned: spec.md
- Asked: 3 · Answered: 3 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/1039-plan-review-convergence/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Resolved |
| Interaction & UX Flow | Resolved |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Resolved |
| Misc / Placeholders | Deferred |

### Findings

- **Domain & Data Model**: the spec gave a deferred MAJOR "#1174's form", but #1174 defines only `rejected` and `stands` lines.
  Q: What handoff line does a deferred MAJOR get? → A: `deferred: plan review <feature> <ID> "<title>" to #<n>`.
  Basis: #1174's `rejected` line on `origin/1167-shared-correction-method` (`wfctl/agents/commands/plan-review.md` section 3), with the follow-up issue that FR-007 requires in place of the check. Derived unattended, with nobody answering.
  Decided against **B, reuse `rejected` with a "deferred to #n" check**: a deferral says the finding holds and is tracked elsewhere, while a rejection says the check didn't bear it out. One word for both would hide which one the PR reviewer is reading.
  Decided against **C, no handoff line, only the filed issue**: the next run couldn't tell a deferred MAJOR from one nobody read, which is the gap this feature closes.
- **Edge Cases & Failure Handling**: the spec didn't say whether a MAJOR's handoff line still counts after `plan.md` changes.
  Q: At which `plan.md` identity does a MAJOR's handoff line count? → A: A `rejected` line counts only at its named identity, and a `deferred` line counts at any identity.
  Basis: #1174's rule that a `rejected` BLOCKER entry for an older identity doesn't count, since an edit can make the finding hold. A deferral is tracked by its issue, so a plan edit doesn't change it. Derived unattended.
  Decided against **B, every line counts at its named identity only**: each revise run would re-file or re-disposition every deferred MAJOR, and the issue already tracks it.
  Decided against **C, every line counts at any identity**: an edit made for another finding can make a rejected MAJOR hold, and #1174 re-checks rejected BLOCKERs for exactly that reason.
- **Interaction & UX Flow**: with auto-approve off, the spec had the user approve MAJOR dispositions but didn't say whether the user approves the reassessment's choice.
  Q: With auto-approve off, does the user approve the reassessment's choice before the agent acts on it? → A: Yes, in the same table as the MAJOR dispositions.
  Basis: the maintainer's 2026-12-14 ruling, recorded in commit 3e6c77d6 and `design.md`, that the agent asks before acting on a MAJOR when auto-approve is off. A reassessment's choice decides how the next fix is made, so it falls under the same ruling. Derived unattended.
  Decided against **B, the agent decides the reassessment in both modes**: an attended user would see a redesign or a continue decided for them, which the 2026-12-14 ruling rules out for the dispositions it precedes.
  Decided against **C, only an `escalate` choice reaches the user**: escalate already goes to the maintainer, so this option leaves the attended user out of the two choices that change the plan.
- **Completion Signals**: SC-001 asked for a replay of 219 historical MAJOR findings, which no run of this feature can perform.
  Q: none asked. The spec was rewritten so SC-001 reads each plan review run after the change. This is a correction to the spec's own wording, not an ambiguity a person settles.
  Basis: the #1040 history is the baseline #1038 owns, and the spec already names #1038 for comparisons.
  No options offered, short answer.

### Outstanding

None.

### Deferred

- **Misc / Placeholders**: where the `## Reassessment` section sits in `plan.md`, and whether it affects the plan template's required sections. This is a plan-level choice for `/speckit.plan`.
