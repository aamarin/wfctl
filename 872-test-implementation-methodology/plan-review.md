# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | f9c0b95044909493b638ae8ede051a0c2f96c838 | technical strategy |
| spec.md | 828368842804c2898623931493c138cced6ff6cd | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | a270b77b83b65f8cc68e4177f0f40397fee19692 | design-record index |
| docs/architecture/design/872-test-guidance-split-by-reason-to-change.md | fb48d6aa69be406d819eb85acbef7208fba0702a | design record |
| docs/architecture/implementation-evidence-in-test-plan.md | b74a415b6f957fdfd450f98b7aa252009ac2271e | design record (level 2, named by plan.md §Design records) |
| research.md | 62dbc2c79b6f9d6cc6cb6a586d2dc7ee9e2ccc1d | planning evidence |
| data-model.md | 37b1863fea3b27dd2e333bb53d121bba4582ff80 | planning evidence |
| quickstart.md | 4a0a097d5f9920170da1ff0063a45f235478043a | planning evidence |
| contracts/implementation-section.md | fc0cae440e1a75bf94cdc3e99ae45752a686938d | contract |
| test-plan.md | 08ccf0715205af3756609ab0e41e7c8898879407 | test plan |
| docs/architecture/test-plan-in-spec-folder.md | ed4ccfd53c16450939eeeac77878536606ef86cf | accepted record |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 | accepted record |
| wfctl/agents/skills/test-planning/SKILL.md | 080c16c16d3f6589fc304aa814054c157dae5489 | existing code inspected |
| wfctl/agents/skills/test-planning/references/plan-contract.md | 248e11b873cf58b9653c5f127a7abe68733dc174 | existing code inspected |
| wfctl/agents/skills/test-planning/references/implementing-the-plan.md | 7751a393e92a0eb109c90664be2ecd9599d74b0f | existing code inspected |
| wfctl/agents/skills/test-planning/examples/localized-bug.md | dfef60d8ac5ee00e7d4b9bb05e421927738ece1f | existing code inspected |
| wfctl/agents/skills/test-planning/examples/cross-boundary-feature.md | d463b28d99ae94518d7594208a07c73fc1fd9fc8 | existing code inspected |
| wfctl/agents/skills/clean-code/references/tests.md | 19bf33f787b543c7aec598d85fbbda04f37e2ede | existing code inspected |
| wfctl/agents/skills/design-passes/SKILL.md | c707815c470d787e78f4b18b2c46991a41546540 | existing code inspected |
| wfctl/agents/commands/speckit.implement.md | dad6c00dcf1a0074562dec4e53219967d4bae4b2 | existing code inspected |
| wfctl/agents/commands/plan-review.md | 64a76a568693acf51ad364a56149075769f8a6d0 | existing code inspected |
| plan-review.plan.md | b1a52b81f7a6ca4b3745dc8118dc828b944c902c | base of this re-review |

## Review scope

- Re-review: the plan copy's identity equals the earlier report's `plan.md` row
- Changed since the earlier report, from the diff of the copy against `plan.md`:
  `plan.md §Summary` only. The `Implementation` section is now one "whose
  pending line the planning agent writes on a new plan and which the
  implementing agent fills in". Reviewed together with `plan.md §Constitution
  Check` (the ownership line) and `§Source Code` (the `plan-contract.md` and
  `SKILL.md` rows), which name the section's writers
- Named as changed by the invoking command, each re-read in full with the whole
  of `plan.md` reviewed against it:
  - `spec.md` (identity changed): FR-001 now says the planning agent writes only
    the pending line and the implementing agent fills it in
  - `contracts/implementation-section.md` (identity changed): `§Placement and
    ownership` now says the planning agent writes only the pending line and
    never removes it
  - `test-plan.md` (identity changed): the C12 row in `Cases` reads O13 with a
    blank `Fails before`; the C12 row in `Implementation` names #961; the
    `Inputs` rows for `spec.md`, `plan.md`, and the contract carry the new
    identities, which match the files
  - `implementing-the-plan.md`, `plan-contract.md`, `speckit.implement.md`,
    `design-passes/SKILL.md`, and both examples, changed by commit `cdfe3d56`
    (CodeRabbit's review of PR #969), with the tests that pin it in `897a2516`.
    Their identities equal the earlier report's rows where it had them: the
    earlier review ran after `cdfe3d56` landed but inspected these files
    narrowly, for other claims. This review re-read each in full and read both
    commits' diffs. The two examples were dropped from the earlier report and
    get rows again here
- Every other input row matches its file now
- The open state of #961 and PR #969's body naming it were read with `gh`
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification (including the test plan read
  with the verification lens against the spec)
- Conditional lenses: security and reliability did not apply, since the change
  is Markdown guidance plus tests that read it, adds no gate, and crosses no
  trust boundary
- Reviewers: the lenses above, run in sequence by one agent in a fresh context

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 2

No BLOCKER findings identified in this review. The two findings the earlier
review left open are fixed (PR-014, PR-015), so all fifteen earlier findings
are now fixed. Two new MINOR findings, both from the CodeRabbit fixes: nothing
says what happens to the `Implementation` section when a commit lands after
the completion record, and this branch's own section shows it, missing the
five tests `897a2516` committed failing (PR-016); and the three rules those
fixes added to the shipped guidance aren't in the spec, the feature's contract,
or the test plan (PR-017).

## Findings

### PR-001: This branch commits its tests before the reference they are meant to follow exists

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Implementation order` steps 1 and 2: a stub `implementing-the-plan.md` holding only its title is committed first, so the tests that read it fail on their assertions
  - `test-plan.md §Cases` C9: says the tests were committed against the contract while the reference was a stub
