# Research: Plan review converges on a sufficient plan

The spec carries no `NEEDS CLARIFICATION` markers. These are the four facts the plan needed from the code and from #1174.

## R1. Where the cap fires and what the agent sees

- Decision: Every review or revise hand-back that leaves an open BLOCKER or MAJOR lists them with their dispositions, so the third review's hand-back is the cap table with no trigger of its own.
- Rationale: `wfctl/_plan_review.py` sets `REVIEW_CAP = 3`. `wfctl/cli.py` `_apply_review_cap` counts plan reviews and sign-offs under the grant, and when the count reaches 3 with the pass still outstanding, it turns auto-approve off. It never revokes on a `done` pass, so a trigger on the revocation line would never fire when the third run leaves only deferred or rejected MAJORs (US5 AS2). The revocation also happens in `wfctl resume`, after the command has handed back, so the command can't read it in the same run.
- Alternatives considered: Triggering the table on wfctl's revocation line. We didn't choose this for the two reasons above. A new `attention` kind for the cap. We didn't choose this because it's a wfctl code change, and `_approval` already reports a hold only a person can clear.

## R2. The handoff form to extend

- Decision: Add `deferred: plan review <feature> <ID> "<title>" to #<n>` beside #1174's `rejected` and `stands` lines.
- Rationale: #1174 section 3 step 2 keys an entry on the feature, the ID, and the title, so another feature's `PR-001` can't carry its ruling over. The `deferred` form keeps that key. A rejected entry counts only at its `plan.md` identity, and the clarify answer extends that rule to MAJORs.
- Alternatives considered: listed in `scans/clarify.md`.

## R3. What the reassessment reads in place of commits

- Decision: Item 3 of the reassessment reads the earlier findings in the `Repeats` family and the `plan.md` identities in each report's `## Reviewed inputs`.
- Rationale: `resolving-engineering-findings/references/reassessment.md` item 3 says to read each commit `wfctl corrections` lists. Plan edits are never commits, so that list is empty. The report carries every earlier finding under its ID, which gives the same history.
- Alternatives considered: Committing plan edits. We didn't choose this because the spec folder is outside the working tree and isn't part of the PR (`scans-live-in-spec-folder`).

## R4. Where `## Reassessment` sits in `plan.md`

- Decision: At the end of `plan.md`, one `###` subsection per family, headed by the family's first ID.
- Rationale: `required-sections-are-wfctls` lists the sections a `plan.md` must carry and reads only those, so an extra section at the end changes nothing wfctl reads. Heading each by the first ID lets the reviewer match a family to its reassessment.
- Alternatives considered: Inside `## Complexity Tracking`. We didn't choose this because that table holds one row per violation, and five answers and a choice don't fit a row.
