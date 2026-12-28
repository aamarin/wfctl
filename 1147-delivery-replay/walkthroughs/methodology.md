# Reassessing how a delivery is checked (#1147)

We recommend splitting the delivery check in two: one agent compares the delivery with the issue, and another tries to break one promise at a time. The paid test ran on 2026-12-28, and the split didn't pass. [experiment/results.md](experiment/results.md) has the results. The rest of this page was written before the test.

This analysis started no agent and changed no code. The maintainer has to approve each paid run below.

## What went wrong

Six walkthroughs covered three historical deliveries, twice each, and all six missed the known defect. Each agent had one assignment: about ten criteria, the PR description, the reviews, and the code.

1. **The agents spent their effort on documents.** In three of the six runs (one for #1258 and both for #1274), the agent opened the code that holds the defect and still missed it. In the other three, including both for #1263, it never opened that file.
2. **No agent ran an experiment.** Python was allowed, and the code imports and runs in all three rerun folders. Some test commands were refused.
3. **The one origin we can trace was a narrower review.** An independent acceptance review found the #1258 defect. It took one claim, built a case with temporary files, and compared it with a control.

This fits the idea that one broad assignment contributes to the misses. It doesn't prove it, for two reasons:

1. **The model was different.** The walkthroughs used Sonnet 5.6. The saved sessions and nearly all the subagents for #1190, #1175, and #1121 used Opus 5.5. We've been testing the page on a different model from the one that did the work.
2. **The page had an advantage.** Its questions were written after these defects were known, and the agents still missed them.

## Who can do each part

No new reviewer, gate, or stage is needed:

| Responsibility | Existing owner | Change |
| --- | --- | --- |
| Compare the delivery with the agreed criteria | `/pre-open`, using `delivery-assessment.md` | Name at most two material promises that rest only on reading, or on tests that never tried a breaking case |
| Try to break one promise | "Focused verification" in `delivery-convergence.md` | Give a fresh agent the promise and the code. It builds a breaking case and a control, runs both, and reports what happened |
| Combine the results | The agent that prepares the PR, using `resolving-engineering-findings` | None |

A delivery with no such promise starts no extra agent. The normal review groups read only the commits since their last run, so they don't cover a promise about the whole delivery. A post-code testing review is the closest existing role, but it's an optional group that wfctl then expects on every commit.

## What published methods offer

I read search summaries and three abstracts, not the full papers.

| Method | What it offers here | Limit | Use |
| --- | --- | --- | --- |
| Requirements-based testing | Finds missing criteria, which the walkthroughs already did well | It can't show a failure the requirement doesn't spell out | Keep for the first part |
| Risk-based testing | Limits investigation to promises about privacy, security, or data that could be wrong without anyone noticing | The search found classifications and no controlled result on effectiveness | Use to choose at most two promises |
| Hypothesis-driven investigation | One claim, one prediction, and one experiment. In a study of 20 developers, those given possible hypotheses were six times more likely to succeed | The study covered people debugging known failures. A wrong hypothesis wastes effort | Use for the second part |
| Independent verification and validation | A fresh agent doesn't inherit the author's assumptions | The large savings NASA reports rest on its own estimates. A required second reviewer costs tokens on every delivery | Use a fresh agent only when a promise needs one |
| Counterexample-based reasoning | The result is a case that runs, so it can be checked. An agent that wrote and ran property tests on 100 Python packages produced valid reports 56% of the time | 44% of its reports weren't valid, so a finding needs a control and a check against the requirement | Use for the second part |

Two more results matter. Studies of code inspection found that checklists rarely beat reading without one, while giving each reader a specific scenario usually did better. Another paper found that models often reject correct code, and that more complex prompts made this worse. That's why the experiment needs deliveries with the defect fixed.

Sources: [inspection reading techniques](https://core.ac.uk/download/83782514.pdf), [hypotheses in debugging](https://arxiv.org/abs/2005.13652), [agentic property-based testing](https://arxiv.org/abs/2510.09907), [models checking code against requirements](https://arxiv.org/abs/2508.12358), [risk-based testing](https://arxiv.org/abs/1912.11519), and [a critique of NASA's savings estimate](https://www.lesswrong.com/posts/tggnLEXxrTDWQwDL3/rocket-science-and-big-money-a-cautionary-tale-of-math-gone).

## The experiment

The maintainer approved a test of up to $8, once they've checked its prompts and rules. [experiment/README.md](experiment/README.md) has both.

## What it would cost in use

One focused check should cost about as much as a walkthrough, which is an assumption until the experiment measures it: about 10,000 output tokens, 600,000 tokens read from the cache, and 65,000 written to it. That's about $0.45 on Sonnet or $0.85 on Opus.

Two checks add about 20,000 output tokens. Whether the checks save any review rounds is unknown, and the experiment doesn't measure it.

## The 14 criteria

The numbers follow the order of the checkboxes in the issue. No criterion is missing its guidance. What's missing is proof that the guidance works.

| Criterion | Status | What's left |
| --- | --- | --- |
| 1. Whole-branch review once fixes pile up | Insufficient evidence | Shown once, on a made-up case. The old guidance gave the same result |
| 2. Says which criteria are met and what's out of proportion | Insufficient evidence | Same run as criterion 1 |
| 3. Replay #1257 | Failed verification, in part | The agent missed that most skills and commands don't use the rules yet |
| 4. Green checks with a criterion missing | Insufficient evidence | Shown once. The old guidance gave the same result |
| 5. Short for a simple change, more for a complex one | Insufficient evidence | The simple case was shown. The historical complex cases didn't get the check they needed |
| 6. Remaining obligations survive a partial delivery | Insufficient evidence | Both cases were shown once |
| 7. Owners, gaps, and smallest change | Met | If the split is adopted, the maintainer approves that change too |
| 8. Separates merge from close, and names what's unresolved | Insufficient evidence | Every assessment separated them. The historical ones left out the unresolved defect |
| 9. A case that would disprove each material promise | Failed verification | The experiment tests this |
| 10. Replay #1258 | Failed verification | The experiment tests this |
| 11. Replay #1263 | Failed verification | The experiment tests this |
| 12. Replay #1274 | Failed verification | The experiment tests this. The defect itself is an independent follow-up, #1284 |
| 13. The PR body matches the evidence | Insufficient evidence | The agents found overstated claims. PR #1420's own body is out of date |
| 14. Template, opening rules, and three test PRs | Insufficient evidence | Each test PR was assessed once. Closing references were checked on GitHub only for PR #1420 |

This is stricter than the table in the evaluation scan, which calls 8, 13, and 14 shown. The scan should be corrected before the PR ships.

## The worktree removal gap

This is confirmed in throwaway repositories, and it's separate from #1147. A normal removal saves the review commits that the branch dropped. If wfctl stops the removal because of uncommitted edits, it prints a `git worktree remove --force` command. Running that command removes the worktree without saving those commits, and nothing in the output names them.

| Case | Result |
| --- | --- |
| Normal removal | The commit is saved |
| Stopped, then the edit is undone and the removal runs again | The commit is saved |
| Stopped, then the printed command is run | The commit isn't saved. It's gone once Git cleans up, which we forced here |

Git normally keeps such a commit for about two weeks, so there's time to recover it. It breaks the goal of #1121, so it has its own issue, #1423.

## If the investigation fails

PR #1420 is still worth shipping as a partial delivery, for its closing rules. In the 17 PRs we replayed, two issues closed too early, and two PR descriptions were out of date at merge. The old rule was also written out in eight files that disagreed.

The page's section on breaking cases hasn't earned a claim. We'd either remove it or say in the PR that it's unproven. The old guidance gave the same recommendation in both cases we compared, so we can't claim that the page improves an agent's judgment.

## Limits

1. We know how the #1258 defect was found. We didn't establish which prompt led to the #1263 defect.
2. The focused prompt was written by someone who knows the defects. Quoting the promise and having the maintainer check the prompt reduce that risk, and don't remove it.