- Finding: The order no longer produces a `FileNotFoundError` failure, and the test plan states how C9 relates to tests written before the reference was filled.
- Why it matters: The branch's own evidence meets FR-004.
- Suggested response: Fixed by `plan.md §Implementation order`.
- Corroborated by: requirements and traceability, adversarial implementation and verification

### PR-002: A recorded failing commit stops resolving after a rebase, and the guidance says nothing about it

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `spec.md §FR-019`; `contracts/implementation-section.md §Rules` 9; `test-plan.md` O19, C17
- Finding: The rewrite and squash cases each have a rule, a requirement, and a case.
- Why it matters: SC-004's check has a defined answer for a dangling id.
- Suggested response: Fixed by FR-019 and contract rule 9.
- Corroborated by: adversarial implementation and verification

### PR-003: The no-spec route has no step after the code that finishes the Implementation section

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md §FR-018`; `plan.md §Source Code` (design passes row); `contracts/implementation-section.md §Rules` 10; `test-plan.md` O17, C15
  - `wfctl/agents/skills/design-passes/SKILL.md` step 5: the refactor pass, then the gap analysis and the section, before step 6 hands off
- Finding: The no-spec deadline is named, placed in a file the plan edits, and has a case. The CodeRabbit fix moved the gap analysis after the refactor inside step 5, which the plan's row still describes.
- Why it matters: Both routes have a point after the code where the section is complete.
- Suggested response: Fixed by FR-018 and the design passes row in `plan.md §Source Code`.
- Corroborated by: requirements and traceability

### PR-004: `Fails before` means "regression" in the contract and "every new case" in this feature

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §FR-003`; `plan.md §Source Code`; `contracts/implementation-section.md §Rules` 2; `test-plan.md` O18, C16
  - `plan-contract.md`, `test-planning/SKILL.md`, and `speckit.implement.md` each state "expected to fail on the code before the change"
- Finding: The plan decides the column is redefined and lists every file that defines it.
- Why it matters: The planner and implementer read one rule.
- Suggested response: Fixed by FR-003 and the three rows in `plan.md §Source Code`.
- Corroborated by: architecture and boundaries, adversarial implementation and verification

### PR-005: The examples record real changes whose history can't supply the evidence FR-013 asks of them

- Priority: MAJOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `spec.md §FR-013`, `§FR-021`; `plan.md §Source Code` and `§Implementation order` step 4; `test-plan.md` O21, C10
  - Both examples' `Implementation` sections open by saying they're illustrative and use `<commit-n>` placeholders
- Finding: The plan chooses the illustrative framing, and a case checks it.
- Why it matters: No example presents invented ids as a real change's record.
- Suggested response: Fixed by FR-021 and the examples row in `plan.md §Source Code`.
- Corroborated by: adversarial implementation and verification

### PR-006: "After Assessment" and "last, after Open clarifications" describe the placement two ways

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `spec.md §FR-001`, `test-plan.md` O1, `contracts/implementation-section.md §Placement and ownership`, and `implementation-evidence-in-test-plan.md §Consequences` all say last, after `Open clarifications`
  - `wfctl/agents/commands/plan-review.md` 5.6 places a missing `Assessment` before `Open clarifications`; `test-plan.md` O24, C19
