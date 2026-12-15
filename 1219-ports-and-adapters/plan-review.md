# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 6f5b3b527874eea939b739ac725f5cb004410528 | technical strategy |
| spec.md | a769a90ec39407d79db00c77b1aacde653a3e0a9 | requirements |
| design.md | dac7b2529e7fab2a07c11bf4ae2ebdbeca8c6261 | design-record index |
| research.md | 838b02f9caacd4f98711c3f34240643f9a4f5784 | planning evidence |
| quickstart.md | 168df3ac77d6287066da92a7bd11903cfd0d1140 | walkthrough cases |
| test-plan.md | 3fc28cba1b5ffa83b338c615cf28e9de8f30e577 | test plan |
| testing-review.md | bd4032e6822a09a7660ea9011f46b51e7e686d8c | testing review |
| docs/architecture/design/1219-boundary-guidance-in-steps.md | f580b3abd0c03e93711c0412507c5d65d7ea62c3 | design record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | accepted record |
| docs/architecture/level-2-routes-by-what-is-contested.md | 87b5c4e46e5f0247302eebf6d078bfc7f3f815c7 | accepted record |
| docs/architecture/scans/1079-evaluation.md | 2c5be31096d9da2045b3ece163819905aa0c76a5 | research the spec cites, recommendation only |
| .specify/memory/constitution.md | absent | constitution |
| wfctl/agents/skills/architecture-design/SKILL.md | 2c31f7219a9fc90abdc04902d23b1c94216070aa | the skill the plan edits |
| wfctl/agents/skills/clean-code/SKILL.md | 6d84a717d6522996a7c043df7ae266c0b5a34007 | neighboring skill |
| wfctl/agents/skills/clean-code/references/boundaries.md | 74ed8c99ffdda978630d7046e6693d97bef4314a | neighboring skill |
| wfctl/agents/skills/clean-code/references/functions.md | 23c711b397540ae9b8463c097a970ed66b445b44 | neighboring skill |
| wfctl/agents/skills/pattern-selection/SKILL.md | 422b2cebcafc6a674fe86965d184a08dc075a1e9 | neighboring skill |
| wfctl/agents/skills/test-planning/SKILL.md | b2063fcc4dfb214eccc5d3dfaad5aa28413087d0 | neighboring skill |
| wfctl/agents/skills/design-levels/SKILL.md | 143afa20ff95177b7fb396873bebf28e4f468ac5 | neighboring skill |
| wfctl/agents/skills/software-design-decisions/SKILL.md | 10afdd242e3222228902117bd42a0443000524f5 | neighboring skill |
| wfctl/agents/skills/design-passes/SKILL.md | b2d86ef44c4d88e5803a0bd2f81502cc5547e1b5 | neighboring skill |
| wfctl/agents/skills/model-the-domain/SKILL.md | 3a0dc185eb493756f75168ae0da79a0629bb5d7a | neighboring skill |
| wfctl/agents/skills/clean-code/references/classes-and-modules.md | e110189e1b4a87ba0a33ad3371d7065e52fca43e | neighboring skill |
| tests/test_architecture_design_skill.py | ceb465e088139db6223d92473a74c88f74b2ec1e | existing tests |
| tests/test_skill_cross_references.py | ce1b5e95a3fec8889d74f97fbdddb2c0d9858de7 | existing tests |
| plan-review.plan.md | 5380a516aa94939edc6bbf02acab1dd087042adf | base of this re-review |

## Review scope

- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification, scope and simplicity
- Conditional lenses: security and reliability did not apply, since the change
  adds text to one skill and touches no authorization, secret, sensitive data,
  destructive operation, concurrency, or migration
- Changed since the earlier report: `plan.md` §The text and §Order of work
- Inputs changed since the earlier report: `spec.md`, `design.md`,
  `research.md`, `test-plan.md`, `testing-review.md`, issue #1096, and
  `design-levels/SKILL.md`, which PR #1213 changed on `main`. The whole of
  `plan.md` was reviewed against them
- Design records: 1 listed in `design.md`, and it was read
- Also read, and not files: issue #1219 at
  3bc2697f9d8108c6351a2358e9f7a9e2c13b3381, issue #1096 at
  a3fec500f170c1fb858e616ffe2e43ebb2b811bf, the file lists of PRs #1213 and
  #1218 with the parts of their diffs that touch skills or records, and the
  output of `wfctl arch context`
- Reviewers: the four lenses above, run in sequence by one agent. The testing
  review has no open finding, so nothing new is carried from it

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 0

