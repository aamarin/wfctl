# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 4788832023b18758d68c44346b1aae1da935cd7d | technical strategy |
| spec.md | e7881505f34c7ffa0efba08d367028b99cbf3b23 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 50c0d477001513e85a715cfff0a0b84ad8a5768e | design-record index |
| docs/architecture/design/879-testing-report-shape.md | cffd616c74937f0602bc2c5b19cede62f79f177c | design record |
| docs/architecture/design/879-testing-findings-reconciliation.md | 7177e4350b7f1fdf6c61f42ec98d9cffe045afba | design record |
| docs/architecture/post-code-testing-review-group.md | 0063da801013d120ecd2d3286ada05463d44cbee | level-2 record (binding) |
| docs/architecture/implementation-evidence-in-test-plan.md | f597a7c8bbcaf6364ed3ad4e6972dfc608b26357 | level-2 record (superseded; research.md R2 names it as replaced) |
| docs/architecture/implementation-evidence-below-planned-part.md | ea6460f31547281abf8ca6d40b10e9b7f2aebb55 | level-2 record (binding, per plan.md §Design records) |
| docs/architecture/pre-code-testing-review.md | 15c848a27b67019a3aee10f3f08c099fb01bff40 | level-2 record (#878; read for what it says of the post-code mode) |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 | testing policy record |
| research.md | 843e92fc8902ac00e64368a58ba391d02ae6865b | planning evidence |
| data-model.md | c14a27e49fe0a0f770bcd016bd0b7b7ffaab636b | planning artifact |
| quickstart.md | 29cf42fa4e985f615b30215ddb381fcdc2e686c3 | planning artifact |
| contracts/testing-report.md | d8ad6cad78f0037f1f9ce87e0a614592fbf1423e | contract |
| contracts/testing-group-config.md | 4472b41bc51d1688b71882add928158bff3c656a | contract |
| test-plan.md | 9985f527334609fe96b50bcdeae2be94de50b027 | test plan |
| testing-review.md | 08ead3681e929a463a45a108ebcde754cf4f2a5f | testing review |
| scans/clarify.md | e56d92c0554a067feb70f1ea542b488f6ac10c27 | clarify record |
| tasks.md | 524d21fc5671843092807ff34feb7fc2b4832d31 | read only to check the plan's reference to T009 |
| wfctl/agents/skills/testing-review/SKILL.md | 3dbc6c6ca450449416a88dcfade18d102f61b568 | shipped skill (#878) the plan extends |
| wfctl/agents/skills/code-review/SKILL.md | 9cfaadb03418ef8bae4698fa0bb499a373cc1d5a | severities FR-008 keeps |
| wfctl/agents/skills/test-planning/references/plan-contract.md | cbfd71d7f79001973ab736354d9d62eb447c741b | test plan contract |
| wfctl/agents/skills/test-planning/references/implementing-the-plan.md | 00f6cf82013cfdf3458a062e8b5b831d9fed83e3 | shipped guidance the plan edits |
| wfctl/agents/skills/test-planning/SKILL.md | 914d9494d6f0bf5b7621c3ded65cabbed2f4bf15 | shipped skill the plan edits |
| wfctl/agents/skills/fanning-out-code-review/SKILL.md | 50b994fa8242dea75abd4f9e6fc32f80b02acf04 | shipped skill the plan edits |
| wfctl/agents/skills/opening-a-change/SKILL.md | a0a8a50e022a1e1549d8022492cc88125f3f6108 | shipped skill the plan edits |
| .github/pull_request_template.md | 630915432028a1f9a4bad506564e6858feb47840 | PR template FR-020 names a heading of |
| docs/reference.md | b61492bdaccbe5d8914660636912e0655c0cf0e3 | docs the plan edits |
| AGENTS.md | b7b5c817b6bc27736963f643318ef350e2f9f190 | docs the plan edits |
| wfctl/agents/trackers/github.json | 9fa54afd89257fd46fa7f82d89140dfd5a59a88d | tracker verbs research R8 relies on |
| plan-review.plan.md | a2d4f48bd9609b243eca5dfa178684fa5c916712 | base of this re-review |

## Review scope

- Re-review: the plan copy's identity matches the earlier report's `plan.md`
  row (`a2d4f48b…`). The diff of the copy against `plan.md` touches
  `§Technical Context` Scale/Scope (four examples), `§Project Structure`
  (`post-code-warning-only.md`), `### The shared section and the post-code
  mode` (a fourth rule, and the description, mode list, and intro sentence
  given to T009), `§Changes to shipped skills outside testing-review` item 2
  (`escalated:` `Gaps` rows, the last-section fallback, C16), and
  `§Dependency and order` step 3 ("four scoped shared rules"). Each was
  reviewed with what refers to it: the shipped `testing-review/SKILL.md`
  (whose identity is unchanged), research R1 and R10, contract rules 9, 14,
  15, and 19, the test plan's O6, O31, O53, O55, C3, C4, C10, C16, C29, P2,
  and P4, and `quickstart.md §C10` and `§C20`.
- Inputs that don't match their rows in the earlier report, each re-read in
  full and reviewed with the whole of `plan.md` against it: `research.md`
  (R1, R10), `quickstart.md` (C10 step 1 item 6 and step 6),
  `contracts/testing-report.md` (rules 15 and 19), `test-plan.md` (O6, O53,
  O55, C3, C4, C10, C16, C29, P2, refreshed `Inputs`), and
  `testing-review.md` (rewritten). Every repository file matches its row, so
  `main` hasn't moved under the plan since the earlier review.
- The test plan's planned part hashes to `8725f2c5…`, which matches the
  `test-plan.md (planned part)` row of `testing-review.md`. Every row of the
  test plan's `Inputs` table matches its file.
- Each fix claimed for PR-046 to PR-052 was checked against the files rather
  than taken from the testing review or the plan. Details are in each
  finding.
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification (with the test plan read
  through the verification lens against the spec), dependency and
  feasibility
- Conditional lenses: security and reliability applied. The feature draws an
  authority boundary: only a person accepts a risk or closes an escalation,
  a finding with `Decides` stays with the person it names, and under
  auto-approve the agent's sign-off at the round cap stops while one is open
  (FR-025). No secrets, data, or concurrency are touched.
- Constitution: absent. The plan substitutes gates from `AGENTS.md` and the
  accepted records.
- Testing review: TR-001 to TR-010 are `fixed`, so PR-050 to PR-052 (TR-008
  to TR-010) are marked fixed. TR-011 is open and is carried as PR-053 at
  MINOR. Its first Disagreement, on where `### What it doesn't do` sits, was
  judged here and holds, as PR-054. Its second confirms PR-047 fixed, and was
  checked against the contract. Its fourth, on `tasks.md`, is `analyze`'s.
- Existing code inspected: none. The plan adds no Python.
- Reviewers: the lenses above, run in sequence by one agent

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 3

No BLOCKER findings identified in this review. Seven earlier findings are
fixed: PR-046 to PR-049, this review's own, and PR-050 to PR-052, carried
from TR-008 to TR-010.

The three open findings are small. PR-053 carries TR-011, which asks P4 to
say "four" shared rules. PR-054 finds that the fourth rule the plan adds,
`### What it doesn't do`, sits under `## Pre-code mode` in the shipped skill
and not under `## Both modes`, so the plan's count of four `## Both modes`
rules is three plus one already scoped, and `§Project Structure` still says
three. That makes TR-011's suggested wording carry the misplacement into P4
(see Reviewer disagreement). PR-055 finds that contract rules 15 and 19 make
a `Decides` finding open without giving it a severity when its obligation
isn't unresolved, so the verdict on a report whose only standing item is
such a finding is left to the implementer.

## Findings

### PR-001: Shipped guidance still tells the post-code reviewer to check out and run a test

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `spec.md §FR-021`; `plan.md §Changes to shipped skills outside
    testing-review` item 4; `test-plan.md` O32 and C17
- Finding: Both references are in the file list with the sentence each
  needs.
- Why it matters: Resolved in the first re-review.
- Suggested response: Fixed by FR-021 and the file list.
- Corroborated by: architecture and boundaries, adversarial implementation

### PR-002: The status of an obligation whose failing-commit claim was not replayed is unstated

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md §FR-005`; `contracts/testing-report.md §Rules` 5
- Finding: Every claim is marked "not replayed", and the artifacts agree when
  a marked claim still reads verified.
- Why it matters: Resolved in the first re-review.
- Suggested response: Fixed by FR-005.
- Corroborated by: adversarial implementation, verification

### PR-003: The `definition of done` fact doesn't say "the suite passes at HEAD" in every repository

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `research.md §R2`; `spec.md §FR-009`; `contracts/testing-report.md
    §Rules` 6
- Finding: The plan says how the reviewer reads each form of the fact.
- Why it matters: Resolved in the first re-review.
- Suggested response: Fixed by R2 and FR-009.
- Corroborated by: dependency and feasibility, verification

### PR-004: Research R8's check can't see an acceptance written in an issue comment

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `research.md §R8`; `data-model.md §Obligation row` Evidence
- Finding: R8 names a read that exists and marks the rest "location not
  checked".
- Why it matters: Resolved in the first re-review.
- Suggested response: Fixed by R8.
- Corroborated by: dependency and feasibility, security and reliability

### PR-005: The coordinator's escalation has no place in Step 5's vocabulary, the plan's ownership rules, or the PR body rules

- Priority: MAJOR
- Category: Boundary / Ownership Concern
- Status: fixed
- Evidence:
  - `spec.md §FR-013`, `§FR-020`; `research.md §R11`
- Finding: The vocabulary, the route into the plan, and the route into the
  PR body are each stated.
- Why it matters: Resolved in the first re-review.
- Suggested response: Fixed by FR-013, FR-020, and R11.
- Corroborated by: architecture and boundaries, adversarial implementation

### PR-006: The rubric's checks aren't outlined, and three of #879's scope items trace nowhere

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md §R10`; `plan.md §The rubric`
- Finding: The rubric has an outline, and each scope item a check.
- Why it matters: Resolved in the first re-review.
- Suggested response: Fixed by R10 and FR-019.
- Corroborated by: requirements and traceability

### PR-007: Spec requirements that no test-plan obligation traces

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O26, O27, O28, O12
- Finding: Each requirement the first review named has an obligation and a
  case.
- Why it matters: Resolved in the first re-review.
- Suggested response: Fixed by the new obligations.
- Corroborated by: verification (test-plan lens)

### PR-008: Test-plan cases claim obligations that the walkthrough as written can't observe

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O21 → C14; `quickstart.md §C10` step 1
- Finding: Each obligation has a case that can show it.
- Why it matters: Resolved in the first re-review.
- Suggested response: Fixed by C14 and the revised seed.
- Corroborated by: verification (test-plan lens)

### PR-009: O17 is escalated though the spec states its outcome

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O17 `planned`, O30 escalated under E1
- Finding: The absence case is planned.
- Why it matters: Resolved in the first re-review.
- Suggested response: Fixed as suggested.
- Corroborated by: verification (test-plan lens)

### PR-010: `withdrawn` is a fifth status in the contract and the data model, while the spec allows four

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §FR-004`; `contracts/testing-report.md §Rules` 3 and 14
- Finding: The artifacts agree that `withdrawn` is a marker.
- Why it matters: Resolved.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability

### PR-011: The C3 and C7 test mechanics are underspecified

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `research.md §R5`; `test-plan.md` C3
- Finding: The snippet's shape, its locator, and C3's form are settled.
- Why it matters: Resolved in the first re-review.
- Suggested response: Fixed by R5 and C3.
- Corroborated by: verification (test-plan lens)

### PR-012: Pages besides `docs/reference.md` that document review groups aren't in scope

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §FR-016`; `test-plan.md` O33, C18
- Finding: The docs scope matches `design.md §MVP Scope` item 4.
- Why it matters: Resolved in the first re-review.
- Suggested response: Fixed.
- Corroborated by: single reviewer

### PR-013: The validation plan omits `wfctl doctor`

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §Technical Context` Testing
- Finding: The gate list matches the definition of done.
- Why it matters: Resolved in the first re-review.
- Suggested response: Fixed.
- Corroborated by: single reviewer

### PR-014: The escalation route runs `/test-planning` for a purpose that skill doesn't describe

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `plan.md §Changes to shipped skills outside testing-review` item 3;
    `test-plan.md` O35 → C19
- Finding: The skill gets an instruction for the job, and a text case holds
  it.
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: dependency and feasibility, adversarial implementation

### PR-015: A plan edit after the testing run can reach no person, and the escalation route makes that edit routine

- Priority: MAJOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `spec.md §FR-013`, `§FR-020`, `§Edge Cases`; `test-plan.md §Failure
    families` P5
- Finding: The route is limited, a withdrawal reaches the maintainer, and
  the remaining gap is stated.
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: security and reliability, architecture and boundaries

### PR-016: FR-005's rule for `failed before` leaves out the row form for a case added after its code

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §FR-005` forms 1 to 3; `test-plan.md` O19, C4
- Finding: The third form is in the spec, its readers, and a case.
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: requirements and traceability, verification

### PR-017: Research R2 names three forms of the `definition of done` fact, and the code has five

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `research.md §R2`; `contracts/testing-report.md §Rules` 6
- Finding: Every form the code returns has a reading and a `Verification`
  value.
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: dependency and feasibility

### PR-018: Two proposed design records still state what the spec has since revised

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `879-testing-findings-reconciliation.md §Decision`;
    `879-testing-report-shape.md §Decision`
- Finding: Both records say what the spec and plan say.
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: architecture and boundaries

### PR-019: Sections of the plan and spec still describe the earlier scope

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Phases`, `§Dependency and order`
- Finding: Fixed for the scope the earlier reviews read. PR-029 and PR-043
  covered the later drift.
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: requirements and traceability

### PR-020: FR-004's invalid-withdrawal clause and half of O31 have no case

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O37 → C4; O31 and C16
- Finding: The negative path has an obligation and an example row.
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: verification (test-plan lens)

### PR-021: FR-020 names a heading only wfctl's own PR template has

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `spec.md §FR-020`, `research.md §R11` step 3, `test-plan.md` C16
- Finding: Every repository shape has a stated place in the spec, and now in
  the plan's edit too (PR-048).
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: single reviewer

### PR-022: The accepted level-2 record and `design.md` still say every plan edit after a review reaches a person

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `post-code-testing-review-group.md §Considered`, fourth bullet, reason
    2; `design.md §Recommended Direction`, set-aside variation 3
- Finding: Both name the rewritten-outcome gap and #873.
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: architecture and boundaries

### PR-023: The walkthrough doesn't check that the escalation run left the escalated obligation's own outcome unchanged

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O36; `quickstart.md §C10` step 7
- Finding: The walkthrough observes O1's own expected outcome.
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: verification (test-plan lens)

### PR-024: FR-015's three named defects in the examples have no obligation

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O38 → C4
- Finding: FR-015's content clause has an obligation and a failing-first
  case.
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: verification (test-plan lens)

### PR-025: Nothing says how a later testing run reports an obligation the plan already marks `escalated`

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md §FR-013`; `data-model.md §How a plan disposition maps`
    `escalated` row; `test-plan.md` O39 → C10; `quickstart.md §C10` step 8
- Finding: The rule, its reader, and its check are each stated.
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: adversarial implementation

### PR-026: FR-025 records the sign-off stop with `wfctl report-block`, which records a host's refusal and which PR #1030 removed from its own testing stop

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `spec.md §FR-025` and US3 scenario 5; `plan.md §The rubric` stop
    paragraph; `opening-a-change` Step 1
- Finding: The stop matches #1030's, now merged.
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: security and reliability, dependency and feasibility

### PR-027: FR-022 doesn't say which open pre-code findings make an obligation unresolved

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md §FR-022`; `contracts/testing-report.md §Rules` 15;
    `research.md §R12` #878 row; `test-plan.md` O40 → C20
- Finding: The priorities that count, and what happens to the others, are
  stated and observed.
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: adversarial implementation, requirements and
  traceability

### PR-028: The contract sends `Decides` to #878's form, which doesn't fit a one-line post-code finding

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/testing-report.md §Rules` 14; `research.md §R12` #1059 row;
    `test-plan.md` O46 → C25
- Finding: The form is defined in the contract, with an example C25 can
  check.
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: adversarial implementation

### PR-029: Plan sections still describe the scope before the 2026-12-08 refinement

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Phases`, `§Dependency and order` step 2, `§The rubric`
- Finding: The three sections follow that refinement.
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: requirements and traceability

### PR-030: FR-023 doesn't say how to read an `Assessment` whose `Reviewed` line names `plan.md`

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md §FR-022`, `§FR-023`; `contracts/testing-report.md §Rules` 16
- Finding: The spec matches the shipped contract's reading of that line.
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: adversarial implementation

### PR-031: C20 and C21 observe half of O41 and O42

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `quickstart.md §C20` step 2; `test-plan.md` O42 and `quickstart.md §C21`
- Finding: Both halves are observed.
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: verification (test-plan lens)

### PR-032: The accepted level-2 record was edited after acceptance with no Log line

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `post-code-testing-review-group.md §Log`, 2026-12-06 amended line
- Finding: The Log shows the edit made after acceptance.
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: architecture and boundaries

### PR-033: US1 scenario 5 and research R10's addendum still state the pre-code rule FR-022 narrowed

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md` US1 scenario 5; `research.md §R10`, 2026-12-08 addendum item 1
- Finding: Both state FR-022's priorities and FR-023's planned-part form.
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: requirements and traceability

### PR-034: The `Reviewed: plan.md` trigger FR-022 added has no obligation or walkthrough step

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O41; `quickstart.md §C20` step 3
- Finding: The third trigger has an obligation and a walkthrough step.
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: verification (test-plan lens), testing review

### PR-035: C2 doesn't show O8's no-testing-group defaults or their skills (TR-001)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O8 lists C2 and C27, which reuse
    `tests/test_review_config.py::test_a_wfctl_json_with_no_review_key_gets_the_defaults`
    and
    `test_a_repository_with_no_wfctl_json_gets_three_claude_reviewers_per_group`
- Finding: Carried from TR-001, `fixed` in `testing-review.md`.
- Why it matters: Resolved.
- Suggested response: Fixed as TR-001 suggested.
- Corroborated by: testing review

### PR-036: FR-022's rule that a pre-code finding with `Decides` stays with the person it names has no obligation or case (TR-002)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O52 → C20, C24; `quickstart.md §C20` step 1
- Finding: Carried from TR-002, `fixed`.
- Why it matters: Resolved.
- Suggested response: Fixed as TR-002 suggested.
- Corroborated by: testing review

### PR-037: FR-008's `Request changes` verdict rule is in no obligation, and no unit case checks the examples' verdicts (TR-003)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O53 → C3, C4, C10
- Finding: Carried from TR-003, `fixed`.
- Why it matters: Resolved.
- Suggested response: Fixed as TR-003 suggested.
- Corroborated by: testing review

### PR-038: O51 is a text check, and C10 seeds no supplemental case or `escalated:` `Gaps` row (TR-004)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O51 is `walkthrough` with C10 and C26;
    `quickstart.md §C10` step 1 items 8 and 10, and step 6
- Finding: Carried from TR-004, `fixed`.
- Why it matters: Resolved.
- Suggested response: Fixed as TR-004 suggested.
- Corroborated by: testing review

### PR-039: The superseding record's Decision item 3, and `Case evidence` rows that name who decides, have no obligation (TR-005)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O54 → C10, C26; `quickstart.md §C10` step 1 items 6 and
    9, and step 6
- Finding: Carried from TR-005, `fixed`.
- Why it matters: Resolved.
- Suggested response: Fixed as TR-005 suggested.
- Corroborated by: testing review

### PR-040: P6's "adds no fallback" doesn't hold beside FR-022 and FR-023 (TR-006)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Failure families` P6 names C20 steps 2 to 4 and C21
- Finding: Carried from TR-006, `fixed`.
- Why it matters: Resolved.
- Suggested response: Fixed as TR-006 suggested.
- Corroborated by: testing review

### PR-041: US2 scenario 5 is cited by no obligation (TR-007)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O11 cites US2 scenario 5 with C28
- Finding: Carried from TR-007, `fixed`.
- Why it matters: Resolved.
- Suggested response: Fixed as TR-007 suggested.
- Corroborated by: testing review

### PR-042: `plan.md` names the superseded record and not the one that replaced it

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `plan.md §Design records` names
    `implementation-evidence-below-planned-part.md` as binding
- Finding: Fixed by the plan edit.
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: architecture and boundaries; testing review

### PR-043: The plan's rubric outline and test order don't carry the O51 and C26 refinement

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Dependency and order` step 2 and `§The rubric` items 2 and 3
- Finding: Fixed in `plan.md`, and R10 now carries it too (PR-049).
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: requirements and traceability; testing review

### PR-044: `opening-a-change` already names unanswered `Escalations` entries in the PR body, and the plan's edit doesn't account for it

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `plan.md §Changes to shipped skills outside testing-review` item 2
- Finding: Fixed. The edit extends Step 4's list.
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: dependency and feasibility

### PR-045: #878's shared `## Both modes` rules contradict the post-code mode, and the plan doesn't say which ones it overrides

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `plan.md ### The shared section and the post-code mode` items 1 to 3;
    `test-plan.md` O55 → C29
- Finding: Fixed for the three `## Both modes` rules the finding named.
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: architecture and boundaries, dependency and feasibility

### PR-046: `## Both modes` holds post-code contradictions beyond the three the plan scopes

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `plan.md ### The shared section and the post-code mode` now gives T009
    the frontmatter `description`, the opening list of modes, and the intro
    sentence saying `## Both modes` holds the shared finding fields, to
    rewrite so each names both modes and what each writes. These are the
    three the earlier finding named in the intro and description, and
    `testing-review/SKILL.md` lines 3, 15 to 22 hold each as the plan
    describes.
  - The earlier finding's other half placed "It doesn't read the change's
    code" in `## Both modes ### Dispositions and authority`. Checked against
    the shipped skill, whose identity hasn't changed: that paragraph is under
    `## Pre-code mode ### What it doesn't do` (line 260), not in
    `## Both modes`. That half of the earlier evidence was wrong, and the
    post-code reviewer, which reads `## Both modes` and its own section,
    doesn't meet it as a shared rule.
  - `test-plan.md` O55 and C29 now check the description and the list of
    modes.
- Finding: Fixed. The contradictions actually in the shared text, the intro
  and the description, are now in the plan's edit and in C29. The plan's
  item 4 adopts the earlier evidence's misplacement, reported as PR-054.
- Why it matters: Resolved.
- Suggested response: Fixed by the plan edit.
- Corroborated by: architecture and boundaries; testing review (its first
  Disagreement)

### PR-047: The report contract doesn't carry the `Decides` rules the plan's rubric outline now states

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/testing-report.md §Rules` 15 now adds: "An open pre-code
    finding with a `Decides` field, whatever its priority, is also carried
    into `Findings` as an open finding ending ` · Decides: <who>`"
  - Rule 19 is new: a row in the plan's `Implementation` that names who
    decides, covering `not written: <why>. Decides: <who>`, a case or
    walkthrough not run, a late case's `escalated: <why>. Decides:
    maintainer`, and an `escalated:` `Gaps` row, is an open finding with the
    same suffix, and an `escalated:` `Gaps` row is never a justified
    exclusion
  - `plan.md §The rubric` items 1 to 3 and `test-plan.md` O52 and O54 say the
    same
- Finding: Fixed. The contract, the rubric outline, and the test plan agree.
  PR-055 reports the severity these findings take, which neither rule gives.
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: requirements and traceability, security and reliability;
  testing review

### PR-048: FR-020's "or the template's last section" fallback is dropped from the plan's edit

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Changes to shipped skills outside testing-review` item 2 now
    adds "the template's last section as the place when it has neither
    section", and says C16 checks it; it names "each `escalated:` `Gaps`
    row", which is what `opening-a-change` Step 4 names
  - `test-plan.md` C16 checks "the template's last section when it has
    neither"
- Finding: Fixed. The plan, `spec.md §FR-020`, and research R11 step 3 now
  say the same thing.
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: requirements and traceability, dependency and feasibility

### PR-049: Research R1 and R10 lag the plan they feed

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md §R1` item 1 now says "`SKILL.md`'s `## Post-code mode`
    placeholder becomes the section", and its closing paragraph records
    #878's merged layout; the bet paragraph is gone. Item 4 names four
    examples.
  - `research.md §R10` has a second 2026-12-08 refinement with four items:
    the pre-code `Decides` rule, the supplemental case and `Case evidence`
    `Decides`, the `escalated:` `Gaps` row, and the `WARNING`-alone verdict
- Finding: Fixed. R1 and R10 match `plan.md §Project Structure` and
  `§The rubric`.
- Why it matters: Resolved.
- Suggested response: Fixed as suggested.
- Corroborated by: requirements and traceability

### PR-050: The `WARNING`-only branch of the verdict rule has no case, and C10 misstates what stands after the fix commit (TR-008)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C3 names a fourth example, `post-code-warning-only.md`,
    with no unresolved row and no `BLOCKER`, one `WARNING`, ending `Request
    changes`; O6 names four examples, and O53 cites C3
  - `plan.md §Project Structure` lists the example, and `research.md §R1`
    item 4 names it
  - `test-plan.md` C10 now says "O1 stays unresolved beside the
    no-verification `WARNING`", which matches `quickstart.md §C10` step 8
- Finding: Carried from TR-008, now `fixed` in `testing-review.md`, and each
  part was checked here.
- Why it matters: Resolved.
- Suggested response: Fixed as TR-008 suggested.
- Corroborated by: testing review

### PR-051: P2 names only C26, a text check, for the supplemental-case and `escalated:` `Gaps` guard (TR-009)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Failure families` P2 now reads "C10, C26: a supplemental
    case outside `Cases` is still read, and an open `escalated:` `Gaps` row
    isn't read as a settled exclusion"
- Finding: Carried from TR-009, now `fixed`.
- Why it matters: Resolved.
- Suggested response: Fixed as TR-009 suggested.
- Corroborated by: testing review

### PR-052: C10 seeds no late case carrying `escalated: <why>. Decides: maintainer` (TR-010)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `quickstart.md §C10` step 1 item 6 gives O6's `Case evidence` row
    `escalated: the policy asks for a separate failing commit. Decides:
    maintainer`, and step 6 checks O6 reads `verified` and that its late-case
    escalation is an open finding ending ` · Decides: maintainer`
  - `test-plan.md` C10 states the same check; contract rule 19 names the form
- Finding: Carried from TR-010, now `fixed`, and checked against
  `quickstart.md` here.
- Why it matters: Resolved.
- Suggested response: Fixed as TR-010 suggested.
- Corroborated by: testing review; security and reliability

### PR-053: P4 still says the post-code rules replace "three" shared rules (TR-011)

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Failure families` P4: "C29: the shared `## Both modes`
    rules and the post-code rules that replace three of them"
  - `test-plan.md` O55 and C29 name four rules, adding "not reading the
    change's code"; `plan.md ### The shared section and the post-code mode`
    lists four
- Finding: Carried from TR-011, open in `testing-review.md`, at the MINOR the
  testing review gave it. The count in P4 disagrees with O55, C29, and the
  plan's list.
- Why it matters: Little, since C29 checks every rule either way.
- Suggested response: Make P4 agree with O55 and C29. TR-011 suggests
  "four"; see PR-054 and Reviewer disagreement for why the wording should
  say three `## Both modes` rules and one `## Pre-code mode` rule instead.
- Corroborated by: testing review

### PR-054: The plan counts `### What it doesn't do` among `## Both modes`' rules, but the shipped skill has it under `## Pre-code mode`

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: open
- Evidence:
  - `plan.md ### The shared section and the post-code mode`: "FR-001 has the
    post-code section reuse `## Both modes`. Four of its rules contradict …",
    with item 4 "`### What it doesn't do` says the reviewer doesn't read the
    change's code"; then "We scope each of the four to the pre-code mode in
    its section … because a reviewer reads `## Both modes` first"
  - `testing-review/SKILL.md`: `## Both modes` runs from line 25 to 150 and
    holds `### Boundaries`, `### Inputs and their identities`, `### Findings`,
    and `### Dispositions and authority`. `### What it doesn't do` is at line
    260, under `## Pre-code mode` (line 151)
  - `plan.md §Project Structure` still says "scopes three ## Both modes
    rules", while `§Dependency and order` step 3 says "four scoped shared
    rules"
  - `test-plan.md` O55 says "the four shared rules"
- Finding: Three rules in `## Both modes` contradict the post-code mode. The
  fourth is already in the pre-code section, so the plan's rationale (a
  reviewer reads `## Both modes` first and meets a contradiction) doesn't
  apply to it, and "scoping" it is only adding the pointer to the post-code
  rule C29 asks for. The plan now says three in one place and four in two.
  The earlier PR-046 evidence made the same misplacement, and the plan
  followed it.
- Why it matters: Small. An implementer looks for the heading in
  `## Both modes`, finds it elsewhere, and has to guess whether to move it.
  Moving it into `## Both modes` would make the pre-code rule shared and then
  need scoping back out. `tasks.md` T009 still says "scope the three
  `## Both modes` rules", which is right about the count and silent on the
  pointer.
- Suggested response: In item 4, say the paragraph sits under `## Pre-code
  mode` and the edit adds a clause pointing at the post-code rule, so the
  section names three `## Both modes` rules and one pre-code pointer. Make
  `§Project Structure`, `§Dependency and order` step 3, O55, and P4 use the
  same words.
- Corroborated by: architecture and boundaries; testing review (its first
  Disagreement)

### PR-055: A `Decides` finding on an obligation that isn't unresolved has no severity, so the verdict it gives is unstated

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `contracts/testing-report.md §Rules` 8: a finding that leaves an
    obligation unresolved is a `BLOCKER`; rule 9: the verdict is `Request
    changes` while a row reads unresolved or a `BLOCKER` or `WARNING`
    stands, otherwise `Approve`
  - Rule 15: an open `MINOR` pre-code finding with `Decides` changes no
    status and is carried as "an open finding ending ` · Decides: <who>`";
    rule 19: a late case's `escalated: <why>. Decides: maintainer` is an open
    finding while the case "keeps the status FR-005 gives it". Neither names
    a severity
  - `spec.md` Clarifications: findings tied to no obligation "keep the
    `code-review` severities", which are `BLOCKER`, `WARNING`, and `NIT`
    (`code-review/SKILL.md` severity table)
  - `quickstart.md §C10` and `§C20` each seed such a finding beside items
    that already give `Request changes`, so no case reads a report whose
    only standing item is one
- Finding: For these two forms the obligation reads `verified` or keeps its
  status, so rule 8 doesn't apply, and the finding is tied to an obligation,
  so the clarification doesn't either. An implementer picks the severity. A
  `NIT` gives `Approve` with a question open that only the maintainer can
  answer.
- Why it matters: The verdict is what a reader of the report sees first.
  FR-025's stop reads the `Decides` suffix, not the verdict, so the
  round-cap sign-off still stops, but an `Approve` beside an open
  maintainer question misreports the review.
- Suggested response: Give an open finding with `Decides` a floor of
  `WARNING` in rule 14 or 19, so rule 9 keeps the verdict at `Request
  changes` until the person answers. Consider having
  `post-code-warning-only.md` or another example show one.
- Corroborated by: adversarial implementation, security and reliability

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §Project Structure, ### The shared section and the post-code mode | covered; intro and description now in T009 (PR-046 fixed); fourth rule's place misstated (PR-054) |
| FR-002 | research.md §R1, data-model.md §Inputs | covered; O12 |
| FR-003 | data-model.md §Testing report, contracts §Rules 4, research.md §R10 | covered; O26 |
| FR-004 | data-model.md mapping, contracts §Rules 3, 14 | covered; O37 |
| FR-005 | data-model.md mapping, research.md §R2, §R10, contracts §Rules 19 | covered; O19; late-case `Decides` seeded (PR-052 fixed) |
| FR-006 | data-model.md mapping, research.md §R8, contracts §Rules 19 | covered; O28 |
| FR-007 | contracts/testing-report.md §Form, research.md §R3 | covered |
| FR-008 | contracts/testing-report.md §Rules 8, 9; plan.md shared-section item 2 | covered; O53; `WARNING`-only example (PR-050 fixed); `Decides` finding severity unstated (PR-055) |
| FR-009 | research.md §R2, contracts §Rules 5, 6; plan.md shared-section item 1 | covered; O55 |
| FR-010 | contracts/testing-report.md §Rules 10, 11 | covered |
| FR-011 | contracts §Rules 13, research.md §R10 3.2 | covered; O3, O27 |
| FR-012 | research.md §R7 | covered; O17 planned, O30 escalated (E1) |
| FR-013 | research.md §R11, data-model.md, plan.md §Changes to shipped skills items 1 and 3 | covered; O36, O39 |
| FR-014 | plan.md §Changes to shipped skills item 1 | covered; O7, O34 |
| FR-015 | plan.md §Project Structure, research.md §R4 | covered; O38; four examples |
| FR-016 | contracts/testing-group-config.md, research.md §R5 | covered |
| FR-017 | contracts/testing-group-config.md item 5 | covered; O8 → C2, C27 |
| FR-018 | plan.md §Summary, §Constraints | covered |
| FR-019 | research.md §R10 2.3 | covered; O29 |
| FR-020 | plan.md §Changes to shipped skills item 2, research.md §R11 | covered; last-section fallback in the plan and C16 (PR-048 fixed) |
| FR-021 | plan.md §Changes to shipped skills item 4 | covered; O32 |
| FR-022 | plan.md §The rubric 1, research.md §R10, §R12, contracts §Rules 15, 16 | covered; O40, O41, O52 (PR-047 fixed) |
| FR-023 | plan.md §The rubric 1, research.md §R12, contracts §Rules 16 | covered; O42 |
| FR-024 | plan.md §The rubric 4, contracts §Rules 17 | covered; O43 |
| FR-025 | plan.md §The rubric stop paragraph, research.md §R12, contracts §Rules 14, 15, 19 | covered; O44, O45, O46 |
| FR-026 | plan.md §The rubric 1, research.md §R12 | covered; O47; the code-reading rule is pre-code only (PR-046 fixed) |
| FR-027 | plan.md §The rubric 4, research.md §R12 | covered; O48 |
| FR-028 | plan.md §The rubric 2, research.md §R12 | covered; O49 |
| implementation-evidence-below-planned-part.md | plan.md §Design records, §The rubric 2 and 3, contracts §Rules 19 | covered; O51, O54 (PR-047, PR-049 fixed) |
| SC-001 | quickstart.md §C10 | covered |
| SC-002 | quickstart.md §C10 step 4 | covered |
| SC-003 | research.md §R4 | covered |
| SC-004 | quickstart.md §C10, test-plan C3, C4 | covered |
| SC-005 | quickstart.md §C10 step 7, §C14 | covered |
| SC-006 | plan.md §Technical Context | covered |

## Assumptions challenged

- Four rules contradict the post-code mode, all in `## Both modes`. Checked
  against the shipped skill: three are, and the fourth is under
  `## Pre-code mode` (PR-054).
- "T009 rewrites each" of the description, the mode list, and the intro
  sentence. `tasks.md` T009 still says "scope the three `## Both modes`
  rules" and doesn't name the description, and T003 and line 216 still name
  `## Post-code review`. `tasks.md` is outside this review's scope; the
  mismatch is `/speckit.analyze`'s to report, and the plan's own text is
  explicit.
- `opening-a-change` Step 4 names `escalated:` `Gaps` rows and unanswered
  `Escalations` entries under Test Details or Additional Context. Checked
  against the shipped skill, unchanged since the earlier review.
- A `WARNING` alone gives `Request changes`. Checked: contract rule 9, R10's
  second refinement item 4, O53, and C3's fourth example agree.
- A late case keeps FR-005's status while its `Decides` stands. Checked:
  contract rule 19 says so, and FR-025 stops on the `Decides`, not the
  status. The severity that finding takes is PR-055.

## Reviewer disagreement

- TR-011's response asks P4 to say "four" rules. This review finds P4's
  "the shared `## Both modes` rules and the post-code rules that replace
  three of them" literally right about `## Both modes`, and the plan's
  "four" the inaccurate side (PR-054). Carried as PR-053 at TR-011's MINOR,
  with the suggested response pointing at PR-054's wording rather than at
  "four". Fixing PR-054 closes both.

## Strengths worth preserving

- The contract now states every `Decides` route in one place, rules 15 and
  19, with the row forms named, so the report reference and the rubric can
  be written from the same rule.
- The `WARNING`-only branch got its own example rather than a reworded case
  description, so a unit case reads a report whose only standing item is a
  `WARNING`.
- Research R1 and R10 now match the plan, so the plan's pointer to R10 for
  the rubric's outline is safe to follow.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