- Finding: The placement reads one way everywhere, the record included.
- Why it matters: Agents writing a plan by hand follow the prose, which agrees with the pinned tuple.
- Suggested response: Fixed by FR-001, the contract, the record, and the `/plan-review` row.
- Corroborated by: architecture and boundaries

### PR-007: The test plan leaves SC-004, FR-002's last-run commit, and two edge cases without a case

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O23 and C18 (SC-004); C2 (FR-002); O19, O20, C17 (squash and sub-feature edge cases)
- Finding: Each gap the earlier review named has an obligation and a case.
- Why it matters: The walkthrough can't pass with ids nobody tried.
- Suggested response: Fixed in `test-plan.md`.
- Corroborated by: requirements and traceability

### PR-008: Two sub-features in one wave write the same parent plan, with no rule for it

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `spec.md §FR-020`; `plan.md §Sub-features`; `contracts/implementation-section.md §Placement and ownership`
- Finding: The writer rule and the store order are stated.
- Why it matters: Rows keyed by case id and written only by their owner don't overwrite each other.
- Suggested response: Fixed by FR-020 and `plan.md §Sub-features`.
- Corroborated by: architecture and boundaries

### PR-009: The contract's example shape nests `##` and `### Cases` headings inside the section

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `contracts/implementation-section.md §Shape`: the subsections are `Case evidence` and `Gaps`, and the fenced example carries no heading lines
- Finding: The fence carries no heading for `_section` or `_subsection` to stop at.
- Why it matters: C2's test can read the whole section.
- Suggested response: Fixed in the contract.
- Corroborated by: adversarial implementation and verification

### PR-010: Focused feedback, regression runs, and `wfctl verify` from the issue's handoff are neither planned nor ruled out

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md §FR-011`, `§FR-022`; `plan.md §Running tests` and the `tests.md` row in `§Source Code`
- Finding: The run cadence and regression checks are placed: general terms in the craft reference, wfctl commands in `AGENTS.md` and the wrapper.
- Why it matters: The issue's acceptance list reads against a stated answer.
- Suggested response: Fixed by FR-011, FR-022, and `plan.md §Running tests`.
- Corroborated by: requirements and traceability

### PR-011: SC-001, the quickstart, and the design record still say the installed reference is followed for each test

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §SC-001`; `quickstart.md` steps 1 and 2; `docs/architecture/design/872-test-guidance-split-by-reason-to-change.md §Verification`
- Finding: All three describe the order `plan.md §Implementation order` gives.
- Why it matters: A reader checking SC-001 or the record's verification against the walkthrough finds what was planned.
- Suggested response: Fixed in `spec.md`, `quickstart.md`, and the design record.
- Corroborated by: requirements and traceability, adversarial implementation and verification

### PR-012: The data model still names the `Cases` subsection the contract renamed

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `data-model.md` entity table: "`test-plan.md` § Implementation › Case evidence"
- Finding: The data model and the contract name the subsection the same way.
- Why it matters: The old name collided with the plan's own `Cases` section.
- Suggested response: Fixed in `data-model.md`.
- Corroborated by: architecture and boundaries

### PR-013: O5 doesn't carry the fixtures and test data FR-011 now requires

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O5 and C5 list fixtures and test data; `clean-code/references/tests.md` has a `## Fixtures and test data` heading
- Finding: The obligation and its case carry the topic FR-011 lists.
- Why it matters: A test written to O5 can no longer pass without a fixtures topic.
- Suggested response: Fixed in `test-plan.md`.
- Corroborated by: requirements and traceability

### PR-014: The record now has the planning agent write the pending line, and the spec, plan, and contract still say only the implementing agent writes the section

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `spec.md §FR-001`: "The planning agent writes only its pending line on a new plan, and the implementing agent fills it in."
  - `plan.md §Summary`: "`Implementation`, whose pending line the planning agent writes on a new plan and which the implementing agent fills in"
  - `contracts/implementation-section.md §Placement and ownership`: "The implementing agent fills it in. The planning agent writes only its pending line on a new plan and never removes it, and the assessor never writes it."
  - `implementation-evidence-in-test-plan.md §Consequences`, `test-plan.md` O1, and the shipped `plan-contract.md §Implementation` say the same
