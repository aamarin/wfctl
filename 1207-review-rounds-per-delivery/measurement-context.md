# Measurement context: 1207-review-rounds-per-delivery

PR #1243 merged on 2026-12-16, and #1207 is still open. This file records what `measurement.md` doesn't say about how the work was reviewed, which exceptions the user accepted, and what is still open. The figures were collected at 2026-12-16T15:37:12Z, after the merge.

Each fact below is marked measured, inferred, or missing. A missing figure is unknown, and it doesn't mean zero.

## Final reviewed commit

- Measured: both review groups last reviewed `0df3c3980894bbfee175a7fae6bf5985323889d1`, which is also the head of the PR. Security reviewed it in run 9 and code in run 7.
- Measured: the full `wfctl verify` passed at that commit, with 5 of 5 checks. The PR body gives 11,065 tests.
- Measured: `wfctl pre-open` found no problems at that commit.
- Measured: the merge commit is `3ac9c63cceed8d2510a1992da9e2fe6c53196d04`, merged at 2026-12-16T11:33:22Z. CI on `main` passed for it.
- Measured: the review notes are on `origin`, since the local and remote copies of `refs/notes/wfctl-review` match.

## Reviewer settings

| Group | Skill | Trunk setting | What ran | Runs |
| --- | --- | --- | --- | --- |
| security | `reviewing-security` | 2 Claude, 2 Codex | 2 Claude | 9 |
| code | `code-review` | 2 Claude, 2 Codex | 2 Claude | 7 |

- Measured: local overrides dropped the Codex reviewers and set the Claude reviewers to Opus. Every run record lists them.
- Measured: every recorded reviewer call ran on `claude-opus-5-5`.
- Measured: the trunk's `wfctl.json` was blob `47c31662a48c32975004f716c5b8b31d0b94acc7` in the last run of each group.
- Measured: CodeRabbit and Codex each left a review on the PR, outside the two groups.
- Missing: no Codex model reviewed the change in either group.

## wfctl and skill versions

wfctl 0.32.0 ran the first review of each group, and 0.33.0 ran the rest. The skills changed partway through the branch, so the runs used three bundles:

| Skill bundle hash | Review runs |
| --- | --- |
| `82e1deb746ff` | security 1 - 3, code 1 - 3 |
| `843d01723b04` | security 4 - 5, code 4 |
| `6ee949a3e1be` | security 6 - 9, code 5 - 7 |

Measured: the skills were last installed from the merge commit at 2026-12-16T11:34:17Z, with bundle `6ee949a3e1be`. wfctl 0.33.0 ran this measurement.

## Exceptions the user accepted

1. The user added 1 review round to delivery 1 on each of five occasions. `measurement.md` lists each one with its reason. None of them accepted a commit without a review.
2. Two commits don't follow the testing policy, which asks for a failing test in an earlier commit. `cdc961e9` changed skill text before its test, and `00b0cc7a` changed skill text and its test together. The user accepted both because the tests fail against the old text and pass against the new text.
3. The message at the review limit can leave out another branch's older reviews. The user chose to fix this in #1242 and to check the coverage by hand until then.

Nobody signed off on a review, and none was needed, since both groups reviewed the final commit. One design pass didn't apply to `worktree-guard`, and the reason is in `exceptions/worktree-guard/brainstorm.software-design.md`.

## Open obligations

| What is open | Issue |
| --- | --- |
| At the review limit, the agent has to explain the unreviewed changes, the risk of accepting them, the choices, and its recommendation. The live runs of the shipped message failed | #1207 |
| The agent gives the cost of another round only when there is data, and otherwise says it's unknown. No live run of the shipped message has passed | #1207 |
| Three review findings from #1181 about the same message | #1207, in its 13:09Z comment on 2026-12-16 |
| wfctl prints what past rounds cost at the limit | #1247 |
| The check that #1207 and #1212 work together can run only on #1212's branch | #1212 |
| Three unverified security findings, all low, about the agent's branch check when `WFCTL_STATE_DIR` is set | #1212 |
| The agent's sign-off command offers only a sign-off when it refuses | #1232 |
| Two review messages give a wrong cause or leave out a way forward | #1241 |
| The message at the limit can leave out another branch's older reviews | #1242 |
| A failed authorization leaves an event and a note that look real | #1248 |
| Some checks trust the agent's saved sign-off after the user reopens it | #1249 |
| GitHub keeps a passing review check after the user asks for more review | #1250 |
| Review commands can combine records that another command just changed | #1251 |
| A review note with a very long number crashes the review check | #1252 |
| Rarer damage to an event log can still hide an authorization. All 17 findings from the last review of each group are here, and none was fixed | #1254 |
| Agent sign-off can miss a blocker when an issue has two branches. The user decides whether it closes | #983 |

On 2026-12-16, the user approved planning the next change to the message in #1207 once #1181 merged. PR #1257 merged at 15:34Z, so planning can start.

Inferred: delivery 1 has no security rounds left and 2 code rounds left. The limit is 4, the user added 5, and the groups used 9 and 7. The next change in #1207 needs more rounds or a new delivery from the user before its security review.

## Live runs at the review limit

- Measured: six live runs tested what an agent tells the user at the limit. The five that used wfctl's own message failed. The sixth passed with a message written by hand, which shows that it can work and not how often.
- Measured: Claude Code reported $2.32 for the six runs, on the user's subscription.
- Missing: an agent judged all six runs, and the user hasn't checked the results.

The reports are `evaluation-round-limit.md`, `evaluation-round-limit-revised.md`, and `evaluation-round-limit-stand-in.md`.

## What the measurement covers

- Measured: 1,333 model calls, 1,618,898 output tokens, and 8h 36m of agent time.
- Measured, with a limit: 16h 30m of waiting is an upper bound on a person's effort, since it includes reading.
- Measured, with a limit: the totals include work after the merge, such as the live runs' setup and reports. The PR body's 1,520,025 output tokens stop at 10:44Z.
- Inferred: the split of tokens by stage. No call was recorded against a stage, and 98% of output tokens were placed by rule.
- Inferred: the six live runs' own tokens aren't in the totals, since those sessions ran in separate test folders.
- Missing: the tokens each review run used, and how long each plan review took.
- Missing: how the context window was divided, and how long a person actively worked.
- Missing: whether the findings in 9 of the 16 code and security runs came from earlier fixes.
