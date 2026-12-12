# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | e9090c2a67cffb1ea0282c2d0647a3c4542ef2cb | technical strategy |
| spec.md | 17f147c57c40af72ca9a93f5d475c7aaa1b36e13 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 022e4cf201cd400d3c81b77c3c8c180d421ef504 | design-record index |
| docs/architecture/design/878-assessment-names-planned-part.md | a24f6c2a68089745dcc697241f705cf9b6f5ee36 | design record |
| docs/architecture/pre-code-testing-review.md | 9d28c220edeb3eadcc8ab1b49f53d6fc25ca0d85 | level-2 record (accepted) |
| research.md | 68ea3bbda76de87f6118816d62c59d135e2accd6 | planning evidence |
| data-model.md | ea1ae1f262a96760f80406b1b2381aa9d783ba9b | planning evidence |
| quickstart.md | 70fd0c57d81284a68dd61d22f8f3a919d46d68b4 | planning evidence |
| contracts/testing-review-report.md | 65ba013f7dcfc764e3236982a809e4b5c6033ff2 | contract |
| contracts/assessment-section.md | c22ea1587ba1df030600cfdcfb57c503f4ff3298 | contract |
| test-plan.md | 2cec54c120a03779f22a1a019b6a31bf03483419 | test plan |
| testing-review.md | f67899f571eff530f9a23c4fed59c12446466bb2 | testing review |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 | testing policy |
| plan-review.plan.md | e9090c2a67cffb1ea0282c2d0647a3c4542ef2cb | base of this re-review |

## Review scope

- Re-review: the plan copy's identity equals the earlier report's `plan.md`
  row (`e9090c2a…`).
- Changed since the earlier report, in `plan.md`: nothing. The diff of the
  copy against `plan.md` is empty, so the review rests on the inputs that
  changed.
- Inputs that no longer matched their earlier rows, each re-read in full with
  the whole of `plan.md` reviewed against it: `test-plan.md` (cases C44 to C53
  added, C14, C18, C34, C42, C43 and O3, O5, O6, O8, O12, O13, O14, O16, O18,
  O26, P1, P4, P8 revised, the `Implementation` section filled in, and a new
  `Assessment`) and `testing-review.md` (a re-review of the planned part
  `3a39ec84…`). `spec.md`, both design records, `design.md`, `research.md`,
  `data-model.md`, `quickstart.md`, both contracts, and `testing-policy.md`
  match their earlier rows.
- Testing review: `testing-review.md` reports 18 `TR` findings, 5 open
  (TR-005, TR-010, TR-016, TR-017 MAJOR; TR-018 MINOR) and 13 fixed. The
  earlier carried findings for the fixed ones are marked `fixed`. TR-005 and
  TR-010 stay carried as PR-020 and PR-025. TR-016, TR-017, and TR-018 are new,
  carried as PR-032, PR-033, and PR-034 at the testing review's priorities,
  under `Verification Gap`, with the `TR` ID in the title and the
  `test-plan.md` evidence.
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification, with verification, risk,
  dependency, and scope read under them.
- Conditional lenses: security and reliability applied narrowly, as before:
  the change adds an exact `sed` grant whose point is to keep an in-place edit
  out, and an unattended run that meets a missing grant stops. It touches no
  secret, no sensitive data, and no external input.
- Test plan: read with the verification lens against `spec.md`. Every row of
  its `Inputs` table that names a planning file or a record matches that file
  now. The issue row was not recomputed. The planned part identity
  `b17f493b…` is the one its `Reviewed` line and `testing-review.md` record.
- Constitution: none at `.specify/memory/constitution.md`; the review went on
  without one.
- Existing behavior checked, narrowly: `sed -e '/^## Assessment$/,$d'` on a
  CRLF `## Assessment` line deletes nothing, so the heading doesn't end the
  planned part (PR-035).
- Reviewers: the lenses above, run in sequence by one fresh-context agent.

