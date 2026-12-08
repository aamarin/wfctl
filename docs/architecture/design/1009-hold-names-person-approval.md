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
  the PR body. Clarify decided that such a record stops the run instead, so it
  has to be reported before the run reaches pre-open.
- `branch_records(repo_root, arch)` in `wfctl/_evidence.py` lists the records
  the branch adds or edits, and with `added_only=True` only the ones it adds.
  The checks `wfctl arch agent-accept` runs live in `cli.py` as `_refuse_*`
  functions that exit, and the pure ones read `wfctl.arch`'s
  `has_threat_model`, `POLICY_PREFIX`, `person_accepted` and the `supersedes`
  field. The Context Map lets evidence and derivation import `wfctl.arch`.
- `_refuse_trunk_record` refuses every record that was on the trunk before the
  branch, so `agent-accept` refuses every proposed record the branch edits.
  `_refuse_without_grant` refuses every record when auto-approve is on with no
  grant in the event log.
- `spec_scan` and `scan_reason` in `wfctl/_evidence.py` check the clarify scan's
  shape only. Nothing reads an `Outstanding` row today.
- `_derive_attention` in `wfctl/_pipeline.py` ranks `blocked`, `manual` and
  `stalled` from material `build_report` already read.
- A reader's `on_finish` is overridden by the auto-approve grant, so it can't
  mean "only a person clears this" (`next_step_content`).

## Assumed

- Under auto-approve, three holds need a person: the review cap, a record the
  agent can't accept, and a clarify question left `Outstanding`. A later reader
  that adds a fourth and forgets to report it reads as a hold the agent can
  clear, and the 3-send limit stops the run with a less helpful message.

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

The other two holds aren't a step's reading, since a record can be written at
any step and clarify is already done when its scan is read. Under auto-approve,
`build_report` asks for them only when the current step sets no `approval`:

1. `wfctl.arch` gains `agent_accept_blocker(record, records)`, which returns why
   `agent-accept` would refuse a record, or None. It holds the checks that read
   only the record set: a threat model, a testing policy, a supersede, and a
   person's earlier accept. `cli.py`'s refusals call it, so the two can't
   disagree. Status reads every proposed record from `branch_records(...)`,
   including the ones the branch edits. It counts a record as refused in three
   cases:
   1. The added-only listing leaves it out, because the record was on the
      trunk.
   2. Auto-approve has no grant in the event log.
   3. `agent_accept_blocker` returns a reason.

   The first refused record by slug gives `Attention("approval", <current
   step>, "wfctl arch accept <slug>")`.
2. `_evidence.py` gains `scan_outstanding(spec_dir, "clarify")`, which returns
   the `Outstanding` rows of the newest session in the scan. A non-empty result
   gives `Attention("approval", "clarify", ...)`. Its detail names
   `/speckit.clarify`, which a person answers in an attended session, and the
   scan file.

If a host block outranks the approval, status re-derives `attention` on every
read, so the approval comes back once the block clears. Meanwhile, two of the
sources stay readable where they come from:

1. A proposed record stays listed in the `architecture accepted` fact.
2. A clarify question stays in the scan file.

The review's sign-off doesn't. A block outranks it only when the block is on
the review step, and the block replaces that step's reason and remedy with its
own, so the sign-off is readable again once the block clears.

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
- 2026-12-08  revised   — #1009 clarify and plan: a record the agent can't accept and a clarify question left `Outstanding` report `approval` too, from one record check shared with `agent-accept`. Still proposed
- 2026-12-08  revised   — #1009 plan review: the record source reads proposed records the branch edits as well as adds, since `agent-accept` refuses every one that was on the trunk. The clarify detail names `/speckit.clarify`, and the Decision says where an outranked condition stays readable. Still proposed
- 2026-12-08  revised   — #1009 implement: a block outranks the review's sign-off only on the review step, where it replaces the step's reason, so the sign-off is readable again once the block clears rather than on the step meanwhile. Still proposed
