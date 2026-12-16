# Clarify scan: Finding records and install history

## Session 2026-12-14

- Verdict: satisfied
- Scanned: spec.md
- Asked: 2 · Answered: 2 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/1159-finding-records/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Resolved |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Resolved |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Deferred |

### Findings

- **Edge Cases & Failure Handling**: a finding a reviewer wrote without a recognized severity line wasn't numbered, so the table needed no entry for it, and the finding went unrecorded with nothing saying so.
  Q: How should wfctl handle a report whose findings aren't in the recognized severity format? → A: Keep the existing format and severity words. Refuse the table when a report holds a malformed finding line, even beside valid ones, or ends in `Verdict: Request changes` with no recognized finding. Reviewers write every actionable finding in the format, whatever the verdict. The coordinating agent checks for findings outside the format while it reconciles, and asks for a format correction instead of a new review. Historical reports read as before.
  Basis: the maintainer chose a refined version of option C in the conversation, after asking whether option B left a gap. The rules were checked against 7,323 reports on this machine: 134 lines flagged, 128 of them real findings in an unrecognized form, and 6 a pasted security prompt in two reports.
  Decided against **A** (count such a report as zero findings): the finding goes unrecorded with no warning, which is the silent gap #1159 exists to close.
  Decided against **B** (count it as zero for the table check, and report its count as unknown in measure): the maintainer asked whether it left a gap, and it does. A report with some recognized findings and one malformed one still passes, since its count isn't zero, and the malformed one disappears.
  Decided against the unmodified **C** (refuse the whole table until someone fixes the report): it also refused a clean report with no findings, and it had no rule for what counts as malformed. The verdict-line rule and the three malformed shapes replace it.
- **Domain & Data Model / Non-Functional (security and privacy)**: the record kept a security finding's rule name and commits, and nothing told a confirmed vulnerability apart from a false positive or a hardening recommendation.
  Q: What should a security finding's record keep until #1175 sets the storage policy? → A: A modified Option B. Security findings reuse the finding model. An optional `vulnerability` field (`confirmed`, `weakness`, `not-security`, unknown when absent) marks confirmed vulnerabilities. Until #1175, the record withholds the summary, evidence ref, rule name, and commit SHAs, stores a commit count, and lists each withheld field so readers report `withheld` and not `unavailable`. The withheld fields are picked by one function, so #1175 replaces it without a format change.
  Basis: the maintainer's answer in the conversation, with the measurement goals they listed (findings per reviewer and round, confirmed vulnerabilities, each disposition, evidence kind, and effort) and #1175's decided constraints (local-only default, separately authorized sync and filing).
  Decided against **A** (keep the rule name and commits): a commit SHA beside "security finding" names the fix before it ships, which breaks coordinated disclosure, and a rule name can hint at what kind of hole it was.
  Decided against **C** (record no security findings until #1175): security is one of the two built-in groups, so measurement would miss half its review data, and the maintainer asked not to block on #1175.

### Outstanding

None.

### Deferred

- **Misc / Placeholders**: the exact `evidence.kind` list (FR-008d) is left to the plan, which fixes it from `resolving-engineering-findings`. The spec gives the starting list, so a test can already name a value outside it.
