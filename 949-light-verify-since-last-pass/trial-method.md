# How the #949 trial reaches its conclusions

Revised 2026-12-27. The maintainer conditionally approved this method and the design that asks only before large runs. Both are unproven until runs logged after #1402 merges confirm them. Both #949 specs use the definitions here.

All numbers come from a replay of 805 past light runs with #1402's preliminary timings, unless a line says otherwise. They're recalculated once #1402's final results are in.

## The candidate design

The hybrid asks the agent, and measures from the last passing run, only on **large runs**. A large run is a light run for which the existing selection would execute 20 or more test files, or the whole suite. The existing selection is `changed_tests.py` as #1402 leaves it, measured from `main`, before the hybrid removes or adds anything.

**Every smaller run keeps #1402's selection and execution.** Nobody is asked, and nothing is measured from the last pass. The savings below were calculated this way, and we checked it: smaller runs contribute exactly zero.

**The agent answers only when the latest light run on its branch was large.** An earlier large run stops counting as soon as a smaller one follows it. The size comes only from the existing selection. Test files that run because they failed earlier, or because a run is recovering, never count toward it. Each light run prints whether it was large. If agents had to run a command before every run to find out, the extra step on smaller runs would cut the average saving to between 23 s and 46 s and cost more in tokens. Waiting for a large run costs little, because 164 of the 186 large runs followed another one on the same branch. The first large run on a branch then has no answer and runs wide, and the numbers below include that.

The 20 files were chosen on the same logs we tested them on. The number is now fixed, and nobody adjusts it on the new runs. A different number would need another set of runs to confirm it.

| At 80% participation and 35 s an answer | Ask before every run | Large runs only |
| --- | --- | --- |
| Runs that ask the agent | 98% | 19% |
| Average net saving per light run (90% range) | 28 s (about 0 to 58) | 52 s (26 to 79) |
| Runs that get slower | 72% of all runs | 26% of large runs, and no smaller run |
| Participation needed for the 40% objective, at the assumed concurrency | 32% | 19% to 22% |

**Where the saving comes from.** Three findings limit how far these numbers carry over:

1. Full-suite runs make up 98 of the 186 large runs and give about 77% of the saving, on 12 branches. A change to `tests/conftest.py`, `pyproject.toml`, or `uv.lock` makes today's selection run the whole suite on every later light run. Much of the hybrid's gain is not repeating that.
2. Large runs were 23% of all runs, but only 10 of the 107 since December 20, and the hybrid would have asked in 5 of them. In those 107, the average net saving is 11 s. There were also fewer runs a day, 16 instead of 40. If both last, the feature doesn't pay back within 90 days, as question 4 shows.
3. In 8 large runs, nothing had changed since the last pass, so the hybrid runs only the kept failures and asks nobody. These give 9% of the saving.

The #949 spec makes one exception on smaller runs. A test file that already failed on the branch still runs, and a killed or unreadable run is repeated in full, since SC-004 allows no run to drop a failure. The maintainer approved this on 2026-12-27. It asks the agent for nothing, and it never makes a smaller run count as large. The savings above don't include the time it adds, which nobody has measured, so the first evaluation includes it.

Because of the first finding, the first evaluation also reports how much of the saving a simpler change would give: measuring only the full-suite rule from the last pass, with no agent involved. That's a comparison, not a proposal to build it.

## Terms

- **Confidence** says how rarely a rule passes something false. At 95% one-sided confidence, a value exactly at the limit passes at most about 5% of the time.
- **Power** is the chance that a check passes when the true value is a stated amount better than the limit.
- **Simulated chance of "proceed"** is the chance that every check in a rule passes at once, under all of the simulation's assumptions. It's neither of the other two. The 75% and 8% reported earlier on 2026-12-27 were this kind of number.
- **Aggregate execution time** is the sum of how long runs take. **Elapsed delivery time** is how long a change takes to reach a PR. **Human effort** is time a person spends. Saving the first doesn't show a saving in the other two.

## The five questions

| Question | Where the answer comes from | What it can conclude |
| --- | --- | --- |
| 1. Do agents take part? | The live trial | Whether the mechanism is operationally practical |
| 2. Is selection quality preserved? | Past failures, then SC-004 and SC-005 on the finished code | Whether the hybrid misses more failures than today's selection |
| 3. What does it cost to run? | The live trial | Agent time, tokens, and added test time for each answer |
| 4. Does it save net time? | A replay of runs logged after #1402 | Whether light runs take less aggregate time |
| 5. Is it worthwhile? | Calculated from 3 and 4, and judged by the maintainer | Whether the saved time is worth its cost |