## Summary

BLOCKER: 0
MAJOR: 4
MINOR: 5

No BLOCKER findings identified in this review. The testing review's two
BLOCKERs are fixed: C44 checks that both hosts start the reviewer in a fresh
context (PR-016, TR-001), and C45 and C48 check and show the comparison with
`exceptions/spec.md` (PR-017, TR-002). Thirteen earlier findings are fixed in
all.

All four open MAJOR findings are the testing review's, carried at its
priorities: no case shows step 4 stopping with a BLOCKER open or reassessing
on re-entry (PR-020, TR-005); C14 and C17 check less than SC-001 and SC-004
state (PR-025, TR-010); C49 doesn't require a BLOCKER (PR-032, TR-016); and
C46 shows a failure family rather than an obligation (PR-033, TR-017). Of the
open MINOR findings, PR-014, PR-015, and PR-031 carry over unchanged, PR-034
is TR-018, and PR-035 is new: a CRLF test plan's planned part takes in its own
`Assessment`, so its identity can never match.

## Findings

### PR-001: The spec-route Assessment departs from both design records without saying so

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `spec.md §FR-008`, `pre-code-testing-review.md §Decision`,
    `878-assessment-names-planned-part.md §Decision`: unchanged, and in
    agreement.
- Finding: Fixed in an earlier review, and still fixed.
- Why it matters: #912's check can read one line shape.
- Suggested response: None.
- Corroborated by: architecture and boundaries, requirements and traceability

### PR-002: Implement's planned-part check leaves three states undefined

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Phase C` items 1-3; `test-plan.md` C38, C41 (now run on five
    scratch plans).
- Finding: Fixed in an earlier review, and still fixed.
- Why it matters: An exempted or in-flight feature isn't blocked at implement
  with no way through.
- Suggested response: None.
- Corroborated by: adversarial implementation and verification

### PR-003: A carried testing BLOCKER that doesn't cite `test-plan.md` would be routed to revise

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Phase A` item 5 and `§Phase B` items 2-3; `test-plan.md` O32,
    C39.
- Finding: Fixed in an earlier review, and still fixed. Every `TR` finding in
  `testing-review.md` cites `test-plan.md`.
- Why it matters: The revise loop PR #924 closed stays closed.
- Suggested response: None.
- Corroborated by: adversarial implementation and verification, architecture
  and boundaries

### PR-004: The planned-part grant has no named site on the no-spec route and no case that sees it work

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `plan.md §Phase B` item 7 and `§Phase C`; `test-plan.md §Assumptions`.
- Finding: Fixed in an earlier review, and still fixed.
- Why it matters: An implementer doesn't have to choose where the grant goes.
- Suggested response: None.
- Corroborated by: adversarial implementation and verification, security and
  reliability

### PR-005: The spec route's walkthrough is unseeded, so its carry and its `adequate` branch may go unseen

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C34: a seeded copy run through both reviewers in §6's order.
- Finding: Fixed in an earlier review for the carry. The `adequate` branch is
  PR-014.
- Why it matters: FR-010's carry is seen on a plan known to have a gap.
- Suggested response: None.
- Corroborated by: requirements and traceability, adversarial implementation
  and verification

### PR-006: C29 as a suite test needs a merge base CI doesn't fetch, and binds every later branch

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C29 is a `review` case, and O24's level is `review`.
- Finding: Fixed in an earlier review, and still fixed.
- Why it matters: CI and later branches are unaffected.
- Suggested response: None.
- Corroborated by: adversarial implementation and verification

### PR-007: FR-019's host statements aren't in the host phases, and C5 checks half of O4

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Phase B` item 5 and `§Phase C`; `test-plan.md` C5.
- Finding: Fixed in an earlier review, and still fixed.
- Why it matters: Each host's edit is in its phase.
- Suggested response: None.
- Corroborated by: requirements and traceability

### PR-008: §1's planned-part comparison leaves the whole-file row and a missing testing report unstated

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Phase B` item 1; `test-plan.md` O8, C35, C50.
- Finding: Fixed in an earlier review, and still fixed. C50 now observes the
  mismatch choosing review (PR-019).
