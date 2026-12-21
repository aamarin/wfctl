# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 56489c0d8b781ce7862f97d7332e4039060c4e4d | technical strategy |
| spec.md | 42b1c7dcfd38426982a9ca1645cb5ed0f3d387a7 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 278b1744b7509da23cba1e2bf06647ac745f6dd6 | design-record index |
| research.md | 97c65020b63db974c416cdad094253f95d225594 | planning evidence |
| data-model.md | 5771f74fd09a664301d889bcf850aa04809f857c | data model |
| quickstart.md | ace2cdc07f74f7fa2bab9a2fdaa23d2fb479e03b | quickstart |
| contracts/asking-inventory.md | 495bfae0908baac2b467b55b250bec3d20585294 | contract |
| contracts/narrative-coherence.md | e34ac5494f0dcd22a82cd31464cacf7d0519d4cb | contract (maintainer's guide text) |
| contracts/information-prioritization.md | 36ebbf9237b221164f83b62737003ce8324add5b | contract (guide text) |
| test-plan.md (planned part) | 3e9c9999cc7755c477bb3046a8fb78546c6a93af | test plan |
| testing-review.md | 2e6027bab3f9eaf0e4a4ab79980eff0a9b868512 | testing review |
| agreed-scope.md | fd4312b2188b0b83603c014039abf79e68a3b1c7 | agreed scope |
| docs/architecture/shared-communication-standard.md | 35cacb2d71cc4536111fe06fee2fea0bbf268320 | accepted record |
| docs/architecture/a-rule-is-expressed-as-a-check.md | 81e9a7d67301935f73a6e3b97c9b06284310879f | accepted record |
| docs/architecture/vendor-upstream-skills.md | b2d02b2055d7b000b20c64d09668f7d1bae030d0 | accepted record |
| docs/architecture/agent-facts-stay-per-context.md | 58d81f68e00a8bc29d8b2edabb4eb9c85a2caf7c | accepted record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| plan-review.plan.md | 93d1fcf6f75fcdcc370348bb29b41d7e3cfe142a | base of this re-review |

## Review scope

- Re-review: the plan copy's identity equals the earlier report's `plan.md`
  row. The diff adds `contracts/information-prioritization.md` to the tree,
  C32 and C33 to implementation order steps 4 and 7, a rewritten § Changes
  after the first plan review item 1 (PR-025), § Changes after the
  maintainer's information prioritization decision, and § Guide source text
  (PR-026). Reviewed together with § Implementation order, § Project
  Structure, § Constitution Check, and the test plan rows those sections name.
- Changed since the earlier report, each re-read in full: spec.md, design.md,
  the test plan's planned part, contracts/narrative-coherence.md, and the new
  contracts/information-prioritization.md. research.md, data-model.md,
  quickstart.md, contracts/asking-inventory.md, agreed-scope.md, and the five
  records match the earlier report's identities.
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification, scope and simplicity.
- Conditional lenses: security and reliability did not apply. The change adds
  a test and a script that read local files and one git ref, and guide text.
  It crosses no trust boundary and handles no secrets.
- Deterministic checks: `wfctl scope check` printed `✓ scope` and one `⚠
  acceptance-coverage` line: 9 of 13 agreed criteria have an obligation, and
  AC3, AC6, AC8, and AC12 wait on the maintainer through the escalated O20,
  O21, and O22. No `✗` line. As in round 2, the maintainer's answers to E1 -
  E3 are recorded with who gave them and where, so the `⚠` line reflects
  criteria that stay open in this delivery by the maintainer's decision.
- Existing material inspected: the maintainer's verbatim prioritization text
  at the end of the state folder's `maintainer-narrative-coherence.md`, the
  draft `proposal-prioritization.md`, and the session summary's record of the
  maintainer's reply, read to check the contract against its source (PR-036).
  The state folder's `maintainer-presentation-clarification.md`, read to
  confirm that item 9, absent from § Guide source text, is scope rather than
  guide content.
- Testing review: TR-006, TR-007, TR-009, TR-010, TR-011, and TR-012 are fixed
  in `testing-review.md`, so PR-013, PR-014, PR-016, PR-017, PR-018, and
  PR-019 are marked fixed. TR-005, TR-008, and TR-013 - TR-017 are still open,
  so PR-009, PR-015, and PR-020 - PR-024 stay open. TR-018 - TR-022 are new
  and open, and are carried as PR-031 - PR-035 at MINOR.
- Reviewers: the lenses above, run in sequence by one agent in a fresh
  context.

## Summary

BLOCKER: 0
MAJOR: 3
MINOR: 20

No BLOCKER findings identified in this review. Eight earlier findings are
fixed: the guide's source texts are now in plan.md (PR-026), the `asks`
ratchet is defined on an empty `main` inventory and keeps FR-011's reason
(PR-025), and the six testing MAJORs from round 2 are closed (PR-013, PR-014,
PR-016 - PR-019).

All three open MAJORs come from the prioritization change:

1. The spec and plan say the maintainer signed off the prioritization
   contract's text, but the maintainer saw a different draft and replied with
   their own text. The merged wording, and the "moved unchanged" claim about
   coherence step 5, have no recorded yes (PR-036).
2. FR-022 and C33 grade "from the opening alone", which narrows the
   maintainer's "without scanning the entire response" and pulls against
   coherence step 7 and the organization instruction's §6, which both put the
   decision at the end. A reply that follows the guide can fail its grading
   (PR-037).
3. The behavior that moved out of coherence, keeping unrelated maintenance out
   of the decision, is now graded nowhere, though SC-007 names it as Reply 02's
   failure (PR-038).

## Findings

### PR-001: E1, the maintainer's approval of the method, has no recorded answer

- Priority: BLOCKER
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md § Open for the maintainer` item 1
  - `test-plan.md § Open clarifications`: "E1 answered: maintainer: … (chat with the agent, 2026-12-21)"
- Finding: The answer is recorded with who gave it and where.
- Why it matters: The reserved item no longer holds the plan.
- Suggested response: None.
- Corroborated by: requirements and traceability

### PR-002: E2, live walkthroughs for AC6 and AC12, has no recorded answer

- Priority: BLOCKER
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md § Open for the maintainer` item 2
  - `test-plan.md § Open clarifications`: "E2 answered: maintainer: … (chat with the agent, 2026-12-21)"
- Finding: The answer is recorded with who gave it and where.
- Why it matters: AC6 and AC12 are settled as unverified.
- Suggested response: None.
- Corroborated by: requirements and traceability

### PR-003: E3, integration order and the #1155 roadmap entry, has no recorded answer

- Priority: BLOCKER
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md § Open for the maintainer` item 3
  - `test-plan.md § Open clarifications`: "E3 answered: maintainer: … (chat with the agent, 2026-12-21)"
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
  - `testing-review.md` TR-002, fixed; `test-plan.md` O25, C22
- Finding: FR-013 has an obligation and a case. PR-020 carries the narrower gap.
- Why it matters: A link added to a vendored file fails.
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
- Status: open
- Evidence:
  - `testing-review.md` TR-005, open
  - `test-plan.md § Cases` C17, C19; `§ Failure families` P1
- Finding: C17 can fail a correct paragraph and pass two, P1 leaves out C13,
  C14, C17, C26, C31, and C32, and C19 shows little for FR-015.
- Why it matters: The checks can pass on wrong text.
- Suggested response: As TR-005 says.
- Corroborated by: testing review

### PR-010: The inventory drops the question type and conflicting-instruction fields AC10 asks for

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md § Changes after the first plan review` item 2; `test-plan.md` O28, C25
- Finding: The inventory records the question type and any conflicting
  instruction.
- Why it matters: AC10's fields are traced to a file and a test.
- Suggested response: None. PR-029 covers the contract that still shows no `types`.
- Corroborated by: requirements and traceability

### PR-011: Research R4 both lists and excludes `start-session` as an exception

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `research.md § R4`, unchanged: the decision lists `start-session (#434 …)`, and its rationale says it "needs no exception"
  - `design.md § Boundaries and Ownership`, revised this round and still: "Each of those skills gets an exception naming that issue", including `start-session` and `wfctl ask`
  - `plan.md § Implementation order` step 2: "Mark exceptions for the skills research R4 lists"
- Finding: Step 2 still points at R4's list, which includes a skill rule 5
  would fail.
- Why it matters: The exception list is the baseline the maintainer reviews in
  the PR and the table FR-019 prints.
- Suggested response: Drop `start-session` from R4's decision line, or say in
  plan.md that it overrides R4 there, and say in design.md that `wfctl ask` and
  the hook are code with no inventory entry.
- Corroborated by: adversarial implementation

### PR-012: The ratchet compares an exception's key, not its issue

- Priority: MINOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - `data-model.md § Validation rules` 4, unchanged
  - `spec.md` FR-019: the table lists each skill's owning issue
- Finding: A branch can change the issue an exception names without failing
  the ratchet, and the plan doesn't say whether that is intended.
- Why it matters: FR-019's table reports the owning issue to the maintainer.
- Suggested response: Say whether rule 4 compares the issue too, and how a
  handover such as #1246 to #1147 is recorded.
- Corroborated by: adversarial implementation

### PR-013: TR-006, no case shows the "never remove required information" sentence, the organization section, or the clarity rule

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-006, fixed
  - `test-plan.md` C13 now checks the statement, the organization and detail sections, and the clarity section word for word against `plan.md § Guide source text`
- Finding: The guide text FR-003 names is pinned.
- Why it matters: Dropping or rewording the clarity rule now fails.
- Suggested response: None.
- Corroborated by: testing review

### PR-014: TR-007, C26 names no text for the parts the organization section must drop

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-007, fixed; `test-plan.md` C26 names four phrases
- Finding: C26 can fail. PR-032 carries the narrower paraphrase gap.
- Why it matters: FR-017's "MUST NOT repeat" has a check for a verbatim copy.
- Suggested response: None.
- Corroborated by: testing review

### PR-015: TR-008, C26 doesn't say which span of the contract is compared

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-008, open
  - `test-plan.md` C26, C32
- Finding: C26 doesn't say which part of the coherence contract is copied, and
  neither C26 nor C32 says whether the heading level may change.
- Why it matters: The test could demand the failure case or fail a correct copy.
- Suggested response: As TR-008 says.
- Corroborated by: testing review

### PR-016: TR-009, C27 names no failing reply, no pass rule, and leaves Reply 02 unscored

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-009, fixed; `test-plan.md` C27; `spec.md` SC-006
- Finding: C27 names Reply 02 as the known failure, states a pass rule, and
  grades it under this delivery's rubric only.
- Why it matters: O30's failing branch is exercised.
- Suggested response: None.
- Corroborated by: testing review

### PR-017: TR-010, no case grades a reply written by following the new guide

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-010, fixed; `test-plan.md` C24
- Finding: C24 writes and grades two replies from the installed guide. PR-035
  carries the narrower self-grading gap.
- Why it matters: US3 scenario 6 has a case.
- Suggested response: None.
- Corroborated by: testing review

### PR-018: TR-011, C31 misses closing-keyword forms and commit messages, and leaves AC8 off

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` TR-011, fixed; `test-plan.md` C31
- Finding: C31 searches the body and every commit for the nine keywords and
  lists AC8. PR-033 carries the narrower gap.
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
- Status: open
- Evidence:
  - `testing-review.md` TR-013, open; `test-plan.md` C22; `spec.md` FR-013
- Finding: A non-link edit to an upstream file passes.
- Why it matters: The next upstream pull reverts it.
- Suggested response: As TR-013 says.
- Corroborated by: testing review

### PR-021: TR-014, the completion criteria don't name the verify commands or required checks

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-014, open; `test-plan.md § Policy`, `§ Completion criteria`
- Finding: The plan could be called done with ruff, mypy, or the release note
  check unrun.
- Why it matters: The repository's definition of done needs all of them.
- Suggested response: As TR-014 says.
- Corroborated by: testing review

### PR-022: TR-015, C30 doesn't show the script failing on a missing or malformed inventory

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-015, open; `test-plan.md` C30, P2
- Finding: An empty table from an unreadable inventory would read as adoption
  complete.
- Why it matters: Silence reads as success.
- Suggested response: As TR-015 says.
- Corroborated by: testing review

### PR-023: TR-016, C30 pins `pending owner` with no cited source

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-016, open; `test-plan.md` C30
- Finding: The test pins a status string no source gives.
- Why it matters: A reader can't tell whether it is what the maintainer meant.
- Suggested response: As TR-016 says.
- Corroborated by: testing review

### PR-024: TR-017, nothing checks that #1267's frozen material stays unchanged

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-017, open; `test-plan.md` C27, C33; `spec.md` FR-018, FR-022
- Finding: The invariant has no case that tries to break it.
- Why it matters: An edit to #1267's evaluation during grading would go unnoticed.
- Suggested response: As TR-017 says.
- Corroborated by: testing review

### PR-025: The new `asks` rule is undefined on the first baseline and drops the reason FR-011 allows

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md § Changes after the first plan review` item 1: a new or already-`false` entry "follows FR-011 unchanged", and when `origin/main` holds no inventory "the ratchet has nothing to compare, the same as rule 4"
- Finding: The rule on an empty `main` inventory is stated, and FR-011's reason
  is kept for new entries. PR-039 covers an obligation the fix left stale.
- Why it matters: The first inventory can mark a skill that only mentions
  asking as not asking, as the spec's edge case allows.
- Suggested response: None.
- Corroborated by: adversarial implementation

### PR-026: The guide's organization, depth, and clarity text has no source in the spec folder

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md § Guide source text`: the organization instruction, the presentation clarification items the guide uses, and the clarity rule revision 2, quoted, with a map from each of the five sections to its source
- Finding: The source texts are in the spec folder, and step 4 names them.
- Why it matters: The guide can be written and checked from durable artifacts.
- Suggested response: None.
- Corroborated by: adversarial implementation, testing review

### PR-027: The plan says the record already names narrative coherence, and it doesn't

- Priority: MINOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - `plan.md § Changes after the maintainer's narrative coherence decision`, unchanged: "The accepted record already names these defaults"
  - `spec.md § Clarifications` 2026-12-21, first question, unchanged
  - `shared-communication-standard.md § Decision` item 2 names organization, progressive disclosure, and clarity
  - `testing-review.md § Disagreements` item 2 raises the same reading
- Finding: The prioritization paragraph now gives the accurate reason, that
  the new default sits under organization and progressive disclosure. The
  coherence paragraph and its clarification still say the record names it.
- Why it matters: #1338's overrides will key on the defaults the record lists.
- Suggested response: Give the coherence paragraph and its clarification the
  same reason the prioritization paragraph gives.
- Corroborated by: architecture and boundaries, testing review

### PR-028: The implementation order leaves out several failing-first cases and the pre-PR walkthroughs

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `plan.md § Implementation order` steps 1 - 8 name C1 - C9, C11 - C14, C17, C26, C27, C28, C30, C32, and C33
  - `test-plan.md § Cases`: C21, C22, and C25 fail first; C23, C29, C31, and C34 are walkthroughs the completion criteria or the spec need
- Finding: An implementer following the order writes C21, C22, and C25 after
  the inventory they test, and has no step for C23, C29, C31, or C34.
- Why it matters: The completion criteria would catch it late.
- Suggested response: Add C21, C22, and C25 to step 1, C29 and C34 to step 7,
  and C23 and C31 to a step before the PR.
- Corroborated by: adversarial implementation

### PR-029: Planning text still describes the plan before this round's additions

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md § Project Structure` Structure Decision: "everything new lives in `tests/`", beside `.github/scripts/asking_exceptions.py` in the tree above it
  - `plan.md § Technical Context` Storage, and `§ Constitution Check` "one TOML file and one test module's growth"
  - `design.md § Key Assumptions` 1: "The existing install test (C13)", which is C12
  - `contracts/asking-inventory.md`, unchanged: asking entries with no `types`
  - `plan.md § Changes after the maintainer's narrative coherence decision`: "The guide's defaults become four sections, with coherence first", which the next section changes to five with coherence second
- Finding: Five statements describe the plan as it stood before FR-019,
  PR-010, or the prioritization change, or name the wrong case. design.md was
  revised this round and kept the wrong case number.
- Why it matters: A reader of the contract would write an inventory the test
  fails.
- Suggested response: Update the four places, and add the script to the
  complexity statement with FR-019 as its reason.
- Corroborated by: adversarial implementation, scope and simplicity
- Repeats: PR-004 (a cross-reference names an ID or shape the target doesn't have)

### PR-030: C29's reuse rule doesn't check FR-018's release limit

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md` FR-018: grading must not "use any result #1267 hasn't released"
  - `test-plan.md` C29, unchanged
- Finding: A #1267 result that matches on behavior, revision, and conditions
  but hasn't been released passes C29.
- Why it matters: Reusing an unreleased result breaks FR-018.
- Suggested response: Add release status to what C29 records, and count only
  released results.
- Corroborated by: requirements and traceability

### PR-031: TR-018, C24's `Shows` cell omits O36

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-018, open; `test-plan.md` O36, C24
- Finding: O36 lists C24, and C24 doesn't list O36.
- Why it matters: A reader following C24 doesn't learn it carries part of O36.
- Suggested response: As TR-018 says.
- Corroborated by: testing review

### PR-032: TR-019, C26's and C32's phrase checks pass a reworded copy

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-019, open; `test-plan.md` C26, C32; `spec.md` FR-017, FR-021
- Finding: A paraphrase of the overview or the narration rule in the
  organization section passes every phrase check.
- Why it matters: The organization section is condensed from the maintainer's
  text, so a paraphrase is the likely form of a repeat.
- Suggested response: As TR-019 says.
- Corroborated by: testing review

### PR-033: TR-020, C31's closing-keyword search misses two GitHub forms

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-020, open; `test-plan.md` C31; `spec.md` FR-020
- Finding: `Fixes: #1181` and `closes <owner>/<repo>#1181` pass the search.
- Why it matters: Either closes #1181 on merge, which the E2 answer forbids.
- Suggested response: As TR-020 says.
- Corroborated by: testing review

### PR-034: TR-021, C34 names no reply expected to fail

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-021, open; `test-plan.md` O37, C34
- Finding: C34 has no known failure, so its failing branch may never run.
- Why it matters: O37 then shows nothing about ranking dropping a required item.
- Suggested response: As TR-021 says.
- Corroborated by: testing review

### PR-035: TR-022, C24's author grades its own sample replies

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` TR-022, open; `test-plan.md` C24, C27
- Finding: A self-grade can't test "from the reply alone".
- Why it matters: The author knows the context the reply leaves out.
- Suggested response: As TR-022 says.
- Corroborated by: testing review

### PR-036: The prioritization text is described as the maintainer's, but its final wording has no recorded yes

- Priority: MAJOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - `spec.md § Clarifications` 2026-12-21, third question, and FR-021; `design.md § Recommended Direction` 1; `plan.md § Changes after the maintainer's information prioritization decision`: each describes the contract's text as signed off by the maintainer
  - `contracts/information-prioritization.md` preamble: "The maintainer asked for this section on 2026-12-21. Their text is saved word for word … Where the earlier draft differed, the maintainer's wording governs." It records a request, not an approval, and says "A later change to the wording goes back to the maintainer"
  - the state folder's session summary: the maintainer replied by restating their own text, which was "taken as a yes", and the contract was then merged from that text and the draft. The merged text wasn't shown again
  - the maintainer's text has no counterpart for the contract's two examples, "Put what matters most first", item 6, or the `## Evaluation` paragraph
  - `contracts/narrative-coherence.md` preamble: step 5 "moved there unchanged as its item 4 … No other wording changed"; `plan.md`: "moves unchanged as its item 4". The contract's item 4 adds "and separate unrelated maintenance from the primary discussion" to the step 5 the maintainer signed off
- Finding: Every planning artifact treats the contract as text the maintainer
  signed off, and FR-021 and C32 pin it word for word. The record shows the
  maintainer agreed to incorporating their own text, and no record shows them
  agreeing to the merged wording or the change to coherence step 5. The
  coherence contract's "unchanged" claim is inaccurate.
- Why it matters: C32 will hold the guide to this wording, and the contract
  itself says wording changes go back to the maintainer. If the maintainer
  reads the merged text differently at PR review, the guide, C32, and the
  grading move together late. The maintainer signed off the coherence step 5
  text, and its change is described as no change.
- Suggested response: Say in the contract preamble what the 2026-12-21 reply
  agreed to and which sentences the agent added, and correct the "unchanged"
  claims in both contracts and plan.md. Whether the merged wording needs the
  maintainer's yes before implementation, or can be confirmed at the PR review
  E1 already sets, is the maintainer's call.
- Corroborated by: requirements and traceability

### PR-037: "From the opening alone" narrows the maintainer's test and pulls against the decision-at-the-end rules

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - the maintainer's text: "The reader should be able to identify what matters, why it matters, and what requires their attention without scanning the entire response"
  - `spec.md` FR-022, SC-007, US3 scenario 9: "from its opening alone"; `test-plan.md` C33: "from its opening paragraph alone", and the grader quotes "the opening line that answers each"
  - `contracts/narrative-coherence.md` step 1 starts with the objective, and step 7: "End on what needs the user's judgment"
  - `plan.md § Guide source text`, organization instruction §6: multiple decisions are presented "together at the end". §1, which put "whether anything requires my attention" in the opening overview, went to coherence, whose step 1 doesn't carry that clause
  - `contracts/information-prioritization.md` item 1: "Put what matters most first", which the maintainer's text doesn't say
- Finding: The spec and C33 turn "without scanning the entire response" into
  "from the opening paragraph alone". The guide's coherence and organization
  sections tell the agent to open on the objective and end on the decision,
  and no section says the opening must also flag what needs the user. A reply
  that follows the coherence section exactly can fail C33 on "what needs the
  user". The spec says "opening" and C33 says "opening paragraph", which grade
  differently.
- Why it matters: Graders and the agents following the guide have to pick
  between two readings. Under one, C24's sample replies and every recorded
  reply that ends on its decision fail prioritization. Under the other, C33
  isn't the case the spec describes.
- Suggested response: Decide what the opening must carry, for example that it
  names whether a decision is needed while the full decision stays at the end,
  and state it in FR-022 and C33 in the same words. If the guide text has to
  say it, that is a wording change that goes back to the maintainer, like
  PR-036.
- Corroborated by: adversarial implementation, requirements and traceability

### PR-038: Keeping unrelated maintenance out of the decision is graded nowhere after the move

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md` SC-007: Reply 02 "is scored as a failure for mixing an ignore-file change, missing Claude hooks, and a session note into the review decision"
  - `spec.md` FR-022 and `test-plan.md` C33 fail a reply for listing without ranking, narration, quoting workflow instructions, or a dropped required item. None of them names mixing unrelated maintenance into the decision
  - `contracts/information-prioritization.md` item 4; `contracts/narrative-coherence.md § Failure case` table row "prioritization item 4"
  - `test-plan.md` C27 grades the coherence steps, which no longer include step 5
- Finding: The step moved from coherence to prioritization, and neither
  rubric grades it now. C33 names it as the reason Reply 02 fails, but its
  pass rule gives no ground to fail a reply for it.
- Why it matters: SC-007's named outcome can't be observed by its case, and a
  reply that mixes housekeeping into a decision passes if its opening is
  clear. That is the failure Reply 02 showed.
- Suggested response: Add mixing unrelated maintenance into the decision to
  FR-022's and C33's failure list, and have the grader quote the line.
- Corroborated by: adversarial implementation

### PR-039: O24 and C21 still state the new-entry rule the PR-025 fix removed

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md § Changes after the first plan review` item 1: a new `asks = false` entry with a backstop phrase fails "unless its `why` contains the matched phrase and says why"
  - `test-plan.md` O24: "a new entry with `asks = false` fails when its file holds a backstop phrase"; C21: "a new `asks = false` entry whose file says 'ask the user' fails"
- Finding: O24 states the rule without the `why` exception, and C21 doesn't
  say its new entry's `why` lacks the phrase.
- Why it matters: An implementer reading O24 writes a test that contradicts C9.
- Suggested response: Add "unless its `why` explains the mention" to O24, and
  say in C21 that the new entry's `why` doesn't name the phrase.
- Corroborated by: requirements and traceability
- Repeats: PR-004 (a cross-reference names an ID or shape the target doesn't have)

### PR-040: Prioritization item 6 and C34 cover four of the eight always-visible items

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `contracts/information-prioritization.md` preamble: item 6 "restates the always-visible list"; item 6 names material risks, costs, uncertainty, and what each approval permits
  - `plan.md § Guide source text`, presentation clarification item 5: eight items, adding external processing, changes to agreed scope, exceptions to requirements, and independent authorization
  - `test-plan.md` O37, C34: fail a reply that left out "a material risk, a cost, uncertainty, or what an approval permits"
- Finding: Item 6 names half the list it says it restates, and O37 and C34
  check only that half, though C34 points at the whole list.
- Why it matters: A reply that ranks away a change to agreed scope or an
  external transmission passes C34. The full list stays in the detail
  section, so the guide still states it.
- Suggested response: Have C34 check all eight items. Whether item 6 should
  name the whole list is a wording change for the maintainer.
- Corroborated by: requirements and traceability

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001, FR-002 | plan.md § Summary 1, § Implementation order 4 | covered; PR-009 |
| FR-003 | plan.md § Implementation order 4, § Guide source text | covered by C13 |
| FR-004 | plan.md § Summary 1 | covered by walkthrough C15 |
| FR-005 | plan.md § Summary 2, § Changes after the first plan review 2 | covered; PR-029 on the contract |
| FR-006, FR-007, FR-010 | data-model.md rules 1, 2, 5 | covered |
| FR-008 | data-model.md rule 3 | covered; PR-012 |
| FR-009 | data-model.md rule 4, research R1 | covered |
| FR-011 | plan.md § Changes after the first plan review 1 | covered by C9; PR-039 |
| FR-012, SC-002 | plan.md § Implementation order 3, research R4 | covered by C11, C23; PR-011 |
| FR-013 | plan.md § Constraints, research R3 | covered by C22; PR-020 |
| FR-014, SC-005 | plan.md § Summary 4 | covered; PR-009 |
| FR-015 | plan.md § Constraints | PR-009 |
| FR-016, SC-003, SC-004 | plan.md § Implementation order 7 | covered |
| FR-017 | plan.md § Implementation order 4, § Guide source text 2 | covered by C26; PR-015, PR-027, PR-032 |
| FR-018, SC-006 | plan.md § Implementation order 7 | covered by C27, C28; PR-024, PR-030, PR-035 |
| FR-019 | plan.md § Open for the maintainer 3 | covered by C30, C31; PR-022, PR-023 |
| FR-020 | plan.md § Open for the maintainer 2 | covered by C29, C31; PR-030, PR-033 |
| FR-021 | plan.md § Implementation order 4, § Changes after the prioritization decision | covered by C32; PR-032, PR-036 |
| FR-022, SC-007 | plan.md § Implementation order 7 | C33, C34; PR-034, PR-037, PR-038, PR-040 |
| SC-001 | data-model.md rule 1 | covered |
| US2 scenario 8 | plan.md § Changes after the first plan review 1 | covered by C21; PR-039 |
| US3 scenarios 8, 9 | plan.md § Changes after the prioritization decision | C32, C33; PR-037 |
| AC3, AC6, AC8, AC12 | plan.md § Open for the maintainer | answers recorded; criteria stay open by the maintainer's decision |
| AC10 | plan.md § Changes after the first plan review 2 | covered by C25 |
| Shared defaults criteria 1 and 2 | plan.md § Summary 1 and 4 | covered by O11, O15, O23 |

## Assumptions challenged

- The maintainer's restated text is a yes to the merged contract. Implicit in
  every artifact that describes the text as signed off. PR-036.
- A reply's opening can carry what matters, why, and what needs the user while
  the coherence section opens on the objective and ends on the decision.
  Unstated. PR-037.
- Presentation clarification item 9 is left out of § Guide source text. Not a
  finding: it assigns scope between #1181 and #1267 and holds no guide rule.
- `origin/main` is readable wherever the suite runs. Explicit in research R1.

## Reviewer disagreement

- None identified. The testing review's disagreement on whether the record
  names the two new defaults is PR-027's question, raised there as MINOR.

## Strengths worth preserving

- § Guide source text maps each of the five sections to its source and says
  which parts are word for word and which are condensed, so C13, C26, and C32
  have fixed text to pin.
- The prioritization contract's item 6 states that ranking never removes a
  required item, which keeps the new section from competing with the
  required-information part of the record.
- The PR-025 fix states the empty-`main` case in the same terms as rule 4, so
  the two ratchets behave the same on the first baseline.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