## Question 1: participation

**Hypothesis**: on large runs, participation is above the rate that the 40% and 20% objectives need. The assumption to disprove is that it's at or below that rate.

| Planning value | Set to | Why |
| --- | --- | --- |
| Limit | 20%, provisional | The rate at which #1402 and the hybrid together save 40%, for the assumed mix of concurrency. It's 19% to 22%, depending on how much test time answers add. Concurrency changes it far more, from 8% to 52%, as "Results by concurrency" shows. The 20% objective needs less |
| Wrong "proceed" | 5% at most | A usual level for a decision that still has other checks after it |
| Power | 80% | A missed "proceed" delays a feature worth about 44 hours of run time in 90 days. It breaks nothing |
| Rate the trial should detect | 60%, provisional | At 60%, the net saving is still about 40 s a run. Our earlier reason, that the hybrid needs 50% to 60% to be useful, applied only to asking before every run. A lower rate could be useful too, and the trial may miss it |

**Sample: at least 40 large runs from at least 10 branches, counting at most 5 from any one branch.** Both minimums have to be met. After five counted runs on a branch, the script stops asking there.

- **Why the cap**: large runs cluster. The 154 past runs that would have asked came from 21 branches, and 9 of those had 10 or more. Without the cap, 30 runs have only about 45% power, so the 30 in the first draft was wrong.
- **Why 10 branches**: with 30 runs on 9 branches or fewer, the range is so wide that a trial nobody answers still ends "inconclusive". With 40 runs on 10 branches, that trial always ends "stop".

| How alike runs on one branch are | "Proceed" when the true rate is 60% | "Proceed" at 50% | Wrong "proceed" at 20% | "Stop" at 5% |
| --- | --- | --- | --- | --- |
| 0.1 | 99% | 89% | 1.2% | 18% |
| 0.3 | 97% | 84% | 2.3% | 27% |
| 0.5 | 94% | 77% | 3.6% | 36% |
| 0.7 | 90% | 71% | 4.8% | 45% |

Nobody has measured the likeness here, so the sample has to work across this whole range. It meets the 5% and the 80% throughout. Each simulated rate can be off by about 1 point near 5% and 2 points elsewhere.

**"Stop" is hard to reach.** The sample was sized to detect a working mechanism, not to prove a failing one. It ends in "stop" reliably only when almost nobody answers. At a true rate of 5% to 20%, the usual outcome is "inconclusive".

At the past pace, the sample takes one to two weeks. At the pace since December 20, it would take more than a month.

**The interval** is a 90% two-sided Wilson range, worked out in these steps:

1. Planned factor: 1 + 0.5 × (sum of squared branch counts ÷ runs − 1).
2. Observed factor, with K branches: K ÷ (K − 1) × sum of (answered − rate × runs on the branch)² ÷ runs² ÷ (rate × (1 − rate) ÷ runs).
3. Divide the number of runs by the larger factor, and never by less than 1. When every run has an answer or none does, the observed factor can't be calculated, so the planned factor is used alone.
4. Use the Wilson formula on that smaller number, with the 95th percentile of a t distribution with K − 1 degrees of freedom instead of 1.645.

Runs whose answer can't be determined are counted once as answered and once as not, and the wider range is used.

**Sessions** sit inside a branch, so working by branch covers sessions that behave alike. It doesn't cover all branches using the same model. The result holds for that model and for the first five large runs of a branch.

**Schedule**: one evaluation, at the first moment both minimums are met. The daily check shows only the count and the cost. If the budget runs out first, the outcome is "inconclusive".

| Outcome | When |
| --- | --- |
| Proceed | The sample is reached, and the low end of the range is at or above the limit |
| Stop | The sample is reached, and the high end is below the limit |
| Inconclusive | Anything else |

## Question 2: quality of the selections

SC-004, SC-005, and the full `wfctl verify` before a PR stay as they are. The live trial doesn't answer this question.

What past failures show, assuming agents add nothing:

| | Known failures | Missed when measuring from the last pass |
| --- | --- | --- |
| Every light run | 23 | 6 |
| Large runs only, the candidate design | 9 | 2 |

Keeping today's selection on smaller runs avoids 4 of the 6 misses. Nine failures are far too few to say that quality is preserved. Showing with 95% confidence that at most 10% are missed takes 29 failures in a row with no miss.

| Outcome | When |
| --- | --- |
| Holds | On the failures we can rebuild, the hybrid misses none that today's selection catches, and there are at least 29 of them |
| Stop | It misses a failure that today's selection catches, and nothing in the design prevents a repeat |
| Inconclusive | Anything else, including too few failures to tell |

