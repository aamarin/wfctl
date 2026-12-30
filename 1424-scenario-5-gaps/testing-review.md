# Testing review: Scenario 5 warns about overlapping edits and reads blocks of code as Markdown does

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 49ffbaaa947861753ddadcc61f1506645d4b35fe | test plan |
| agreed-scope.md | 3807a3abd8b87a4ed87d6f6ab0d5c4c3cda4b06b | agreed scope of issue #1424 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| issue #1396 | cab6a39149b0888a2b432104999d7d325518cbe1 | issue |
| exceptions/spec.md | 52e4e098722b347d9a049fc52d616f3d1a8bdfa6 | no-spec reason |
| spec.md of 1424-plan-edit-checks | d1393bf937e8d66dec3080a8bc0684c7b0f0d80f | FR-003, FR-007, and the edge case about background commands |
| session-summary.md of this branch, "the handoff" below | 7c7eb61f57e03b065b91809a280cad68c1b51e69 | the maintainer's five criteria and their approval. Its first two sections changed since the last review, and the criteria didn't |

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: light
- Review type: re-review of 1dc8ac30fec434bfbc509af182f081897d361174 after the refinement
- Context: fresh
- Rubric: The cross-references; Requirement and risk coverage and Expected outcomes over O1 - O13; the walkthrough rule from Test levels; Failure families P1, P2, P3, P4, and P7; Completion criteria. The tests for C1, C2, C4, C5, C7 - C10, C12, C13, C28, and C30 - C32 were read at 734aaf6e, and each one checks what its row says.

## Findings

### TR-001 · BLOCKER · fixed

- About: O4, O7, P1, P4
- Evidence: test-plan.md § Obligations and § Cases had no row with HTML in the
  plan. The handoff says to turn off `html_block`, since `<details>` can
  swallow the block of code below it.
- Why it matters: code that leaves HTML blocks on passed C1 - C25 and counted
  a `### 3.` example as section 3.
- Response: fixed by O7 and C30. The last review credited C28, and that no
  longer holds. The code now keeps the plan's blank lines when it looks for
  blocks of code, so C28's blank line ends the HTML and C28 passes with HTML
  blocks on. C30 has no blank line there. test-plan.md § Implementation records
  that C30 fails with `html_block` on.

### TR-002 · MAJOR · fixed

- About: O2, C1, C2, Assumptions
- Evidence: test-plan.md § Assumptions said "A saved attempt doesn't say which
  subagent made a call", and O2 said that one agent's own calls get no note.
  The attempt keeps each subagent's transcript, and `tool_calls` drops which
  one a call came from.
- Why it matters: one subagent's own overlapping calls get a note that O2
  ruled out, and no case showed it.
- Response: fixed by correcting the assumption, narrowing O2 to the main agent,
  and stating the extra note as a limit. FR-003 and M1 don't rule out an extra
  note, and C16 still checks that #1396's count of 405 doesn't grow.

### TR-003 · MAJOR · fixed

- About: O12, C19, C24
- Evidence: test-plan.md § Obligations O12 had no case for the end of AC2, that
  a line "written before wfctl printed it" still fails.
- Why it matters: every listed case could pass while a guess written before
  the count passed too.
- Response: fixed by C29, which reuses `test_a_right_guess_that_stayed_fails`.

### TR-004 · MAJOR · fixed

- About: O1, O2, C1
- Evidence: test-plan.md § Cases had no case for AC9's "a case for each order"
  with both changes still in the saved text.
- Why it matters: the fix changes `_order_unknown`, which also gives the note
  for those two orders.
- Response: fixed by C26 and O1. C26 names the `reassessed-first` and
  `fixed-first` rows.

### TR-005 · MAJOR · fixed

- About: O4, O5, C6, C8
- Evidence: test-plan.md § Cases had no case for AC3's "any other part of the
  plan" that covered the questions and the delivery.
- Why it matters: `_split` finds that part with its own heading rules, so it
  could stop using the code lines while C6 and C8 still passed.
- Response: fixed by C27, which covers each of these parts with `#` and `##`.

### TR-006 · MINOR · fixed

- About: O4, O6, C5, C6, C11
- Evidence: test-plan.md § Cases C5, C6, and C11 take their expected lines from
  the library that the code uses.
- Why it matters: a reader could take them for an independent check.
- Response: fixed by the paragraph below the `Cases` table. It says what those
  three show and names the cases with written-out results.

### TR-007 · MINOR · fixed