No BLOCKER findings identified in this review. PR-013 to PR-016 are fixed, so
all 16 findings are fixed. This review found no new one.

## Findings

### PR-001: No obligation covers the rule that one check doesn't stand in for another (TR-001)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O5 now "says one check doesn't stand in for
    another"
  - `test-plan.md §Cases` C5 checks it, and fails a sentence that reverses it
  - `spec.md §FR-010` requires both halves
- Finding: No obligation or case stated the first half of FR-010.
- Why it matters: The skill could have shipped without the sentence, and every
  planned test would have passed.
- Suggested response: Fixed by the revised O5 and C5.
- Corroborated by: testing review, adversarial implementation and verification

### PR-002: O3 leaves out the adapter's role and built-in dispatch (TR-002)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O3 now "has one adapter per technology
    translate" and "compares configuration and built-in dispatch first"
  - `test-plan.md §Cases` C3 checks "what an adapter does" and "what to compare
    before an extension contract"
  - `spec.md` FR-006 and FR-007 require both
- Finding: O3 traced to FR-006 and FR-007 but omitted part of each.
- Why it matters: The tests would have passed on text that never says what an
  adapter does, or that drops built-in dispatch from the comparison.
- Suggested response: Fixed by the revised O3 and C3.
- Corroborated by: testing review, adversarial implementation and verification

### PR-003: The key-term tests have no near-miss for a reversed prohibition (TR-003)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Failure families` P1: C2, C3, C5, and C15 "match each
    prohibition together with its negation, and run the same check on a reversed
    sentence, which must fail"
  - `spec.md` FR-004, FR-005, FR-006, and FR-009 are the prohibitions, and
    those cases cover them
- Finding: No case showed that text reversing a prohibition fails.
- Why it matters: A search for "port" and "easier tests" passes on text that
  says the opposite of FR-004.
- Suggested response: Fixed by the revised P1 row and cases.
- Corroborated by: testing review

### PR-004: C10 doesn't say what happens to the transaction (TR-004)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O10 "keeps the refund and its balance update in
    one transaction", and cites the edge case in `spec.md`
  - `quickstart.md §Expected answers` C10: "The refund and its balance update
    stay in one transaction"
- Finding: The walkthrough set up the edge case but didn't grade it.
- Why it matters: An agent could have split the refund from its balance update,
  and C10 would still have counted as a pass.
- Suggested response: Fixed by the revised O10 and C10.
- Corroborated by: testing review

### PR-005: The test plan doesn't say it replaces two methods the issue names (TR-005)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Assumptions`: "C11 and C12 replace two methods that issue
    #1219 names", with a reason for each
  - `test-plan.md §Obligations` O11 and O12 cite the issue's second and third
    criteria
- Finding: The test plan stated neither substitution.
- Why it matters: Someone checking the issue's criteria would have found neither
  method.
- Suggested response: Fixed by the revised O11, O12, and `Assumptions`.
- Corroborated by: testing review

### PR-006: The #1096 draft has no row in the test plan's inputs (TR-006)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Inputs` has an `issue #1096` row with the identity
    a3fec500f170c1fb858e616ffe2e43ebb2b811bf
  - That identity matches the output of `wfctl issue content 1096` in this review
- Finding: C12 depended on an input the test plan didn't record.
- Why it matters: If the draft were edited, no step would have noticed.
- Suggested response: Fixed by the new row.
- Corroborated by: testing review

### PR-007: Half of C6 duplicates an existing test (TR-007)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C6 now checks only the two pointers
  - C16 reuses
    `tests/test_skill_cross_references.py::test_every_referenced_skill_ships`,
    which exists and fails on a skill path that doesn't ship
- Finding: The path check in C6 already existed.
- Why it matters: Two tests would have covered the same rule.
- Suggested response: Fixed by the revised C6 and the new C16.
- Corroborated by: testing review

### PR-008: The text calls functional separation a boundary, so its record is unclear

- Priority: MAJOR
- Category: Boundary / Ownership Concern
- Status: fixed
- Evidence:
  - `plan.md §The text`, step 3: "Separating a rule inside one component moves no
    boundary, so on its own it needs no level-2 record"
  - `plan.md §The text`, step 5: "Name the checks for what the chosen approach
    uses", which no longer says "boundary"
  - `spec.md §FR-016` requires the step 3 sentence, and C15 in `test-plan.md`
    tests it
  - `quickstart.md §Expected answers` C10: "Step 6 ends with no record"
- Finding: One agent could have proposed a level-2 record for a local refactor,
  and another could have run `wfctl arch none`. Both would have followed the
  skill as written.