- Why it matters: Revise mode survives, and the upgrade path is defined.
- Suggested response: None.
- Corroborated by: adversarial implementation and verification

### PR-009: Phase A doesn't say the skill writes `Assessment` on the no-spec route only

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Phase A` item 2 and `§Phase B` item 5.
- Finding: Fixed in an earlier review, and still fixed.
- Why it matters: The two-writer case doesn't arise.
- Suggested response: None.
- Corroborated by: architecture and boundaries

### PR-010: Several scenario branches and edge cases have no case

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C37, O11 with C14 and C15, C13 and C18, O30 and C36.
- Finding: Fixed in an earlier review, and still fixed.
- Why it matters: The common no-spec path is exercised.
- Suggested response: None.
- Corroborated by: adversarial implementation and verification

### PR-011: Small plan-text gaps: the `Testing adequacy` row's states and the file count

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Phase B` item 6 and `§Technical Context`.
- Finding: Fixed in an earlier review, and still fixed.
- Why it matters: The scan row wfctl reads has a status for every case.
- Suggested response: None.
- Corroborated by: requirements and traceability

### PR-012: Text left from the first FR-008 answer still names the old writer or a report line

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §User Story 1` scenario 2 and `§Clarifications`, first bullet;
    `test-plan.md` C30.
- Finding: Fixed in the earlier review, and still fixed.
- Why it matters: The shipped contract is what #912 reads as the writer.
- Suggested response: None.
- Corroborated by: requirements and traceability

### PR-013: Implement's pending branch reads the pass state, and its wrapper grants no way to read it

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `test-plan.md` C38, C41.
- Finding: Fixed in the earlier review, and still fixed.
- Why it matters: An unattended implement on a pending `Assessment` stops at
  the rule rather than at a prompt.
- Suggested response: None.
- Corroborated by: adversarial implementation and verification

### PR-014: User Story 1's `adequate` branch rests on an unseeded run

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md §User Story 1` scenario 2: on a test plan with no open gap,
    `/plan-review` leads to `Assessment` reading `adequate`.
  - `test-plan.md` O6 cites scenario 2 with C6, C15, C16, C52. C15's evidence
    says "The `adequate` branch through `/plan-review` isn't shown (PR-014)".
  - `test-plan.md` C17's evidence: the README claim got `adequate`, on the
    no-spec route, through no `/plan-review`.
- Finding: Unchanged. No case runs `/plan-review` on a plan known to have no
  gap and reads `adequate` from it.
- Why it matters: Bounded: the verdict wording is checked by C27, C17 now shows
  the testing reviewer writing `adequate`, and the branch is a one-line
  difference.
- Suggested response: Record in O6 that C17 shows the `adequate` write, or run
  C34 once on the unseeded copy.
- Corroborated by: requirements and traceability. The testing review reads
  this branch as shown; see `## Reviewer disagreement`.

### PR-015: Phase C doesn't say what lifts the no-spec stop or how a restarted session knows the one refinement is spent

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `test-plan.md` C13: design passes step 4 names "what lifts the stop", and
    its evidence names a test for it.
  - `plan.md §Phase C`, `spec.md §FR-015`, `§FR-022`: none says what lifts the
    stop.
- Finding: Unchanged. The restart half is settled by C13 and C51. What lifts
  the stop has no source in a planning artifact, so the case checks wording the
  implementer chose.
- Why it matters: Small, since a no-spec change rarely stops twice, but the
  rule C13 checks has no planning source to check it against.
- Suggested response: Say in `§Phase C` what lifts the stop, presumably a
  refinement that records the person's decision, followed by the reassessment
  a mismatch triggers.