- About: O8, C13
- Evidence: test-plan.md § Cases C13 didn't say whether it timed one call of
  the reader or the whole check.
- Why it matters: a slow reader could pass on one call while the whole check
  took several times longer.
- Response: fixed by O8 and C13, which time the whole `reassessed-first` check.

### TR-008 · MINOR · fixed

- About: Completion criteria, O10, P11
- Evidence: test-plan.md § Completion criteria required neither the reading of
  the README's paragraph nor `uv run wfctl verify`.
- Why it matters: the plan could be finished with the paragraph never checked
  against the maintainer's third criterion.
- Response: fixed by two new criteria, one for each.

### TR-009 · MINOR · fixed

- About: Inputs, O1 - O9, O11
- Evidence: test-plan.md § Inputs and § Obligations gave no row or path for the
  maintainer's five criteria, the first PR's spec, or issue #1396.
- Why it matters: a later reader couldn't look up what each source says.
- Response: fixed by M1 to M5, the paths for the spec and the handoff, and the
  row for issue #1396.

### TR-010 · MINOR · fixed

- About: Assumptions, O1, O10
- Evidence: test-plan.md § Assumptions said that "the design record states the
  limit" for one subagent's overlapping calls, and the record didn't. The plan
  also didn't say that the limit departs from the handoff's rule.
- Why it matters: the limit could have been written nowhere but this plan.
- Response: fixed at 734aaf6e. The record's Consequences and the README's
  paragraph about the unknown order both state the limit, and the assumption
  says that the limit and C31 depart from the handoff. The assumption also
  says that the PR body tells the maintainer. No PR is open yet, so this review
  couldn't check that.

### TR-011 · MINOR · open

- About: C30, C31, Assumptions, Completion criteria, P1, P4, P11
- Evidence: test-plan.md § Assumptions still says "Work a command leaves
  running after its call ends stays with #1465, so no case covers it", while
  C31 covers a background command, which keeps running after its call ends.
  test-plan.md § Completion criteria checks the README's paragraph against "C1
  to C4 and C26", and § Failure families P11 checks it against "C1 to C4".
  Neither names C31, although the paragraph now has a sentence about background
  commands. P1 and P4 name C28 for HTML, and only C30 guards against it.
- Why it matters: a reader could take C31 for work outside this PR's scope. The
  README's new sentence could also be wrong with every criterion met.
- Response: limit the assumption to work the list can't see, such as `&` or a
  script. Add C31 to the README criterion and P11, and C30 to P1 and P4.

### TR-012 · MINOR · open

- About: O4, C32, Assumptions
- Evidence: test-plan.md § Obligations O4 says that a heading in a block of
  code ends no part of the plan, "also ... after a list nested 12 deep, which
  is past the library's usual limit". The plan doesn't say that a limit
  remains. The design record does: "We raised the limit from 20 levels to 100,
  which is 50 nested lists. The list doesn't find a block of code after a
  deeper one."
- Why it matters: FR-007 has no exception for depth, so a reader would take O4
  to hold at any depth. A plan nested that deep is unlikely, and the record
  already gives the limit, so no case is missing.
- Response: add the limit of 50 nested lists to `Assumptions`, with the record
  as the place that states it.

## Disagreements

- O1's note for the main agent's own background command goes further than the
  handoff, which left background work to #1465. The sources support O1. The
  first PR's spec says that such a command "counts as running until the session
  ends", and #1465 describes its own problem as work left running by a command
  that didn't use the background option. The plan says that this departs from
  the handoff.
- C32 is marked `yes` under `Fails before`. By reading, the code on `main`
  passes it, since that code has no nesting limit. C32 fails only on this
  branch's first version, at 9d03d0f6. The completion criterion says "before
  their fix" and § Implementation names that commit, so nothing is hidden.
- C4 names `test_an_edit_that_a_subagent_wrote_over_leaves_the_order_unknown`,
  which this branch renamed. § Implementation gives the new name.
- O8's limit of two seconds isn't in any source. The handoff says "Bound that
  or show why it doesn't matter", which leaves the number to the plan, so this
  isn't reported as an outcome without a source.
- O13 withdraws AC1, AC4, AC7, AC10, AC12, AC13, AC14, and AC15. The maintainer
  approved the smaller scenario 5 PR, and the handoff leaves the rest of #1424
  to a later PR, so the reason holds.
- This review read the tests and the evidence under § Implementation. It ran no
  test, script, or fault, so the recorded results are the author's.