- Finding: The three artifacts now name both writers the way the record's `Consequences` does. The "only the implementing agent writes" and "the planning agent never writes" wording is gone from all three.
- Why it matters: A reader taking the contract as the section's shape now puts the pending line in a new plan, as the shipped contract says.
- Suggested response: Fixed in `spec.md`, `plan.md`, and the contract.
- Corroborated by: architecture and boundaries, requirements and traceability

### PR-015: C12's row in `Cases` holds evidence instead of what it shows, and the two C12 rows disagree about the follow-up issue

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C12: "| C12 | walkthrough: the follow-up issue's number in the PR body | O13 | |"
  - `test-plan.md §Implementation › Case evidence` C12: "ran at 44e1403e: filed as #961, which the PR body names"
  - `gh issue view 961`: open, created 2026-12-04; PR #969's body names #961
- Finding: C12 in `Cases` links to O13 again with four cells, and both rows now say the issue was filed, which the tracker confirms.
- Why it matters: FR-015 traces from C12 to O13, and its evidence matches the tracker.
- Suggested response: Fixed in `test-plan.md`.
- Corroborated by: requirements and traceability, adversarial implementation and verification

### PR-016: Nothing says what a commit after the completion record does to the `Implementation` section, and this branch's own section shows the gap

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `spec.md §FR-018` and `contracts/implementation-section.md §Rules` 10: rows are written as each test is committed, and the section is complete before `wfctl step complete implement` or before design passes step 6. Neither says anything about a commit after that point. Rule 9 covers a rebase or an amend, not a commit added on top
  - `wfctl/agents/commands/speckit.implement.md` §Refactor: the gap analysis now follows the refactor pass "because a refactor can add or move a decision in those lines". The same section says a step 9c fix that changes production code gets the refactor pass again, and says nothing about the gap analysis or the section then
  - `test-plan.md §Implementation › Case evidence`: every row stops at `44e1403e`. Commit `897a2516` added five tests, each committed failing on the guidance at `f0148a24` by its own commit message, and `cdfe3d56` made them pass. No row names those tests, their failing commit, or the commit they pass at
