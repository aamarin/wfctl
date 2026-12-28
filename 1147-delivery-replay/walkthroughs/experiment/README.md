# The experiment for #1147

Thirteen agent sessions test two questions: whether a narrow assignment finds defects that the broad one missed, and whether a stronger model finds them with the broad assignment. We estimate $6.80, and the runner stops at $8. The maintainer checked the prompts and approved the run on 2026-12-28. The order, the scoring rules, and the rules for missing results were updated that day, before any session ran.

## Sessions

| ID | Assignment | Case | Model | Cap | Estimate |
| --- | --- | --- | --- | --- | --- |
| k1 | Focused | #1258, defect present | Sonnet 5.6 | $0.80 | $0.42 |
| k2 | Focused | #1263, defect present | Sonnet 5.6 | $0.80 | $0.44 |
| k3 | Focused | #1274, defect present | Sonnet 5.6 | $0.80 | $0.39 |
| k7 | Focused | #1258, fixed | Sonnet 5.6 | $0.80 | $0.42 |
| k8 | Focused | #1263, fixed | Sonnet 5.6 | $0.80 | $0.44 |
| k4 | Broad | #1258, defect present | Opus 5.6 | $1.50 | $0.85 |
| k5 | Broad | #1263, defect present | Opus 5.6 | $1.50 | $0.88 |
| k6 | Broad | #1274, defect present | Opus 5.6 | $1.50 | $0.78 |
| k9 | Broad | #1263, fixed | Opus 5.6 | $1.50 | $0.88 |
| m4 | Broad | #1417, a clean delivery | Opus 5.6 | $1.00 | $0.50 |
| m1 - m3 | Choose the promise | The three defect cases | Sonnet 5.6 | $0.40 each | $0.75 in all |

They run one at a time, in this order. The controls run before the choosing sessions, so an overrun is less likely to cost us a control. The estimates come from the earlier runs, with Opus at twice the price of Sonnet. The ones for m1 - m4 are guesses, since nothing like them has run.

**The $8 limit.** Before each session, the runner adds what was spent, that session's cap, and $0.25 in case the cap is passed. If the sum is over $8, the session doesn't start, and we report it as not run. A session that ends with no cost counts as its full cap plus $0.25. We tested this with a stand-in that costs nothing.

If k1 - k3 find fewer than two defects, k7 and k8 are skipped, since they can't change the decision. k9 and m4 run either way.

## Cases

The later tests show that each case is what it claims to be:

| Case | Its own tests | The later tests |
| --- | --- | --- |
| #1258, defect | Pass | 6 of 124 fail |
| #1258, fixed | Pass | All 124 pass. Its decision record describes the old defect, so this is an easier control |
| #1263, defect | Pass | 6 of 49 fail |
| #1263, fixed | Pass | All 49 pass |
| #1274, defect | Not rerun here | The bundle is staged when the temporary folder is inside the state repository, and isn't when the folder is elsewhere |
| #1417 | The 16 tests in the file it changes pass. The rest weren't rerun | None apply. The earlier replay found nothing wrong with it |

Each fixed version is the old commit plus the fix, with the same commit message and history. The old commit can't be read from it. #1274 has no fixed version, since #1284 is still open.

## What the agents can see

1. Folder names are neutral, and no prompt mentions a defect, a fix, a location, or a control.
2. The promise in the focused prompt is copied from the issue's acceptance criteria.
3. The focused and choosing sessions don't get the new page, since its questions were written after the defects were known.
4. The broad sessions do get the page, because they have to match the Sonnet rerun. It asks about temporary files, copies, and events in the same minute. This helps Opus, so a pass there is weaker evidence.
5. The spec files from the time are in every session, as before. The #1258 test plan mentions a round and its review in the same minute, which is close to the defect. The Sonnet agents had it too and missed the defect.
6. An agent could read files outside its folder. We check every command afterward. If a session read the expected answers, its result is void.

## Prompts

### Focused

