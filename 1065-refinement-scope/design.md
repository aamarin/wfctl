# A test plan refinement fixes only what its caller asked for

Contexts: design-method

Mode: auto-approve was on for this design, so each gate's answer is written here, and the maintainer reviews it at the PR. The scope question (both routes or plan review only) was the maintainer's own answer in the session, on 2026-12-09.

## Problem Statement

When a review sends a test plan back to `/test-planning`, the refinement fixes only the findings the review named, and every other finding keeps its text and stays open.

Currently, plan review hands `/test-planning` the open BLOCKERs that cite `test-plan.md`, but step 2 of `/test-planning` reads every open finding in `plan-review.md` that cites the test plan, MAJOR and MINOR included, and fixes them all. This means the next review has to assess changes nobody asked for, and spends review effort on them. The no-spec route has the same gap: design passes step 4 sends "the findings", and `/test-planning` reads every open finding in `testing-review.md`. This is item 3 of #1065, found by the walkthroughs of PR #1030.

Who it's for: the maintainer, who reads the next review and decides the MAJOR and MINOR findings, and the agent running the review, which should spend a round only on what it asked for. Success looks like this: after one refinement with one BLOCKER and an open MAJOR and MINOR, the BLOCKER is fixed and the MAJOR and MINOR text in `test-plan.md` is unchanged.

## Recommended Direction

`/test-planning` fixes only the findings its caller names by ID, and reads the rest of the report for context only. Each caller states which findings it names:

1. Plan review names the open BLOCKERs that cite `test-plan.md`, as section 4 item 6 already says, and now passes them by `PR` ID.
2. Design passes step 4 names the open BLOCKERs in `testing-review.md` by `TR` ID, in the first refinement and in the one after a person lifts the stop.

The rule lives in the caller because the caller already states it, and a second copy in `/test-planning` is how the two drifted apart. The level-3 record below weighs that against repeating the rule in `/test-planning`.

### Level 1: what changes, state by state

Each row is one way `/test-planning` is run to fix findings. "Named" means the IDs the caller hands it.

| # | Caller and trigger | Open findings citing the test plan | Before | After |
|---|---|---|---|---|
| R1 | Plan review, open BLOCKER, planned part unchanged | 1 BLOCKER, 1 MAJOR, 1 MINOR | All three fixed | BLOCKER fixed; MAJOR and MINOR text unchanged and still open |
| R2 | Plan review, changed input, BLOCKER open | 1 BLOCKER, 1 MAJOR | Input change applied, both findings fixed | Input change applied, BLOCKER fixed, MAJOR not acted on |
| R3 | Plan review, changed input, no BLOCKER open | 1 MAJOR, 1 MINOR | Input change applied, both findings fixed | Input change applied, no finding acted on |
| R4 | Plan review, BLOCKER carried from a `TR` finding still open | 1 carried BLOCKER, 1 MAJOR | Both fixed | Carried BLOCKER fixed by its `PR` ID; MAJOR not acted on |
| R5 | Plan review, test plan missing | none | Plan written | Plan written (unchanged) |
| R6 | Design passes step 4, first refinement | 1 BLOCKER, 1 MAJOR in `testing-review.md` | Both fixed | BLOCKER fixed; MAJOR stays open and the PR body names it |
| R7 | Design passes step 4, after a person lifts the stop | 1 BLOCKER, 1 MAJOR | Answer applied, BLOCKER fixed (line 227 already says BLOCKER) | Same, now by `TR` ID |
| R7b | Design passes step 5, after writing the cases leaves a BLOCKER open | 1 BLOCKER, 1 MAJOR | Both fixed ("with the findings", line 280) | BLOCKER fixed by `TR` ID; MAJOR stays open |
| R7c | Implement, changed input | 1 BLOCKER, 1 MAJOR in `testing-review.md` | Already passes "each open BLOCKER" (`speckit.implement.md:40`), but `/test-planning` step 2 names no rule for this caller | BLOCKER fixed by `TR` ID; MAJOR not acted on |
| R8 | Any other caller (specify, clarify, plan, an escalated post-code finding, a post-code `Decides` finding) | any | Not changed by this work | Not changed |
| R9 | A BLOCKER fix has to change text a MAJOR also cites | 1 BLOCKER, 1 MAJOR on the same obligation | Both fixed | BLOCKER fixed as needed; the MAJOR isn't targeted, and the next review decides whether it still holds |

