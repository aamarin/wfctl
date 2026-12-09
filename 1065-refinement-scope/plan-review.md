# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | ccc6871d7fded433a4c332914a6eb2bce2eeab0f | technical strategy |
| spec.md | 477988c0e3fa515eb3d44487a5421a5c6de3c81e | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | b1c25d5ec8f5db2ac619f91b6f55cbc1c169d15d | design-record index |
| docs/architecture/design/refinement-fixes-named-findings.md | 8fa69b81e067e94b30c333fea875a4d7de072fab | design record |
| research.md | adddcabf51b61e4022307efb81398b1268fd7171 | planning evidence |
| data-model.md | 3605f16c132b8491fd3b8c4eed3d0a83439b37dc | planning evidence |
| quickstart.md | 006eb4c8fa93f3521eb00921c19cd081d596ea64 | planning evidence |
| contracts/refinement-call.md | 5122915126463a53e4b3888e3377ac9c0cfa26bd | planning evidence |
| test-plan.md | de16d08515f174fa9bbd45c742f3f175a07c855b | test plan |
| testing-review.md | 43b4b82116e802cb81fcb24f5fe990f79701593e | testing review |
| plan-review.plan.md | 5d288700946b190ddf804054b09fae648bebddb1 | base of this re-review |

## Review scope

- Re-review: the earlier report exists, and the plan copy's identity
  (`5d288700…`) equals its `plan.md` row
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification
- Conditional lenses: security and reliability did not apply, since the change
  edits skill and command text and adds no state, trust boundary, secret,
  destructive operation, or concurrency
- Changed since the earlier report: `plan.md` § Technical Context
  (Scale/Scope), § Edits 1.1 (report keyed on the ID prefix), § Edits 2
  (revise mode added as 2.2), and § Edits 3.5 and 3.6 (the two
  restarted-session lines). Reviewed together with § Design records, § Edits
  6 (the existing tests the edits break), and the test plan cases that pin
  each edit. `spec.md`, `research.md`, `data-model.md`, `quickstart.md`,
  `test-plan.md`, and `testing-review.md` changed too, and each was re-read in
  full with the whole of `plan.md` reviewed against it. `design.md`,
  `contracts/refinement-call.md`, and the design record are unchanged.
- Existing code inspected, to check the plan's quoted text and line numbers:
  `wfctl/agents/skills/test-planning/SKILL.md` § When to run it and step 2
  (lines 23-75), `wfctl/agents/skills/test-planning/references/plan-contract.md`
  lines 55-61 and 392-402, `wfctl/agents/skills/design-passes/SKILL.md` steps
  4 and 5 (lines 168-291), `wfctl/agents/commands/plan-review.md` § summary
  item 2, § 3 item 3, § 4 item 6, and § 5 item 6,
  `wfctl/agents/commands/speckit.implement.md` lines 33-46,
  `wfctl/agents/skills/testing-review/SKILL.md` lines 198-210 and 260-266,
  `wfctl/agents/commands/speckit.analyze.md` lines 150-158, a grep of
  `wfctl/agents/` for every `/test-planning` call site, and a grep of `tests/`
  for every phrase the edits replace
- Reviewers: the three lenses above, run in sequence by one agent, in a fresh
  context. The testing review's open `TR` finding is carried as PR-009 at the
  priority it gave it.

## Summary

BLOCKER: 0
MAJOR: 1
MINOR: 2

No BLOCKER findings identified in this review. PR-001 to PR-008 are fixed:
the plan now edits plan review's revise mode and both restarted-session lines
in design passes, keys the report on the ID prefix, and the testing review
reports TR-001 to TR-005 fixed. Every quote in § Edits matches the current
text, and every line number lands on the quoted sentence. A grep of
`wfctl/agents/` finds no `/test-planning` call that passes findings beyond the
nine the plan names; the one remaining wording gap is in `/test-planning`'s
own "When to run it" list (PR-009, carried TR-006). The MAJOR finding is new:
a third existing test asserts two of the sentences the plan replaces, and
§ Edits 6 doesn't name it (PR-010).

## Findings

### PR-001: Plan review's revise mode is a fifth caller the edits leave out

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md` § Edits 2.2: "run `/test-planning` with the finding for the test
    plan's half" becomes "run `/test-planning` with that finding's ID for the
    test plan's half", which matches `wfctl/agents/commands/plan-review.md`
    § 3 item 3 (lines 224-225)
  - `spec.md` § FR-011; `research.md` item 1; `data-model.md` table row for
    revise mode
- Finding: The earlier plan left revise mode passing "the finding" with no ID.
  It now passes the finding's ID, and the spec carries the requirement.
- Why it matters: Revise mode's refinement now names what it fixes.
- Suggested response: Fixed by `plan.md` § Edits 2.2.
- Corroborated by: requirements and traceability; TR-001 (PR-004) is fixed
  with it

### PR-002: Two restarted-session refinements in design passes name no finding

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md` § Edits 3.5 and 3.6 quote
    `wfctl/agents/skills/design-passes/SKILL.md` lines 244-245 and line 291
    exactly, and add "with the IDs of the open BLOCKERs" to each
  - `spec.md` § FR-006 now names "the refinement a restarted session runs at
    step 4 or step 5", and `test-plan.md` C5 and C6 pin both lines
