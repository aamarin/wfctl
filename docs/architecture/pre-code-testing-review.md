---
status: accepted
diagram: data-flow
governs: design-method, evidence-and-derivation
---

# An independent reviewer assesses the test plan before code

## Decision

Before any code is written, a testing reviewer with a fresh context reads the
change's `test-plan.md` and reports what it lacks, on both routes. The reviewer
writes its findings to `testing-review.md` in the spec folder and writes the
plan's `Assessment` section. It never edits the plan, never states an expected
behavior no source states, and never grants an exemption.

The reviewer's findings feed the gates that already exist, so this adds no
pipeline step and no approval of its own:

1. On the spec route, `/plan-review` runs the testing reviewer first. The plan
   review then carries each open testing finding into `plan-review.md` at the
   same priority, so its BLOCKER count, revise mode, review cap, and plan
   walkthrough cover the test plan the same way they cover `plan.md`. If the
   plan review has an exception (using `wfctl step none plan.plan-review`),
   the agent runs the testing review on its own with `/testing-review`, which
   runs the same pre-code mode and writes the same two results. The exception
   covers the plan review only. wfctl holds `implement` while a task is
   incomplete until a testing review names the current planned part and leaves
   no BLOCKER open. If the review is missing or out of date, `wfctl status`
   gives `/testing-review` as the next command, so an unattended run goes on by
   running it. If a BLOCKER is open, the hold waits for a person, and the agent
   asks the one who decides it right away, without the refinement the no-spec
   route allows first. This hold decides only whether implementation may start.
   The answer is given, recorded, and reviewed the way step 4 of the design
   passes already says, and the hold lifts once the reviewer has closed every
   BLOCKER.
2. On the no-spec route, step 4 of the design passes runs the testing reviewer
   after `/test-planning` and before the failing test. When a BLOCKER finding
   is open, the agent refines the plan with `/test-planning` and the reviewer
   assesses it once more. A BLOCKER still open after that stops the change
   before code, and the agent asks the person who decides it.

The session that wrote or refined the plan never runs the review, since it
would be grading its own plan. If no reviewer could start, such as on a host
with no subagents, the plan stays unreviewed and the change stops before code
until a session that didn't write the plan runs the review once a person in
it asks, such as a new session the user starts. Auto-approve doesn't lift this
stop, and neither does a session the restart hook started with nobody at its
prompt.

A question in the plan that only a person answers stays open until the person its `Decides` names, or the maintainer,
answers it, and filing an issue doesn't answer it. Anyone else's words, such
as a comment on a public issue, don't answer it. A person's answer that
changes nothing the plan shows, such as a deferral to an issue, is recorded
as an `answered:` line under the plan's `Open clarifications`, below the
reviewed part, so recording it doesn't read as a refinement. An answer that
gives an expected outcome is recorded the same way, and the refinement that
follows cites the line as the outcome's source, which the testing reviewer
accepts. Under auto-approve, the agent doesn't sign off at the review round cap while such a
question is open, or while a review finding says the change departs from the
testing policy, whatever its priority. wfctl's round-cap line tells the agent
the same.

Two of these stops rely on the agent for now:

1. Nothing checks which session ran the review, since the report's `Context`
   line is the reviewer's own.
2. `wfctl review agent-sign-off` doesn't check for an open question or a
   policy departure, and nothing checks who wrote an `answered:` line. The PR
   body copies each `answered:` line whole, so the maintainer reads who
   answered before the merge.

Most open questions on the stop list are a fixed marker in a file, such as
an `escalated:` row, and a walkthrough or review that wasn't run has none.
For the ones with a marker, `a-rule-is-expressed-as-a-check` asks for a
check, and #1059 adds one. It
changes `agent-signs-off-at-round-cap`, which is accepted on `main`, so it
waits for the maintainer. A policy departure is a review finding with no
marker, so it stays guidance.

The review's depth follows the plan's depth. An exemption claim gets a check of
the claim against the testing policy's conditions, a light plan gets the
obligations its issue states and the failure families a light plan considers
first, and a full plan gets every part of the rubric.

## Boundary

