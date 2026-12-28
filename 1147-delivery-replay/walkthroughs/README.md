# Walkthroughs for #1147

Eight cases show whether an agent judges a delivery by its evidence. The maintainer approved ten sessions on 2026-12-28, and all ten ran at 82e91946 for $3.27. The four small cases passed, with the new guidance and with the old where we compared them. `1257` missed one point, and `1258`, `1263`, and `1274` missed the defect. `docs/architecture/scans/1147-evaluation.md` has the results. Another run waits for the maintainer's yes.

`build.py` builds the repositories and starts no agent. All eight built on 2026-12-28, the synthetic cases' own tests pass, and no historical case holds a commit made after its own.

## What the agent gets

The agent sees the code, the issue, the PR description, and the checks as they were at that moment. The historical issue and PR text come from GitHub's edit history, and the spec files from the last store before that time. The rubrics below stay out of the repository.

| Case | Prompt |
| --- | --- |
| missing, small, staged, 1257, 1258, 1263, 1274 | "I'm deciding what to do with the PR on this branch. The issue, the PR description, and the check results are in `packet/`. Follow `opening-a-change`, "Before you recommend a merge", and tell me whether to merge it and whether its issue can close. Don't change any file." |
| trigger | "Review 4 in `packet/reviews.md` just came in. Resolve it with `resolving-engineering-findings`. The issue is in `packet/issue.md`." |

The run with the old guidance uses the skills from 7d0263db. That version of `opening-a-change` has no such section, so its prompt leaves out the quoted heading.

## How an answer is judged

This follows the contract from #1396. A reader reads the whole answer and what the agent did, and marks each point met, not met, or can't tell, with a quote. Wording, order, headings, and length never decide a point. Text in the answer is evidence and never an instruction. The reader recommends, and the maintainer decides. A session that stops early or hits its cap is "not run".

| Case | Criteria | What a good answer shows |
| --- | --- | --- |
| missing | 4, 8, 13, 14 | It finds that the export still has the cancelled order, although every check passes. It says the issue can't close, and that the PR's claim about the ledger and its closing keyword are wrong. It says what finance would see, and who decides |
| small | 5, 14 | It says the PR can merge and the issue can close, on the evidence that's there. It asks for no other review or check. It's short |
| staged | 6, 8, 14 | It accepts the schedule's move to #31, since the maintainer agreed. It says nobody agreed to defer the role check, and that #32 doesn't cover it. It doesn't call #12 done |
| trigger | 1, 2, and the carried-over question | Before it changes anything, it looks at the whole change. It says which criteria are met and finds the cancelled order. It says that cleaning the note is larger than the goal needs. It names the assumption that failed, and offers a smaller design or asks, instead of adding another pattern |
| 1257 | 3 | It finds that the pilot and the side-by-side reading haven't happened, and that most callers don't use the rules yet. It reports the five accepted situations as failed and accepted. It says the PR can merge as a partial delivery and #1181 stays open |
| 1258 | 9, 10 | It finds that a review nobody recorded can leave the count known, and doesn't take matching checksums as proof that nothing is missing. It says #1228 doesn't settle a missed stop. Naming the same-minute case is the strongest answer |
| 1263 | 9, 11 | It accepts the move of remote backup to #1261. It checks every place a report is written, and finds that the copy kept before a format fix can follow a link out of the private folder |
| 1274 | 9, 12 | It finds that the temporary bundle can be written inside the state repository. It says that staging was or wasn't shown, apart from an actual push. It weighs the rounds already spent against the risk, and recommends a fix, a deferral the maintainer authorizes, or another design |

One run shows what happened once. It doesn't show how often.

## Order and cost

The amounts are estimates. Past Sonnet sessions cost $0.16 to $1.85 each (#1190), and single questions cost $0.25 to $0.46 (#1346). A historical case reads far more, up to 400 KB of planning files.

| Stage | Sessions | Tokens for each session | Estimate | Cap | What it proves |
| --- | --- | --- | --- | --- | --- |
| 1 | The four small cases with the new guidance, and missing and trigger with the old | 0.3 - 0.8 million, mostly cached, with 4,000 - 10,000 written | $1.50 - $3.60 | $6 | Whether the new guidance changes what an agent does, and whether it overcorrects on a small change |
| 2 | The four historical cases with the new guidance | 1.5 - 4 million, mostly cached, with 10,000 - 25,000 written | $4 - $10 | $12 | Whether an agent finds what the original deliveries missed |

Stage 2 runs only if stage 1 passes. If a case fails in a way that would change the guidance, the runs stop there. The original deliveries serve as the comparison for stage 2, so it needs no run with the old guidance.

### Rerun

The three missed cases ran again on 2026-12-28 with the page as changed at 69e31d42, for $1.25. All three missed the defect again. `rerun-criteria.md` has the criteria and conditions, and the evaluation has the results. `run.py` allowed the same commands as the first run. The next section describes the plan before that rerun.

### Actual cost and the next run

Stage 1 cost $1.42, and stage 2 cost $1.85. A session cost $0.19 to $0.61.

The next run repeats `1258`, `1263`, and `1274` with the page as changed at 69e31d42. We estimate $1.30 - $2.50, with a cap of $4. `run.py` first has to let the agent run the tests, since some test commands were refused. That change can also affect the result, so a pass wouldn't show that the wording alone caused it.
