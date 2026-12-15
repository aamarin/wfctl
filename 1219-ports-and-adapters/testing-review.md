# Testing review: Boundary guidance in architecture-design

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 13478eb98e438cb52c6ae61fe572b03623a68d79 | test plan |
| design.md | dac7b2529e7fab2a07c11bf4ae2ebdbeca8c6261 | design |
| spec.md | a769a90ec39407d79db00c77b1aacde653a3e0a9 | requirements |
| plan.md | 6f5b3b527874eea939b739ac725f5cb004410528 | implementation plan |
| research.md | 838b02f9caacd4f98711c3f34240643f9a4f5784 | plan decisions |
| quickstart.md | 168df3ac77d6287066da92a7bd11903cfd0d1140 | walkthrough cases |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/design/1219-boundary-guidance-in-steps.md | f580b3abd0c03e93711c0412507c5d65d7ea62c3 | design record |
| issue #1219 | 3bc2697f9d8108c6351a2358e9f7a9e2c13b3381 | issue |
| issue #1096 | a3fec500f170c1fb858e616ffe2e43ebb2b811bf | the draft C12 reads |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 4111fa5cf92356301c023b5d0e91acb5c388139b
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · BLOCKER · fixed

- About: O5
- Evidence: test-plan.md § Obligations O5 cited FR-010 but left out spec.md
  FR-010's "one check doesn't stand in for another". C5 left it out too.
- Why it matters: the skill could ship without the sentence and every planned
  test would pass.
- Response: O5 and C5 now both say that "one check doesn't stand in for
  another", and C5 also fails a sentence that reverses it.

### TR-002 · BLOCKER · fixed

- About: O3
- Evidence: test-plan.md § Obligations O3 cited FR-006 and FR-007 but left out
  that "an adapter translates for each technology", and shortened
  "configuration and built-in dispatch first" to "configuration first".
- Why it matters: the tests would pass on text that never says what an adapter
  is for, or that drops built-in dispatch from the comparison.
- Response: O3 now says that step 3 "has one adapter per technology translate"
  and "compares configuration and built-in dispatch first for extensions". C3
  checks "what an adapter does" and "what to compare before an extension
  contract".

### TR-003 · MAJOR · fixed

- About: P1
- Evidence: test-plan.md § Failure families answered P1 with key terms only,
  with no near-miss that must not match, while FR-004, FR-005, and FR-009 are
  prohibitions.
- Why it matters: text that says the opposite of a prohibition could pass.
- Response: the P1 row now says that C2, C3, C5, and C15 "match each prohibition
  together with its negation, and run the same check on a reversed sentence,
  which must fail". Each of those cases names what its reversed sentence
  covers.

### TR-004 · MAJOR · fixed

- About: O10
- Evidence: test-plan.md § Obligations O10 and quickstart.md's C10 didn't say
  that the refund and its balance update stay together, though spec.md § Edge
  Cases says "The agent leaves the check where it is."
- Why it matters: an agent could split the refund from its balance update and
  C10 would still count as a pass.
- Response: O10 now "keeps the refund and its balance update in one
  transaction" and cites the edge case. quickstart.md's expected answer for C10
  says the same.

### TR-005 · MINOR · fixed

- About: O11, O12
- Evidence: test-plan.md § Cases C11 and C12 replaced the two verification
  methods that issue #1219's acceptance criteria name, without saying so.
- Why it matters: someone checking the issue's criteria against the plan would
  find neither named method.
- Response: O11 and O12 now cite the second and third criteria, and
  `Assumptions` gives the reason for each replacement.

### TR-006 · MINOR · fixed

- About: Inputs
- Evidence: test-plan.md § Inputs had no row for issue #1096, whose draft C12
  reads.
- Why it matters: if the draft were edited, no step would notice.
- Response: `Inputs` now has an `issue #1096` row. TR-010 covers a later
  mismatch in that row.

### TR-007 · MINOR · fixed

- About: C6
- Evidence: test-plan.md § Cases C6 checked that "each path exists", which
  `tests/test_skill_cross_references.py::test_every_referenced_skill_ships`
  already checks.
- Why it matters: half of C6 would duplicate an existing test.
- Response: C6 now checks only the two pointers. C16 reuses the existing test,
  which exists and fails on any `.agents/skills/<name>` path that doesn't ship.

### TR-008 · MINOR · fixed

- About: P1, for C1 and C5
- Evidence: test-plan.md § Failure families P1 said that "the tests look for key
  terms inside the right step", and today's steps already contain some of those
  terms.
- Why it matters: C1 and C5 could pass on the old text if the new sentence were
  dropped.
- Response: the P1 row now says that the tests look "inside the new passage of
  the right step" and "don't read the rest of the step, since today's steps
  already contain some of the terms C1, C5, and C13 look for". research.md R2
  makes the same choice.

### TR-009 · MINOR · fixed

- About: O9, O13
- Evidence: test-plan.md § Obligations O9 and O13 left out the source that
  states part of their outcome.
- Why it matters: a later edit to FR-010 or to design.md wouldn't lead a reader
  to these rows.
- Response: O9's `Source` now lists FR-010, and O13's lists `design.md`.

### TR-010 · BLOCKER · fixed

- About: Inputs
- Evidence: test-plan.md § Inputs recorded `issue #1096` as
  `cd08704f06d8e3adcc29b0b38b693dedca6b709d`, but the issue was edited on
  2026-12-15 at 14:21Z.
- Why it matters: the plan recorded a revision that was no longer current,
  though the draft that C12 reads hadn't changed.
- Response: the row now records `a3fec500f170c1fb858e616ffe2e43ebb2b811bf`,
  which matches the issue. Every other `Inputs` row matches its source too.

## Disagreements

- C1 and C3 are described more briefly than the obligations they show. C1
  doesn't mention going through every driver and invariant. C3 doesn't mention
  the dependency direction, versioning, or failure. O1 and O3 state all of it,
  and both cases name them under `Shows`, so this review doesn't count it as a
  gap.
- C5's description leaves out that step 5 asks only for the chosen approach's
  checks. O5 states it and C5 shows O5, so this review doesn't count it as a gap
  either.
- The spec's last edge case, an accepted record that already settles the
  boundary, has no obligation. It relies on the skill's existing skip rule,
  which this change doesn't edit, so this review doesn't count it as a gap.
- No agent exercises the microkernel text. The spec and the plan both state
  that limit, so it isn't a finding.
