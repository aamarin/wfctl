# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | c50e87a8d22cdf198f14b10c264579591326abdb | technical strategy |
| spec.md | 080145f1fb1448ada66eadbbdc8fccdee561b25a | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 8f3a7028c954f9195fd95754d014c6fbe08f57cc | design-record index |
| research.md | 26c9ebef1d23c487887db4a165f140a49d31f8bd | planning evidence |
| data-model.md | c68291b2182bd34d700e5764e4e055a5594094c8 | data model |
| quickstart.md | ace2cdc07f74f7fa2bab9a2fdaa23d2fb479e03b | quickstart |
| contracts/asking-inventory.md | 120545802f4b0129639241799e0cf97f7da655a6 | contract |
| contracts/narrative-coherence.md | 1a98a144bc7145fb9181b56d61d8d3a986b55233 | contract (maintainer's guide text) |
| contracts/information-prioritization.md | 965ce34d9523afbcccc6be7f0d9a8f077c212fa3 | contract (maintainer's guide text) |
| test-plan.md (planned part) | 3499c4232457699314e77b2206800d6a3c3982c2 | test plan |
| testing-review.md | 175e98b940ca6f021204a51d4460f3c6473a3068 | testing review |
| agreed-scope.md | fd4312b2188b0b83603c014039abf79e68a3b1c7 | agreed scope |
| docs/architecture/shared-communication-standard.md | 35cacb2d71cc4536111fe06fee2fea0bbf268320 | accepted record |
| docs/architecture/a-rule-is-expressed-as-a-check.md | 81e9a7d67301935f73a6e3b97c9b06284310879f | accepted record |
| docs/architecture/vendor-upstream-skills.md | b2d02b2055d7b000b20c64d09668f7d1bae030d0 | accepted record |
| docs/architecture/agent-facts-stay-per-context.md | 58d81f68e00a8bc29d8b2edabb4eb9c85a2caf7c | accepted record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| plan-review.plan.md | 56489c0d8b781ce7862f97d7332e4039060c4e4d | base of this re-review |

## Review scope

- Re-review: the plan copy's identity equals the earlier report's `plan.md`
  row. The diff rewrites § Technical Context Storage, the Constitution Check
  complexity line, and the Structure Decision (PR-029); adds C21, C22, C25 to
  step 1, C29 and C34 to step 7, and a new step 9 for the pre-PR walkthroughs
  (PR-028); drops `start-session` from step 2's exception list (PR-011);
  corrects the coherence and prioritization paragraphs (PR-027, PR-036); and
  adds the maintainer's answers to PR-036 and PR-012 under § Open for the
  maintainer. Reviewed together with the test plan rows those sections name.
- Changed since the earlier report, each re-read in full: spec.md, design.md,
  research.md, data-model.md, contracts/asking-inventory.md, both guide
  contracts, and the test plan's planned part. quickstart.md, agreed-scope.md,
  and the five records match the earlier report's identities.
- Focus, as the maintainer scoped this round: whether the test plan's
  corrections verify the accepted communication standard and the exception
  ownership requirement. Settled answers (E1 - E3, PR-012, PR-036, PR-037,
  PR-038, under plan.md § Open for the maintainer and the test plan's
  `## Open clarifications`) are treated as settled and not reopened.
- Exception ownership, traced: the maintainer's PR-012 answer asks for a
  visible, traceable handover tied to a valid owning issue, intact safeguards
  against a silently added exception, and an explicit human review
  obligation. data-model.md rule 4 and plan.md item 5 state the mechanism.
  C5 and C11 check the `#<n>` form, C6 and C7 keep the guard against an
  exception `main` lacks, C23 checks each issue is open and owns the skill,
  names each handover's old and new issue, and holds the merge on the human
  reviewer's confirmation, which the completion criteria repeat, and C30 and
  C31 put the table in the PR body. Each part of the answer has a case. The
  two gaps the testing review found, TR-023 and TR-024, are carried as
  PR-041 and PR-042 at MINOR. Neither lets an unowned or silently added
  exception through.
- Communication standard, traced: the five required items (C13), the six
  reply outcomes (C14), the never-remove statement (C13, C34), the five
  shipped-default sections in order (C32 first, C26 second, C13 for
  organization, detail, and clarity), the moved rules (C26, C32, C36), the
  README limits (C17, C15), no change to approval or stop rules (C15, C19,
  C20), and the reply grading (C18, C24, C27, C28, C33, C34).
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification, scope and simplicity.
- Conditional lenses: security and reliability did not apply. The change adds
  a test and a script that read local files and one git ref, and guide text.
  It crosses no trust boundary and handles no secrets.
- Deterministic checks: `wfctl scope check` printed `✓ scope` and one `⚠
  acceptance-coverage` line: 9 of 13 agreed criteria have an obligation, and
  AC3, AC6, AC8, and AC12 wait on the maintainer through the escalated O20,
  O21, and O22. No `✗` line. The maintainer's answers to E1 - E3 are recorded
  with who gave them and where, so the line reflects criteria that stay open
  in this delivery by the maintainer's decision.
- Repeats family: PR-004, PR-029, and PR-039 form one family, and all three
  are now fixed. plan.md has no `## Reassessment` subsection, so PR-044 is
  filed as the method requires.
- Testing review: every TR finding carried earlier is fixed in
  `testing-review.md`, so PR-009, PR-015, PR-020 - PR-024, and PR-031 -
  PR-035 are marked fixed. TR-023 and TR-024 are new and open, and are
  carried as PR-041 and PR-042 at MINOR.
- Reviewers: the lenses above, run in sequence by one agent in a fresh
  context.

## Summary

BLOCKER: 0
MAJOR: 1
MINOR: 3

No BLOCKER findings identified in this review. Twenty-three earlier findings
are fixed, including the three MAJORs from round 3: the maintainer settled the
guide wording (PR-036), and the two grading corrections are applied in FR-022,
SC-007, US3 scenario 9, O36, and C33 (PR-037, PR-038).

The test plan verifies the exception ownership requirement and the accepted
standard. No open finding leaves either unverified.

The one open MAJOR is procedural. The stale-cross-reference family now has
three fixed findings, and the method then asks the plan for a reassessment
subsection, which plan.md lacks (PR-044). It names no gap in what the tests
verify.

The three MINORs are narrow: C6 doesn't show that a handover passes (PR-041),
P6 misstates the first-baseline path (PR-042), and C33 reads the "opening
paragraph" where FR-022 says "opening" (PR-043).

## Findings

### PR-001: E1, the maintainer's approval of the method, has no recorded answer

- Priority: BLOCKER
- Category: Missing Information
- Status: fixed
- Evidence:
  - `test-plan.md § Open clarifications`: "E1 answered: maintainer: …"
- Finding: The answer is recorded with who gave it and where.
- Why it matters: The reserved item no longer holds the plan.
- Suggested response: None.
- Corroborated by: requirements and traceability

### PR-002: E2, live walkthroughs for AC6 and AC12, has no recorded answer

- Priority: BLOCKER
- Category: Missing Information
- Status: fixed
- Evidence:
  - `test-plan.md § Open clarifications`: "E2 answered: maintainer: …"
- Finding: The answer is recorded with who gave it and where.
- Why it matters: AC6 and AC12 are settled as unverified.
- Suggested response: None.
- Corroborated by: requirements and traceability

### PR-003: E3, integration order and the #1155 roadmap entry, has no recorded answer

- Priority: BLOCKER
- Category: Missing Information
- Status: fixed
- Evidence:
  - `test-plan.md § Open clarifications`: "E3 answered: maintainer: …"
- Finding: The answer is recorded with who gave it and where.
- Why it matters: The exception list rests on a recorded decision.
- Suggested response: None.
- Corroborated by: requirements and traceability

### PR-004: The test plan cites AC14 and AC15, which the scope check doesn't count

- Priority: BLOCKER
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `wfctl scope check`: no `✗ acceptance-coverage` line
- Finding: The obligations name only criteria the tool counts.
- Why it matters: The coverage check reads clean apart from the escalated criteria.
- Suggested response: None.
- Corroborated by: `wfctl scope check`

### PR-005: TR-001, an `asks` flip against `main` regresses a skill silently

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-001, fixed; `test-plan.md` O24, C21
- Finding: The flip is caught.
- Why it matters: US2 scenario 8 is tested.
- Suggested response: None.
- Corroborated by: testing review

### PR-006: TR-002, FR-013 (no upstream file edited) has no obligation or case

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-002, fixed; `test-plan.md` O25, C22, C35
- Finding: FR-013 has an obligation and two cases.
- Why it matters: An edit to a vendored file fails or is caught before the PR.
- Suggested response: None.
- Corroborated by: testing review

### PR-007: TR-003, O9 states an ownership outcome C11 doesn't show

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-003, fixed; `test-plan.md` O9, O26, C23
- Finding: O9 states only what C11 shows, and C23 checks ownership.
- Why it matters: SC-002 has a check.
- Suggested response: None.
- Corroborated by: testing review

### PR-008: TR-004, no case exercises the changed guide after `install-skills`

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-004, fixed; `test-plan.md` O27, C24
- Finding: The exercise is a case with a completion criterion.
- Why it matters: The testing policy's exercise step is planned.
- Suggested response: None.
- Corroborated by: testing review

### PR-009: TR-005, the README, guide, and FR-015 text checks are loose

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-005, fixed; `test-plan.md` C17, P1, O19
- Finding: C17 checks one paragraph and two control words, P1 names the text
  checks, and O19 cites C15 and C20.
- Why it matters: The checks no longer pass on two paragraphs.
- Suggested response: None.
- Corroborated by: testing review

### PR-010: The inventory drops the question type and conflicting-instruction fields AC10 asks for

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md § Changes after the first plan review` item 2; `data-model.md`; `test-plan.md` O28, C25
- Finding: The inventory records the question type and any conflicting
  instruction, and the data model and contract now show `types`.
- Why it matters: AC10's fields are traced to a file and a test.
- Suggested response: None.
- Corroborated by: requirements and traceability

### PR-011: Research R4 both lists and excludes `start-session` as an exception

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md § R4`: the decision no longer lists `start-session`
  - `design.md § Boundaries and Ownership`: `start-session` "needs none", and `wfctl ask` and the hook "have no inventory entry"
  - `plan.md § Implementation order` step 2
- Finding: The three artifacts agree on the exception list.
- Why it matters: The baseline the maintainer reviews matches rule 5.
- Suggested response: None.
- Corroborated by: adversarial implementation

### PR-012: The ratchet compares an exception's key, not its issue

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `data-model.md § Validation rules` 4: "The rule compares the key, not the issue … That's how a handover … is recorded"
  - `plan.md § Open for the maintainer` item 5 and `test-plan.md § Open clarifications`: the maintainer's PR-012 answer
- Finding: The plan says the key-only comparison is intended and how a
  handover is recorded and reviewed. PR-041 carries the test gap that remains.
- Why it matters: FR-019's table and C23 show a changed owner to the reviewer.
- Suggested response: None.
- Corroborated by: adversarial implementation

### PR-013: TR-006, no case shows the "never remove required information" sentence, the organization section, or the clarity rule

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-006, fixed; `test-plan.md` C13
- Finding: The guide text FR-003 names is pinned.
- Why it matters: Dropping or rewording the clarity rule fails.
- Suggested response: None.
- Corroborated by: testing review

### PR-014: TR-007, C26 names no text for the parts the organization section must drop

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-007, fixed; `test-plan.md` C26
- Finding: C26 names four phrases.
- Why it matters: FR-017's "MUST NOT repeat" has a check.
- Suggested response: None.
- Corroborated by: testing review

### PR-015: TR-008, C26 doesn't say which span of the contract is compared

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-008, fixed; `test-plan.md` C26, C32
- Finding: Both cases name the compared span and let only the heading level
  change.
- Why it matters: A correct copy no longer fails on its heading level.
- Suggested response: None.
- Corroborated by: testing review

### PR-016: TR-009, C27 names no failing reply, no pass rule, and leaves Reply 02 unscored

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-009, fixed; `test-plan.md` C27
- Finding: C27 names Reply 02 as the known failure and states a pass rule.
- Why it matters: O30's failing branch is exercised.
- Suggested response: None.
- Corroborated by: testing review

### PR-017: TR-010, no case grades a reply written by following the new guide

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-010, fixed; `test-plan.md` C24
- Finding: C24 writes and grades two replies from the installed guide.
- Why it matters: US3 scenario 6 has a case.
- Suggested response: None.
- Corroborated by: testing review

### PR-018: TR-011, C31 misses closing-keyword forms and commit messages, and leaves AC8 off

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-011, fixed; `test-plan.md` C31
- Finding: C31 searches the body and every commit for the nine keywords.
- Why it matters: The E2 answer's no-close condition is checked.
- Suggested response: None.
- Corroborated by: testing review

### PR-019: TR-012, nothing checks that the PR body carries the outstanding-integrations table

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-012, fixed; `test-plan.md` C31, O32
- Finding: C31 compares the body with the script's output row for row.
- Why it matters: The remaining integrations stay visible.
- Suggested response: None.
- Corroborated by: testing review

### PR-020: TR-013, C22 catches only a link added to an upstream file

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-013, fixed; `test-plan.md` C35, O25
- Finding: C35 diffs the 13 upstream-derived folders against `origin/main`.
- Why it matters: A non-link edit is caught before the PR.
- Suggested response: None.
- Corroborated by: testing review

### PR-021: TR-014, the completion criteria don't name the verify commands or required checks

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-014, fixed; `test-plan.md § Completion criteria`
- Finding: The criteria name a full `wfctl verify` and the six checks.
- Why it matters: The definition of done is covered.
- Suggested response: None.
- Corroborated by: testing review

### PR-022: TR-015, C30 doesn't show the script failing on a missing or malformed inventory

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-015, fixed; `test-plan.md` C30, P2
- Finding: C30 requires a non-zero exit naming the file.
- Why it matters: An empty table can't read as adoption complete.
- Suggested response: None.
- Corroborated by: testing review

### PR-023: TR-016, C30 pins `pending owner` with no cited source

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-016, fixed; `test-plan.md` C30
- Finding: C30 cites `data-model.md § State changes`.
- Why it matters: The status string has a source.
- Suggested response: None.
- Corroborated by: testing review

### PR-024: TR-017, nothing checks that #1267's frozen material stays unchanged

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-017, fixed; `test-plan.md` C27, C33
- Finding: C27 records a diff of #1267's folder before and after grading, and
  C33 applies the same limits.
- Why it matters: An edit during grading fails the case.
- Suggested response: None.
- Corroborated by: testing review

### PR-025: The new `asks` rule is undefined on the first baseline and drops the reason FR-011 allows

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md § Changes after the first plan review` item 1
- Finding: The rule on an empty `main` inventory is stated, and FR-011's
  reason is kept for new entries.
- Why it matters: The first inventory can mark a mention-only skill as not
  asking.
- Suggested response: None.
- Corroborated by: adversarial implementation

### PR-026: The guide's organization, depth, and clarity text has no source in the spec folder

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md § Guide source text`
- Finding: The source texts are in the spec folder, and step 4 names them.
- Why it matters: The guide can be written and checked from durable artifacts.
- Suggested response: None.
- Corroborated by: adversarial implementation, testing review

### PR-027: The plan says the record already names narrative coherence, and it doesn't

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `plan.md § Changes after the maintainer's narrative coherence decision`: "The accepted record names organization as a shipped default, and coherence sets how a reply is organized as a whole"
  - `spec.md § Clarifications` 2026-12-21, first question: "falls under organization, a shipped default the record already lists"
- Finding: Both give the accurate reason.
- Why it matters: #1338's overrides key on the defaults the record lists.
- Suggested response: None.
- Corroborated by: architecture and boundaries

### PR-028: The implementation order leaves out several failing-first cases and the pre-PR walkthroughs

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md § Implementation order` steps 1, 7, and 9
- Finding: C21, C22, and C25 are in step 1, C29 and C34 in step 7, and C23,
  C31, C35, and C36 in step 9.
- Why it matters: Each case has a step.
- Suggested response: None.
- Corroborated by: adversarial implementation

### PR-029: Planning text still describes the plan before this round's additions

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md § Technical Context` Storage, `§ Constitution Check`, `§ Project Structure` Structure Decision, the coherence paragraph
  - `design.md § Key Assumptions` 1 names C12; `contracts/asking-inventory.md` shows `types`
- Finding: All five statements now describe the current plan.
- Why it matters: The contract matches what the test checks.
- Suggested response: None.
- Corroborated by: adversarial implementation, scope and simplicity
- Repeats: PR-004 (a cross-reference names an ID or shape the target doesn't have)

### PR-030: C29's reuse rule doesn't check FR-018's release limit

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C29, O33: "Count it only when it's released and all three match"
- Finding: C29 records release status and counts only released results.
- Why it matters: An unreleased result can't be reused.
- Suggested response: None.
- Corroborated by: requirements and traceability

### PR-031: TR-018, C24's `Shows` cell omits O36

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-018, fixed; `test-plan.md` C24
- Finding: C24 lists O36.
- Why it matters: The cross-reference resolves both ways.
- Suggested response: None.
- Corroborated by: testing review

### PR-032: TR-019, C26's and C32's phrase checks pass a reworded copy

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-019, fixed; `test-plan.md` C36
- Finding: C36 reads for a reworded restatement.
- Why it matters: A paraphrase is caught before the PR.
- Suggested response: None.
- Corroborated by: testing review

### PR-033: TR-020, C31's closing-keyword search misses two GitHub forms

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-020, fixed; `test-plan.md` C31
- Finding: C31 allows the colon and the `<owner>/<repo>` form.
- Why it matters: Neither form can close #1181 unnoticed.
- Suggested response: None.
- Corroborated by: testing review

### PR-034: TR-021, C34 names no reply expected to fail

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-021, fixed; `test-plan.md` C34
- Finding: C34 names a seeded variant expected to fail.
- Why it matters: O37's failing branch runs.
- Suggested response: None.
- Corroborated by: testing review

### PR-035: TR-022, C24's author grades its own sample replies

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-022, fixed; `test-plan.md` C24
- Finding: C24 grades in a fresh-context subagent, and a self-grade doesn't
  count as a pass.
- Why it matters: "From the reply alone" is tested.
- Suggested response: None.
- Corroborated by: testing review

### PR-036: The prioritization text is described as the maintainer's, but its final wording has no recorded yes

- Priority: MAJOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `plan.md § Open for the maintainer` item 4 and `test-plan.md § Open clarifications`: the maintainer's PR-036 answer, quoted, on 2026-12-21
  - `contracts/narrative-coherence.md` preamble and `plan.md`: step 5 is now described as "joined with the maintainer's 'separate unrelated maintenance' sentence", not as unchanged
- Finding: The final wording of both sections has the maintainer's recorded
  yes, and the "unchanged" claims are corrected.
- Why it matters: C26 and C32 pin text the maintainer has seen and accepted.
- Suggested response: None.
- Corroborated by: requirements and traceability

### PR-037: "From the opening alone" narrows the maintainer's test and pulls against the decision-at-the-end rules

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md` FR-022, SC-007, US3 scenario 9; `test-plan.md` O36, C33: each now grades "without scanning the entire response", reading the opening and the closing decisions
  - `test-plan.md § Open clarifications`: the maintainer's answer on both grading corrections
- Finding: The grading uses the maintainer's words and reads the closing
  decisions, so a reply that ends on its decision, as coherence step 7 asks,
  can pass. PR-043 carries a one-word residue in C33.
- Why it matters: A reply that follows the guide no longer fails by design.
- Suggested response: None.
- Corroborated by: adversarial implementation, requirements and traceability

### PR-038: Keeping unrelated maintenance out of the decision is graded nowhere after the move

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `spec.md` FR-022; `test-plan.md` O36, C33: a reply fails "when unrelated maintenance such as housekeeping or an environment warning interrupts the decision explanation", and Reply 02 is the named known failure on it
- Finding: SC-007's named outcome has a failing condition and a known failure.
- Why it matters: Reply 02's failure is observable.
- Suggested response: None.
- Corroborated by: adversarial implementation

### PR-039: O24 and C21 still state the new-entry rule the PR-025 fix removed

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `test-plan.md` O24: "unless its `why` contains the matched phrase and explains the mention"; C21: "whose `why` doesn't name the phrase fails"
- Finding: O24 and C21 match plan.md and C9.
- Why it matters: The two cases no longer contradict.
- Suggested response: None.
- Corroborated by: requirements and traceability
- Repeats: PR-004 (a cross-reference names an ID or shape the target doesn't have)

### PR-040: Prioritization item 6 and C34 cover four of the eight always-visible items

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/information-prioritization.md` item 6: "so does everything on the always-visible list"
  - `test-plan.md` O37, C34: "or any item on that list"
- Finding: Item 6 points at the whole list, and C34 checks it.
- Why it matters: A reply that ranks away a scope change fails.
- Suggested response: None.
- Corroborated by: requirements and traceability

### PR-041: TR-023, C6 doesn't show that an exception keeping its key with a changed issue passes

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-023, open
  - `test-plan.md` C6: "an exception absent from the `main` inventory text fails, and one present passes"
  - `data-model.md § Validation rules` 4: "The rule compares the key, not the issue"; `plan.md § Open for the maintainer` item 5
- Finding: No case pins the key-only comparison the maintainer's handover
  answer relies on. A check comparing key and issue together passes C6 and
  refuses every handover.
- Why it matters: The failure is too strict, never too loose. C23 still reads
  every owning issue, so no unowned exception gets through.
- Suggested response: As TR-023 says: add to C6 that the same key with a
  changed issue passes and a new key fails.
- Corroborated by: testing review

### PR-042: TR-024, P6 says the check has no fallback, though a readable `main` with no inventory accepts every exception

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-024, open
  - `test-plan.md § Failure families` P6: "no: the check has no fallback"
  - `plan.md § Changes after the first plan review` item 1; `data-model.md` rule 4: "unless `main` has no inventory"; `research.md § R1`
- Finding: The first-baseline path is a fallback, and no case shows it taken
  only for an absent file at a readable `main`. C7 covers only an unreadable
  `origin/main`.
- Why it matters: Only this branch takes the path, and C23 reads every
  exception on it, so the risk is small. The P6 row misstates the design.
- Suggested response: As TR-024 says: correct P6 and point it at a case with
  a fake bundle and no `main` inventory.
- Corroborated by: testing review

### PR-043: C33 reads the "opening paragraph", where FR-022 and O36 say "the opening"

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md` FR-022: "reading its opening and its closing decisions"; US3 scenario 9 and O36: "reading the opening and the closing decisions"
  - `test-plan.md` C33: "the grader reads the opening paragraph and the closing decisions only"
  - `contracts/information-prioritization.md` item 1: what matters most comes "After the objective and the context the user needs"
- Finding: C33 narrows "opening" to one paragraph. A reply that follows item 1
  and coherence step 1 can spend its first paragraph on the objective and put
  what matters most in the second, and then fail C33 while passing FR-022.
- Why it matters: Graders reading the spec and the case can score the same
  reply differently. The closing decisions still carry what needs the user,
  so the effect is limited to the "what matters" and "why" answers.
- Suggested response: Use FR-022's words in C33, "the opening and the closing
  decisions".
- Corroborated by: adversarial implementation

### PR-044: The cross-reference family has three fixed findings and plan.md has no reassessment

- Priority: MAJOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - PR-004, PR-029, and PR-039, linked by `Repeats: PR-004`, are all `fixed`
  - `plan.md`: no `## Reassessment` section and no `### PR-004` subsection
- Finding: The method requires a reassessment once a `Repeats` family reaches
  three fixed findings, and the plan carries none.
- Why it matters: Three rounds each found a cross-reference that named an ID
  or shape the target didn't have. The reassessment asks whether one more
  fix per round is the right response or whether the cross-referencing
  itself should change. It doesn't point at an unverified requirement: each
  instance is fixed, and this round found no new one.
- Suggested response: Add `## Reassessment` with `### PR-004` to plan.md,
  giving the five answers and a choice of continue, redesign, or escalate.
- Corroborated by: requirements and traceability

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001, FR-002 | plan.md § Summary 1, § Implementation order 4 | covered by C13, C14 |
| FR-003 | plan.md § Implementation order 4, § Guide source text | covered by C13, C26, C32 |
| FR-004 | plan.md § Summary 1 | covered by walkthrough C15 |
| FR-005 | plan.md § Summary 2, § Changes after the first plan review 2 | covered by C1, C2, C25 |
| FR-006, FR-007, FR-010 | data-model.md rules 1, 2, 5 | covered |
| FR-008 | data-model.md rule 3 | covered by C5, C11 |
| FR-009 | data-model.md rule 4, research R1 | covered by C6, C7; PR-041, PR-042 |
| FR-011 | plan.md § Changes after the first plan review 1 | covered by C9, C21 |
| FR-012, SC-002 | plan.md § Implementation order 3, 9, § Open for the maintainer 5 | covered by C11, C23 |
| FR-013 | plan.md § Constraints, research R3 | covered by C22, C35 |
| FR-014, SC-005 | plan.md § Summary 4 | covered by C17, C15 |
| FR-015 | plan.md § Constraints | covered by C15, C19, C20 |
| FR-016, SC-003, SC-004 | plan.md § Implementation order 7 | covered by C18 |
| FR-017 | plan.md § Implementation order 4, § Guide source text 2 | covered by C26, C36 |
| FR-018, SC-006 | plan.md § Implementation order 7 | covered by C24, C27, C28 |
| FR-019 | plan.md § Open for the maintainer 3 | covered by C30, C31 |
| FR-020 | plan.md § Open for the maintainer 2 | covered by C29, C31 |
| FR-021 | plan.md § Implementation order 4 | covered by C32, C36 |
| FR-022, SC-007 | plan.md § Implementation order 7 | covered by C24, C33, C34; PR-043 |
| SC-001 | data-model.md rule 1 | covered |
| US2 scenario 8 | plan.md § Changes after the first plan review 1 | covered by C21 |
| US3 scenarios 8, 9 | plan.md § Changes after the prioritization decision | covered by C32, C33 |
| PR-012 answer (exception handover and review obligation) | plan.md § Open for the maintainer 5, data-model.md rule 4 | covered by C5, C6, C11, C23, C30, C31; PR-041 |
| AC3, AC6, AC8, AC12 | plan.md § Open for the maintainer | answers recorded; criteria stay open by the maintainer's decision |
| AC10 | plan.md § Changes after the first plan review 2 | covered by C25 |
| Shared defaults criteria 1 and 2 | plan.md § Summary 1 and 4 | covered by O11, O15, O23 |

## Assumptions challenged

- A handover keeps its key and changes its issue. Explicit in data-model.md
  rule 4 and the maintainer's PR-012 answer. Untested, PR-041.
- A readable `main` with no inventory is the only path that accepts every
  exception. Explicit in research R1. Untested, PR-042.
- `origin/main` is readable wherever the suite runs. Explicit in research R1.

## Reviewer disagreement

- None identified. This review agrees with the testing review that TR-023 and
  TR-024 aren't material, since C23 and its completion criterion verify every
  owning issue whatever the automated check does.

## Strengths worth preserving

- C23 turns the maintainer's PR-012 conditions into one walkthrough with a
  merge hold, and the completion criteria repeat the hold, so the human
  review obligation can't be skipped quietly.
- Every grading case names a known failure, so each failing branch runs at
  least once.
- C26 and C32 pin the two sections word for word with only the heading level
  free, and C36 covers the paraphrase a phrase check can't.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
