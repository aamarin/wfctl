# Deciding whether more verification is worth it

Read this page in the situations step 1 of `SKILL.md` lists. It helps you
recommend the smallest step that settles what's still open, and it adds no
review, gate, or stage.

Before you recommend or ask for anything on this page, read
`.agents/skills/start-session/references/asking-the-user.md` (or
`../../start-session/references/asking-the-user.md` relative to this file, if
`.agents/skills` isn't present) and follow it.

Nothing here removes or delays a required review, verification, security fix,
freshness check, or maintainer approval. Run those when they're due, even while
a recommendation waits for an answer.

## Before you recommend more verification

**A review round that no rule requires.** Name these three things first:

1. Each material obligation that's still unresolved.
2. Why the evidence you have isn't enough for it.
3. What the round is expected to show.

If no material obligation is unresolved, don't recommend the round. Rounds left
under the cap aren't a reason.

**Any other verification that no rule requires.** Name a failure the current
evidence can't distinguish: a wrong behavior it would accept, or a correct one
it would reject. For example, a test that checks only for exit code 1 accepts a
command that fails with no explanation. If you can't name a realistic failure,
don't recommend the verification.

If one test or criterion can't tell right from wrong, correct that one so it
shows the missing behavior. Leave the cases that already can, and don't expand
the rest of the test plan.

A recommendation isn't authorization. Ask the maintainer, and don't start the
round until they agree.

## Compare the options

Compare the ones that apply, and recommend the smallest one that would settle
the open obligation. If none of them is worth its cost or risk, recommend
stopping:

1. **Focused verification.** Run or correct one test or check.
2. **Targeted review.** Have reviewers read only the affected commits.
3. **Simplification.** Remove the part that keeps failing, when no requirement
   needs it.
4. **Redesign.** Change the approach or the component that owns the rule.
5. **Broader independent review.** Have reviewers read the whole change again.
6. **Stopping.** Make no more corrections, list the open defects, and hold
   whatever they affect. It settles no obligation and accepts no defect.

Don't assume a targeted review costs less. Cite a cost you observed and where
you read it, or say the cost is unknown. A subagent's reported token total is
its final context size, so don't cite it as usage.

## Start from the goal

Another section or page sends you here before you choose what to do next. Answer
these first. Answer them from the goal and the accepted requirements, not from the
current solution or the findings:

1. What is the smallest solution that meets the goal?
2. Which scenarios come from accepted requirements, and which came from reviews?
   A finding can show that a scenario fails. It doesn't show that the goal needs
   it.
3. Which ones are required behavior, realistic risks, optional hardening, or
   speculation, and which can be left out safely?
4. Does the complexity come from the problem, or from the design we chose?
5. Knowing what we know now, would we choose the same approach?

Then use the findings to answer two more:

1. Is the evaluation larger than the outcome needs?
2. Is the scope right? Check whether one supported setup causes most of the
   findings, and whether an agreed criterion needs that setup.

If no requirement needs a scenario that keeps failing, compare leaving it out with
correcting it again. If an accepted requirement needs it, a solution that drops it
doesn't meet the goal. Keep every security, privacy, and correctness obligation.
Only the maintainer changes an accepted requirement, so ask before you narrow one.

Continuing can be the right answer. Whatever you choose, give these answers as the
reason. They need no record of their own.

## When corrections have caused two material defects

Count the material defects that earlier corrections on this branch caused,
whether they're in one rule or several. A defect no correction caused doesn't
count, and neither does one whose cause you can't find. At two, reassess the
delivery before another correction. This is separate from the count for one rule
in step 4 of `SKILL.md`, which still applies.

Take the count from what wfctl saved, where a command or file gives it:

1. The `From fixes` line of each plan review in `scans/plan-review.md`, which
   `wfctl measure` also reads. It counts findings that came from fixes and
   doesn't say which were material, so check each one.
2. The finding records. A plan review or a testing review keeps them in the
   spec folder, as `findings/<review>/<round>.json`. A code review group keeps
   them in `findings.json` beside each run's reports, under
   `$XDG_STATE_HOME/wfctl-private/<project>/<branch>/reviews/<group>/runs/`,
   or `~/.local/state/wfctl-private/` when `XDG_STATE_HOME` isn't set. Look in
   both places and cite what you find. If neither has a record, go on without
   them.
3. The commits and the review reports.

Missing or incomplete history is unknown, not zero. If you can't recover it,
reassess as if the count had reached two, and say that's the reason. If the
saved rounds already show two, give those defects as the reason instead.

Then answer the questions in "Start from the goal". With those answers, read the
whole change as one delivery, and not only the newest fixes, as
`delivery-assessment.md` says. Say whether each agreed criterion is met, and which
part of the change is larger than the goal needs. Do this before another
correction, since each review round reads only the commits since the last one.

With that result, answer these:

1. Is the design still right for the agreed outcome?
2. Which component should own the rule? `reassessment.md` has the question.
   Check whether the change repeats a rule that another component, record, or
   skill owns.
3. Was a better owner rejected only because another branch is changing it? That
   calls for coordinating with that branch. It isn't a reason to reject the
   owner.

Read the options reviewers gave outside their findings too, since a simpler
design often appears there first. Ask the maintainer before you narrow anything
a requirement names, and keep every security requirement.

The count restarts after a reassessment. For a plan, the next time it reaches
two, ask the maintainer instead of reassessing again. For any other deliverable,
"When a correction fails after a reassessment" below says when to ask.

### Record the reassessment

A restarted session has to find it, so write it down once you've chosen, before
you make the change:

1. If the branch hasn't changed the deliverable yet and has a `plan.md`, under a
   `### Delivery` heading in the `## Reassessment` section of `plan.md`.
2. Otherwise, under `## In Flight` in the handoff, with the open finding you were
   about to fix. Each new handoff copies an open finding, so the reassessment
   stays with it until the fix is committed.
3. Once you commit the change it chose, in the body of that commit too, after a
   `Delivery reassessment` line. Don't add a `Reassessed` trailer, since that
   restarts the count for one rule.

Leave an unfixed security case out of all three, as step 6 of `SKILL.md` says.

## When a correction fails after a reassessment

This section covers corrections to every deliverable. A correction to a plan
follows `/plan-review` instead.

A correction fails when it doesn't settle the finding it was made for, or when
it causes another material defect. After a reassessment of one rule, this
section covers later corrections to that rule. After a reassessment of the
delivery, it covers every later correction to a deliverable on the branch. The
choice the reassessment made doesn't matter.

First, answer the questions in "Start from the goal". Put the answers in what you
tell the maintainer. They don't count as another reassessment.

Then identify whether the limitation is in the implementation, the design, or the
available evidence. If the evidence can't establish the conclusion the deliverable
has to reach, changing how the deliverable interprets it doesn't help. Recommend
getting evidence that can, narrowing the claim, leaving the judgment to someone who
can make it, or removing the decision the evidence doesn't support. If the evidence
is sufficient, a different algorithm can solve the problem with the same evidence.

Tell the maintainer before you make another correction. Say what failed, what it
means in practice, the cause or that it's unknown, and what you'll do next. Stop
and ask if any of these is true:

1. The failure invalidates the underlying approach.
2. The correction introduced another material defect.
3. You can't establish why the correction failed.
4. The proposed alternative changes scope, architecture, authorization, or
   accepted risk.
5. Continuing requires a consequential trade-off that belongs to the maintainer.

If none is true, go on only when the next correction is localized and a focused
check can show whether it worked. Say why the approach still fits, why the change
addresses the demonstrated cause, which check you'll run, and that no decision is
needed. Otherwise, ask. This section adds no extra attempt. The counts for one
rule and for the delivery still decide when you reassess and when you ask, and
required reviews, security checks, and approvals still apply.

This section handles each failure once. Once the maintainer has answered, follow
their answer, and don't ask again about the same failure. If you didn't have to
ask, the failure is handled once you've told them. When you can go on, go on to
item 2 of step 4 in `SKILL.md`. This section applies again when a later
correction fails.

Make routine choices yourself, such as which test to extend.

### When you ask

Follow `.agents/skills/start-session/references/asking-the-user.md` (or
`../../start-session/references/asking-the-user.md` relative to this file, if
`.agents/skills` isn't present) for how to explain it. Under auto-approve, also
write the question to a file, in one sentence of at most 200 characters, and run
`wfctl ask --from <file>`, which holds the run until the maintainer replies. The
rest goes in your message. These are facts to cover, not headings to print:

1. What was tried, what the last reassessment claimed, and what disproved it.
   Give the number of corrections in a row, across every rule, that caused a
   material defect, or say it's unknown.
2. Whether the failure is an implementation mistake, a wrong assumption, a limit
   of the approach, evidence that can't establish the conclusion, or a broader
   design problem. Say what showed it, or that you don't know.
3. What harm the open defects could do, and what already prevents it.
4. What each realistic alternative gains, costs, and leaves at risk, including
   stopping and continuing as we are.
5. What can continue without the answer.

Recommend stopping or a different approach, unless you can name new evidence you
didn't produce to support your own fix. If the open defects would do harm once
the work is used, recommend a different approach or holding the release. The
maintainer decides whether to accept a defect. An unfixed security finding stays
open.

Write the original problem, what was tried and how it failed, your
recommendation, and the open question under `## In Flight` in the handoff. Also
write the commit you judged, what can go on and what waits, and what would change
your recommendation. After a restart, check what changed since that commit before
you rely on the note. Leave the details of an unfixed security finding out of that
note and out of the `wfctl ask` question, since both can be pushed, as step 6 of
`SKILL.md` says.

While you wait, hold only the failed approach and the work that depends on it.
Continue independent work that's already authorized, including a security fix
that doesn't depend on the answer. If the maintainer decides to continue, their
answer covers the correction they agreed to. Report its result before you ask
for more work, and ask again if it fails.

## When a check still misses cases

A detection rate or a pass rate isn't evidence that a check is enough. For each
kind of failure that remains, say:

1. What it could cause.
2. Whether it's realistic.
3. Whether another protection covers it.

If a realistic failure would let the agent act without required authorization
or would expose private data, and nothing else covers it, the obligation stays
open.

## When the rounds run out and some commits weren't read

Name the commits each group hasn't read, what they change, and what a missed
defect in them could cause. Passing tests don't replace the review, since they
show only what they check. Then recommend one of these:

1. **More review of those commits.** Recommend it when a realistic missed defect
   would break security, confidentiality, authorization, or another critical
   invariant, and nothing else covers it. Limit it to those commits and the
   behavior they affect, and keep the evidence from earlier rounds.
2. **Accepting the commits.** You can recommend it in any other case.

The maintainer decides either way. Authorizing a review and accepting commits
are two decisions, so "run one more round" accepts nothing. Don't run a sign-off
on the strength of it.

## When something is unresolved

A finding, an approval, or a dependency that's unresolved holds only the work it
affects. Name two lists:

1. The work that waits, including work that depends on the affected part.
   If the plan holds a file until another PR merges, such as "don't edit
   `opening-a-change` until #1181 merges", every task that edits that file
   waits, and the PR it waits on is the reason. Check the plan for these
   holds before you judge a file unaffected.
2. The work that can go on under the existing requirements and authorization.

Go on with the second list, and don't repeat its reviews for this reason alone.
Required verification still runs, and so does an integration the work depends
on. Keep each open finding recorded, and resolve it before the affected work
starts. Don't open the PR while a mandatory obligation is unresolved.
