# Clarify scan: An amended record needs a new accept

## Session 2026-12-06

- Verdict: satisfied
- Scanned: spec.md
- Asked: 2 · Answered: 2 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/255-records-amended-vs-skill/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Resolved |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Deferred |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Domain & Data Model** — the spec didn't say whether an `amended` line the
  trunk already had counts. Eleven accepted records on `main` end their `Log`
  with `amended`, which a scan of `docs/architecture/` found.
  Q: Does a branch that touches one of those records, such as by appending an
  `implemented` line, get listed as waiting for an accept? → A: No. Only an
  `amended` line the branch adds counts (option A).
  Basis: the gate judges what the branch changes, as `touched` already does,
  and SC-004 says no amended record holds a PR that only appends a `Log` line.
  Nobody answered; the recommendation was taken.
  Decided against **B (count any trunk record whose last line is `amended`)**:
  it would hold every ordinary PR that touches one of the eleven records for an
  accept the branch didn't cause.
- **Edge Cases & Failure Handling** — the spec covered an accepted record that
  stays accepted or becomes superseded or retired, but not one set back to
  `proposed`.
  Q: A branch sets an accepted trunk record back to `proposed` and edits its
  text. Which checks apply? → A: Both. It's listed as proposed, and the
  unlogged edit is a fix problem (option A).
  Basis: FR-009 keys the check on the status at the merge base, and the skill
  offers no path that reopens an accepted record. Nobody answered; the
  recommendation was taken.
  Decided against **B (treat it as reopened and exempt it from the fix)**: an
  agent could skip the `amended` line by setting the status back, and the
  user's later accept would then cover an edit no `Log` line describes.

### Outstanding

None.

### Deferred

- **Integration & External Dependencies** — whether the new problems are
  recorded by the pre-open step under a new check name or under the existing
  two. A result written before a new name ships reads as missing it, so the
  choice affects pre-open results already on disk. It's a plan decision, since
  the spec only requires the guard and the pre-open step to agree (FR-011).
