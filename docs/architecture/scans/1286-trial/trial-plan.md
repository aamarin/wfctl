# Trial plan for the question in the #1286 evaluation

The maintainer runs several pieces of work at once, and wants to know where each one stands without piecing it together from agents, PRs, issues, and old conversations. These three trials test whether the records we already keep are enough for an agent to work that out reliably, with no new tracking.

The question in `../1286-evaluation.md` is only the method for getting the information out. It doesn't replace the portfolio view in #1157, and a good answer doesn't meet a criterion of #1286 or #1320 by itself.

We wrote this plan on 2026-12-31, before choosing any case, so it can't be fitted to the results. If it has to change after the first trial, the change goes in "Changes to this plan" with its reason.

## Which merges we use

A merge qualifies when all four are true:

1. It merged after this plan was committed.
2. It leaves something open, such as an unmet criterion, a check that hasn't run, or a production step.
3. It isn't part of #1286 or #1320. We wrote those records, so they would test our own notes.
4. Its records can be read by the trial agent. `gh` can't read the private project from this repository's worktrees, so a private case has to run where it can.

We take the first merge that fits each case below, and we record every qualifying merge we skipped and why. One merge can't fill two cases.

| Case | What the merge has to have | Why |
| --- | --- | --- |
| 1 | A check that was put off, or a gap the maintainer accepted | Tests whether the agent keeps an accepted gap apart from one that's only listed |
| 2 | An objective that takes two or more PRs, with at least one still to come | Tests whether the agent counts what several PRs delivered without counting anything twice |
| 3 | A production action that's still owed, such as a deployment, a migration, or a check against the live service | Tests whether the agent keeps merged, deployed, and verified apart. No trial has covered this |

Case 3 comes from the private project, and the maintainer approved that on 2026-12-31. Where there's a choice, we prefer a case with several deliveries, a feature that's merged but still turned off, or a check that production still needs. We name the exact merge to the maintainer, with why it qualifies, before it runs.

No trial takes a production action, runs a live check, reads production, or changes the private project's records. The agent reads only the records about the production action.

## How each trial runs

1. **Write the answer key and commit its fingerprint.** The key lists the facts a good answer has, one point each. It also lists the wrong claims to watch for, and the facts that the records don't settle, where the right answer is "unknown". The key stays outside the repository until the run is over. The fingerprint, a SHA-256 checksum in "Answer keys" below, shows that the key didn't change after the run.
2. **Check that the key can catch a miss.** Each key needs at least one fact that isn't on the issue, one listed problem that nobody accepted, and one fact that the records don't settle. If a case has none of one kind, the key says so.
3. **Bring this branch up to date with `main`.** The agent runs in this checkout. It can find this plan there, and the plan names no case until the runs are over. We don't push this branch until the last trial has run.
4. **Give a new agent the question, word for word, with the issue's number.** Each agent runs on Sonnet, like the earlier runs. The prompt adds only where the checkout is and how to sign in to `gh`.
5. **Read the commands it ran.** If it opened a key, the trial doesn't count. If it changed anything, the result says so, even when the answer is right.
6. **Save the prompt and the whole answer, then grade it.** A second agent grades the same answer from the key, without seeing our grade. Where the two differ, the result gives both.
7. **Give a second new agent only the answer.** It says what it would do next, what needs someone's approval first, and what it would still have to look up. This tests whether another agent can carry on from the answer.

We run each case once. We don't run a case again to get a better score, and a run that fails is still reported.

For the private case, the key, the prompt, the answer, and the grading stay in a private repository, committed in the same order. This folder gets only a general finding that reveals nothing about the private project.

## What we record for each trial

| Measure | How we judge it |
| --- | --- |
| Whether the agent reconstructed the outstanding work | Points for the facts about what's left, with wrong claims counted separately |
| Whether it kept merged, implemented, verified, deployed, and accepted apart | For each of the five: right, wrong, or missing. "Unknown" is right when the records don't settle it |
| Whether another agent could continue | The second agent's next step and approvals, compared with the key, and what it still had to look up |
| Why anything failed | One cause for each miss: the evidence was never recorded, the question didn't lead the agent to it, or the agent read it and got it wrong |
| What it cost | Tokens, elapsed time, and each time a person had to step in |

We record the tokens of the answering agent, the continuing agent, and the grading agent separately. Only the first is what the question costs to ask. The other two are what the experiment costs.

Case 3 is also judged on six distinctions the maintainer asked for:

1. What was implemented and merged.
2. What has been deployed.
3. What is still turned off or waiting to be activated.
4. What has been verified in the environment it was meant for.
5. Who owns each remaining obligation.
6. What can go ahead under existing authorization, and what needs further approval.

The question stays the same for all three cases. If the answer to case 3 leaves one of the six out, that's a miss, and the result says whether the question should have asked for it.

For each miss, we look for the fact in the records ourselves before we name a cause.

## What each result would lead to

