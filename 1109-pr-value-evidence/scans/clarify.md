# Clarify scan: PR descriptions lead with value and evidence

## Session 2026-12-09

- Verdict: unsatisfied
- Scanned: spec.md
- Asked: 4 · Answered: 3 · Outstanding: 1 · Deferred: 0
- Detail: /home/pfms/wfctl-specs/1109-pr-value-evidence/spec.md § Clarifications

Auto-approve was on and nobody answered during the run, so each answered
question took the recommendation step 4 rendered, with its basis below.

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Resolved |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Resolved |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Outstanding |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Interaction & UX Flow**: this repo's required headings sit under
  Engineering details, which FR-004 marked as a section a change can leave
  out, so a small change could drop both required answers.
  Q: May this repo's Engineering details carry an omit marker? → A: No. This
  repo's template marks it as always present, and the shipped template keeps
  the marker.
  Basis: `template-marks-optional-sections.md` says a marker on a required
  heading contradicts the check, and a section containing one never has
  nothing to say. Derived, nobody answered.
  Decided against **B** (move the two required headings into their own
  top-level section): it adds an eighth section to every PR in this repo, and
  the issue places required disclosures in Engineering details.
  Decided against **C** (keep the marker and add "unless it holds a required
  section" to its condition): the condition is always false in this repo, so
  the marker states a rule that never applies.
- **Edge Cases & Failure Handling**: a stock template checked out with CRLF
  line endings differs from every shipped hash (test plan E2).
  Q: Does a template that differs only in line endings count as unedited? →
  A: No. doctor compares raw bytes.
  Basis: `doctor-flags-stock-pr-template.md` decides on "byte-identical", and
  a miss leaves doctor silent, which loses one informational line and
  overwrites nothing. Derived, nobody answered.
  Decided against **A** (normalize line endings before hashing): it departs
  from the accepted record's wording for a case nobody has reported.
- **Integration & External Dependencies**: the spec named the seeded path, but
  not whether doctor also reads root, `docs/`, or upper-case template paths.
  Q: Which file does doctor read? → A: Only `.github/pull_request_template.md`.
  Basis: doctor reports on what wfctl installed, and `install-config` writes
  only that path; a moved or renamed file is the project's own. Derived,
  nobody answered.
  No options offered — short answer.

### Outstanding

- **Terminology & Consistency**: withdrawn. `testing-policy.md` says an
  exemption claim goes in the PR body's Test Details section, and this repo's
  new template has none. Whether the policy's wording covers Validation, or
  the record is amended, is the maintainer's call on an accepted testing
  policy, and no source in the repository settles it. The skill sends the
  claim to Validation until the maintainer answers (test plan E1).

## Session 2026-12-09 (follow-up)

- Verdict: satisfied
- Scanned: spec.md
- Asked: 1 · Answered: 1 · Outstanding: 0 · Deferred: 0
- Detail: /home/pfms/wfctl-specs/1109-pr-value-evidence/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Resolved |
| Non-Functional Quality Attributes | Clear |
| Integration & External Dependencies | Resolved |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Resolved |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Terminology & Consistency**: `testing-policy.md` sent exemption claims to
  Test Details, which the new template drops (test plan E1).
  Q: Treat Validation as covered, amend the policy, or keep a Test Details
  subsection under Validation? → A: Amend the policy without naming a
  heading. It now asks for the claim in the PR body's validation or testing
  section, and `opening-a-change` and the template decide where and how it
  appears. The exemption, review, and maintainer confirmation requirements
  are unchanged. The user accepted the amendment on 2026-12-09.
  Basis: the user, in chat.
  Decided against **A** (Validation is covered by the old wording): the
  policy named a heading the template no longer has.
  Decided against **C** (a Test Details subsection): it keeps the policy tied
  to a heading, so every template change would need another amendment.
