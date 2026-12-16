# Measurement context: 1181-behavior-first-decisions

PR #1257 merged on 2026-12-16, and #1181 stays open for the maintainer's blind comparison and the pilot. This file records what `measurement.md` doesn't say about how the work was reviewed and what is still open. The figures were collected at 2026-12-16T15:37:13Z, after the merge.

Each fact below is marked measured, inferred, or missing. A missing figure is unknown, and it doesn't mean zero.

## Final reviewed commit

- Measured: both review groups last reviewed `e9739dfb00bf4cc306f19a3a68b3ad7d852e1ae1`, which is also the head of the PR. The git notes on that commit name both groups, and the notes are on `origin`.
- Measured: the full `wfctl verify` passed at that commit, with 11,088 tests.
- Measured: the merge commit is `a9eecc75e11e3031a38dbe561c869575358197b0`, merged at 2026-12-16T15:34:00Z. Everything under `wfctl/agents` is identical in both commits.
- Missing: the result of CI on `main` for the merge commit. It was still running when this file was written.

## Reviewer setup

| Group | Skill | Trunk setting | What ran | Runs |
| --- | --- | --- | --- | --- |
| security | `reviewing-security` | 2 Claude, 2 Codex | 1 Claude | 3 |
| code | `code-review` | 2 Claude, 2 Codex | 1 Claude | 3 |

- Measured: each run record lists one Claude reviewer, and all 6 reports approved. The trunk's `wfctl.json` was blob `47c31662a48c32975004f716c5b8b31d0b94acc7`.
- Measured: the security group raised 1 finding, and it was fixed. The code group raised 13. Three were fixed, 9 were deferred to issues, and 1 was rejected with evidence.
- Measured: the plan had 5 review passes. The last one left 6 major and 5 minor findings.
- Reported, not measured: a local setting on the maintainer's machine lowered the count to one. The PR description says so.
- Inferred: the reviewers ran on `claude-opus-5-5`, since every recorded call on the branch used that model. The run records name only "claude".
- Missing: a review by a second reviewer or by another model in either group.
- Measured: on the PR, the Codex and CodeRabbit bots reviewed `740d7010`. Codex found nothing, and CodeRabbit left two comments. CodeRabbit reached its usage limit before it could review the later commits.

## wfctl and skill versions

- Measured: wfctl 0.32.0 ran the planning and all 5 plan reviews. wfctl 0.33.0 ran the code and security reviews and this measurement.
- Measured: the skills were reinstalled as the branch changed them, so the review runs used different bundles:

| Review runs | Skill bundle hash | Installed from |
| --- | --- | --- |
| Plan 1 to 5 | `459e0430cc127027ab687191609b8ee7218f7255c10385a85998d1e361287335` | `406ccb22` |
| Security 1 | `847b4069fb3faa02ea3467df37e4f2c71e2bcc6652f40f67be104d587a6d6f7e` | `888faba3` |
| Code 1, security 2, code 2 | `84fa4d6476d427b3f08129713206fecbca0de81e053a3b16ee43c19265f023de` | `b9239e96` |
| Security 3, code 3 | `63814bd85243eef1463c506fbf457ba33038c29fb897853c4f7ad30493b6eac9` | `5dfd9158` |

- Measured: the final bundle is `93dc48e2597dea334dbf874001399313d3cc9657488e605cee8a3bd0addb7798`, from `e9739dfb`. It was installed at 14:59Z, after the last review. The third runs used the bundle before it, which has an older version of `opening-a-change` Step 1.

## Exceptions the maintainer accepted

1. The plan edits were signed off without another full plan review. PR-005, PR-024, and PR-042 to PR-050 stay listed as open in `plan-review.md`, though `plan.md` carries their corrections.
2. Five evaluation situations (1, 3, 4, 6, and 8) are accepted as known limitations. Their results stay failed.
3. The PR shipped with one reviewer in each group, and the maintainer decided not to repeat the reviews for that reason alone.

Nobody signed off on unreviewed commits, and none was needed, since both groups reviewed the final commit. Auto-approve was on from 2026-12-15T14:56:54Z. The maintainer kept merging, accepting records, signing off, and waiving a review for themselves.

## Open obligations

| What is open | Issue |
| --- | --- |
| The maintainer's answers in `evaluation/blind-review.md` (T035, SC-003) | #1181 |
| The pilot in normal deliveries, including a session that restarts with a question open and an agent other than Claude Code | #1181, with measurements from #1038 and #1062 |
| At least 15 skills and commands that ask questions don't link to the rules. A text search found them, so each one still needs confirming | #1260 |
| At the review limit, the agent doesn't explain the risk or the cost. Three code review findings about that message are there too | #1207, with past cost in #1247 |
| An agent at the review limit stops for questions about later work, and the asking rules can be read two ways on when to ask | #1246 |
| An agent can sign off at the review limit without mentioning open questions, and two refusals don't explain what a sign-off accepts | #1059 and #1232 |
| An agent's own rule can pass as an approved requirement | #1255 |
| An unattended run can ask one open question at a time | #1253 |
| Each unanswered approval stays open after a reply | #1239 |
| The plan blames the asking rules for any early stop in situation 10 (TR-035) | #1230 |
| Session briefings repeat the handoff and a pending question | #434 |
| The live scenarios aren't regression tests yet | #1245 |
| Commits `16093663`, `740d7010`, and `e9739dfb` fix findings but have no `Corrects` trailer that git can read. They need judging by hand the next time `wfctl corrections` runs | None filed |

## What the measurement covers

- Measured: 906 model calls, 1,016,521 output tokens, and 6h 16m of agent time.
- Measured, with a limit: 7h 10m of agent effort is partial.
- Measured, with a limit: 17h 28m of waiting is an upper bound on a person's effort, since it includes reading and idle time.
- Measured: the totals include the work after the PR was ready, up to the cutoff. They leave out this file and the rest of the closeout.
- Inferred: the split of tokens by stage. No call was recorded against a stage, 97% of output tokens were placed by rule, and 25,552 tokens have no stage.
- Reported apart from the totals: the evaluation sessions ran on `claude-sonnet-5-5`, and `measurement.md` counts only `claude-opus-5-5` calls. The first 34 runs used 226,448 output tokens, and their dollar cost isn't in `evaluation.md`. The 7 runs after the corrections cost $3.68, and the 18 PFMS runs cost $9.06.
- Missing: the tokens each review run used, how long each plan review took, and the cost of fixing each finding.
- Missing: clarification exchanges, time to reach a decision, and whether the maintainer understood each question. The pilot has to observe these.
- Missing: how the context window was divided, and how long a person actively worked.

## Evidence kept only on the maintainer's machine

The raw session logs are in `~/.cache/relay-eval`, `~/.cache/relay-eval-after`, and `~/.cache/relay-eval-1470`. They aren't in the spec folder because they hold text from personal hooks. The shortened replies and commands for each run are in the evaluation folders here. Removing the worktree doesn't delete the raw logs, but clearing `~/.cache` does.
