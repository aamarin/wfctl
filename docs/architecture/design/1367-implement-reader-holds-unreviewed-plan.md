---
status: proposed
governs: evidence-and-derivation, design-method
---

# The implement reader holds an unreviewed test plan

## Context

If the plan review has an exception, nothing in wfctl stops implementation from
starting on a test plan nobody reviewed. The `testing review` entry in
`wfctl status --json` reads `needs-run`, but that list holds nothing, and
`next_command` still reads `/speckit.implement`. An agent under auto-approve
runs the next command, so it skips the review.

`pre-code-testing-review` decides that wfctl holds the step. This record
decides which part of wfctl does it, and how the next command reaches the
testing review.

## Verified

- `_pass_states` in `_pipeline.py` reads a pass's exception before it calls the
  pass's reader, so `_evidence.plan_review` never runs under an exception.
- A pass runs only after its step's own reading is `done`, as the `_pass_states`
  docstring says, so a pass under `implement` comes up after the tasks close.
- `next_step_content` routes a step that has a reason to the step's own command,
  or to `wfctl verify` for `implement` with no open task, and always returns
  `auto` as false.
- `_testing_review_check` in `_evidence.py` already compares the last `Reviewed`
  line with the planned part's identity.
- `read_findings` in `wfctl/evidence/_rounds.py` already returns each finding's
  priority and status from `testing-review.md`, and raises when it can't read one.
- `_approval` in `_pipeline.py` reports a step's `approval` as `attention` in any
  mode, and the auto-continue hook lets a stop through on it.
- `testing-review` has no file in `wfctl/agents/commands/`, so no agent can run
  it by name. `test-planning` has one that only points to its skill.

## Assumed

- An agent under auto-approve follows `next_command`. The walkthrough shows this,
  and an agent that types `/speckit.implement` anyway meets the same check in the
  command's `Assessment` section.

## Direct baseline

`speckit.implement.md` tells the agent to read the `testing review` entry and
stop unless it reads `current`. This needs no code. However, the current
wording is what let agents through, and `next_command` would still name
`/speckit.implement`.

## Decision

The `implement` reader holds the step when all three of these are true:

1. The plan review has an exception.
2. `tasks.md` has an incomplete task.
3. `_testing_review_check` doesn't read `current`, or the current review left a
   BLOCKER open.

The reader calls `_testing_review_check`, so the hold always stands when the
readiness list says a review is owed. It returns `in_progress` with the check's
reason and a new `command` field on `Assessment`, which names `/testing-review`,
or `/test-planning` when there is no `test-plan.md`. `next_step_content` returns
that command with the step's usual `auto` value, since the agent can clear this
hold without a person. A block the host filed still comes first.

If the check reads `current`, the reader looks for an open BLOCKER with
`read_findings`. When it finds one, it also sets `approval`, so `auto` is false
and `attention` names the BLOCKER, as the review round cap does today. If
`read_findings` can't read the report, the step is held and `/testing-review`
runs again, since wfctl can't tell whether a BLOCKER is open.

The reader decides only whether implementation may start. The existing
workflows decide how a finding is answered and closed.

`/testing-review` is a command file that points to the skill's pre-code mode and
states no rule of its own.

## Diagram

```
        baseline                          decision

        ┌──────────────┐                  ┌──────────────┐
        │ test-plan.md │                  │ test-plan.md │
        └──────────────┘                  └──────────────┘
              ▲                                 ▲
              │ reads                           │ reads
══ evidence and derivation ═══════════════════════════════════
        ┌─────┴────────┐                  ┌─────┴────────┐
        │ readiness    │                  │ readiness    │
        │ check        │                  │ check        │
        └──────────────┘                  └──────────────┘
              ▲                                 ▲
              │                                 │ calls (new)
              │                           ┌─────┴────────┐
              │                           │ implement    │
              │                           │ reader       │
              │                           └──────────────┘
              │                                 ▲
══ design method ═════════════════════════════════════════════
              │ reads                           │ next command
        ┌─────┴────────┐                  ┌─────┴────────┐
        │ agent        │                  │ agent        │
        └──────────────┘                  └──────────────┘
```

The drawing leaves out `testing-review.md`, which only the implement reader
reads. The two graphs differ by one arrow inside wfctl. In the baseline, the agent has
to read the check and act on it. In the decision, the reader calls the check,
and the agent gets the result as its next command. If the check's rule changes,
one function changes in both graphs.

## Considered

- A second pass under `plan` that comes up only with the exception. We didn't
  choose it because a plan refined after `tasks` would send the whole pipeline
  back to `plan`, and `pre-code-testing-review` already set aside a separate
  testing pass.
- A new command that exits 1, such as `wfctl step start implement`. We didn't
  choose it because it only works if the agent runs it, and `status` would still
  name `/speckit.implement`.
- Sending the agent to `/plan-review`, which would run only its testing half
  under an exception. We didn't choose it because the person has just said that
  command doesn't apply.
- Leaving an open BLOCKER to the text of the skill and of `speckit.implement.md`.
  We didn't choose it because `next_command` would still name
  `/speckit.implement`. The text then needed its own steps for each kind of
  answer, which repeated what `design-passes` already says.
- Holding after every task is complete, or refusing `wfctl step complete
  implement`. We didn't choose either because #1367 asks for a stop before
  implementation starts, and both would reopen finished work from before this
  check.

## Consequences

An agent that ticks every task without running the review gets past the hold.
`speckit.implement.md` still checks the planned part again before the step
closes, so that case relies on the agent.

## Verification

1. A test crosses the exception with a missing, stale, and current testing
   review, and with an open BLOCKER, and reads `next_command`, `auto`, and
   `attention` from the status payload.
2. A test checks that a host block, a no-spec branch, and a branch with no
   exception route as they did before.
3. A walkthrough runs `/testing-review` on a branch with the exception, and
   implementation starts afterwards.

## Log

- 2026-12-28  proposed  — #1367 needs the hold to reach an unattended agent through its next command