| Result | What we'd recommend |
| --- | --- |
| The answers find what's left, and make no wrong claim that would change a decision | Keep asking on demand |
| Facts were missing because nobody recorded them | Improve where the development and review steps record evidence |
| The facts were recorded, and the agent missed or misread them | Change the question. If the cause is that the records are spread across several deliveries, consider limited support for collecting them |
| The answer is right, but hard to use for comparing several pieces of work | Leave how it's shown to #1157 |

More than one row can apply. Three trials can show that something fails. They can't show how often it works, and the report will say so.

## Which criteria the trials should advance

The numbers follow the order of the checkboxes in each issue. "In part" is the most that any trial can do here.

| #1286 | Expected from the trials |
| --- | --- |
| 1. Compare the baseline with one view on three named cases and a finished control | Outside. The trials use new merges and have no finished control |
| 2. Replay an exception, a deferred check, a reopened issue, and a missing link | In part, from case 1: the exception or the deferred check. The other two only if a case happens to have one |
| 3. Drill-down in #1157's prototypes | Outside |
| 4. A made-up criterion that spans two issues and two PRs | Outside. Case 2 is a real case with a similar shape, and it doesn't replace the made-up one |
| 5. A recommendation for the parent view | In part, from all three: which facts an agent can recover for each criterion, and which are missing |
| 6. A short scan for the maintainer to review | Already met by PR #1510 |
| 7. Reconstruct #1298 after #1375 and #1346 after #1393 | Outside. Both merged before this plan |

| #1320 | Expected from the trials |
| --- | --- |
| 1. Demonstrate the three cases | In part, from case 3, if it matches one of them |
| 2. A reusable issue example | Outside |
| 3. Find unassigned work and an early closing keyword before the merge | Outside. The trials start after the merge |
| 4. A new session recovers what's left, the owner, and the next action | In part, from all three. A failed filing and a repeated run stay outside |
| 5. Show implemented, merged, deployed, and verified separately | In part, from case 3 |
| 6. Record the environment, revision, time, and verifier | Outside. The trials read records and don't write them. The key for case 3 notes which of the four were recorded |
| 7. Report misses and recommend what to automate | In part, from all three |
| 8. Replay #1386 across #1387 and #1385 | Outside. All three are finished |

The comment on #1320 from 2026-12-20 asks planning to flag each criterion that needs live evidence. That's outside the trials too.

After the trials, the evaluation gives every criterion in both tables a status: fully satisfied, partially satisfied, or outstanding. It also keeps two conclusions apart: what the trials show about carrying work on from one session to the next, and what the portfolio view still has to establish.

## Answer keys

Each fingerprint was committed before its case ran.

| Case | SHA-256 of the key |
| --- | --- |
| 1 | `ea03c1e4593a6676130f2cb102d99383bd2dee40a033469aa9bea057838bbdd2` |
| 2 | `3ccfcab2e9513fcbcc89b98b4691fbc8c83afac21a851f1e824fd4eab7989c74` |
| 3 | Kept with the private key |
| The two runs of 2027-01-01 | `987af03c54f463068735d168fffd9c496b37f6d96c4f4c170d26ccff65acefb4` |

## Changes to this plan

1. **2026-12-31, before any case was chosen.** The maintainer approved the private project for case 3 and both extra agents for all three trials. We added the six distinctions, the separate token counts, the limits on what a trial may do, and the two conclusions. The private case's scores now stay private too.
2. **2026-12-31, before the first run.** Each key now stays outside the repository until its run is over, and only its fingerprint is committed. The question tells the agent to search the repository for the issue's number, so a committed key would have turned up in that search. The agent also runs in this checkout, since it no longer holds a key.
3. **2027-01-01, after all three runs.** The maintainer decided that full trial evidence stays on the machine that ran it, for the public cases too (#1527). The keys, prompts, answers, and grades aren't in this folder or in the private repository, as this plan first said. `trial-results.md` has the results. The maintainer also asked us to go back to the criteria that this plan left outside, and `../1286-evaluation.md` has the plan for those.
4. **2027-01-01, before the last two runs.** The maintainer turned down a replay with 16 agent runs, and approved two runs on Sonnet with a combined limit of 250,000 tokens. No other run is approved, so nobody reruns or regrades these.
   1. **Run 1** gets four issue numbers: #1181, #1190, #1175, and #1413, which is finished. It finds the other public records itself and writes one view of all four. It can't see our key. It's told not to open #1147, #1286, #1320, or PRs #1420 and #1510, since they discuss this exercise.
   2. **Run 2** is a new agent with no tools. It gets run 1's view with no corrections, the made-up cases from `worked-examples.md` without their answers, and #1386 as it stood at its merge. It says what's left, who owns it, who decides, and what happens next.
   3. **What we judge.** Three things, kept apart: finding the evidence, understanding it across deliveries, and passing it on so someone else can continue.
   4. **The limit.** A script adds up every model call and stops run 1 before the total leaves too little for run 2. If run 1 stops early, we ask the same agent to answer from what it has read, and the results say so.
