# Delivery record: #1182, PR #1225

Written 2026-12-15 after the merge. `measurement.md`, `measurement.json`, and `measurement-records.jsonl` beside this file hold the figures, collected at 21:36Z. `correction-history.md` has the corrections by rule, with token totals from an earlier collection at the same commit.

## What was delivered

| Item | Value | Evidence |
| --- | --- | --- |
| Merged | 2026-12-15T21:34:36Z, merge commit ba90360e | measured |
| Final reviewed commit | 01dc47a9, the last commit on the branch | measured |
| Review coverage | Security and code each list all 55 commits across their six runs | measured |
| Last full verify | passed at 01dc47a9, 20:48Z, on committed code | measured |
| CI on the PR | passed at 01dc47a9 | measured |
| CI on the merge commit | passed at ba90360e, 21:48Z. Lint, wheel, tag, and both test jobs passed, and the release note job was skipped. CI was still running when the figures were collected at 21:36Z, and this row was updated on 2026-12-16 | measured |

## Reviewer settings

| Setting | Value | Evidence |
| --- | --- | --- |
| Reviewers | 3 Claude reviewers in each of security and code, for all six runs | measured |
| Requested model | Opus, for all 36 reviewers | measured |
| Observed model | Opus 5.5, for all 36 | inferred, by matching each agent's start to a run's time window |
| Trunk setting | 2 Claude and 2 Codex reviewers in each group | measured |
| Local overrides | 3 Claude instead of 2 and the Opus model (branch), and Codex dropped (clone) | measured |
| Review skills | `reviewing-security` and `code-review` | measured |

The code and security reviewers used about 460,635 output tokens, inferred the same way. `wfctl measure` reports tokens per run and each run's observed model as unavailable.

## Skill version

The final skill bundle is d9ebfe79, installed from the branch's working copy at 19:45Z with wfctl 0.32.0. Runs 005 and 006 of both groups used it. Earlier runs used other bundles, since the branch changed its own skills, and the plan reviews used bf70ee55. Review runs 004 and 006 recorded wfctl 0.33.0 as the running version. Comparing rounds on this branch therefore compares more than one method.

## Figures

1. **Measured:** 1,235,301 output tokens, 1,174 calls, 12 code and security runs, 3 plan review passes, and 1 sign-off by a person. Verify ran 18 times, and 17 passed.
2. **Inferred:** 628,927 output tokens on review, 379,762 on correction, 44,698 on planning, and 20,052 on implementation. No record names the stage of a call.
3. **Unattributed:** 161,862 output tokens, 13%. Most came after the last review.
4. **Missing:** decisions for plan review passes 1 and 2, since the recorder didn't exist yet. The testing review pass isn't detected (#1238), so its round counts in the totals and has no row of its own. Active effort and the split of context use are also missing. None of these is zero.

The totals include the acceptance assessment, the issue updates, and part of this final step. Work after 21:36Z isn't counted.

The PR body says 58 calls ran on Sonnet 5.5, from the first walkthrough. The records show 139, from 14 agents: 58 at 04:33Z and 81 at 16:35Z. All of them ran outside the code and security review windows.

## Exceptions

1. The maintainer signed off once, at 60275299. Run 004 of each group later covered those commits too.
2. The maintainer authorized runs 004, 005, and 006 of each group one round at a time.
3. The maintainer accepted the test order for case C29 after a fault run showed that its assertion detects the missing permission.
4. The maintainer accepted leaving line 63 of `plan.md` as it is (#1231 item 9).
5. The plan walkthrough was skipped, since it needs a person and auto-approve was on.
6. The plan and testing reviews didn't read the final FR-011 or the last change to `1182-round-records-follow-report`.
7. Neither context moved a boundary, and design-method needed no software design pass. The reasons are in `exceptions/`.

## Open obligations

| Issue | What is left |
| --- | --- |
| #1237 | Refuse damaged rounds, and unchanged files that pass as fixes |
| #1231 | Seven follow-ups in the recorder and its tests, including times stored in whole seconds |
| #1226 | Add two cases to the threat model, and decide whether wfctl refuses a table in a folder it pushes |
| #1189 | Label work after a testing review. Waits on #1237 items 1 and 2 and #1231 item 2 |
| #1238 | Detect testing reviews that measurement misses |
| #1187 | Show finding counts in the text report, and correct the `distinct` total and the `verified` wording |
| #1190 | Close the remaining plan review gaps |
| #1224 | Count every plan review toward the limit, and count a corrected report once |
| #1227 | Clarify two unclear spots in `/plan-review` |
| #1221 | Fix the code review reader's handling of nested code blocks, which predates this branch |
| #100 | Decide whether an undecided finding holds the pipeline |

A recorded correction isn't a verified resolution. `applied` means the agent recorded a fix, and `fixed` means a later review's report said so. PR-034 and TR-025 are recorded as applied, and their reports still list them as open.
