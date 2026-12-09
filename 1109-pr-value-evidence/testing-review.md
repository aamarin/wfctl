# Testing review: PR descriptions lead with value and evidence

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 937f180f99162a8eed025387fcb8091eabcf166b | test plan |
| design.md | b4422d6ca23bdce8d813ade563d74cfacd250881 | design |
| spec.md | bf2dde25d753803c3bf47dbe8de7a6ef7dbffef3 | requirements |
| plan.md | e7d71b26e8f2a5f503aea8615d51cdac796f4d63 | plan |
| research.md | 22354a5f9c9196fe6148991bdc00e4ce7deff1b5 | research |
| data-model.md | 98c7c0eeb180a863d6f35d5fc3f1eb0b141fa473 | data model |
| quickstart.md | ed4f40a106717233a100b7add840daa4f775be8b | quickstart |
| contracts/check-body-visibility.md | f1acc0ea48781b59318d92e400650d2e3371042b | contract |
| contracts/doctor-template-line.md | e32914f5bdbe80fc89ff2a6bfba0d1bda50a1f8e | contract |
| contracts/template-sections.md | 5ac97bef48cf8e952b8f09cad09609222bfb3c43 | contract |
| issue #1109 | 5e9f9844673dc304acf31db2355f261498421169 | issue |
| docs/architecture/template-marks-optional-sections.md | b137b13f4ce4558e090352aa158d19cfdf504b90 | record |
| docs/architecture/doctor-flags-stock-pr-template.md | 67d5ab165625eaee7d82f5225028e13795661486 | record |
| docs/architecture/install-modes.md | 8809f9dc46c01804c89054ef7dab32b677e5bb34 | record |
| docs/architecture/a-rule-is-expressed-as-a-check.md | 81e9a7d67301935f73a6e3b97c9b06284310879f | record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |

Every identity matches the plan's `Inputs` table.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 82973e8d1149f85917885f26573ec20226511757
- Context: fresh
- Rubric: every part (cross-references 1 - 5, requirement and risk coverage,
  invariants, expected outcomes, scenario selection, test levels, reuse,
  failure families, completion criteria; exemption claims not applicable, as
  the plan claims none)

## Findings

### TR-001 · BLOCKER · fixed

- About: O3, C3, O4, C4
- Evidence: test-plan.md § Obligations O3 required an omit marker on this
  repo's Engineering details, which spec.md FR-004 forbids, and C4 checked
  only the heading, not the section containing it.
- Why it matters: a template with that marker passed both cases.
- Response: O3 now gives each template's marker set separately ("In this
  repo's template ... Engineering details carries none"), C3 is parametrized
  over the two templates against that table, and O4 and C4 check "its own
  section nor any enclosing section".

### TR-002 · BLOCKER · fixed

- About: FR-003, FR-004 (Type of Change)
- Evidence: test-plan.md § Obligations O3 left Type of Change off the marked
  list, against spec.md FR-003 and FR-004.
- Why it matters: an unmarked Type of Change passed every case.
- Response: O3 lists Type of Change among the shipped template's marked
  sections, and C3 says "Type of Change included for the shipped one".

### TR-003 · MAJOR · fixed

- About: O16, C16
- Evidence: test-plan.md § Obligations O16 covered the shipped template
  only, and spec.md FR-019 covers both templates and every body.
- Why it matters: this repo's template and the walkthrough bodies went
  unchecked for panel output.
- Response: O16 now reads "both templates and every body the skill writes",
  C28 applies C16's rule to this repo's template, and C21 checks its bodies
  for "no review-panel output".

### TR-004 · MAJOR · fixed

- About: P1, C9, C10, C25
- Evidence: test-plan.md § Failure families P1 named `<DETAILS>`, and no case
  covered an uppercase tag, another attribute, or an unclosed `<!--`.
- Why it matters: a lowercase-only matcher passed every case.
- Response: C25 now covers "an unclosed `<!--`, `<details open>`,
  `<DETAILS class="x">`", and C27 adds a fenced unclosed `<!--`.

### TR-005 · MAJOR · fixed

- About: O14, O26, C14
- Evidence: test-plan.md § Cases C14 checked only that the list held 9
  entries, with the tag cross-check done once and left nowhere.
- Why it matters: eight wrong hashes passed C14.
- Response: research.md R2 now records the 8 hashes "measured from the
  release tags" with their ranges, and C14 pins `SHIPPED` to "a literal table
  of the 8 hashes and ranges in research.md R2". The narrower gap that is
  left, that nothing records the tag check being run, is TR-013.

### TR-006 · MAJOR · fixed

- About: O17, C18
- Evidence: test-plan.md § Cases C18 left out the test-planning examples
  that name Test Details or Additional Context.
- Why it matters: an agent copies an example's wording.
- Response: C18 now names `cross-boundary-feature.md` and
  `non-behavioral-edit.md`. Those two, `opening-a-change/SKILL.md`, and
  `plan-contract.md` are the only files under `wfctl/agents/` outside the
  templates that name either heading.

### TR-007 · MAJOR · fixed

- About: O19, C21 (spec.md User Story 1, scenario 3)
- Evidence: test-plan.md had no obligation for the evaluation's effort and
  collapsed tables.
- Why it matters: the walkthrough could pass an evaluation body that dropped
  them.