- Finding: Both restart lines now name the open BLOCKERs by ID.
- Why it matters: A restarted session's one refinement now fixes its BLOCKER.
- Suggested response: Fixed by `plan.md` § Edits 3.5 and 3.6.
- Corroborated by: adversarial implementation, requirements and traceability

### PR-003: The new step 2 picks the report by caller, not by ID prefix

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `plan.md` § Edits 1.1: "A `PR` ID is a finding in
    `FEATURE_DIR/plan-review.md`, and a `TR` ID is a finding in
    `FEATURE_DIR/testing-review.md`. The skill finds the report from the ID's
    prefix and doesn't name the callers"
  - `docs/architecture/design/refinement-fixes-named-findings.md` § Diagram
- Finding: Step 2 no longer lists callers by name.
- Why it matters: `/test-planning` keeps no copy of caller knowledge, as the
  record wants.
- Suggested response: Fixed by `plan.md` § Edits 1.1.
- Corroborated by: architecture and boundaries

### PR-004: Revise mode's `/test-planning` run has no obligation (carried TR-001)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` § TR-001, now `fixed`
  - `test-plan.md` § Obligations O13 and § Cases C15
- Finding: TR-001 is fixed: O13 and C15 pin what revise mode passes.
- Why it matters: A test now shows revise mode names its finding.
- Suggested response: Fixed by O13 and C15.
- Corroborated by: testing review

### PR-005: Text cases don't assert the old step 2 and caller sentences are gone (carried TR-002)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` § TR-002, now `fixed`
  - `test-plan.md` § Cases C1, C4, C7, C8, C15, and § Failure families P1
- Finding: TR-002 is fixed: those cases assert the old sentences are gone.
- Why it matters: An edit that keeps the old sentences can no longer pass.
- Suggested response: Fixed in `test-plan.md`.
- Corroborated by: testing review

### PR-006: No walkthrough reaches the no-named-finding or unmatched-ID branch (carried TR-003)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` § TR-003, now `fixed`
  - `test-plan.md` § Obligations O14 and § Cases C16; `quickstart.md`
    "Plan review route, nothing named"
- Finding: TR-003 is fixed: C16 walks the no-named-finding branch in a fresh
  agent, and P2 gives a reason the unmatched-ID branch is checked in text only.
- Why it matters: The change's main risk is now shown by an agent following
  the installed text.
- Suggested response: Fixed by C16 and O14.
- Corroborated by: testing review

### PR-007: C11 and C14 are failing-first cases with a blank `Fails before` (carried TR-004)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` § TR-004, now `fixed`
  - `test-plan.md` § Cases C11 and C14 are marked `yes`
- Finding: TR-004 is fixed.
- Why it matters: The completion check now covers both.
- Suggested response: Fixed in `test-plan.md`.
- Corroborated by: testing review

### PR-008: C5, C11, and C14 pin overlapping step 4 phrases (carried TR-005)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `testing-review.md` § TR-005, now `fixed`
  - `test-plan.md` § Cases C5 names which case owns each step 4 point
- Finding: TR-005 is fixed.
- Why it matters: Each step 4 point has one owning case.
- Suggested response: Fixed in `test-plan.md`.
- Corroborated by: testing review

