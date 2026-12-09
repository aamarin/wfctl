# Research: Skip an unchanged plan review

## R1. Can a no-run hand back count as a stall for the auto-continue hook?

- Decision: No. The no-run outcome needs no guard against the stall count.
- Rationale: `wfctl status` names `/plan-review` as the next command only while the pass reads `in_progress` (`plan_review` in `wfctl/_evidence.py`). On a `done` pass, the next command is the plan walkthrough or `/speckit.tasks`, so the auto-continue hook never sends the agent to `/plan-review` on a `done` pass. A replay on a `done` pass comes from a restart's handoff instead. After the no-run hands back, the hook sends the next command, and running it moves the pipeline. The hook stops only after 3 sends with no movement (`CAP` in `wfctl/session/_auto_continue.py`), so one no-run can't reach the cap. A `done` pass with a scan annotation does get `/plan-review` from status, but section 1 sends it to scan mode, which writes the scan section, and the pass moves. That case never reaches the no-run outcome. This answers the question the clarify scan deferred to this step.
- Alternatives considered: A wfctl annotation on `done` saying the inputs are unchanged. We didn't choose it, because it moves the input comparison into wfctl, which design.md rules out.

## R2. Which readings can a `done` pass carry?

- Decision: The new `done` rows apply to a `done` pass with no annotation.
- Rationale: `plan_review` returns `done` with an annotation only through `_plan_review_scan`, and those annotations are the scan row's (`no scan file`, `scan file has no verdict`, `scan file has no coverage rows`). Every other `done` has no annotation. A sign-off that accepts the current `plan.md` also reads `done`, even when `plan.md` changed after the report. That's why the input check's `plan.md` exclusion names a sign-off too (FR-007).
- Alternatives considered: Keeping one `done` row and putting the split in prose under the table. We didn't choose it, because the agent picks its mode from the table, and a rule that lived only in the prose left a row choosing the wrong mode before (`test_the_mode_table_sends_an_open_test_plan_blocker_to_review`).

## R3. Does section 8 need to change?

- Decision: Yes. Section 8 says to invoke `speckit-orchestrate` once the scan section is written or `plan.md` is edited. A no-run does neither, so section 8 also names the no-run.
- Rationale: Without it, the command gives no hand back for the new outcome, and FR-003 requires one.
- Alternatives considered: Leaving the hand back to the paragraph under the table. We didn't choose it, because section 8 is where the command says how every mode ends.

## R4. Which commands does the no-run outcome need?

- Decision: None beyond today's grants.
- Rationale: The no-run outcome runs the input check, which uses `cat`, `git hash-object`, and the planned part's `sed`, all already in the command's `allowed-tools`. `test_the_command_is_granted_every_command_it_tells_the_agent_to_run` keeps that true.
- Alternatives considered: None.

## R5. What does a false match cost now?

- Decision: Accept the higher cost, and make the input check count anything it can't compare as changed.
- Rationale: Previously, a false match on an `N BLOCKER findings open` pass chose revise instead of review, which cost one more run. Now a false match on a `done` pass skips a review that was owed. The check reads the `## Reviewed inputs` table the reviewer wrote in a fresh context, and wfctl still decides whether `plan.md` matches. To keep the risk small, a missing or empty table, a malformed identity, and a file that appeared or disappeared all count as changed (FR-010). The sentence saying a misfire "only ever chooses review" is reworded, since it's no longer true.
- Alternatives considered: A wfctl annotation saying the inputs are unchanged, which would make the check deterministic. We didn't choose it, for the reason in R1.
