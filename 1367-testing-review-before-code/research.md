# Research: Implementation waits for a testing review

Every item was read in the code on 2026-12-28.

## R1. The hold is read once, in `build_evidence`

- **Decision**: `build_evidence` fills a new `Evidence.testing_hold` field, and the `implement` reader and the stall digest both read it.
- **Rationale**: `Evidence` already holds each answer that two readers need, such as `verification`. Two reads of a plan that an agent is editing could disagree.
- **Alternatives considered**: The reader calls the check itself. The digest would then need a second read.

## R2. The host block still wins

- **Decision**: `_apply_block_hold` clears the step's hold command when it writes a host block onto the step.
- **Rationale**: It already replaces the step's reason and fix there. Clearing the command in the same place means neither caller of `next_step_content` has to know about the order.
- **Alternatives considered**: Each caller checks `by_step` first. That puts one rule in two places.

## R3. The automatic flag stays true

- **Decision**: If the agent can clear the hold, `next_step_content` returns its command with the flag from the step's own row, which is automatic for `implement`. R3a covers the hold that needs a person.
- **Rationale**: `speckit-orchestrate` reads `stall`, then `attention`, then `auto`. A reason beside a true flag doesn't stop it. The auto-continue hook reads `next_command` and `attention`, and never the flag.
- **Alternatives considered**: Returning false, as every other held step does. An unattended run would stop on a hold it can clear.

## R3a. An open BLOCKER uses the existing approval hold

- **Decision**: For an open BLOCKER, the `implement` reader sets `Assessment.approval`, and the automatic flag is false.
- **Rationale**: `_approval` already reads it from the current step in any mode, `_derive_attention` reports it, and the auto-continue hook lets the stop through. The review round cap works this way today.
- **Alternatives considered**: A new kind of attention, which every reader of the payload would have to learn. Leaving the stop to the skill's text, which an earlier version did and which wfctl couldn't check.

## R3b. `read_findings` already parses the report

- **Decision**: `build_evidence` reads the open BLOCKERs with `read_findings` in `wfctl/evidence/_rounds.py`.
- **Rationale**: It returns each finding's ID, priority, and status, and raises when it can't read one. `wfctl review findings` refuses the same reports, so the two can't disagree. The import stays inside evidence and derivation.
- **Alternatives considered**: Reading the bullets under `Assessment`. They're a summary with no status, and a second parser could disagree with the first.

## R4. The stall digest has to see the test plan

- **Decision**: While the hold stands, `_stall.digest` includes it, with the planned part's identity.
- **Rationale**: The digest covers `spec.md`, `plan.md`, and `tasks.md`. Writing, reviewing, and refining a test plan changes none of them, so three useful runs would read as a stall.
- **Alternatives considered**: Adding `test-plan.md` to the digest for every step. That changes when other steps count as stalled, which this issue doesn't ask for.

## R5. A completion record with no copy isn't open work

- **Decision**: The hold doesn't apply when `uncopied_record` is true.
- **Rationale**: That state means the tasks were recorded complete by an older wfctl, so the work may have shipped. The reader already has its own reason for it.
- **Alternatives considered**: Holding whenever `tasks_open` is true, which would send shipped work to a testing review.

## R6. One command file makes the review runnable

- **Decision**: Add `wfctl/agents/commands/testing-review.md`, which points to the skill's pre-code mode.
- **Rationale**: `/test-planning` has the same form, and `install-skills` installs every file in that folder.
- **Alternatives considered**: Naming the skill's path as the next command. The auto-continue hook tells the agent to run the next command, and a path isn't one.

## R7. Both commands join the inventory of commands wfctl names

- **Decision**: Add `/testing-review` and `/test-planning` to `_LOOSE_COMMANDS` in `_pipeline.py`.
- **Rationale**: That tuple holds the commands wfctl names that no step advances to, so the check that each one ships covers them.
- **Alternatives considered**: None. The tuple exists for this case.

## R8. The readiness reason changes for a sign-off too

- **Decision**: `TESTING_UNCOVERED` names `/testing-review` in place of `/plan-review`.
- **Rationale**: The reason is shown beside an exception or a sign-off. In both cases the plan review is excused, so the command that runs only the testing review is the right one. A sign-off still adds no hold (FR-011).
- **Alternatives considered**: One text for each case, which adds a constant for no difference in what the agent does.