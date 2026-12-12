# Skip an unchanged plan review

Contexts: design-method

## Problem Statement

A `/plan-review` run on a pass that already reads `done` spends a review round only when something it reviewed has changed.

This change covers item 1 of #1065, plus item 2, since the fix edits the sentence item 2 is about. Items 3 to 5 are out of scope.

## Recommended Direction

Currently, the mode table in section 1 of `wfctl/agents/commands/plan-review.md` sends every `done` pass to review. Its reason assumes a person ran the command to have the plan reviewed again. A restarted session replays `/plan-review` from its handoff in the same way, and the command can't tell the two apart, because the restart types the command into the pane with `workmux send`. As a result, the rule can't depend on who ran the command. It depends only on what changed.

The `done` row splits into two outcomes:

1. If the existing input check finds every checked row matching, the test plan's planned part matching, and no testing review owed, the run reviews nothing and writes nothing. It says in one line that nothing changed since the last review, and hands back.
2. If any of those differs, the run reviews as it does today.

The invocation's arguments don't change either outcome. A handoff can quote `/plan-review` with arguments, and a restart replays them, so an argument that started a review would let a restart spend a round with nothing to review.

A `done` pass already guarantees that `plan.md` matches its review or a sign-off, so `plan.md` needs no check of its own.

Item 2 is in because the same sentence has to change. Section 1 runs the input check "on the first two rows", which read literally are the scan row and the revise row. If the fix added the `done` row and left "first two rows" in place, the scan row would still be in the list, and #1065 asks to show that recording a scan starts no review. That's why the sentence now names the rows it means: the three `N BLOCKER findings open` rows and the `done` row, and never the scan row.

## Decision table

The columns mean the following:

1. Mode is the `plan-review` pass's state and annotation in `wfctl status --json`.
2. Inputs is the result of the existing input check. It compares every `## Reviewed inputs` row except `plan.md`, `plan-review.plan.md`, `plan-review.md`, and `test-plan.md`, and it compares the test plan's planned part with `testing-review.md`.
3. Trigger is how the run started. A resumed session and a run by a person share one column, since the command can't distinguish them, and arguments don't change the outcome.

| # | Mode | Inputs | Trigger | Outcome | Basis |
|---|---|---|---|---|---|
| 1 | scan file missing or short | any | any | scan: write the section from the last report, no round | the scan row's reason in section 1; #1065's requirement that recording a scan starts no review; item 2 |
| 2 | N BLOCKERs open | unchanged | any | revise, no round | today's rule |
| 3 | N BLOCKERs open | changed | any | review | today's rule |
| 4 | done | unchanged | any, arguments included | no run: one line saying nothing changed since the last review, no write, hand back | #1065 item 1 |
| 5 | done | testing review owed (`testing-review.md` missing, or the last `Testing adequacy` row reads `Deferred` because no reviewer could start) | any | review | today's input check, unchanged; section 6 sends a person to a new session for this run |
| 6 | done | changed | any | review | a review counts only for the inputs it read (`plan-edit-requires-new-review.md`) |
| 7 | done by sign-off, `plan.md` edited since the report | unchanged | any, arguments included | no run, as row 4 | a sign-off exists so a harmless edit costs no review (`plan-edit-requires-new-review.md`, Decision) |

The rows for `stale`, `no review recorded`, `pending`, and the other `in_progress` readings don't change, and all of them review.

The plan review cap is `REVIEW_CAP = 3` in `wfctl/_plan_review.py`. wfctl counts it only under auto-approve, from changes to the report's hash. #1065 item 1 says four, which is the code review cap. If the user runs the pipeline attended, a wasted round costs tokens and the user's time, not a round of the cap.

## Boundaries and Ownership

No boundary moves. wfctl still checks whether a review matches the current plan (`plan-edit-requires-new-review.md`), and the command still chooses which mode a run is in (`plan-review-boundaries.md`). The change narrows one row of the command's own table, so level 2 is answered with `wfctl arch none` for `design-method`.

Level 3 makes no structural choice. The change applies the existing input check to one more row of the existing table, so level 3 is answered with `wfctl step none brainstorm.software-design` for `design-method`.

## Software design decisions

This change has no level-3 record, since it applies the existing input check to one more row of the existing mode table and makes no structural choice.

## Key Assumptions to Validate

- [ ] A restart replays `/plan-review` as `next-step.md` writes it, with or without arguments, and both reach row 4. To test it, read what `wfctl resume` writes to `next-step.md` and what the restart sends.
- [ ] The existing input check, applied to `done` as it is, finds every input change a person expects to start a review. To test it, change `spec.md` on a `done` pass and replay `/plan-review`. The run has to review.
- [ ] A run that reviews nothing hands back cleanly, and the pipeline moves on to `tasks`, so the auto-continue hook doesn't count a stall. To test it, replay under auto-approve.

## MVP Scope

The change includes:

1. The `done` row split into rows 4 to 7 of the table above.
2. The input check sentence naming the right rows (item 2).
3. The paragraph under the mode table that gives the `done` reason.
4. One test per changed row in `tests/test_plan_review_skill.py`.
5. A release note.

The change makes no change to wfctl's code, since the status payload already carries what the command needs.

## Not Doing (and Why)

- Item 3, the refinement scope in `/test-planning`. It gets its own branch, following the order #1065 sets.
- Items 4 and 5. They change who can lift a stop and how a state changes, so they wait for the #1079 model and a decision from the maintainer.
- A wfctl annotation on `done` saying the inputs are unchanged. It would make the check deterministic, but it moves the input comparison from the command into wfctl, which is a larger change than the finding needs.
- Telling a replay from a run by a person. Nothing in the invocation distinguishes them.
- A way to force a review when nothing changed. The user decided on 2026-12-09 to leave it out, since they don't need one now. Allowing one means deciding who may ask for it, because a restart can copy the request out of a handoff and spend a round. #1065 asks that an authorized re-review follow the applicable policy, and with no re-review authorized, there's nothing for that policy to cover. If one is needed later, it gets its own issue.

## Open Questions

None. The question of who may force a review when nothing changed went away when the user decided to leave the forced review out (see Not Doing).