### PR-009: `/test-planning`'s "When to run it" still says step 5 runs it with the findings (carried TR-006)

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md` § TR-006
  - `wfctl/agents/skills/test-planning/SKILL.md` § When to run it item 2
    (lines 29-31): "step 5 runs it again with the testing review's findings
    when the reassessment after the cases leaves a BLOCKER open"
  - `plan.md` § Edits 1 changes step 2 only, and `test-plan.md` C1 checks
    only step 2
- Finding: TR-006: after the edit, the skill's own opening list still
  describes step 5's run in the "with the findings" form the change removes
  from every caller, and no edit or case covers it.
- Why it matters: The skill would say in one place that step 5 sends all the
  findings and in another that it fixes only the named ones.
- Suggested response: Add item 2 to `plan.md` § Edits 1 ("with the IDs of the
  open BLOCKERs"), and have C1 or a new case assert the old form is gone, or
  record in the plan why item 2 stays. The parametrized case `when-to-run` in
  `tests/test_testing_review_skill.py` line 1089 pins an earlier phrase of the
  same item, which such an edit should keep.
- Corroborated by: testing review

### PR-010: A third existing test asserts two sentences the plan replaces

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `tests/test_testing_review_skill.py` lines 1085-1099,
    `test_the_planner_knows_step_5_hands_it_findings`, cases `read-findings`
    ("step 4 or step 5 of the design passes runs this skill with the testing
    review's findings", in `test-planning/SKILL.md`) and `contract`
    ("`/plan-review` or step 4 or step 5 of the design passes runs this skill
    to fix them", in `plan-contract.md`)
  - `plan.md` § Edits 1 removes the first sentence and § Edits 5 replaces the
    second
  - `plan.md` § Edits 6: "Three existing tests assert the old wording" lists
    two that change and one that passes unchanged, and not this one;
    `test-plan.md` § Cases reuses C11 and C14 only
- Finding: Edits 1 and 5 make two cases of this parametrized test fail, and
  neither the plan nor the test plan says what happens to them. The test
  guards a past failure (code run 011): step 5's one refinement spent without
  the planner reading the BLOCKER. Under the new design that guard moves to
  C1 (the prefix rule) and C6 (step 5 names its IDs), but nothing says so.
- Why it matters: The suite goes red at the first text edit, and the
  implementer has to choose between deleting the two cases, rewriting them to
  the new wording, or keeping the old sentences to make them pass, which C1's
  "old sentence is gone" assertion then fails. The earlier report's claim that
  no other test asserts the changed phrases was wrong.
- Suggested response: Add the test to `plan.md` § Edits 6 with what each of
  the two cases becomes (for example, `read-findings` asserting step 2's
  prefix sentence and `contract` asserting the new contract sentence), and
  reuse it as a case in `test-plan.md`, or say the two cases are removed
  because C1 and C6 now carry their guard.
- Corroborated by: adversarial implementation

### PR-011: SC-003 and the plan's design record line still count four callers

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md` § SC-003: "All four callers (plan review, design passes step 4
    in two places, design passes step 5, and implement) … none says 'with the
    findings'", while FR-006 and FR-011 now add the restart lines and revise
    mode, whose current text says "with the finding"
  - `spec.md` § Validation Strategy: "new tests pinning FR-001 to FR-009",
    while FR-010 and FR-011 are pinned by C13 and C15
  - `plan.md` § Design records: "its Decision lists the same four callers as
    the edits below", while § Edits now covers nine places, and the record's
    Decision names neither revise mode nor a restarted session
- Finding: The success criterion and two summary lines describe the scope
  before PR-001 and PR-002 were fixed.
- Why it matters: A reader checking SC-003 alone would not look at revise mode
  or the restart lines. The FRs and test plan cover them, so no behavior is
  in doubt.
- Suggested response: Extend SC-003's list to the nine places, say FR-001 to
  FR-011 in the Validation Strategy, and have § Design records say the edits
  apply the record's rule at every call site, including two the record's
  Decision doesn't list.
- Corroborated by: requirements and traceability

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md § Edits 1.1, 1.2 | covered |
| FR-002 | plan.md § Edits 1.3 | covered |
| FR-003 | plan.md § Edits 1.5 | covered |
| FR-004 | plan.md § Edits 1.4 | covered |
| FR-005 | plan.md § Edits 2.1 | covered |
| FR-006 | plan.md § Edits 3.1 to 3.6 | covered |
| FR-007 | plan.md § Edits 4 | covered |
| FR-008 | plan.md § Edits 5 | covered; PR-010 |
| FR-009 | plan.md § Edits 1, closing sentence | covered |
| FR-010 | plan.md § Edits 1.6 | covered |
| FR-011 | plan.md § Edits 2.2 | covered |
| SC-001, SC-002 | plan.md § Summary, quickstart.md | covered |
| SC-003 | plan.md § Edits 2 to 4 | covered; PR-011 |

## Assumptions challenged

- The nine places in § Edits are the whole set. A grep of `wfctl/agents/` for
  `/test-planning` finds no other run that passes review findings: the
  remaining calls are for a changed input or a missing plan (specify, clarify,
  plan, tasks, analyze, decompose, implement item 2, brainstorm), the
  escalated post-code and `answered:` runs, which keep their scope, and
  descriptive text in `testing-review/SKILL.md` and `plan-review.md` § summary
  item 2 that sends no finding. The only wording left is in `/test-planning`'s
  own "When to run it" (PR-009).
- § Edits 6 lists every test that asserts the replaced wording. It misses one
  (PR-010).
- Plan review and testing review findings carry `PR` and `TR` IDs. Holds for
  both report formats today, and stated in `spec.md` § Assumptions.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- Every quote in `plan.md` § Edits, including the new 2.2, 3.5, and 3.6,
  matches the current file, and every line number lands on the quoted
  sentence.
- § Edits 1.1 keys the report on the ID prefix, which keeps `/test-planning`
  free of caller knowledge, as the design record's Diagram asks.
- `test-plan.md` gives each design passes point one owning case, and P11 names
  all six lines, so a partial edit fails a named case.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
