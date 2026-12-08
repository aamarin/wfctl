---
status: proposed
governs: evidence-and-derivation
---

# The step that holds the pipeline names the approval it waits on

## Context

The `attention` field in `wfctl status --json` gains an `approval` kind, for a
step held until a person approves something
(`stop-hook-continues-autonomous-run.md`). Status has to know which holds those
are. A hold the agent can clear, such as brainstorm waiting on a record, must
not report it, or the auto-continue hook would let the agent stop where it
should keep going.

## Verified

- `Assessment` in `wfctl/_evidence.py` carries `state`, `reason`, `display`,
  `remedy` and `on_finish`. None of them says who clears the hold.
- The `review` reader returns `in_progress` with a reason ending in "so a person
  has to sign off" when a group is past its round cap and the agent's own
  sign-off can't cover it, including a cap of 0 (`_capped_reason`).
- Under auto-approve, `assess` in `wfctl/evidence/_pre_open.py` marks the step
  done and moves a `person` problem, such as a record the agent can't accept, to
  the PR body. So that case reaches story complete and needs no `approval` kind.
- `_derive_attention` in `wfctl/_pipeline.py` ranks `blocked`, `manual` and
  `stalled` from material `build_report` already read.
- A reader's `on_finish` is overridden by the auto-approve grant, so it can't
  mean "only a person clears this" (`next_step_content`).

## Assumed

- The review cap is the only hold under auto-approve that only a person clears.
  A later reader that adds one and forgets the field reads as a hold the agent
  can clear, and the 3-send limit stops the run with a less helpful message.

## Direct baseline

`_derive_attention` checks whether the current step is `review` and its reason
ends with "a person has to sign off", and returns `approval` when it does. No
field is added.

## Decision

`Assessment` gains an `approval` field, holding the command a person runs to
clear the hold, such as `wfctl review sign-off`. The review reader sets it on
every capped reading that carries a reason. `build_report` carries it onto the
step, and `_derive_attention` returns `Attention("approval", step, approval)`
after a block and before a manual pass.

## Diagram

```
          baseline                            decision

stable    _derive_attention                   _derive_attention
                │ reads the reason's wording         │ reads the field
════════════════╪══ evidence: reader │ derivation ═══╪════════════════
                ▼                                     ▼
volatile  review reader's reason text         Assessment.approval (new)
          (reworded freely)                          ▲ sets
                                               review reader
```

The two graphs differ by one dependency. In the baseline, attention depends on
the review reason's wording, which changes whenever the sentence is reworded. In
the decision, it depends on a field the reader sets, so rewording the reason
touches no arrow.

## Considered

- **Match the reason text.** This is the baseline. We didn't choose it because
  the reason is written for a person and gets reworded, and the same argument
  moved the fix line onto `Assessment` in
  `design/498-the-fix-line-travels-with-the-reason.md`.
- **A third `Continuation` value, such as `person`.** This reuses an existing
  field. We didn't choose it because `on_finish` answers whether the loop may go
  on past a finished pass, and the grant overrides it. A hold on an unfinished
  step is a different question.

## Consequences

Each reader that can hold on a person's approval sets the field, and a reader
that forgets it degrades to the 3-send limit rather than to a loop. The status
output's version goes up for the new kind.

## Verification

A test builds a report with the review group past its cap under auto-approve,
with the agent's sign-off refused, and checks that `attention` is `approval`
with the sign-off command. A second test holds brainstorm on a missing record
and checks `attention` stays null.

## Log

- 2026-12-08  proposed  — #1009 level 3: status has to tell a hold that needs a person from one the agent clears
