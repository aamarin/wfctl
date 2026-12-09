# Decision table for #1065's review routing

This table is the lightweight method in the #1079 comparison. It was written from the text of `/plan-review` section 1, `/speckit.implement`'s test plan check, and design passes step 4 at `main` 02b536ee, before any model was run. Each row is one combination of conditions, with what the text does today and what this experiment proposes for #1065.

The last column names the property a row breaks, using the IDs in `README.md`. A row with no property listed behaves as intended.

## /plan-review mode

The pass state is the `plan-review` sub-step that `wfctl status --json` reports. "Inputs match" means every checked row of `plan-review.md`'s `## Reviewed inputs` table and the test plan's planned part are unchanged since the review. A replay is a run nobody asked for in this session, such as a resumed session running the command its handoff names. An explicit run is one a person asked for in this session.

| # | Pass state | Inputs | Trigger | Today | Proposed | Breaks |
|---|---|---|---|---|---|---|
| 1 | no scan, or scan short | match | any | scan | scan | |
| 2 | no scan, or scan short | changed | any | review, since "the first two rows" puts the input check on this row | scan | P2 |
| 3 | BLOCKERs open, none citing `test-plan.md` only | match | any | revise | revise | |
| 4 | BLOCKERs open, one citing `test-plan.md` only | any | any | refine the test plan, then review | same | |
| 5 | BLOCKERs open, none citing `test-plan.md` only | changed | any | review | review | |
| 6 | no report, stale, `skipped`, or `pending` | any | any | review | review | |
| 7 | done | match | replay | review | no run | P1 |
| 8 | done | match | explicit | review | review | |
| 9 | done | changed | any | review | review | |

Rows 2 and 7 are #1065 items 2 and 1.

## Implement's gate

"Planned part matches" means the test plan's planned part has the ID on the `Assessment` section's `Reviewed` line.

| # | Condition | Today | Proposed | Breaks |
|---|---|---|---|---|
| I1 | A test plan `Inputs` row changed | refine the test plan, then stop for `/plan-review` | same | |
| I2 | Planned part doesn't match | stop for `/plan-review` | same | |
| I3 | Planned part matches, no BLOCKER open | go on | go on | |
| I4 | Planned part matches, a BLOCKER open, reached through the pipeline, and no sign-off reads the pass done (row I6) | not reached, since the plan review pass holds `tasks` | same | |
| I5 | Planned part matches, a BLOCKER open, `/speckit.implement` run directly, and no plan sign-off names the current `plan.md` | go on | stop | P3 |
| I6 | Planned part matches, a BLOCKER open, and a plan sign-off names the current `plan.md` | go on | go on only if a person signed off after the last review, on the current plan, spec and planned part | P4 |

Row I5 is #1065 item 4. Row I6 depends on what the sign-off binds, which the skill text doesn't say. `wfctl step sign-off` records only `plan.md`'s identity (`wfctl/cli.py`, `step_sign_off_cmd`), and `_evidence.plan_review` reads the pass done on any sign-off naming the current `plan.md` once the scan section is there, before it reads the report. The table records the row, but it can't show whether a sequence of steps reaches it with a BLOCKER the person never saw.

## Design passes step 4 stop

| # | Condition | Today | Proposed | Breaks |
|---|---|---|---|---|
| D1 | No BLOCKER open | write the failing test | same | |
| D2 | A BLOCKER open, refinement still owed | refine once, then reassess | same | |
| D3 | A BLOCKER open after the refinement, with a question, and a person answers | record an `answered:` line, refine, reassess | same | |
| D4 | A BLOCKER open after the refinement, no question, and a person says "refine again" | no rule, so the stop stays | record the direction where a restarted session reads it, refine, reassess | L1 |
| D5 | The agent decides to refine again with no person's answer or direction | not allowed | not allowed | |

Row D4 is #1065 item 5. Row D5 breaks nothing, and S2 is the property that checks it stays that way.

## What the table shows on its own

The table finds items 1, 2, 4 and 5 by inspection, since each is one row whose outcome contradicts the property. It is complete for the conditions it names: every combination of pass state, inputs and trigger has exactly one row.

The table can't show three things:

1. Whether a fix to one row strands the run in another. For example, if row 7's "inputs match" test leaves out the planned part, implement stops for `/plan-review` on a refined test plan, and `/plan-review` does nothing.
2. Whether a sign-off from earlier in the branch's history still counts after later edits and reviews (row I6).
3. Whether a person's direction survives a restart between the reply and the refinement.

Those depend on the order of events. The TLA+ models in this folder check the first two. They don't check the third, because under the proposed rules a restart in `DesignPassStop` never falls between a person's reply and the agent writing it down (assumption 3 in the evaluation scan).