**An inconclusive result never counts as "holds".** It means we didn't find a problem, which isn't evidence that there is none. It affects the decision in three ways:

1. The combined outcome is "inconclusive", whatever the other questions say.
2. The feature can still come back to the maintainer, with the misses, what they're out of, and the cost of rebuilding more failures. Building it then would be the maintainer's explicit acceptance of an unproven risk.
3. The finished code still has to meet SC-004 and SC-005 before any PR step. That acceptance doesn't waive them.

## Question 3: overhead

Two different times are easy to mix up:

- **Agent time**: how long the agent takes to look at the list, decide, and answer. We plan with 35 s. It's not measured yet.
- **Added test time**: how long the extra tests it names take to run.

**Why 28 s became 13 s.** They measure different things, and the first draft should have said so:

| Added test time, one worker | Mean | Median | What it measured |
| --- | --- | --- | --- |
| Experiment, 10 past fixes | 28 s | 8 s | Agents were asked to name tests. Two fixes added 115 s each and two added none |
| Ordinary work, all runs | 13 s | 0 s | Tests agents had already run by themselves before a light run. Nobody asked them to name any |
| Ordinary work, better-logged runs | 32 s | Not recalculated | The same, on fewer runs |
| Ordinary work, large runs | 35 s | 0 s | The same, on the runs the candidate design would ask about |

The 13 s can be too low, because agents who are asked may name more. The method now uses 28 s and tests 57 s and 115 s. The choice hardly matters for the candidate design: at 115 s, the net saving is 46 s a run instead of 52 s, because only 19% of runs ask and the tests run on four workers.

Thirty answers would give the average agent time to within about 20 s. Question 4 uses the high end. Even at 120 s an answer, the candidate design would save about 39 s a run.

## Question 4: net time

**Hypothesis**: over #1402 alone, and after the agent's time, the candidate design saves more than the smallest useful amount for each light run. That amount earns back about 5 hours of agent time to build it, our estimate from a median past branch, within the payback period:

| Payback period | Smallest useful saving per light run |
| --- | --- |
| 30 days | 18 s |
| 60 days | 9 s |
| **90 days, provisional** | **6 s** |
| 180 days | 3 s |

**The limit depends on how many light runs there are.** It's the hours of work divided by the runs in the payback period. The table assumes the average pace of the whole log, 34 runs a day. The first evaluation uses the pace of the new runs, and counts the time to build the trial script too, since neither has been spent yet. We assume the script takes another 5 hours, the same median branch.

| Over 90 days | All past runs, 34 a day | Since December 20, 16 a day |
| --- | --- | --- |
| Estimated average saving (90% range) | 52 s (26 to 79) | 11 s (-2 to 24) |
| Total time saved | 44 hours | 4.6 hours |
| Needed to pay back the feature | 6 s | 12 s |
| Needed to pay back the feature and the trial script | 12 s | 24 s |

At the recent pace, the estimate falls short even without the trial. That week had only 107 runs on 17 branches and included Christmas, so it isn't enough to conclude that the feature is no longer worth building.

The 90 days are a judgment. The logs behind the forecast cover 24 days, and the test scripts and the kinds of branches keep changing, so a longer promise would rest on less evidence. A shorter one would reject a feature that pays back within a few months.

**Data**: only runs logged after #1402 merges, on branches that carry it. The 805 past runs produced the design, so they can't also confirm it.

**The interval** is a 90% range for the average saving per run, with whole branches as the unit. It uses the ratio of total saving to total runs, a standard error from the differences between branches, and a t distribution with one degree of freedom fewer than the number of branches. As a check, we resample whole branches 10,000 times with seed 949, and use the wider of the two ranges.

**Schedule**:

1. **On January 10, 2027 or at 55 branches, a check that hides the result.** It runs at whichever comes first: two weeks after #1402 merged, or once 55 branches that include it have logged a light run. The 55 is half of what the evaluation needs. It's a judgment, not a calculated minimum. The check reports the number of runs, branches, and large runs, how many worktrees were testing at once, missing data, and the width of the range. It never shows the average saving. It also says whether 110 branches still look like enough. If they don't, the maintainer decides what changes.
2. **One evaluation**, when 110 branches have logged a light run, or on day 90, whichever comes first. That's about 30 days at the past pace. The date depends only on the count, never on the result.

| True average saving | Power at 52 branches, about 14 days | Power at 111 branches, about 30 days |
| --- | --- | --- |
| 52 s, as the past runs suggest | 80% | 99% |
| 26 s | 62% | 94% |
| 18 s | 49% | 85% |