```mermaid
flowchart LR
  subgraph planner [Planning agent]
    tp[writes test-plan.md<br/>above Assessment]
    ex[claims an exemption<br/>under the policy]
  end
  subgraph reviewer [Testing reviewer, fresh context]
    tr[writes testing-review.md<br/>and Assessment]
  end
  subgraph gate [Existing gates]
    pr[plan-review.md<br/>BLOCKER count]
    dp[design passes step 4<br/>stops on a BLOCKER]
  end
  subgraph person [Maintainer]
    auth[authorizes exceptions<br/>and accepts risk]
  end
  tp -. read .-> tr
  ex -. read .-> tr
  tr -->|spec route| pr
  tr -->|no-spec route| dp
  tr -->|claim outside policy, escalated| auth
  tr -- edits the plan --x tp
  tr -- grants the exemption --x auth
  tp -- writes Assessment --x tr
```

A dotted arrow is a file read later. A crossed edge is a write the receiving
side never accepts from the sender.

## Context

The testing methodology accepted on #623 asks for an independent assessment of
the test plan before any code, so that a missing case is found while it's
cheap to add. Previously, #877 put the plan in the spec folder and gave
`/plan-review` the job of writing its `Assessment`, judged with the plan
review's verification lens alongside everything else the plan review checks.
Before #878, no-spec changes had no assessor at all, and their plan's
`Assessment` reads "Pending: no assessor runs before code on this route
(#878)" (`test-plan-in-spec-folder.md`).

The plan review's verification lens asks whether the plan's tests can observe
what the spec requires. It doesn't ask whether the obligations cover the
change's risks, whether each failure family was weighed, whether an exemption
meets the policy's conditions, or whether the completion criteria can be met.
Those questions need a reviewer whose only job is testing, which is what the
methodology's `testing-review` skill provides. #879 adds the same skill's
post-code mode to the review panel.

## Direct baseline

The plan review keeps judging the test plan through its verification lens, and
the no-spec route keeps its pending `Assessment` until the code review group
reads the plan at the PR. This needs no new skill and no new file. However, on
the no-spec route the first reviewer to read the plan is reading code that was
written against it, so a missing case costs a rewrite instead of a row. On the
spec route, the plan review's three lenses share one reviewer's attention with
the testing questions, and nothing records which of those questions the review
asked.

## Owns truth

The testing reviewer decides which gaps a test plan has, measured against the
issue, the spec, the accepted records, and the testing policy. The planning
agent shouldn't judge its own plan, since it would be grading its own work.

The sources decide expected behavior. When the reviewer finds an outcome no
source states, it reports the gap and who decides it. It shouldn't supply the
outcome, since the tests would then confirm a rule the reviewer invented.

The maintainer authorizes an exception to the testing policy and accepts
outstanding risk. The reviewer checks a claimed exemption against the policy's
stated conditions and reports a claim that doesn't meet them. It shouldn't
grant one, since the testing policy gives that authority to the maintainer
(`testing-policy.md`).

The existing gates decide whether work goes on. On the spec route that is the
plan review's BLOCKER count, and on the no-spec route it's step 4 of the design
passes. If the plan review has an exception, it's wfctl's hold on `implement`.
A report on its own proves nothing about adequacy, so no step reads the
existence of `testing-review.md` as a pass.

## Considered

- A fourth lens inside the plan review method. We didn't choose it because the
  no-spec route has no plan review to host it, and the methodology asks for one
  testing reviewer on both routes. The lens would also share one reviewer's
  context with the other three.
- A separate testing pass under `plan`, with its own verdict that wfctl reads.
  We didn't choose it because #878 rules out a parallel approval process, and
  the plan review's BLOCKER count, revise mode, and review cap already decide
  when a plan is fit to break into tasks. A second count would let the two
  disagree about the same plan.
- Writing the testing findings straight into `plan-review.md`, with no report of
  their own. We didn't choose it because the no-spec route has no
  `plan-review.md`, and the two routes would then record the same assessment in
  two shapes.
- On the no-spec route, letting an unattended run go on to code with a BLOCKER
  open and listing it in the PR body. We didn't choose it because a BLOCKER
  means the plan can't be implemented safely, and the code would be written
  against the gap the reviewer found. A no-spec change is small, so the stop is
  cheap.
- On the no-spec route, reassessing until no BLOCKER is open. We didn't choose
  it because a finding the planning agent can't fix in one refinement is
  usually one only a person can decide, such as an outcome no source states.
- If the plan review has an exception, letting the agent refine the plan once
  before it asks, as the no-spec route does. We didn't choose it because a
  restarted session would have to know whether that refinement was already used,
  and getting that wrong allows a second one with nobody asked. The person is
  also asked about a BLOCKER the agent could have fixed, but only when someone
  skipped the plan review.
- If the plan review has an exception, giving that path its own steps for each
  kind of answer. We didn't choose it because the design passes already have
  them, and a second copy left cases out each time it was corrected.
- Folding the no-spec answer check from #681 into this reviewer. We didn't
  choose it because that check asks whether the change needs a spec, which is a
  separate question from whether its tests are adequate. The testing reviewer
  reads the no-spec reason as an input and reports a contradiction it finds,
  and #681 can add its questions to the same run later.

## Consequences

The `testing-review` skill, the `/plan-review` command, step 4 of the design
passes, and the test plan contract carry the decision. wfctl's code changes in
two places. The line `wfctl review start` prints at the round cap under
auto-approve names the stop on an open test-plan question and on a testing
policy departure. If the plan review has an exception, the `implement` step
reads the plan's `Reviewed` line and the BLOCKERs in `testing-review.md`, and
holds until the line names the current planned part and no BLOCKER is open.

`testing-review.md` records the identity of every input the reviewer read. The
plan's `Assessment` names the identity of the part of `test-plan.md` the
reviewer judged (`878-assessment-names-planned-part.md`), so any step that reads
the plan can tell when it changed after the assessment.

The testing policy's exemption flow keeps every step it has. The code review
group still validates a claimed exemption after the code, and the maintainer
still confirms it at the PR. The pre-code check adds an earlier reader and
removes none.

## Log

- 2026-12-06  proposed    — #878 decides who assesses a test plan before code and how its findings reach the existing gates
- 2026-12-06  accepted    — by the agent under auto-approve, with no person asked
- 2026-12-08  amended     — the plan's author never runs its review, and an open testing question stops the agent sign-off (PR #1030 review)
- 2026-12-08  accepted    — by the agent under auto-approve, with no person asked
- 2026-12-08  amended     — answers are recorded below the reviewed part, and the record names the stops that rely on the agent (#1059)
- 2026-12-08  accepted    — by the agent under auto-approve, with no person asked
- 2026-12-08  amended     — the plan author asks for a new session, and the record names all three stops that rely on the agent (#1059)
- 2026-12-08  accepted    — by the agent under auto-approve, with no person asked
- 2026-12-08  amended     — only the person a question names, or the maintainer, answers it, and the author's stop applies whichever row chose review (PR #1030 review)
- 2026-12-08  accepted    — by the agent under auto-approve, with no person asked
- 2026-12-08  amended     — the maintainer can answer any question, not only one that names nobody (walkthrough of PR #1030)
- 2026-12-08  accepted    — by the agent under auto-approve, with no person asked
- 2026-12-08  amended     — an answer that gives an expected outcome is recorded as an `answered:` line the refinement cites (PR #1030 review)
- 2026-12-08  accepted    — by the agent under auto-approve, with no person asked
- 2026-12-28  amended     — an exception for the plan review no longer lets implementation start without a testing review, wfctl holds the step, and the testing review can run on its own (#1367)
- 2026-12-28  amended     — if the plan review has an exception, an open BLOCKER goes to the person who decides it right away, with no refinement first (maintainer's decision, #1367)
- 2026-12-28  amended     — after an answer on that path, the reviewer assesses the plan again whether or not the answer changed it (maintainer's decision, #1367)
- 2026-12-28  amended     — if the plan review has an exception, wfctl holds `implement` on an open BLOCKER too, and the answer goes through the design passes' existing steps (maintainer's decision, #1367)
- 2026-12-28  accepted    — confirmed with --yes at a terminal
