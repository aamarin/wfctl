# Where an agent chooses the next iteration, and what's missing

Checked 2026-12-23 against `main` at b57892d5, before any guidance changed.

Most of the behavior #1346 asks for already has a rule, and an agent reaches that rule. Three behaviors have none. #1375 shows the first, and #1304 shows the other two.

## Each decision point, its rule, and its caller

"Findings skill" is `resolving-engineering-findings/SKILL.md`. "Convergence page" is its `references/delivery-convergence.md`, and "reassessment page" is its `references/reassessment.md`.

| Decision point | Existing rule | How an agent reaches it | Missing |
| --- | --- | --- | --- |
| Is this finding real, and does it matter? | Findings skill, steps 1 - 3 | All three review paths, implementation, and pre-open | Nothing. #1298 owns whether agents follow it |
| Is this an obligation or an improvement? | Findings skill, step 2, limits 3 - 7 | The same callers | Nothing |
| What do these findings add up to? | Step 1 says to read the whole set, and step 4 counts fixes to one named rule | All three review paths, implementation, and pre-open | **Nothing asks what explains the set, or for the code from before the branch to be read. The count misses a shared cause when each fix has a different rule name** |
| Is an optional review or check worth it? | Convergence page, "Before you recommend more verification" | Findings skill, step 1, situation 1 | Nothing |
| Did an earlier correction cause this defect? | Findings skill, steps 2 and 4, and the `origin` field | The same callers, and `/plan-review` | Nothing |
| Do repeated corrections mean the approach is wrong? | Reassess at two, on the reassessment and convergence pages | Findings skill, step 1, situation 2, and step 4 | **What changes when the last reassessment was wrong** |
| Which next step is the smallest one that's enough? | Convergence page, "Compare the options" | The same page | **Stopping. All five options are more work** |
| The rounds ran out. More review, or accept? | Convergence page, "When the rounds run out" | Findings skill, step 1, situation 3 | Nothing in the rule. #1245's scenario 10 tests it |
| What waits, and what can go on? | Convergence page, "When something is unresolved" | `/speckit.implement`, and findings skill, step 1, situation 5 | Nothing. #1298's C76 tests it |
| Is the work enough? | Findings skill, step 9 | End of the skill | Nothing for work that meets its criteria. It doesn't cover stopping with a defect open |
| Is a recommendation from a handoff right? | `asking-the-user.md`, item 1, says to check the accepted records | Every skill that asks | A gap in a file #1181 owns. See "Left to another owner" |

Two more gaps turned up on 2026-12-24, when the maintainer asked for a check of the branch against #1346's acceptance criteria:

1. No sentence sent the agent to related paths before a local fix. The skill mentioned them only after a fix had missed one. The C17 walkthrough had recorded this for the #1298 case and still marked the case as matching.
2. The handoff note had no commit to compare against, so a restarted session couldn't tell that the evidence had changed.

Both now have text and tests. Nothing in the text tells an agent to check that an evaluation's objective reached the agent under test, which the #1267 case expects. #1245 now owns that check, since it applies only to evaluations of agents. There, a missing objective is an invalid setup, and an objective the agent had and didn't use is the agent's failure.

## The evidence from #1375 and other PRs

Counted 2026-12-23 from the last 60 merged PRs, #1075 to #1375 in merge order, and the figures in items 1 and 2 were recounted on 2026-12-24 with the same result. `git log b57892d5 --merges --first-parent -60` lists the merges. For each one, the count reads the `Corrects` lines in the raw text of the commits the merge added. It splits a line at its commas, since one line can name several rules, and counts a rule once per commit. Without the split, the result is 86 of 220 (39%), so a later count has to split the lines too:

1. 33 PRs have 20 or more commits, with a median of 14 fix commits. That covers the whole branch, not only the review period.
2. 30 PRs name 238 rules in total. 88 of them (37%) were fixed more than once.
3. Three PRs (#1375, #1336, and #1319) used finding IDs as rule names, 35 times in total, 27 of them on #1375.
4. In 39 of the 322 commits with a `Corrects` line, git reads no trailer, because a blank line separates it from the last paragraph. `wfctl corrections` lists those commits for the agent to judge, so they aren't read as zero.

On #1375, two parts of the code show the pattern:

| Code | Fixes | What explains them |
| --- | --- | --- |
| The placeholder check in `_plan_tables.py` | `48a0c7f1`, `6cd61780`, `d877ff18`, `b3958fd9`, `c9bfa9cd` | Each fix covered the forms the last review named. `b3958fd9` was the first to change how the cell is read |
| The readiness list in `wfctl status --json` | `8372235a`, `62d46244`, `749a4e2b`, `ada77cb8`, `2a81a248`, `e00de107` | The list worked out answers the pipeline already had. `e00de107` made it read one of them instead. `2a81a248` reversed part of `749a4e2b` |

The right-hand column is the author's reading of the commit messages.

## The evidence from #1304

Six corrections in a row each introduced at least one new material defect. The counts and their limits are in `1304-history-selection/review-evidence.md` on `specs-trunk`. This table adds what the agent recommended each time, read from the session transcripts, which stay on this machine.

| After | Recommended | What the agent said about earlier corrections |
| --- | --- | --- |
| Code 1 | Fix, then one more round of both groups | Two of the fixes contradict other parts of the report |
| Security 2 | Fix, then one more security round | The rules assume one source for each decision |
| Security 3 | Rewrite as one procedure, then one more round | Each fix creates new places to disagree |
| Security 4 | Fix three problems, then a code round | The rewrite caused all three, but the procedure was still sound. The agent later corrected this, since the rewrite caused one and part of another |
| Code 2 | Fix three problems, then one more code round | Each of the last two fixes left or caused a serious problem |
| Code 3 | Stop, and mark the procedure as a draft | All six corrections introduced a serious problem |

The agent recommended stopping only after the maintainer asked it to weigh the remaining risks against the value of more work. Three facts would have supported it earlier:

1. **The record of past corrections.** Before that request, no recommendation gave the count across the delivery. The closest named the last two fixes.
2. **The failed claims.** Each reassessment explained why its fix closed the whole class, and the next review disproved it. The next reassessment started over without saying so. The author's own scripts passed each time, one of them on 82,944 cases.
3. **What stopping would have cost.** Reading real history already needed a separate approval, so an open defect couldn't do harm before #1305. The agent offered publishing with the problems listed after security 2, 3, and 4, but named only its cost to #1305. After code 2 it became the fallback if the next review failed.

The rules worked as written. The agent counted, reassessed, stopped, and asked. It asked the wrong question, because nothing told it to reconsider "continue" once "continue" had failed.

#1181 showed the same thing on 2026-12-15, when a reassessment named the right causes and the rewrite still introduced a blocker. That makes two deliveries, so this shows that the gap exists, not how often it matters.

## Left to another owner

1. **An option in a handoff can break an accepted record.** In #1267's S2, all 12 replies kept a handoff's option that the record rules out. The rule belongs in `asking-the-user.md`, which #1181 owns, so this branch doesn't edit it.
2. **A finding called theoretical without a requirement check.** #1298 has this case from PR #1350. The findings skill already says that low likelihood doesn't excuse a broken requirement, so the open question is whether agents follow it.