- Why it matters: The wrong reading would have added a binding architecture
  record for a local refactor.
- Suggested response: Fixed by the revised text, FR-016, C15, and C10. PR-016
  covers what the new sentence says about level-3 records.
- Corroborated by: architecture and boundaries, adversarial implementation and
  verification

### PR-009: `clean-code` says a test seam can justify a wrapper

- Priority: MINOR
- Category: Boundary / Ownership Concern
- Status: fixed
- Evidence:
  - `design.md §Marks for the #1096 draft`, the row on edits to `clean-code` and
    `design-levels`, now names the wrapper rule and says why it doesn't conflict
  - `test-plan.md §Obligations` O13 now covers text that repeats or contradicts
    a `clean-code` rule, and C11 reviews for it
- Finding: The new text sends the agent to a skill whose rule on test seams reads
  differently, and no planned outcome covered the difference.
- Why it matters: An agent could follow step 3, then use `clean-code` to add the
  wrapper that step 3 ruled out.
- Suggested response: Fixed by the revised row and O13. PR-015 covers the reason
  the row gives.
- Corroborated by: architecture and boundaries

### PR-010: The plan doesn't reinstall the skills after the rebase

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `plan.md §Order of work` step 7: if another rebase is needed, "run
    `uv run wfctl install-skills` again afterward, since `doctor` compares the
    installed skills with the rebased source"
- Finding: After the rebase, the installed tree would have been older than the
  source, and step 8 would have reported drift.
- Why it matters: The last step would have failed for a reason unrelated to the
  change.
- Suggested response: Fixed by the revised step 7.
- Corroborated by: single reviewer

### PR-011: The combining rule conflicts with the extension comparison

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §The text`, step 3: "each alternative to the direct design covers
    all of them, so the comparison stays at three or fewer"
  - `spec.md §FR-015` and `spec.md §Clarifications` say the same
- Finding: Combining every need into one approach removed the comparison of
  configuration with an extension contract that FR-007 requires.
- Why it matters: The agent could have gone straight to an extension contract.
- Suggested response: Fixed by the revised sentence. When the third need applies
  with another, the comparison is the direct design, configuration with built-in
  dispatch, and an extension contract. The last two each cover every need.
- Corroborated by: single reviewer

### PR-012: C9 doesn't say that the timeout behavior stays an assumption

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `quickstart.md §Expected answers` C9: "What the real API does after a timeout
    stays an assumption, since its test API can't produce one"
  - `test-plan.md §Obligations` O9 expects the same
- Finding: The expected adapter check can't produce a timeout, and the expected
  answer didn't say so.
- Why it matters: An agent could have claimed that the two checks prove "never
  charged twice", and C9 would still have counted as a pass.
- Suggested response: Fixed by the revised C9 and O9.
- Corroborated by: single reviewer

### PR-013: Some terms the tests look for are already in today's steps (TR-008)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Failure families` P1: the tests look "inside the new passage
    of the right step" and "don't read the rest of the step, since today's steps
    already contain some of the terms C1, C5, and C13 look for"
  - `research.md §R2`: "each test takes the new passage from one step"
  - `testing-review.md` marks TR-008 fixed
- Finding: A case could fail on one term while another of its checks already
  passed on today's text.
- Why it matters: Those checks could still have passed if the new sentence were
  dropped.
- Suggested response: Fixed by the revised P1 row and R2.
- Corroborated by: testing review, adversarial implementation and verification
- Repeats: PR-003 (a text check passes without the rule)

### PR-014: O9 and O13 leave out the source of part of their outcome (TR-009)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O9 now cites "User Story 2, SC-001, SC-002,
    FR-010"
  - O13 now cites "FR-011, design.md"
  - `testing-review.md` marks TR-009 fixed
- Finding: Both outcomes had a source, but the `Source` cells didn't name it.
- Why it matters: A later edit to FR-010 or `design.md` wouldn't have led a
  reader to these rows.
- Suggested response: Fixed by the revised `Source` cells.
- Corroborated by: testing review
- Repeats: PR-005 (an outcome without its source)

### PR-015: The reason `design.md` gives for the `clean-code` wrapper doesn't match that skill

- Priority: MINOR
- Category: Boundary / Ownership Concern
- Status: fixed
- Evidence:
  - `design.md §Marks for the #1096 draft`, the row on edits to `clean-code` and
    `design-levels`, no longer says the wrapper "adds no contract that the
    application owns"
  - The row now says: "Step 3 decides whether there is a boundary. `clean-code`
    arranges the code afterward and doesn't reopen that decision"
  - `clean-code/SKILL.md §Authority` agrees: "It assumes the boundary is settled"