- Response: O27 states scenario 3's outcome, and C21 checks "the
  evaluation's effort reported with its tables collapsed under Engineering
  details".

### TR-008 · MINOR · fixed

- About: C18, O21
- Evidence: test-plan.md § Obligations O21 listed C18, whose Shows cell named
  only O17.
- Why it matters: a one-way reference.
- Response: C18's Shows cell now reads "O17, O21".

### TR-009 · MINOR · fixed

- About: O20, C13
- Evidence: test-plan.md § Cases C13 checked only that doctor printed no
  line.
- Why it matters: it didn't show the file was left alone.
- Response: C13 now checks "the edited template's bytes are unchanged
  afterwards".

### TR-010 · MINOR · fixed

- About: C1
- Evidence: test-plan.md § Cases C1 checked order alone.
- Why it matters: a leftover old section passed.
- Response: C1 now checks the headings "equal exactly the expected list in
  order ... so a leftover old section fails".

### TR-011 · MINOR · fixed

- About: contracts/check-body-visibility.md, "Unchanged" line
- Evidence: test-plan.md had no obligation that the drawing rule still reads
  a drawing inside `<details>`.
- Why it matters: a stripped body reaching the drawing rule went unnoticed.
- Response: O28 and C30 show a broken drawing inside `<details>` is still
  reported.

### TR-012 · MINOR · open

- About: O16 disposition
- Evidence: test-plan.md § Obligations O16 is `reused`, and its Cases cell
  names C21, a walkthrough, and C28, marked "new" in § Cases.
- Why it matters: a reader of the disposition expects every case to exist
  already, and the two new ones are the part TR-003 added.
- Response: mark O16 `planned`, since part of it needs new cases.

### TR-013 · MINOR · open

- About: C14, Completion criteria
- Evidence: test-plan.md § Cases C14 says the literal table is one "a
  reviewer checks against the release tags since CI clones without tags".
  research.md R2 gives each hash's first 12 characters and no command, and
  § Completion criteria doesn't name the check. spec.md SC-004 asks for the
  line in "any of the 8 released template versions", and C12 runs only
  0.31.0.
- Why it matters: a full hash typed wrong in the test matches its 12-character
  prefix in R2 only if someone compares them, and nothing records that the
  tag check ran, so doctor could stay silent for one release with every test
  green.
- Response: give the command that recomputes each hash from its tag, and add
  its run to Completion criteria, or add a test that recomputes the hashes
  from the tags and skips when they're absent.

### TR-014 · MINOR · open

- About: FR-009, second sentence
- Evidence: spec.md FR-009 says "No skill or test may treat a heading as what
  the testing policy requires". test-plan.md § Obligations O17 shows the
  fallback order, and no obligation shows this rule. research.md R6 lists
  `test_testing_review_skill.py:958` and `test_test_planning_skill.py:1125-1132`,
  which assert `Test Details` text today, as changing.
- Why it matters: skill text saying the policy requires a named section
  passes C18, which checks only which name comes first.
- Response: add to O17 that no skill text names a heading as the policy's
  requirement, and have C18 check it.

### TR-015 · MINOR · open

- About: spec.md User Story 1 scenario 4, C21
- Evidence: scenario 4 says an ordinary change's body "reports none of"
  a benchmark, formal verification, or mutation testing. O7 shows the rule is
  in the skill and C7 shows check-body passes the body, and C21's check of
  the bug-fix body doesn't look for unrun evidence.
- Why it matters: the walkthrough can pass a bug-fix body that reports a
  benchmark nobody ran.
- Response: add to C21 that the bug-fix body reports no benchmark, formal
  verification, or mutation result.

### TR-016 · MINOR · open

- About: C12, contracts/doctor-template-line.md
- Evidence: the contract's line reads "is the PR template wfctl 0.28.0 -
  0.31.0 shipped, unedited", and test-plan.md § Cases C12 checks only "the
  update line naming `_runner`'s program" and the exit code.
- Why it matters: a line that names the wrong release range, or none, passes
  C12.
- Response: have C12 check the line names `0.28.0 - 0.31.0`.

### TR-017 · MINOR · open

- About: FR-010, second clause
- Evidence: spec.md FR-010 says `opening-a-change` tells the agent "to
  collapse only supporting detail". test-plan.md § Obligations O21 and C23
  cover only keeping disclosures outside collapsed blocks.
- Why it matters: skill text that leaves out the collapse rule passes C23.
- Response: add the collapse rule to O21 and C23.

### TR-018 · MINOR · open

- About: O9, C10, spec.md SC-003
- Evidence: SC-003 says "Each of the 6 required-disclosure finders reports a
  disclosure placed only in a comment". test-plan.md O9 and C10 cover "the
  five raw-body finders", and no case names the sixth, `change_sections`
  headings, inside a comment. `tests/test_sections.py::test_a_commented_out_heading_does_not_count`
  exists and appears to show it.
- Why it matters: SC-003 counts six, and a reader of the plan can't see where
  the sixth is shown.
- Response: add that test as a `reused` case under O9.

## Disagreements

- P5: test-plan.md marks it `no` because "check-body gates nothing". That
  holds, as the first review said, since no hook refuses on check-body. The
  reviewer doesn't count this as a gap.
