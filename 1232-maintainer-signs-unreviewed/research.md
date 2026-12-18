# Research: Only the maintainer signs off on unreviewed commits

## R1: Does status set `attention` at the cap under auto-approve once the agent path is gone?

- Decision: yes, with no new code in `_pipeline`. The capped branch of the review assessment returns `approval=_capped_sign_off(coverage)`, and `_pipeline._derive_attention` returns `Attention("approval", ...)` whenever the current step carries an approval. Today the auto-approve branch returns before the capped branch, with no approval, which is why the cap sets no `attention` under auto-approve. Removing the sign-off conditions from that branch sends a fully capped review to the capped branch.
- Rationale: one path for attended and unattended runs, as the record's Consequences require ("the same one an attended run sees").
- Alternatives considered: a new `attention` kind for the cap. Rejected because `approval` already means a person has to act, and a new kind would need every reader of `attention` to learn it.
- Checks design.md level 3 assumption 1.

## R2: What runs first when one group is capped and another has rounds left?

- Decision: the same as today. Under auto-approve, a group with rounds left runs first only when every capped group's last completed round is clean, no capped group reached the cap on rounds from an older wfctl, and every capped group's rounds ran on this branch under its current name. Otherwise the run stops for the maintainer at once. These are the three conditions of `agent_sign_off_open` that don't depend on the agent's sign-off, kept as `HeadCoverage.rounds_left_first`.
- Rationale: spec FR-009 keeps every decision auto-approve makes today, and the issue lists the blocker stop as unchanged. Another group's round can't clear a capped group's blocker, so running it first spends rounds the maintainer may not want.
- Alternatives considered: run every group with rounds left first, whatever a capped group found, so the maintainer decides once. Rejected because it changes a decision the issue keeps, and no maintainer answer asks for it (plan review PR-008).

## R3: Does the auto-continue Stop hook let the stop through at the cap?

- Decision: yes, with no change. `wfctl/session/_auto_continue.py` returns a `Stopped: <kind> at <step>: <detail>` message whenever `status["attention"]` is set, with a special case only for a waiting question.
- Checks design.md level 3 assumption 2. Test plan C4 covers it.

## R4: Does the attended cap message list the unreviewed commits?

- Decision: yes, already. `_evidence.ask_at_cap` lists `coverage.accepts`, every commit a person's sign-off would accept (`sign_off_scope`, #1181), and says why when it can't. FR-006 and record E11 need nothing new.
- Closes the clarify scan's Deferred row.

## R5: What happens to the `review-agent-sign-off` event kind?

- Decision: keep it in `wfctl measure`'s sign-off sets and in `_session._LOGGED_WORK`. Nothing writes it after this change, and earlier event logs keep reading as they did.
- Alternatives considered: remove it with the command. Rejected because `wfctl measure` would then misreport earlier deliveries.

## R6: Import check baseline

- Decision: after the removal, run `.github/scripts/check_imports.py` and delete any baseline line that no longer matches. No new import is added, so no approval from the maintainer is needed.
