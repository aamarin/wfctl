# Assessing a delivery against its issue

Read this page in any of these situations:

1. You're about to open a PR (`/pre-open` sends you here).
2. You're about to recommend merging a PR or closing an issue, on a PR you wrote
   or one you were asked to look at.
3. Corrections on the branch have caused two material defects, and you're about
   to reassess the delivery (`delivery-convergence.md` sends you here).

It answers one question: does the evidence show that this delivery does what its
issue is for? It adds no gate, review round, or report. Use evidence that already
exists, and run a check again only when a rule requires it or the evidence can't
settle a promise.

## Read these first

1. The issue's goal, the criteria in `agreed-scope.md`, and the outcomes in
   `scope-changes.md`, in the folder `wfctl feature-paths` prints. If the PR will
   close a different issue, read that issue's goal and criteria too. They don't
   add to the agreed scope.
2. The plan, the test plan, and the accepted records the change names.
3. The whole change as one diff, from where the branch left the trunk, and not
   only the newest fixes.
4. The review findings, the test results, and the walkthroughs, with the commit
   each one ran at.

Fit the effort to the change. A small change whose criteria all have evidence
needs a few sentences and no new check. Take the longer route below for a change
with several deliveries, missing evidence, repeated corrections, or a promise
about security, privacy, or authorization.

## Answer three questions for each criterion

Keep the answers apart, since one doesn't settle another:

1. **Was it built?** Read the code or the artifact.
2. **What shows that it works now?** Name the evidence and its commit. Say whether
   you read the source, reproduced one part on its own, or ran the whole thing end
   to end. Evidence from before a change that affects it no longer counts.
3. **Who settled what's left?** Name the person and where they said it.

Then call the criterion met, partly met, not met, not verified, or not applicable
with the reason. Three limits apply:

1. Passing checks, a reviewer's approval, a ticked task, a planned test, and a
   merged PR each show only what they looked at. None of them makes a criterion
   met.
2. An accepted failure is still a failure. Report the result and the exception
   side by side.
3. A follow-up issue doesn't authorize a deferral. Open each one and check that it
   covers the gap. Only the maintainer defers required work, so if nobody did, the
   criterion is not met.

## Look for a case that breaks the promise

For the goal, name one realistic case where every criterion is met and the goal
still fails, such as a check that passes its saved examples and misses an answer
that is only partly written. Do the same for each material promise, with a case
that would pass every current check. These questions find most of them:

1. What can't the evidence see? Files that pass a checksum show that nothing
   changed, and not that nothing is missing.
2. What else does the same thing? Look at temporary files, backups, and the copies
   made when something is refused, and not only the final write.
3. What if two events come in another order, or in the same minute?
4. Did a requirement change partway through? Look for unchanged code that still
   follows the old one.

Read the code that would have to stop the case, and follow each place that writes
the data the promise is about. A passing test or an approval counts only if it
tried that case. If nothing rules the case out, run the smallest check
you're authorized to run. If that isn't possible, the goal is unproven, or that
promise is, and the PR body says so. If the case is a security weakness that isn't
fixed, keep its details out of the PR body and handle it as step 6 of `SKILL.md`
says. The body says only that the goal is unproven.

## Look at the size of the change

Compare each part of the change with the goal it serves. Name any part that's
larger than the goal needs, such as a parser that takes most of the commits in a
change about PR descriptions, and say whether a smaller one would do.

After repeated corrections, also say what the rounds so far have cost, or that
it's unknown, and what could happen if the open finding stays. Then recommend a
fix, a deferral the maintainer authorizes, or another design. The number of rounds
is never a reason to drop a security obligation.

## Compare the PR body with the evidence

Read the body in both directions. Which promises does it leave out, and which of
its claims go further than the evidence? Correct both before you ask anyone to
merge.

## Recommend

Judge the evidence by what it shows, and not by its wording, layout, or labels.
Give two separate answers:

1. **Ready to merge.** The change works on its own, nothing required of this
   delivery is open, and the body tells the reader what isn't done.
2. **Ready to close.** Every criterion and the goal have evidence now, or the
   maintainer accepted the gap. `opening-a-change` Step 4 has the rule for the
   closing keyword.

For the goal and each material promise, name the case you tried and the code that
rules it out. If you didn't look, call the promise not verified, and say so beside
the merge answer. One sentence is enough for a small change.

For each criterion that isn't met or verified, say what could go wrong, what you
propose, and who decides. A few sentences can be enough.