In the simulation, a true saving of exactly 6 s passed 3% to 4% of the time. If large runs stay as rare as they've been since December 20, power will be lower, and this check would show that.

| Outcome | When |
| --- | --- |
| Proceed | The low end of the range is above the smallest useful saving |
| Stop | The high end is below it |
| Inconclusive | Anything else |

The report also gives the average without the three branches that gained the most. In past runs, that's 29 s.

### Results by concurrency

**Concurrency** is the number of worktrees running tests at the same time on this machine, counting the run itself. One average can't stand for every workload, so the evaluation reports it as its own dimension:

1. It measures how much of the new runs' time was spent at each level.
2. It uses #1402's final timings for each level it measured. A run at a level between two measured ones gets an estimate from both, labeled as an estimate. A run above the highest measured level is counted and left out of the average, and the report says how many there were.
3. For each level, it reports the number of runs and branches, #1402's saving, what the hybrid adds, the participation needed for the 40% and 20% objectives, and the 90% range.
4. The average that decides question 4 weights the levels by how often the new runs were at each one, never by an assumed mix.

The levels add no verdicts of their own, since testing each one separately would raise the chance of a wrong "proceed". Two results still go to the maintainer as a limit on the recommendation: a common level where the hybrid loses time, and a common level where an objective can't be reached. A level is common when at least 10% of the new runs were at it.

#1402's preliminary timings cover one run alone and three at once. Applied to the 805 past runs, they give:

| | Alone | Three at once | The mix assumed so far, 25% at three |
| --- | --- | --- | --- |
| Saved by #1402 alone, every run | 37% | 21% | 33% |
| Saved by the hybrid on top, at 80% participation (90% range) | 51 s (25 to 77) | 56 s (28 to 84) | 52 s (26 to 79) |
| Participation needed for the 40% objective | 8% | 52% | 20% |

So the hybrid's own saving hardly changes with concurrency, but the participation it needs does. #1402 saves less when runs overlap, which leaves more for the hybrid to make up. If half of the runs were at three at once, the needed participation would be 31%.

The 52% may be too high, because the past runs' own times weren't slowed down to match. **The 20% limit in question 1 therefore holds only for the assumed mix.** It's recalculated from the measured mix before the trial is considered, and a higher limit would need a larger and more expensive sample.

## Question 5: economic value

This question decides whether the time saved is worth what the feature costs to build, run, and maintain. The maintainer judges it. The amounts are kept in a private repository, and this file holds only the rules.

1. Costs already spent don't count, since no choice gets them back.
2. The $5 ceiling covers tokens spent while the live trial runs. Building the trial script is a separate cost and needs its own approval.
3. Question 4 compares hours with hours, and this question compares tokens with the value of hours, so no cost is counted twice.
4. Nobody has measured how much of the saved time shortens delivery, so the calculation uses three scenarios instead of one figure.

| Outcome | When |
| --- | --- |
| Proceed | The saved time is worth more than it costs in all three scenarios |
| Stop | It's worth less even in the most favorable scenario |
| Inconclusive | It depends on the scenario |

## The combined decision

The feature comes back as "proceed" only when questions 1, 4, and 5 say "proceed" and question 2 says "holds". Any "stop" makes the combined outcome "stop". Everything else is "inconclusive". No outcome authorizes implementation, spending, or an extension. An inconclusive one comes with the expected value and the cost of more evidence.

**What the rule guarantees.** If participation or net time is really at or below its limit, the chance of a combined "proceed" is about 5% at most, because every check has to pass. Adding checks doesn't raise it. The chance of a correct "proceed" is lower than any single check's power.

**What stays conditional on assumptions:**

- The 5% for participation holds if runs on one branch are about as alike as we simulated, and branches are independent of each other.
- The 5% for net time covers differences between branches. It doesn't cover errors in the replay itself, such as #1402's timing model or how much concurrent runs slow each other. Results for a single concurrency level have no error rate of their own.
- Question 5 has no error rate. It's arithmetic on estimates and scenarios.
- Question 2 has no error rate until enough failures can be rebuilt.
- Every hybrid saving is modeled until the code exists. Only the before-and-after measurements under concurrent load can confirm it.

## Order of work

