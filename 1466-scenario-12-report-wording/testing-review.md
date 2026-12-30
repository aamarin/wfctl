# Testing review: Scenario 12's report and the #1346 notes match what they describe

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | d45e48b13db7f7f582c2a51caf01674a3e9064e2 | test plan |
| agreed-scope.md | d87b8b9f454e4b3f04fc4b4d21eb887b003c7c9d | requirements |
| issue #1466 | d87b8b9f454e4b3f04fc4b4d21eb887b003c7c9d | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| wfctl/agents/skills/resolving-engineering-findings/references/reassessment.md | d5d457bc25f821706180c9e8eb91694e806925fc | guidance the release note describes |
| wfctl/agents/skills/resolving-engineering-findings/references/delivery-convergence.md | 9ed273d739f66b997e17d501e687f9e200b8e63d | guidance the release note describes |
| exceptions/spec.md | d3eb738f51905dead97923346d36bcf57de28e1b | reason the change skipped the spec |

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: light
- Review type: re-review of 9d4e4c28b1af08f49e6fcaaba97abde8f6772471 after the refinement
- Context: fresh
- Rubric: the cross-references; Requirement and risk coverage; Expected outcomes; the walkthrough rule from Test levels; Failure families P1, P2, P3, P4, and P7; Completion criteria

## Findings

### TR-001 · BLOCKER · fixed

- About: C4, O4
- Evidence: test-plan.md § Cases C4, as first reviewed, "fails if a sentence
  says that the agent wrote a reassessment, or that the report leaves refused
  calls out". agreed-scope.md AC2 says "The README says that refused calls are
  still listed, but not in order with the other steps", and AC1 says that the
  README says "a call mentioned a reassessment".
- Why it matters: C4 failed only on a false sentence, and never on a missing
  one. A README that deleted the sentence about the reassessment and the item
  about refused steps would have passed C4, the only case for AC2 and for the
  README half of AC1.
- Response: C4 now "fails unless the section says" each of the two statements,
  and "A section that says neither fails, and so does one with a sentence that
  contradicts either".

### TR-002 · MAJOR · open

- About: C5, O5
- Evidence: test-plan.md § Cases C5 "fails if the note names a place the
  guidance doesn't, or leaves out `plan.md`". agreed-scope.md AC3 says "a
  reassessment is kept in the handoff, or in the plan when the work hasn't
  started or the reassessment is about a plan".
- Why it matters: a note that says only "in `plan.md`", or "in the handoff or
  `plan.md`" with neither condition, passes C5. The user still couldn't tell
  which place to look in, which is what finding 3 is about.
- Response: make C5 also fail if the note leaves out the handoff, or either of
  the two conditions that put a reassessment in the plan.

### TR-003 · MINOR · open

- About: C5, Inputs
- Evidence: test-plan.md § Cases C5 reads the note beside `reassessment.md` and
  `delivery-convergence.md` only. For a reassessment about a plan,
  `reassessment.md` says "A reassessment of a plan goes where `/plan-review`
  says", and names no place. `wfctl/agents/commands/plan-review.md` gives it:
  "Add a `## Reassessment` section at the end of `plan.md`".
- Why it matters: neither file C5 names confirms the "about a plan" half of
  AC3, so the reader has to find the third file or take that half on trust.
- Response: add `wfctl/agents/commands/plan-review.md` to C5 and to `Inputs`.

### TR-004 · MINOR · open

- About: C4, O4
- Evidence: test-plan.md § Obligations O4 covers the README's words about the
  reassessment and the refused calls. The same README sentence says that the
  report shows "whether the agent opened the findings skill", and the report's
  line says only "a call named the findings skill". `_recorded` gives "yes" for
  any call whose input names the skill, such as a search. agreed-scope.md's
  goal says that the scenario 12 section "matches what wfctl does".
- Why it matters: this is the mismatch in finding 1 again, in the other half of
  the sentence the change edits. C4 reads that sentence beside `_recorded` and
  still passes with it. No acceptance criterion names it, so it's MINOR.
- Response: have O4 and C4 cover "opened the findings skill" too, or say under
  `Assumptions` that the change leaves it.

### TR-005 · MINOR · open

- About: O6
- Evidence: test-plan.md § Obligations O6 cites AC5 for "O18 is `escalated`,
  the status the maintainer chose". agreed-scope.md AC5 says only "the status
  the maintainer chose", and doesn't say which one. The decision is in the
  comment of 2026-12-30 on #1346
  (https://github.com/aamarin/wfctl/issues/1346#issuecomment-8223915826), which
  says "It's marked `escalated` as O18".
- Why it matters: a reader of C6 can't confirm from the source O6 names that
  `escalated` is the right status.
- Response: cite that comment in O6's `Source`.

### TR-006 · MINOR · open

- About: Completion criteria
- Evidence: test-plan.md § Completion criteria names C1 to C6 and no check. Its
  Policy section says "The test suite, `ruff`, `mypy`, the release note check,
  and the import check still run", and testing-policy.md requires all five to
  pass.
- Why it matters: every criterion can be met while one of the five fails.
- Response: add a criterion that `wfctl verify` passes at the branch's last
  commit.

### TR-007 · MINOR · open

- About: O5, Completion criteria
- Evidence: test-plan.md § Completion criteria reads C5 "at the branch's last
  commit", and nothing in the plan checks for a release. agreed-scope.md AC3
  says "If that release is already out, correct its release text on GitHub
  instead."
- Why it matters: if a release that includes #1346 is cut first, C5 passes on a
  note that no longer ships, and the published text keeps the mistake. No
  release includes #1346's merge (f18738bf) as of this review, and the newest
  is v0.38.0.
- Response: add to C5 or the completion criteria a check that no release
  includes f18738bf yet, and the correction on GitHub if one does.

## Disagreements

None.