Each row has a level-3 consequence: R1 to R4 and R6 to R7c need the callers to pass IDs and `/test-planning` step 2 to act only on them. R3 needs step 2 to treat "nothing named" as "fix nothing", not "fix everything". R9 needs the rule to say a named fix may change shared text, so an agent doesn't leave a BLOCKER half-fixed to protect a MAJOR.

### Variations set aside

- **Plan review only.** It matches the issue's wording, but the maintainer chose both routes, since one step in `/test-planning` following two rules is the inconsistency being removed.
- **`/test-planning` picks the BLOCKERs itself.** It keeps the callers unchanged, but the rule then lives in two places again. The record's `Considered` section has the full reason.
- **Freeze the MAJOR and MINOR text by hash.** It makes R1 checkable by a tool, but adds state and a check for a rule the next review already judges. The walkthrough checks it instead.

## Boundaries and Ownership

No boundary moves. Plan review and design passes already choose which findings to pass, and this change makes `/test-planning` follow that choice. The level-2 answer is recorded with `wfctl arch none --context design-method`, with this reason: "Item 3 changes which findings a test plan refinement fixes, inside the design method's own skills. Plan review already chooses the findings it passes to /test-planning, so no ownership moves between contexts, no state is added, and no published interface outside the design method changes."

## Software design decisions

- docs/architecture/design/refinement-fixes-named-findings.md — a test plan refinement fixes only the findings its caller names, and each caller states which ones it names

## Key Assumptions to Validate

- [ ] An agent following the new step 2 leaves MAJOR and MINOR text alone. Test it with the walkthrough in R1, run in a fresh agent from the installed skills.
- [ ] Passing IDs is enough to find each finding. Both reports carry `PR` and `TR` IDs today. Test it in the same walkthrough.
- [ ] R9 doesn't come up often enough to need its own rule beyond one sentence. If a walkthrough shows a half-fixed BLOCKER, the rule needs an explicit exception.

## MVP Scope

In scope:

1. `wfctl/agents/skills/test-planning/SKILL.md` step 2: fix only the named findings, by ID, for both the plan review and the design passes callers.
2. `wfctl/agents/commands/plan-review.md` section 4 item 6: pass the BLOCKERs by `PR` ID.
3. `wfctl/agents/skills/design-passes/SKILL.md`: name the open BLOCKERs by `TR` ID at lines 174, 208 and 227 (step 4) and line 280 (step 5). Line 174 already says "each open BLOCKER" while lines 208 and 280 say "the findings", so the skill disagrees with itself today.
4. `wfctl/agents/commands/speckit.implement.md:40`: pass the open BLOCKERs by `TR` ID. It already names BLOCKERs, so only the ID changes.
5. `wfctl/agents/skills/test-planning/references/plan-contract.md`, the sentence at line 59 that says the open findings reach the plan, if it reads as "all findings".
6. Tests pinning each row of the table above that the skill text can show.
7. A release note, `changes/1065.fix.md`.

## Not Doing (and Why)

- Items 4 and 5 of #1065. They change who may continue past a stop, and wait for the review state model in #1079 and a maintainer decision.
- A forced re-review on an unchanged `done` pass. The maintainer dropped it in #1111 (E1), and this change doesn't bring it back.
- A tool check that MAJOR text is unchanged. The next review and the walkthrough cover it, and a check would add state for one rule.
- Changing how `/test-planning` handles an escalated post-code finding. That caller is already scoped to one obligation.

## Open Questions

None. The scope question was answered by the maintainer, and R9's answer is stated above.