1. #1402 merges, and representative runs collect. This spends nothing on answers.
2. **First evaluation, with assumptions that favor the hybrid**: every agent answers, in 20 s, and adds no tests. It includes the time that kept failures and recoveries add, reports each concurrency level separately, and answers the four questions in the next section. Past runs give 69 s (35 to 104). We recommend stopping, with no live trial, if any of these holds:
   - The high end of the range is below the smallest useful saving, at the pace of the new runs and with the trial script's build time included.
   - The 40% or 20% objective can't be reached at the measured mix of concurrency.
   - The cost check in question 5 fails even in its most favorable scenario, with ongoing, building, and trial costs included.
3. If it's still viable, the limit, the sample, and the costs are recalculated from the new large runs. We also check whether a smaller experiment or an existing tool would give enough evidence for less. The maintainer gets those, the limits of the measurement, and a recommendation, and then decides whether to build the trial script.
4. If the trial runs, question 4 is worked out again on the same new runs, with the low end of participation and the high end of agent time it observed.

Step 4 uses the same runs as step 2. That doesn't raise the chance of a wrong "proceed", because step 2 can only stop the work.

## Questions for the first evaluation

The maintainer asked on 2026-12-27 for these four to be answered from the runs logged after #1402 merges. The past numbers below are a starting point, not answers. Putting #949 off indefinitely is an acceptable result.

### 1. Why do full-suite runs give most of the saving?

Each full-suite run is one of two kinds:

- **Needed now**: something changed since the last pass requires the whole suite, such as `tests/conftest.py`. The hybrid still runs everything.
- **Repeated**: only an earlier change required it, and a run has passed since then. Only these can be narrowed.

In past logs, 19 of the 98 full-suite runs were needed now, and 79 were repeated. The estimates already keep the 19 at full size. The evaluation reports both kinds for the new runs, lists which file caused each one, and counts savings only from the repeated kind. It also shows whether any failure appeared in a repeated run that the narrower selection would have missed.

### 2. Is the drop from 52 s to 11 s lasting?

The 698 runs before December 20 average 59 s, and the 107 since then average 11 s. The evaluation compares three explanations, using the share of large runs, runs a day, and branch sizes for each week:

- **A lasting change**: large runs stay rare across many branches and weeks.
- **Unusually large branches that have finished**: the earlier saving came from a few branches, and new ones don't resemble them.
- **Temporary variation**: the share goes back up.

The verdict on net time uses the new runs only. The past runs are shown beside them and never averaged in. If the evidence can't separate the three, the report says so.

### 3. Does asking after a large run work in both directions?

| What happened in past logs | Runs | Effect |
| --- | --- | --- |
| A large run followed a large run | 164 | The agent can be asked |
| A large run followed a smaller one | 9 | Missed saving, since it runs wide |
| A large run was the branch's first | 13 | Missed saving, since it runs wide |
| A smaller run followed a large one | 3 | Unneeded request |

The estimates include the missed savings and a cost of one short command for each unneeded request. The evaluation counts all four on the new runs, with the seconds and tokens each one costs.

### 4. Is there a cheaper way to get the evidence?

The estimated cost of building the trial script is part of the decision, and the $5 ceiling for running the trial doesn't change. Before recommending the script, the evaluation compares it with a smaller experiment and with tools that already exist, on three points: what each would cost, which of the five questions it could answer, and what it would leave unknown. The sample of 40 runs and the statistics are checked again against the new large runs.

## Budget

The $5 stays a hard ceiling, and it doesn't set the sample. Reaching both minimums usually takes 42 counted runs.

| 42 counted large runs | At 80% participation | If every agent answers |
| --- | --- | --- |
| Answers of two agent steps, $0.13 each | $4.40 | $5.50 |
| Answers of three steps, about $0.20 each | $6.70 | $8.40 |
| With the $1.80 held back | $6.20 to $8.50 | $7.30 to $10.20 |

So the trial probably needs $6 to $10, and the plan review found the $1.80 may be too little. If the ceiling stays at $5, it will probably end "inconclusive".

This holds only if agents don't run the script on smaller runs. With one call before each smaller run, 100 or more calls would add at least $7 to $10. #1402's light run doesn't print whether it was large, and the trial can't change it. The trial's plan therefore has to find a way for the agent to learn the size without an extra step, such as printing it in the same command as the light run. If it can't, the cost goes back to the maintainer. The alternatives are approving more, holding back less by removing the instruction as soon as the trial closes, or not running it. That request comes after step 2, if the hybrid is still viable.

## What this analysis assumes

- Past branches and their mix of changes resemble future ones. The drop in large runs since December 20 shows that may not hold.
- Until it's measured, a quarter of the runs are at three worktrees at once and the rest are alone. This is a judgment. The first evaluation replaces it with the measured mix.
- #1402's preliminary timings hold.
- Its final version keeps the selection it has today.
