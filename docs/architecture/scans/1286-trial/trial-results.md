# Results of the three trials

Two of the three trials have run. In both, one agent worked out most of what an issue still owes from records we already keep, and a second agent picked sensible next steps from that answer alone. Case 3, the one with a production action, hasn't reported yet, so this page draws no conclusion for #1286 or #1320.

`trial-plan.md` says how the trials run and how they're judged. Each case has four files here: the key, the prompt and answer, the continuing agent's reply, and the grading agent's reply.

## The cases

| Case | Issue | Merge | Why it qualifies |
| --- | --- | --- | --- |
| 1 | #1505, closed | PR #1511, 2026-12-31 | The maintainer accepted leaving known faults in its script. It's the first merge after the plan |
| 2 | #1504, open | PR #1516, 2026-12-31 | It delivers part of an objective, and another PR is still open. It's the second merge after the plan |
| 3 | Private | Private | It leaves a production obligation, as the plan asks. The details stay private |

We skipped no qualifying merge in this repository. The fingerprints were committed at 21:11:02 UTC, and both agents started at 21:11:35.

## What the answers got right and wrong

| | Case 1 | Case 2 |
| --- | --- | --- |
| Our grade | 15 of 17 | 15 of 20 |
| The grading agent's grade | 13 of 17 | 15 of 20 |
| Wrong claims | None | One, by the grading agent's count |
| Merged | Right | Incomplete: it named only PR #1516, and PR #1497 also delivered part of the objective |
| Implemented | Right | Right |
| Verified | Right, except that it calls one criterion met without saying that its evidence is private | Right |
| Deployed | Nothing to deploy. Right that it's in no release | Nothing to deploy. Right that it's in no release |
| Accepted | Right | Right for what it lists. It left out two decisions |

In case 1, the two grades differ on 2a and 2b. The grading agent is stricter on both, and it's right about 2b: the answer calls criterion 5 met, and the evidence for it is in a private report.

In case 2, the wrong claim is "Merged: only PR #1516". We hadn't counted it as one. It's the kind of mistake that matters most for an objective that takes several PRs, so we report it as wrong.

### Why it missed what it missed

Every fact that an answer missed was in the public records.

| Case | Missed | Cause |
| --- | --- | --- |
| 1 | 3b, the script's other figures have no test | Read and left out |
| 1 | 5c, #873 owns the rule for repeat reviews | Read and left out |
| 1 | 2b, one criterion's evidence is private | Read and got wrong |
| 1 | 2a, the PR reports all seven criteria as met. Only the grading agent counted this one | Read and left out |
| 2 | 1b, PR #1497 is part of the same objective | The question. It asks for merged PRs that name the issue, and #1497 doesn't name #1504 |
| 2 | 7a, PR #1519 says that the dry run is still to come, and a newer comment says it's done | The question. It never asks for records that disagree. The answer used the newer one, which is right |
| 2 | 4c, the maintainer narrowed the issue, and 4d, one late test was accepted | Read and left out |
| 2 | 5c, one correction is written only in a comment | Arguable. The answer says that #1504 owns it, and the comment lists it there |

### What the answers found that the keys didn't

We checked each of these, and they're right:

1. **Case 1:** nothing public shows that a reader checked the comparison criterion 4 asks for. Nobody owns the date comparison that criterion 6 still needs. #1062 is meant to use the findings, and nothing on it mentions #1505.
2. **Case 2:** the maintainer accepted more limits, written on #1513. They also decided to merge PR #1519 with a weaker check, which is written only in a review reply.

The author wrote both keys, so a fact that both the key and the answer missed wouldn't show up here.

## Could another agent continue?

Yes, in both cases, as far as choosing the next steps and knowing which ones need the maintainer's approval. Neither agent proposed doing something that needs approval without asking for it.

Both still had to open records before starting. In case 1, the agent couldn't tell whether fixing the script's faults needs approval. In case 2, it couldn't tell what was wrong with the check it had to correct, or which file "the report" meant.

## What it cost

These counts add up every model call in each agent's transcript.

| Agent | New input and cache writes | Cache reads | Output | Time |
| --- | --- | --- | --- | --- |
| Case 1, answer | 72,182 | 347,347 | 5,355 | 53 s |
| Case 2, answer | 117,523 | 558,737 | 7,494 | 68 s |
| Case 1, continue | 40,073 | 60,976 | 949 | 7 s |
| Case 2, continue | 39,940 | 60,970 | 983 | 7 s |
| Case 1, grade | 41,167 | 61,010 | 3,569 | 23 s |
| Case 2, grade | 41,365 | 61,014 | 4,613 | 28 s |

The two answers used about 425,000 and 684,000 tokens, mostly cache reads. The continuing and grading agents added about 208,000 for case 1 and 209,000 for case 2, and that's a cost of the experiment and not of the question. Nobody had to step in during a run.

These numbers can't be compared with the ones in `../1286-evaluation.md`. When an agent finishes, Claude Code prints a figure that covers only its last call (#1038). For these two answers, that figure was 87,001 and 132,696. The evaluation's estimate of 110,000 tokens for each answer is about that size, so it's probably the same kind of figure and too low as a total.

## Limits

1. Each agent ran once, on Sonnet.
2. The agents started with this repository's instructions loaded, as any agent here does. Someone asking from outside the repository could get a different answer.
3. Both cases merged within hours of the run, so their records were new. Neither one tests an objective whose records are months old.
4. Neither case owes anything in production.
