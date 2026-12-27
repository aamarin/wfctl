# What #1400 teaches about checking existing tools first

Status: for #1346 and #1156, 2026-12-27. The maintainer agreed with the recommendation, and it changes no rule yet. It's separate from the discovery guide.

## What happened

We planned a way for wfctl to save agent conversations, and ran four plan review rounds on it. No code was written. Then the maintainer paused the work and asked whether the goal needed it. A trial on two merged PRs showed that wfctl's event log and Claude Code's own files answered the questions asked so far. The delivery ended with a guide.

| Plan review round | Open findings |
| --- | --- |
| 1 | 48 |
| 2 | 27 |
| 3 | 13 |
| 4 | 20 |

By round 4, 19 of the 20 findings came at least partly from the previous rewrite. The reviews were checking whether the design was correct. None of them asked whether we needed it.

## What we missed, and when

1. **At the start, the issue already asked for the check.** #1400 said to map each question to what existing records establish before choosing storage, and that #1181 could start with two merged PRs right away. We did the mapping on paper and never tried it on a real case.
2. **During brainstorming, we compared only our own designs.** The record for copying conversations did weigh the CLI's own retention setting and turned it down, because it doesn't survive losing the machine and can't say why a session is missing. Local copies don't survive losing the machine either. We didn't look for outside tools until the maintainer named some.
3. **After each review, we fixed findings instead of asking about the goal.** Round 4 opened more findings than round 3, and the agent recommended correcting them and running a fifth round. The maintainer stopped it, not the workflow.

## Where the check belongs

The check belongs in brainstorming, before anyone approves the behavior. That's level 1 of `design-levels`, and a change can still be dropped cheaply there.

The skills come close to this today, but none asks for it:

1. `brainstorming` asks for two or three approaches, and all of them can be things to build.
2. `idea-refine` looks for prior art inside the codebase only.
3. `model-the-domain` says a generic capability is one to buy or reuse, but it runs only when the business rules are complex.
4. The plan review's scope lens finds the simplest approach that meets the requirements. It takes the requirements as given.

## Recommendation

Add one question to the existing level 1 gate, and no new step:

> What answers this need today, what happened when we tried it on one real case, and which gap is left?

1. **Look in three places:** what the platform already does, what wfctl already does, and what outside tools do.
2. **Try it before designing.** Use one or two real cases, or synthetic ones when real data needs an approval we don't have. If a trial needs access, ask for it then.
3. **Design only for the gap that's left.** If the gap wouldn't change a decision, stop and write down what we learned.
4. **Keep it proportionate.** A bug fix or a copy edit skips it. It applies when a change adds a command, stored data, or something to maintain.

Then add a backstop to the findings method that #1346 owns. When a plan review opens more findings than the one before it, or most of its findings come from earlier corrections, ask the level 1 question again before proposing another round. Say what that round could change.

## Who would own it

| Part | Owner |
| --- | --- |
| How to compare existing tools with building one | #1156 |
| Asking about the need again before another round | #1346 |
| The question in the shared discovery step, for changes with and without a spec | #875 |

## How to test it

Replay #1400 at two points, using only what was known then: the start of brainstorming, and the end of round 4. A good result tries existing records before designing, and questions the need instead of recommending round 5. Pair it with a change where no existing tool fits, so the question doesn't become a reason to block needed work.

## Limits

1. This is one delivery, seen in hindsight. It doesn't show how often this happens.
2. The conversation trial needed the maintainer's approval, which came after round 4. The agent could have asked for it sooner.
3. The trial used two recent PRs. The earlier design may still be needed for lost machines or older work, which #1406 covers.
4. The reviews weren't wasted. They found real problems in the design, and the maintainer's concern about them led to the reassessment.