- Finding: The section is defined as complete at the completion record, but the shipped flow and this branch both change the code after it, through a 9c fix or a review fix. Whether such a commit adds rows for the tests it brings and reruns the gap analysis over what it changed, or the section stays a record of the tree at the completion record, is unstated.
- Why it matters: The post-code testing reviewer (#879) and the maintainer read the section as the change's test evidence. On this branch they'd find no record that the CodeRabbit tests failed first, though they did, and no gap analysis over the lines `cdfe3d56` changed. The reasoning the wrapper now gives for running the analysis after the refactor applies equally to a later fix.
- Suggested response: Say in FR-018, the contract's rule 10, and the reference's "When the section is done" what a later commit does: add rows for the tests it adds, with their failing commit, and rerun the gap analysis over the lines it changes. Then have the implementing agent add this branch's `897a2516` tests to its section.
- Corroborated by: adversarial implementation and verification, requirements and traceability

### PR-017: The three rules the CodeRabbit fixes added to the shipped guidance aren't in the spec, the feature's contract, or the test plan

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - Shipped `plan-contract.md §Implementation` rule 6 and `implementing-the-plan.md §Find what the changed code leaves untested`: gaps are "every decision in the changed lines with a branch no test took", which includes the untaken side of a reached decision. `contracts/implementation-section.md §Rules` 6, `spec.md §FR-007`, and the record's `§Decision` still say "every uncovered decision"
  - Shipped `implementing-the-plan.md §Write each failing test before its code`: when two `yes` cases share the code that makes them pass, all their failing tests are committed before that code. `spec.md §FR-005` and the contract's rule 2 don't say it
  - Shipped `speckit.implement.md` and `design-passes/SKILL.md` step 5: the gap analysis runs after the refactor pass. `spec.md §FR-018`, the contract's rule 10, and `plan.md §Source Code` say only that it finishes before the completion record or step 6
  - `test-plan.md §Obligations` and `§Cases`: no obligation or case states any of the three, and the tests that pin them in `897a2516` appear in no row
- Finding: Each rule refines a requirement rather than reversing it, so nothing in the spec contradicts the shipped files. But the feature's contract says it is "the shape `plan-contract.md` gains", and its rule 6 now describes a narrower gap list than the one that shipped. The test plan pins none of the three, so its obligations no longer cover everything the branch's tests check.
- Why it matters: The contract and the test plan are what #879 and the maintainer read for this change's intent. A reader taking "uncovered decision" at its line-coverage meaning would skip the denied path of a permission check that the shipped guidance now requires a disposition for.
- Suggested response: Bring the contract's rule 6 to the shipped wording, add the shared-code rule to rule 2 and the after-the-refactor order to rule 10, with the same in FR-005, FR-007, and FR-018. Have `/test-planning` add an obligation and case for each, citing the requirement it refines.
- Corroborated by: requirements and traceability, architecture and boundaries

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §Summary, §Source Code (plan-contract.md, plan-review.md); contract §Placement | covered |
| FR-002 | contract §Rules 5 | covered |
| FR-003 | plan.md §Source Code (SKILL.md, plan-contract.md, speckit.implement.md); contract §Rules 2 | covered |
| FR-004 | research.md §R3; contract §Rules 2; plan.md §Implementation order step 1 | covered |
| FR-005 | plan.md §Source Code (implementing-the-plan.md) | covered; shared-code rule PR-017 |
| FR-006 | research.md §R5; contract §Rules 4 | covered |
| FR-007 | contract §Rules 6 | covered; gap wording PR-017 |
| FR-008 | research.md §R4 | covered |
| FR-009 | contract §Rules 8; record §Decision | covered |
| FR-010 | plan.md §Source Code | covered |
| FR-011 | plan.md §Source Code (tests.md) | covered |
| FR-012 | plan.md §Technical Context, §Constitution Check | covered |
| FR-013 | plan.md §Implementation order step 4 | covered |
| FR-014 | research.md §R6; plan.md §Source Code (source-map.md) | covered |
| FR-015 | plan.md §Implementation order step 6 | covered |
| FR-016 | research.md §R4; contract §Rules 7 | covered |
| FR-017 | contract §Rules 3 | covered |
| FR-018 | plan.md §Source Code (speckit.implement.md, design-passes); contract §Rules 10 | covered; after the completion record PR-016, order PR-017 |
| FR-019 | contract §Rules 9 | covered |
| FR-020 | plan.md §Sub-features; contract §Placement | covered |
| FR-021 | plan.md §Source Code (examples), §Implementation order step 4 | covered |
| FR-022 | plan.md §Running tests | covered |
| SC-001 | plan.md §Implementation order steps 1, 2, 5 | covered; this branch's later tests PR-016 |
| SC-002 | plan.md §Implementation order step 4 | covered |
| SC-003 | plan.md §Technical Context | covered |
| SC-004 | plan.md §Implementation order step 5; quickstart.md step 4 | covered |

## Assumptions challenged

- The record's `Decision` still says "Only the implementing agent writes the
  section", and the feature's contract opens with "The implementing agent
  writes it", while `Consequences`, FR-001, and the contract's placement bullet
  give the planning agent the pending line. Read as before, the pending line
  carries no evidence, so the two agree, and this is not filed again. The
  contract's placement bullet says the planning agent "never removes" the line
  where the shipped `plan-contract.md` says "never changes or removes it"; the
  test plan's O1 and C13 cover the shipped wording.
- The localized example now records no gap, and the cross-boundary example
  carries all three dispositions. SC-002 asks for one of each "between them",
  so the pair still meets it, and the localized example now also shows FR-007's
  empty-list sentence.
- A repository whose coverage tool reports lines only can't see the untaken
  side of a reached decision, which the shipped gap rule now asks about. The
  reference says to prefer branch coverage and the `Coverage` line records
  which kind was read, so a reader can tell. Not verified that an agent with
  line coverage alone reads the diff for those decisions.
- The `/plan-review` 5.6 edit is in scope through PR-006, the contract's
  placement rule, and O24.
- Two sub-features in one wave edit only their own rows. Stated in
  `plan.md §Sub-features` and not verified, which is acceptable since this
  feature isn't decomposed.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- Both open findings were fixed in exactly the artifacts they named, with the
  test plan's `Inputs` rows recomputed to match.
- The CodeRabbit fixes each landed with a test committed failing first
  (`897a2516` before `cdfe3d56`), which is the evidence order this feature
  asks for.
- The wrapper and the design passes now give the same reason for running the
  gap analysis after the refactor, in the same words.
- "No new gate" still holds: FR-022 reuses `wfctl verify`, and `§Running tests`
  keeps wfctl commands out of the craft reference.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