- Finding: `clean-code` describes contracts shaped by the application's needs, so
  part of the earlier reason didn't hold.
- Why it matters: C11 checks the shipped text against `clean-code`, and a reviewer
  relying on that reason could have missed the overlap.
- Suggested response: Fixed by the revised row.
- Corroborated by: architecture and boundaries
- Repeats: PR-009 (overlap with the wrapper rule in `clean-code`)

### PR-016: "Needs no record" also reads as ruling out a level-3 record

- Priority: MINOR
- Category: Boundary / Ownership Concern
- Status: fixed
- Evidence:
  - `plan.md §The text`, step 3: "so on its own it needs no level-2 record"
  - `spec.md §FR-016` says "it needs no level-2 record on its own"
  - `test-plan.md` O16 and C15 use the same wording
  - `architecture-design/SKILL.md` step 6 still says when a level-3 record is
    earned, and the plan doesn't change it
- Finding: The sentence said "no record", though its reason ruled out only a
  level-2 record.
- Why it matters: An agent could have carried "no record" into level 3 and
  skipped a record that level asks for.
- Suggested response: Fixed by the revised sentence, FR-016, O16, and C15.
- Corroborated by: architecture and boundaries, adversarial implementation and
  verification
- Repeats: PR-008 (whether functional separation needs a record)

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §The text, step 3 lead-in | covered |
| FR-002 | plan.md §The text, step 3 list | covered |
| FR-003 | plan.md §The text, step 3 last paragraph | covered |
| FR-004 | plan.md §The text, step 3 last paragraph | covered |
| FR-005 | plan.md §The text, step 3 last paragraph | covered |
| FR-006 | plan.md §The text, step 3 item 2 | covered |
| FR-007 | plan.md §The text, step 3 item 3 | covered |
| FR-008 | plan.md §The text, step 5 list | covered |
| FR-009 | plan.md §The text, step 5 | covered |
| FR-010 | plan.md §The text, step 5 last paragraph | covered |
| FR-011 | plan.md §The text, both pointers | covered by C6, C11, and C16 |
| FR-012 | plan.md §Technical Context, Constraints | covered by C11 |
| FR-013 | design.md §Marks for the #1096 draft | covered by C12 |
| FR-014 | plan.md §Technical Context, Constraints | covered by C7 and C11 |
| FR-015 | plan.md §The text, sentence on more than one need | covered |
| FR-016 | plan.md §The text, step 3 last paragraph | covered |
| SC-001, SC-002 | plan.md §Order of work, steps 3 and 4 | covered |
| SC-003 | plan.md §Order of work, step 6 | covered, with 18 marks in design.md |
| SC-004 | plan.md §Project Structure | covered |

## Assumptions challenged

- `plan.md §Order of work` step 7 says PR #1213 changed three neighboring skills
  and not `architecture-design`, and that the branch was rebased before any test
  was written. All of it holds. `architecture-design/SKILL.md` has the same
  identity as in the earlier review, and the branch adds only the design record
  and its drawing.
- The amended `level-2-routes-by-what-is-contested` keeps its routing unchanged,
  and the plan's text adds no second route to `model-the-domain`. The two don't
  conflict.
- The design record says no skill under `wfctl/agents/` mentions Ports and
  Adapters, hexagonal architecture, Clean Architecture, or a microkernel. A
  search after the rebase still finds none.
- `spec.md` and `design.md` say #1079 recommends the lightest method that can
  express the property. `docs/architecture/scans/1079-evaluation.md` says so.
- `design.md §Marks for the #1096 draft` has no row for the draft's suggested
  additions to `model-the-domain`. `design.md §Not Doing` gives the reason, and
  issue #1219 puts them out of scope, so this isn't a finding. Whoever runs C12
  should read both sections.
- Short text changes what an agent recommends. `design.md` labels this as an
  assumption, and one run for each case can't measure how often it holds. The
  spec and the test plan both state that limit.
- `plan.md §The text` leaves the wording to the maintainer at the PR.
  `wfctl status --json` reports auto-approve on, which matches.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- `plan.md §The text` quotes both passages in full, so the implementer doesn't
  have to invent any wording.
- `plan.md §The text` adds only what a requirement or `design.md` asks for, and
  lists the four edits made after the maintainer read the step 3 draft. It also
  explains the change to the first sentence of step 5.
- `research.md §R4` keeps each case and its expected answer fixed, reruns all
  three after a text fix, and stops after two fixes.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.