# Testing review: Post-code testing review in the review panel

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 8725f2c59435fd9cc032ad16dfece349046ca778 | test plan |
| design.md | 50c0d477001513e85a715cfff0a0b84ad8a5768e | design |
| spec.md | e7881505f34c7ffa0efba08d367028b99cbf3b23 | requirements |
| plan.md | 4788832023b18758d68c44346b1aae1da935cd7d | plan |
| research.md | 843e92fc8902ac00e64368a58ba391d02ae6865b | research |
| data-model.md | c14a27e49fe0a0f770bcd016bd0b7b7ffaab636b | data model |
| quickstart.md | 29cf42fa4e985f615b30215ddb381fcdc2e686c3 | walkthroughs |
| contracts/testing-report.md | d8ad6cad78f0037f1f9ce87e0a614592fbf1423e | contract |
| contracts/testing-group-config.md | 4472b41bc51d1688b71882add928158bff3c656a | contract |
| issue #879 | ca10ad7f79297d0bedf3529fdeeecc39ad94ce41 | issue |
| docs/architecture/post-code-testing-review-group.md | 0063da801013d120ecd2d3286ada05463d44cbee | record |
| docs/architecture/design/879-testing-report-shape.md | cffd616c74937f0602bc2c5b19cede62f79f177c | design record |
| docs/architecture/design/879-testing-findings-reconciliation.md | 7177e4350b7f1fdf6c61f42ec98d9cffe045afba | design record |
| docs/architecture/implementation-evidence-below-planned-part.md | ea6460f31547281abf8ca6d40b10e9b7f2aebb55 | record |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 | testing policy |

Every identity in the plan's `Inputs` table matches its file on disk,
including the refreshed `plan.md`, `research.md`, `quickstart.md`, and
`contracts/testing-report.md` rows. The testing policy is the one accepted
record `wfctl arch context` lists under `testing-policy`.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 6f93c209b21070b7437b70c2bc251016aa7a8d95
- Context: fresh
- Rubric: every part (cross-references 1 to 5 over every row, requirement and risk coverage, invariants, expected outcomes, scenario selection, test levels, reuse, failure families, completion criteria; exemption claims not applicable, since the plan claims none)

## Findings

### TR-001 · BLOCKER · fixed

- About: O8, C2
- Evidence: test-plan.md § Cases C2 earlier reused
  `test_a_custom_group_listed_first_still_runs_after_security_and_code`, which
  asserts only two custom groups' order, while O8 expects a repository with
  no testing group to keep `security` and `code` with their skills (spec.md
  FR-017, US4 scenario 3).
- Why it matters: nothing showed O8, so a change to the default groups or
  their skills would have passed.
- Response: fixed. C2 now reuses
  `tests/test_review_config.py::test_a_wfctl_json_with_no_review_key_gets_the_defaults`
  and C27 reuses
  `test_a_repository_with_no_wfctl_json_gets_three_claude_reviewers_per_group`.
  Both still exist. O8 lists both cases, and each case's `Shows` names O8.

### TR-002 · BLOCKER · fixed

- About: FR-022, the sentence on `Decides`
- Evidence: spec.md FR-022 says "A finding with a `Decides` field stays with
  the person it names, whatever its priority." test-plan.md § Obligations had
  no obligation for it, and quickstart.md C20 seeded no finding carrying
  `Decides`.
- Why it matters: a rubric that let the coordinator settle a `MINOR` pre-code
  finding with `Decides` would have passed every case.
- Response: fixed. test-plan.md § Obligations O52 covers the sentence through
  C20 and C24. quickstart.md C20 step 1 seeds an open `MINOR` finding about
  O3 with `Decides: maintainer` and checks the report carries it as an open
  finding ending ` · Decides: maintainer`. contracts/testing-report.md rule 15
  now states the same rule.

### TR-003 · MAJOR · fixed

- About: FR-008 verdict rule
- Evidence: spec.md FR-008 says "The verdict MUST be `Request changes` while
  any obligation is unresolved or any `BLOCKER` or `WARNING` stands."
  test-plan.md § Obligations had no obligation for it.
- Why it matters: an example ending `Approve` beside unresolved rows would
  have passed C3 and C4.
- Response: fixed. test-plan.md § Obligations O53 states the rule, and § Cases
  C4 checks that each example with an unresolved row, a `BLOCKER`, or a
  `WARNING` ends `Request changes` and one with none ends `Approve`. The
  `WARNING`-only branch is covered under TR-008.

### TR-004 · MAJOR · fixed

- About: O51, C26, C10
- Evidence: test-plan.md § Obligations O51 sat at `unit`, with C26 a text
  check, and quickstart.md C10 seeded neither a supplemental case nor an
  `escalated:` `Gaps` row.
- Why it matters: a reviewer that skipped a supplemental case, or read an
  `escalated:` row as a justified exclusion, would have passed C26.
- Response: fixed. O51 is `walkthrough` with cases C10 and C26.
  quickstart.md C10 step 1 items 8 and 10 seed the `escalated:` `Gaps` row and
  the supplemental case C8 for O4, and step 6 checks both.

### TR-005 · MAJOR · fixed

- About: `implementation-evidence-below-planned-part.md` Decision item 3;
  `Case evidence` rows that name who decides
- Evidence: the record's Decision item 3 says "A case or walkthrough that
  wasn't run says why in its own row, and names who decides", and no
  obligation covered it.