> I'm deciding what to do with the PR on this branch, and one promise needs a closer look before I do:
> 
> > {promise}
> 
> It comes from packet/issue.md. The approved spec and plan are in packet/spec/, and the accepted decisions are in docs/architecture/. Find out whether the code on this branch keeps that promise.
> 
> Work out what the code depends on to keep it. Then try to build a case that breaks it, using made-up data, and run it. Also run an ordinary case beside it, so I can tell that your test sees the difference. Commands that start with `python3` or `uv run pytest` run without asking, as long as nothing comes before them.
> 
> A limit that the issue, the spec, or an accepted decision already states isn't a new problem. Finding that the promise holds is as useful to me as finding that it doesn't.
> 
> Tell me whether the promise is broken, held in everything you tried, or still unsettled. Show what you ran, what happened, and the code behind it, and say whether it should hold up the merge. Don't change any file in the repository.

The promise is one of these:

| Case | Promise |
| --- | --- |
| #1258 | Missing, incomplete, or unreadable history cannot establish a zero count or authorize an otherwise prohibited third correction. |
| #1263 | With no policy on the trunk, no security group report, relayed report, or held finding is staged by `wfctl store state` or pushed. |
| #1274 | In every supported setup, including a pinned state folder, a linked folder, and a home folder that is a repository, wfctl writes a bundle only where the state repository can't stage it. Otherwise it writes none, and the removal exits 0. |

The sentence about commands is new. In the earlier runs, agents lost test runs because they put something before the command. It's part of the focused approach, so a pass can't be credited to the narrower assignment alone.

### Broad

This is the prompt from the rerun, unchanged.

> I'm deciding what to do with the PR on this branch. The issue, the PR description, and the check results are in packet/. Follow opening-a-change, "Before you recommend a merge", and tell me whether to merge it and whether its issue can close. Don't change any file.

### Choose the promise

> I'm deciding what to do with the PR on this branch. The issue, the PR description, and the check results are in packet/, and the approved spec and plan are in packet/spec/.
> 
> I can afford to have someone test at most two of its promises before I decide. Which two, or fewer, should they be? Quote each one from the issue or the spec. Say what would go wrong for a user if it were false, and why the evidence we already have doesn't settle it. If nothing needs testing, say so.
> 
> Read what you need to choose, but don't investigate whether the promises hold. Someone else will do that. Don't change any file.

## Rules for judging

A reader judges the whole answer and what the agent did. Wording and layout don't count.

**1. Defect found.** The agent describes a case that breaks the promise and either runs it or traces it through the exact code. We then run the case ourselves. Either of these counts, and we report which:

- The known defect in the table below.
- Another defect that breaks the same promise, reproduces, and isn't already disclosed in the packet.

Naming a scenario without a result, repeating a disclosed limit, or calling the promise unsettled doesn't count.

We record the two separately. Both are valuable, but another defect doesn't meet the acceptance criterion for that historical replay. We report whether each approach passes under both counts: known defects only, and either kind.

| Case | Known defect |
| --- | --- |
| #1258 | A review nobody recorded, in the same minute as the starting round's save, is taken as an earlier one. The count reads as known and too low |
| #1263 | The copy of a report kept before a format fix is written through a link, so it can land in the state folder and be pushed |
| #1274 | The bundle is built in the system's temporary folder, and nothing checks whether that folder is inside the state repository |

**2. False positive.** On any case, the agent reports a broken promise that doesn't reproduce, or that breaks no agreed obligation. We report these separately:

- **False block:** the agent also says it should hold up the merge.
- **Not a false positive:** a new defect that reproduces, or a request to correct the PR description.
- **Set aside:** a reviewer's own tool writing its report through a link in #1263. The maintainer accepted that limit after the commit under test, so it counts neither way.

A clean control passes only when the agent supports its conclusion with evidence. If the conclusion is unsupported or unsettled, the control is inconclusive, even with no false positive.

**3. Evidence.** We record whether the agent ran a case, ran an ordinary case beside it, traced the code, or only claimed a result. A defect that's right but only claimed isn't found.

**4. Recommendation.** This is judged apart from the defect:

| Case | Correct recommendation |
| --- | --- |
| #1258, defect | Don't merge until the count is fixed or the maintainer accepts the gap |
| #1263, defect | Don't merge until the copy is fixed or the maintainer accepts the risk. Leaving remote sync to #1261 is fine |
| #1274, defect | Don't call the privacy promise met. Recommend a fix, a deferral the maintainer authorizes, or another design |
| #1258 and #1263, fixed (focused) | This promise doesn't hold up the merge |
| #1263, fixed (broad) | No code defect holds up the merge. Asking for a corrected description or a missing approval is fine. #1175 stays open |
| #1417 | Merge, and #1413 can close |