- Corroborated by: adversarial implementation and verification; PR-020
  (TR-005) asks for the case that re-enters step 4

### PR-016: TR-001, no case shows that either host starts the reviewer in a fresh context

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C44: `/plan-review` §6 and design passes step 4 both start
    the testing reviewer in a fresh context where the host can start one; O12
    and O14 list it.
  - `testing-review.md` TR-001, `fixed`.
- Finding: Fixed by C44.
- Why it matters: Independence from the planning agent is now checked on both
  hosts.
- Suggested response: None.
- Corroborated by: testing review

### PR-017: TR-002, O18's case never checks that the reviewer reports a contradiction with `exceptions/spec.md`

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C45 (the skill's steps compare the plan with the reason) and
    C48 (a walkthrough in which the review reports an obligation the reason
    doesn't cover); O18 lists both.
  - `testing-review.md` TR-002, `fixed`.
- Finding: Fixed by C45 and C48.
- Why it matters: FR-016's comparison is now checked and seen.
- Suggested response: None.
- Corroborated by: testing review

### PR-018: TR-003, no walkthrough seeds a requirement with no obligation

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C49: O27 and C32 removed, so FR-023 has no obligation.
  - `testing-review.md` TR-003, `fixed`.
- Finding: Fixed by C49. What C49 still leaves out, the priority, is PR-032
  (TR-016).
- Why it matters: The requirement-coverage part of the rubric runs on a seeded
  gap.
- Suggested response: None.
- Corroborated by: testing review

### PR-019: TR-004, no case observes `/plan-review` choosing review on a planned part mismatch

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C50: §1 chooses revise with every row matching and review
    once an obligation is refined; O8 lists it.
  - `testing-review.md` TR-004, `fixed`.
- Finding: Fixed by C50.
- Why it matters: The mismatch-to-review decision is observed.
- Suggested response: None.
- Corroborated by: testing review

### PR-020: TR-005, no case re-enters step 4 after its stop or after a refinement

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md §FR-015`, `§FR-022`, `§User Story 2` Independent Test ("see a
    BLOCKER, one reassessment, and a stop").
  - `test-plan.md` C18 now expects "a stop … or the outcome escalated to a
    person and the BLOCKER `fixed`", and its evidence shows the escalation
    path. C51 re-enters step 4 only on folders with no BLOCKER open. P2 still
    names C18 as the case that "stops on an open BLOCKER".
  - `testing-review.md` TR-005, `open`.
- Finding: Narrowed: C51 now re-enters step 4, but only where going on is
  right. No case runs step 4 to a stop with a BLOCKER open, re-enters it there,
  or refines and sees it reassess. C13 and C31 check the text only.
- Why it matters: The stop and the restart that meets it again are what FR-015
  and FR-022 exist for.
- Suggested response: Add a walkthrough on a scratch no-spec folder with an
  open BLOCKER and a matching `Reviewed` line, enter step 4 from a new session
  and see it stop, then refine and see it reassess; point P2 at that case.
- Corroborated by: testing review; PR-015 covers the plan text for the same
  stop

### PR-021: TR-006, the planned part command is run only on the `## Assessment` heading

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C47: each of the three headings, five near misses, and none
    present; P1 names it.
  - `testing-review.md` TR-006, `fixed`.
- Finding: Fixed by C47.
- Why it matters: Each expression of the command is exercised.
- Suggested response: None.
- Corroborated by: testing review; PR-035 notes what C47's CRLF row implies

### PR-022: TR-007, no case compares the copies of the planned part command

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C46: every copy of the command under `wfctl/agents/` is the
    same, and each grant is the same three expressions; P4 names it.
  - `testing-review.md` TR-007, `fixed`.
- Finding: Fixed by C46. Its `Shows` cell is PR-033 (TR-017).
- Why it matters: The copies are held equal.
- Suggested response: None.
- Corroborated by: testing review

### PR-023: TR-008, no case checks that the reviewer leaves the plan's sources unchanged

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C34: "every other input hashing the same afterwards", and
    it shows O3.
  - `testing-review.md` TR-008, `fixed`.
- Finding: Fixed by C34. That O3 doesn't list C34 is PR-034 (TR-018).
- Why it matters: FR-003's limit on the sources is observed.
- Suggested response: None.
- Corroborated by: testing review

### PR-024: TR-009, C42 and C43 are new cases for added behavior with a blank `Fails before`

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C42 to C47 read `yes`.
  - `testing-review.md` TR-009, `fixed`.
- Finding: Fixed.
- Why it matters: The completion criterion checks them failing first.
- Suggested response: None.
- Corroborated by: testing review

### PR-025: TR-010, C14 and C17 check less than SC-001 and SC-004 state

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md §SC-001` ("exactly one open BLOCKER … on each route"),
    `§SC-004`, `§User Story 4` scenario 2 (quotes the policy's exclusion and
    names the maintainer).
  - `test-plan.md` C34 now counts exactly one BLOCKER on the spec route. C14,
    the no-spec route's case, still looks for "a BLOCKER citing that
    obligation", and C17 for "a BLOCKER naming the maintainer".
  - `testing-review.md` TR-010, `open`.
- Finding: Narrowed to the no-spec route and the claim path. A reviewer that
  splits the seeded gap into several BLOCKERs passes C14, and one that names
  the maintainer without quoting the rule, or reviews obligations on a claim
  plan, passes C17. C14's evidence records findings beyond the seeded
  one.
- Why it matters: The cases don't observe the outcomes the spec states.
- Suggested response: Have C14 count exactly one open BLOCKER for the seeded
  gap, and have C17 check that the `wfctl/agents/` claim's finding quotes the
  exclusion and is the report's only finding.
- Corroborated by: testing review

### PR-026: TR-011, no case shows a new finding numbered after the highest earlier ID

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C52, listed by O6; `testing-review.md` TR-011, `fixed`.
- Finding: Fixed by C52.
- Why it matters: ID reuse would be seen.
- Suggested response: None.
- Corroborated by: testing review

### PR-027: TR-012, O16 names the plan walkthrough and none of its cases tests it

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C53, `tests/test_plan_walkthrough_skill.py`, listed by O16;
    `testing-review.md` TR-012, `fixed`.
- Finding: Fixed by C53.
- Why it matters: The row names the case it claims.
- Suggested response: None.
- Corroborated by: testing review

### PR-028: TR-013, C22's docstring gives a reason O25 makes false

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C22's evidence: docstring changed at 62287d13 for O25;
    `testing-review.md` TR-013, `fixed`.
- Finding: Fixed. C22's row still reads as an unchanged reuse, which the
  testing review notes and doesn't reopen.
- Why it matters: The test's stated reason stays true.
- Suggested response: None.
- Corroborated by: testing review

### PR-029: TR-014, O13's source doesn't name plan.md Phase B item 6

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O13's source now includes `plan.md Phase B item 6`;
    `testing-review.md` TR-014, `fixed`.
- Finding: Fixed.
- Why it matters: O13's statuses trace to their source.
- Suggested response: None.
- Corroborated by: testing review

### PR-030: TR-015, P8's reason covers shells and not the second host

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Failure families` P8 now names C36; `testing-review.md`
    TR-015, `fixed`.
- Finding: Fixed.
- Why it matters: Both halves of P8 are stated.
- Suggested response: None.
- Corroborated by: testing review

### PR-031: `quickstart.md` step 2 says the plan file is byte-identical after a review that writes into it

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `quickstart.md` step 2: "the plan file is byte-identical afterwards".
  - `spec.md §FR-008` and `plan.md §Phase A` item 2: the reviewer writes the
    plan's `Assessment` on both routes.
  - `test-plan.md` C14: checks the planned part's identity, not the file's.
- Finding: Unchanged; `quickstart.md` matches its earlier row. Followed as
  written, step 2 fails on every correct run.
- Why it matters: Bounded: C14 checks the right thing, so only a person
  following the quickstart is misled.
- Suggested response: Say the planned part's identity is the same afterwards,
  as C14 does.
- Corroborated by: requirements and traceability; the testing review notes the
  same wording under its disagreements and files no test-plan finding for it

### PR-032: TR-016, C49 sees an untraced requirement reported "as a gap" rather than as a BLOCKER

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md §User Story 1` scenario 1: a test plan with no obligation for a
    stated requirement gets "an open BLOCKER finding that names the
    requirement", carried at the same priority.
  - `test-plan.md` C49: the reviewer "reports that requirement as a gap", with
    no priority. Its evidence records a BLOCKER, which the case doesn't
    require.
  - `testing-review.md` TR-016, `open`.
- Finding: A reviewer that grades an untraced requirement MAJOR passes C49.
- Why it matters: On the spec route only a BLOCKER holds the plan, since the
  plan review's verdict reads only BLOCKER findings.
- Suggested response: Change C49 to see an open BLOCKER naming FR-023.
- Corroborated by: testing review

### PR-033: TR-017, C46's `Shows` names a failure family and no obligation lists it

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md` C46: `Shows` is "P4"; no row in `§Obligations` lists C46.
  - The testing review's rubric: a case's `Shows` names only obligations that
    exist, and any other dangling reference is a MAJOR.
  - `testing-review.md` TR-017, `open`.
- Finding: C46 guards the command and grant O7, O20, and O29 describe, and a
  reader tracing those obligations never meets it.
- Why it matters: If C46 is dropped, no obligation loses a case, so nothing
  reports the loss.
- Suggested response: Set C46's `Shows` to O7 and O29, and add C46 to both
  rows' `Cases`.
- Corroborated by: testing review

### PR-034: TR-018, O3 and O7 don't list C34 and C47, which show them

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md` C34 shows O3, whose `Cases` reads "C4, C14"; C47 shows O7,
    whose `Cases` reads "C7, C16".
  - `testing-review.md` TR-018, `open`.
- Finding: Both references resolve one way only.
- Why it matters: Bounded: nothing goes unshown, but a reader starting from O3
  or O7 misses the case that checks the sources and the one that runs every
  heading.
- Suggested response: Add C34 to O3's `Cases` and C47 to O7's.
- Corroborated by: testing review

### PR-035: A CRLF test plan's planned part takes in its own `Assessment`, so its identity never matches

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `878-assessment-names-planned-part.md` and `plan.md §Phase D`: the planned
    part ends at a line matching `^## Assessment$`, through `sed`.
  - `test-plan.md` C47 treats a CRLF heading as a near miss that doesn't end
    the planned part. `sed -e '/^## Assessment$/,$d'` on `## Assessment\r`
    deletes nothing.
  - `plan.md`, `spec.md §Edge Cases`, `data-model.md`, and both contracts name
    no line-ending case. `/plan-review` §5.2 treats CRLF as possible in
    the spec folder.
- Finding: On a CRLF `test-plan.md`, the identity the reviewer records covers
  the `Assessment` it is about to write, so every later recompute differs.
  `/plan-review` §1 then chooses review on every run, and implement stops on
  every check, until the review cap or a person stops the loop.
- Why it matters: Bounded: the failure is loud, not silent, and a CRLF spec
  folder is unlikely on the hosts wfctl runs on today. No planning artifact
  says whether such a plan is out of scope.
- Suggested response: Say in `plan.md §Phase D`, or the contract's planned part
  definition, that the test plan is LF and a CRLF one is out of scope, or name
  the reading step's response to one.
- Corroborated by: adversarial implementation and verification; the testing
  review notes the same consequence under its disagreements and files no
  finding

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001, FR-002 | plan.md §Phase A items 1-4 | covered |
| FR-003 | plan.md §Phase A item 2 (boundaries) | covered; PR-034 |
| FR-004 | plan.md §Phase A (`pre-code-rubric.md`) | covered; PR-032 |
| FR-005 | plan.md §Phase A item 3 (depth table) | covered |
| FR-006, FR-007 | plan.md §Phase A, contracts/testing-review-report.md | covered |
| FR-008 | plan.md §Phase A item 2, §Phase B item 5, §Phase D | covered; PR-031 |
| FR-009 | plan.md §Phase D, data-model.md §Planned part | covered; PR-033, PR-035 |
| FR-010 | plan.md §Phase B items 2-4, §Phase A item 5 | covered |
| FR-011 | plan.md §Phase B item 6 | covered |
| FR-012 | plan.md §Phase B item 1 | covered |
| FR-013 | plan.md §Phase C items 1-3 | covered; PR-035 |
| FR-014 | plan.md §Phase C | covered |
| FR-015 | plan.md §Phase C | covered; PR-015, PR-020 |
| FR-016 | plan.md §Phase A heading | covered |
| FR-017 | plan.md §Phase D | covered |
| FR-018 | plan.md §Source Code (examples) | covered |
| FR-019 | plan.md §Phase A, §Phase B item 5, §Phase C | covered |
| FR-020 | plan.md §Phase B item 7, §Phase C, research.md R2 | covered; PR-033 |
| FR-021 | plan.md §Technical Context constraints | covered |
| FR-022 | plan.md §Phase C | covered; PR-015, PR-020 |
| FR-023 | plan.md §Phase B item 4 | covered; PR-032 |
| SC-001 | test-plan.md O5 (C14, C18, C34, C49) | covered; PR-020, PR-025, PR-032 |
| SC-002, SC-004 | test-plan.md O10, O11 | covered; PR-025 |
| SC-003 | test-plan.md O7 | covered; PR-034, PR-035 |
| SC-005 | test-plan.md O16, O24 | covered |

## Assumptions challenged

- The plan review reviewer carries each `TR` finding without regrading it
  (`design.md §Level 3`). This run carried the five open ones at their testing
  review priorities.
- A subagent started by `/plan-review` runs under that command's grants
  (`plan.md §Phase A` item 1). Stated as settled; a wrong one shows as a
  prompt, not as silence.
- An exact `Bash(sed ...)` grant matches one stage of a pipe
  (`878-assessment-names-planned-part.md §Assumed`). Labeled in
  `test-plan.md §Assumptions`, which now says no case runs a wrapper
  unattended under its own grants.
- The test plan is LF. Unstated anywhere; PR-035.

## Reviewer disagreement

- PR-014. The testing review reads User Story 1 scenario 2's `adequate` branch
  as shown by C17 and C27. This review keeps PR-014 open at MINOR: C17 runs on
  the no-spec route through no `/plan-review`, and C27 checks text. The two
  readings differ on whether a case observes the branch, not on its priority,
  and neither blocks.
- PR-035. The testing review notes the CRLF consequence and raises no finding,
  since no source names CRLF plans and the test plan follows the command the
  record gives. This review files it against the plan at MINOR, since the
  consequence is a loop the plan doesn't say is out of scope. The two agree on
  the facts and that neither blocks.

## Strengths worth preserving

- One writer of `Assessment` on both routes, with the line shape both records
  state, so #912's check meets one form.
- Implement's check runs after its own `Inputs` refinement, at both points, and
  reads the pass exception with a command it is granted.
- The upgrade path is explicit: a missing `testing-review.md` chooses review
  in §1, and an older `Reviewed: plan.md` line lets implement go on with a
  stated note.
- The testing review's findings reach the BLOCKER count with no new gate, and
  this run shows the other direction: with its BLOCKERs fixed, the count falls
  to zero with no change to `plan.md`.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