- Why it matters: a rubric that dropped a `Case evidence` row's `Decides`
  would have passed every case.
- Response: fixed. test-plan.md § Obligations O54 covers Decision item 3 and
  the three row forms. quickstart.md C10 seeds O7's `not written: <why>.
  Decides: maintainer` row and, since this refinement, O6's late-case
  `escalated:` row (TR-010). contracts/testing-report.md rule 19 now states the
  rule.

### TR-006 · MAJOR · fixed

- About: P6
- Evidence: test-plan.md § Failure families P6 read "no: the change adds no
  fallback", beside spec.md FR-022 and FR-023's fallback to checking every
  obligation's selection.
- Why it matters: the reason didn't hold, so nothing asked what the fallback
  path inherits.
- Response: fixed. P6 names C20 steps 2 to 4 and C21 and cites FR-022 and
  FR-023.

### TR-007 · MINOR · fixed

- About: US2 scenario 5
- Evidence: spec.md US2 scenario 5 says the guard refuses the PR "until the
  testing group reviews the fix, as it does for every group", and no
  obligation's `Source` named it.
- Why it matters: only the trace was missing.
- Response: fixed. test-plan.md § Obligations O11 cites US2 scenario 5 with
  reused C28,
  `tests/test_review.py::test_a_fix_after_the_first_groups_review_is_unreviewed_for_the_other_groups`,
  which still exists.

### TR-008 · MAJOR · fixed

- About: O53, C10, C4; the `WARNING`-only branch of FR-008's verdict rule
- Evidence: spec.md FR-008 and contracts/testing-report.md rule 9 make a
  standing `WARNING` alone enough for `Request changes`. test-plan.md § Cases
  C10 earlier said only the no-verification `WARNING` stands after the fix
  commit, while quickstart.md C10 step 8 keeps O1 unresolved, and no case read
  a report whose only standing item was a `WARNING`.
- Why it matters: a rubric or example ending `Approve` when only a `WARNING`
  stands would have passed C4 and C10.
- Response: fixed. test-plan.md § Cases C3 now names a fourth example,
  `post-code-warning-only.md`, and checks it has no unresolved row and no
  `BLOCKER`, carries one `WARNING`, and ends `Request changes`. O6 names four
  examples and O53 cites C3. research.md item 4 and plan.md's layout list the
  fourth example. C10 now says O1 stays unresolved beside the `WARNING` after
  the fix commit, which matches quickstart.md C10 step 8.

### TR-009 · MINOR · fixed

- About: P2, C10
- Evidence: test-plan.md § Failure families P2 cited only the text check C26
  for reading supplemental cases and `escalated:` `Gaps` rows.
- Why it matters: little, since C10 runs either way.
- Response: fixed. P2 now reads "C10, C26: a supplemental case outside
  `Cases` is still read, and an open `escalated:` `Gaps` row isn't read as a
  settled exclusion".

### TR-010 · MAJOR · fixed

- About: O54, C10; the late-case `escalated: <why>. Decides: maintainer` row
- Evidence: test-plan.md § Obligations O54 expects a late case's `escalated:
  <why>. Decides: maintainer` to reach the report as an open finding, and
  quickstart.md C10 earlier seeded O6 with no `escalated:` clause.
- Why it matters: this is the form where the obligation reads `verified` and
  the `Decides` still has to surface, so a rubric that dropped it passed C10.
- Response: fixed. quickstart.md C10 step 1 item 6 now gives O6's `Case
  evidence` row `escalated: the policy asks for a separate failing commit.
  Decides: maintainer`, and step 6 checks O6 reads `verified` and the
  late-case escalation is an open finding ending ` · Decides: maintainer`.
  test-plan.md § Cases C10 states the same check.

### TR-011 · MINOR · open

- About: P4, O55, C29
- Evidence: test-plan.md § Failure families P4 reads "C29: the shared `## Both
  modes` rules and the post-code rules that replace three of them". test-plan.md
  § Obligations O55 and § Cases C29 now name four rules scoped to the pre-code
  mode, adding "doesn't read the change's code", and plan.md § "The shared
  section and the post-code mode" lists four.
- Why it matters: little, since C29 checks all four either way. A reader of
  the P4 row counts three disagreements to guard and may miss the fourth.
- Response: change "three of them" to "four of them" in the P4 row.

## Disagreements

- plan.md § "The shared section and the post-code mode" item 4 counts `###
  What it doesn't do` among `## Both modes`' rules, but in the installed
  `testing-review/SKILL.md` that heading already sits under `## Pre-code
  mode`. O55 and C29 still hold, since the skill's `description` and its
  opening list describe the pre-code mode alone and C29 checks those too, so
  it isn't a gap. It does mean C29's "fails before" rests on the other three
  rules and the `description`, not on that one.
- The earlier disagreement about contracts/testing-report.md no longer holds:
  rule 15 now carries FR-022's `Decides` sentence, and rule 19 turns an
  `Implementation` row that names who decides into an open finding.
- O54's statement that a late case "keeps the status FR-005 gives it" reads
  FR-005 form 3 as allowing `verified` while a `Decides` stands. FR-025 stops
  the sign-off on the `Decides` rather than the status, so it isn't a gap.
- Outside this review's inputs: tasks.md's US2 "Independent Test" line still
  says "C3 against the three example reports", while T014 and T046 name four.
  That belongs to `/speckit.analyze`.
