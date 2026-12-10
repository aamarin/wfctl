---
status: accepted
governs: design-method
---

# A test plan refinement fixes only the findings its caller names

## Context

When a review finds gaps in a test plan, the step that ran the review sends the plan back to `/test-planning` to fix them. Two steps do this. Plan review sends the open BLOCKERs that cite `test-plan.md`, and step 4 of the design passes sends the testing review's findings on a change that skips the spec.

Currently, `/test-planning` doesn't use the list it is handed. Its step 2 reads every open finding in the review report that cites the test plan, MAJOR and MINOR included, and changes the plan until none of them holds. This means the next review has to assess changes nobody asked for, and a MAJOR that the maintainer meant to leave open for the PR body is fixed by an agent instead. Item 3 of #1065 describes the gap, found by the walkthroughs of PR #1030.

The fix has to decide where the choice of findings lives: in `/test-planning`, which would repeat each caller's rule, or in the caller, which already states it.

## Verified

- `wfctl/agents/commands/plan-review.md:279-281`, section 4 item 6: "For a changed input or an open BLOCKER, pass `/test-planning` the open BLOCKERs that cite `test-plan.md`, so it fixes them."
- `wfctl/agents/skills/test-planning/SKILL.md:60-63`, step 2: "When `/plan-review` runs this skill to fix its findings, also read each open finding in `FEATURE_DIR/plan-review.md` that cites `test-plan.md`, and change the plan so its evidence no longer holds."
- `wfctl/agents/skills/test-planning/SKILL.md:57-58`, step 2: "When step 4 or step 5 of the design passes runs this skill with the testing review's findings, read each open finding in `FEATURE_DIR/testing-review.md`."
- `wfctl/agents/skills/design-passes/SKILL.md:208`: "With an open BLOCKER, run `/test-planning` once with the findings". Line 227 sends "the person's answer and each open BLOCKER in `testing-review.md`" after a person lifts the stop.
- `wfctl/agents/skills/test-planning/SKILL.md:63-69` already scopes one caller this way. A run with an escalated post-code finding changes that one obligation "and change nothing else".

## Assumed

- A caller can name its findings by ID. Plan review's findings carry `PR` IDs and the testing review's carry `TR` IDs, so this holds today. If a report format drops its IDs, the caller has to quote each finding instead.
- Fixing a BLOCKER sometimes changes text that a MAJOR or MINOR finding also cites. The refinement doesn't try to keep that text, and the next review decides whether the other finding still holds. If walkthroughs show agents leaving a BLOCKER half-fixed to protect a MAJOR's text, this rule needs an explicit exception.

## Direct baseline

Edit the sentence in `/test-planning` step 2 to read "each open BLOCKER in `plan-review.md` that cites `test-plan.md`" instead of "each open finding". Do the same for the design passes sentence. `/test-planning` then chooses the findings itself, with the same rule each caller already states.

## Decision

`/test-planning` fixes only the findings its caller names, by ID, and reads the rest of the report for context only. Each caller states which findings it names:

1. Plan review names the open BLOCKERs that cite `test-plan.md`, as section 4 item 6 already says.
2. Design passes names the open BLOCKERs in `testing-review.md` by `TR` ID, at every point it runs a refinement: step 4's first refinement, the one after a person lifts the stop, and step 5's refinement after the cases are written. Step 4 already says "each open BLOCKER" in one place and "the findings" in another, and this makes them agree.
3. Implement names the open BLOCKERs in `testing-review.md` by `TR` ID when a changed input sends it to `/test-planning`. It already names BLOCKERs, so only the ID is new.

A run with no named findings, such as a refinement for a changed input with no BLOCKER open, fixes no finding. It still updates the plan for the changed input.

The maintainer chose to cover both routes in this change (#1065, 2026-12-09). This changes the no-spec route too. A MAJOR or MINOR in `testing-review.md` now stays open after the refinement, and the PR body names it, as design passes step 4 already says for a MAJOR the reassessment leaves open.

## Diagram

```
             baseline                                decision

stable    ┌───────────────────────┐          ┌───────────────────────┐
          │ /test-planning        │          │ /test-planning        │
          │ step 2: picks BLOCKERs│          │ step 2: fixes the     │
          │ for each caller       │          │ named IDs only        │
          └───────────────────────┘          └───────────────────────┘
               ▲            ▲                     ▲            ▲
═══ caller / callee, in force ═══════════════════╪════════════╪═════════
               │ runs       │ runs                │ runs, IDs  │ runs, IDs
volatile  ┌────┴──────┐ ┌───┴────────┐      ┌────┴──────┐ ┌───┴────────┐
          │plan-review│ │design-     │      │plan-review│ │design-     │
          │ picks     │ │passes      │      │ picks     │ │passes      │
          │ BLOCKERs  │ │"findings"  │      │ BLOCKERs  │ │ picks      │
          └───────────┘ └────────────┘      └───────────┘ │ BLOCKERs   │
                                                          │ (new)      │
                                                          └────────────┘
```

The two graphs differ in where the selection rule is written. In the baseline, it's written twice: once in each caller and again in `/test-planning`, which has to repeat a rule for every caller it has. In the decision, it's written once, in each caller, and `/test-planning` has no rule of its own to change. If a caller later sends MAJORs on purpose, the decision needs one edit in that caller, and the baseline needs two that have to agree.

## Considered

- **The baseline, with the rule repeated in `/test-planning`.** It is one sentence per caller and keeps the callers unchanged. We didn't choose it because the two copies of the rule can drift, and that drift is how item 3 happened: plan review's list said BLOCKERs while `/test-planning` read every finding.
- **Plan review only, leaving the design passes route as it is.** This matches the issue's wording. The maintainer chose both routes, because one rule in `/test-planning` that applies to one caller and not the other is the inconsistency this change removes.

## Consequences

A review after a refinement sees only the changes it asked for, plus any change a changed input caused. MAJOR and MINOR findings keep their text and stay open until a person or a later review decides them.

A caller that forgets to name its findings gets no fix. That failure is visible, since the next review reports the same BLOCKER open, while the baseline's failure is a fix nobody asked for that the next review accepts.

## Verification

1. Tests in wfctl's suite pin that `/test-planning` step 2 fixes the named findings only, and that plan review, design passes steps 4 and 5, and implement each name their BLOCKERs by ID.
2. A walkthrough with one test plan BLOCKER and an open MAJOR and MINOR, both citing `test-plan.md`, shows the BLOCKER fixed and the MAJOR and MINOR text unchanged in `test-plan.md`.

## Log

- 2026-12-09  proposed  — #1065 item 3, level 3. The maintainer chose to cover both the spec and the no-spec route.
- 2026-12-10  accepted  — Andre, in the #1065 session after PR #1114 merged.
