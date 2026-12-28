# Testing review: Pin the rule for closing issues in tests

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 6cf22928575c353e11bbbba93e97c8f60b4c7d4a | test plan |
| agreed-scope.md | e2282fe02dbc28887b47e32ee8a4c84ee56bdea2 | issue #1419, as agreed |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| exceptions/spec.md | a0bd45b4743a95ff1f4625fb7f5640df7374f6f0 | no-spec reason |

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: light
- Review type: first
- Context: fresh
- Rubric: The cross-references; Requirement and risk coverage and Expected outcomes over O1 - O4; the walkthrough rule from Test levels; Failure families P1, P2, P3, P4, and P7; Completion criteria

## Findings

### TR-001 · MAJOR · open

- About: O1, C1, C3, P3
- Evidence: test-plan.md § Cases C1 checks that "Each delivery plan form and
  the commit check point to Step 4", and C3 removes only "the condition or the
  pointer". agreed-scope.md AC1 asks that "Each epic rule" allow an accepted
  gap. In `issue-grouping-patterns.md`, the sentence with the pointer covers
  only the PR's own issue: "`opening-a-change` Step 4 decides whether it closes
  its issue or says `Part of`". The epic rule is the next sentence, "The parent
  close follows the same rule". No case and no existing test reads that
  sentence.
- Why it matters: if that sentence is removed, or replaced by an epic rule that
  leaves out the accepted gap, C1 still passes because the pointer is there.
  That is the defect the issue reports for this file, so AC1 is shown for four
  of the five places and not for the epic rule in this one.
- Response: have C1 also check that `issue-grouping-patterns.md` applies the
  same rule to the parent, as it already does for the two templates, and have
  C3 remove that sentence as its own run.

### TR-002 · MAJOR · open

- About: O4
- Evidence: test-plan.md § Obligations O4 quotes the goal, "a test fails when
  one of them leaves the condition out", and covers "any one of the five places
  or from Step 4". In agreed-scope.md § Goal, "them" is "every shipped file".
  Other shipped files state the rule too.
  `resolving-engineering-findings/references/delivery-assessment.md` gives it
  under "Ready to close", and the existing tests check only that those words are
  there, so its condition can be removed with no test failing. `end-session`
  states it twice, and its tests check the evidence condition but not "or the
  user accepted the gap". The plan doesn't say these copies are left out.
- Why it matters: every case could pass while a shipped file loses the
  condition, so the evidence for the goal would cover less than the goal says.
  The issue closes only when its goal has evidence too.
- Response: either add those two files to C1 and C3, or narrow O4 openly. To
  narrow it, cite agreed-scope.md § Scope, "The epic rule in the four files, and
  the commit check", and list under `Assumptions` the copies that no test
  covers, so the PR body can say so.

### TR-003 · MINOR · open

- About: C3, O4
- Evidence: test-plan.md § Cases C3 says to "remove the condition or the
  pointer", while O4 says "Removing the accepted gap, or the pointer to it".
- Why it matters: removing a template's whole condition is an easier change to
  detect than removing only "or the maintainer accepted the gap", which is the
  wording the issue found missing. A run that removes the whole condition
  doesn't show that C1 detects the smaller loss.
- Response: say in C3 that the runs on the two templates and on Step 4 remove
  only the accepted gap clause.

### TR-004 · MINOR · open

- About: P1, C1
- Evidence: test-plan.md § Failure families P1 covers only rewrapped and
  reworded text. The family also covers a check that "matches more than it
  should". The commit check is in the `Order` section of `opening-a-change`,
  and that section also says "its Step 4 menu", which is Step 4 of
  `finishing-a-development-branch`.
- Why it matters: a check for "Step 4" in that section passes with the pointer
  removed. C3 would expose this, but only after C1 is written.
- Response: have C1 match the commit check's own phrase, "an issue that Step 4
  says to leave open", and name C3 beside C1 in the P1 row.

## Disagreements

1. The plan's `Policy` section says the policy asks the author to read the
   installed section. The policy asks the author to exercise what changed. C5
   reads the clause and doesn't follow it. This isn't a finding, since the
   agreed scope leaves whether a live agent follows the wording to #1147, and
   the plan says so under `Assumptions`.
2. `exceptions/spec.md` opens with "No behavior change", and O2 adds an
   instruction that C2 expects to fail before the edit. This isn't a finding,
   since the reason names that clause itself and the plan doesn't add to it.
   This review doesn't judge whether the reason is right.
