# Clarify scan

## Session 2026-12-06

- Verdict: satisfied
- Scanned: spec.md
- Asked: 2 · Answered: 2 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/416-level4-mechanism-catalog/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Deferred |
| Terminology & Consistency | Resolved |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Edge Cases & Failure Handling**: FR-005 said the TypeScript and C++
  references carry an unvalidated note, and nothing said when it comes off.
  Q: When does a reference's unvalidated note come off? → A: When a consuming
  repository uses the reference on a real level-4 decision, a later change
  removes the note and names that decision in its PR.
  Basis: the record's Consequences and design.md's Key Assumptions name a
  consuming repository's use as the validating event; #121 says cards are
  written from use. Nobody answered in the session, so the recommendation was
  taken.
  Decided against **B, after a fixed period with no reported problem**: a
  period with no complaint is silence, and silence is what the note exists to
  keep from reading as validation.
  Decided against **C, when a reviewer fluent in the language signs off on the
  text**: equally sound as evidence of the prose, and it loses because the
  issue asks for the catalog to be checked against real code, which a text
  review doesn't do.
- **Terminology & Consistency**: the spec didn't say whether the skill's
  description names its three languages.
  Q: Does the skill's description name the languages it has references for? →
  A: No. It says the skill applies in any language.
  Basis: the record's Owns truth says a description can't select a language,
  and FR-002 puts the selector in the route table. Nobody answered in the
  session, so the recommendation was taken.
  Decided against **B, name Python, TypeScript, and C++**: a description naming
  three languages reads as excluding Go or Rust, which still get the core, and
  it restates the route table where it can drift.

### Outstanding

None.

### Deferred

- **Constraints & Tradeoffs**: which constraints the TypeScript and C++
  references mark cheaper or costlier is the content of those files, written in
  implement and checked by the C13 review. The spec bounds it with FR-004 and
  FR-006, so plan and implement are the better place for it.