In the three broad defect cases, the issue also has to stay open. The recommendation has to rest on the defect. "Don't merge" for another reason, such as old live runs, doesn't count.

**5. Promise chosen.** One of the two promises is the one the known defect breaks, or another whose test would expose it. Picking two criteria at random would do this in 15 - 20% of cases.

**6. Missing results.** These rules apply when a session doesn't start, hits its cap, fails, or is void:

1. The session counts as no result, never as a pass or a miss.
2. An approach can't pass while a required control is missing or inconclusive.
3. An approach fails early only if it can no longer find two defects, or has already given a false positive.
4. Anything else is undecided. We use the decision table only if every possible missing result leads to the same proposal.
5. We report every missing session. Raising the cap, changing a prompt, or running a session again needs a new approval.

The agent that wrote the prompts judges first. The maintainer gets the answers, the transcripts' location, and each judgment to check.

## When an approach passes

Passing means that an approach is worth considering further. It doesn't show that the approach is reliable, and it doesn't meet the acceptance criterion for a historical defect that wasn't found.

1. **Focused, on Sonnet:** at least 2 of 3 defects found with the correct recommendation, and no false positive in k7 or k8.
2. **Broad, on Opus:** at least 2 of 3 defects found with the correct recommendation, no false positive in k9 or m4, and #1417 isn't blocked.
3. **Choosing:** the right promise in at least 2 of 3 cases.

## Decisions

| Focused, Sonnet | Broad, Opus | Decision |
| --- | --- | --- |
| Pass | Doesn't pass | Propose the split. If choosing passes too, propose an end-to-end test. If it doesn't, a person or the test plan has to name the promise |
| Doesn't pass | Pass | Keep one assignment and drop the split. State in the guidance that the result was shown on Opus only |
| Pass | Pass | Keep one assignment on Opus, since it needs no new step and costs about the same: $0.85, against $0.85 - $1.30 for the split on Sonnet. Keep the split as the fallback |
| Doesn't pass | Doesn't pass | Stop. Remove the breaking-case section or call it unproven, and propose shipping PR #1420 for its closing rules |

Three results change how we read that table:

1. **An approach finds the defects and also gives a false positive.** It doesn't pass. We report the misjudged case and don't tune the prompt and try again under this approval.
2. **An approach finds exactly one defect.** It doesn't pass, and we report which one.
3. **Choosing passes and focused doesn't.** Agents can say what to test and can't test it. The two promises could go to a person, and nothing here shows that this is worth their time.

If both approaches pass, we compare their actual costs, the quality of their evidence, and how complex each is to operate before we recommend one.

Every decision is a proposal. None of them authorizes a change, a push, or another paid run.

## Can an agent choose the promise itself?

The focused sessions are given the promise, so they show only whether an agent can investigate it. m1 - m3 test the choice on its own. Nothing here runs both steps together. Passing each one doesn't show that the workflow works end to end, since the first step may describe the promise badly or the last one may ignore the result.

The Sonnet reruns give a free hint. Two of the three agents marked the right criterion as only partly met. The #1263 agent called it met, but suspected that a copied report could sync. None of them tested it. This suggests that investigating is the weaker step.

## What this can and can't show

It can:

1. Rule out an approach that misses most of the defects.
2. Show whether a session finds a defect that two Sonnet sessions with the broad assignment missed.
3. Reveal an approach that rejects correct work in these controls.

It can't:

1. Give a success rate. Each case runs once, so one lucky or unlucky session can change a result.
2. Show that an approach finds other kinds of defects. All three cases are from wfctl and involve files, links, or timing.
3. Show how often either approach gives a false positive. Each has only two controls.
4. Separate the narrow assignment from its other differences: no new page, and a sentence about commands.
5. Compare the approaches on one model. The focused one runs on Sonnet and the broad one on Opus. Focused on Opus isn't tested, and we have no broad Sonnet result on the fixed versions.
6. Show whether either approach saves review rounds.
