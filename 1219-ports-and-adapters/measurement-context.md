# Measurement context: 1219-ports-and-adapters

PR #1223 merged on 2026-12-15 and closed #1219. This file records what `measurement.md` doesn't say about how the work was reviewed and what is still open. The figures were collected at 2026-12-15T21:36:10Z, after the merge.

Each fact below is marked measured, inferred, or missing. A missing figure is unknown, and it doesn't mean zero.

## Final reviewed commit

- Measured: both review groups last reviewed `190339edd6003ce8bf410f11adbf2ec8bb1b436d`, which is also the head of the PR. The git notes on that commit name both groups.
- Measured: the full `wfctl verify` passed at that commit, with 10,357 tests.
- Measured: the merge commit is `7f7694e71c240e6d321c95dfe8428ced5a1cec51`. The shipped `architecture-design/SKILL.md` is identical in both commits (blob `900879dc102cbc9a8695bf22e201aa3ec94cb3a2`).
- Measured: CI failed on `main` for the merge commit, on Python 3.13 only. One timing test, `test_a_long_line_of_spans_after_an_open_tag_reads_in_linear_time` in `tests/test_sections.py`, took 1.04 seconds against a limit of 1 second, and 10,346 tests passed. All required checks had passed on the PR, including Python 3.13.
- Inferred: the failure comes from a slow CI machine and not this change, which edits only a skill, its tests, two design files, and a release note. The rerun below supports this.
- Measured: the failed job was rerun on the same commit and passed at 2026-12-16T01:50Z, so CI on `main` is green for this merge. This line was added after the figures were collected.

## Reviewer settings

| Group | Skill | Trunk setting | What ran | Runs |
| --- | --- | --- | --- | --- |
| security | `reviewing-security` | 2 Claude, 2 Codex | 1 Claude | 2 |
| code | `code-review` | 2 Claude, 2 Codex | 1 Claude | 2 |

- Measured: a local override in this clone reduced both groups, and each run record lists it. The trunk's `wfctl.json` was blob `47c31662a48c32975004f716c5b8b31d0b94acc7`.
- Measured: all 4 reports approved. The code group raised 4 findings. Three were fixed, and one was rejected with evidence. The security group raised none.
- Measured: the plan had 3 review passes, and the last one found nothing.
- Inferred: the reviewers ran on `claude-opus-5-5`, since every recorded call on the branch used that model. The run records name only "claude".
- Missing: no Codex model reviewed this change. Codex's review on the PR also didn't run, because the account had reached its usage limit. CodeRabbit ran and had no actionable comments.

## Skill version

- Measured: wfctl 0.32.0 ran the work and the reviews. wfctl 0.33.0 ran this measurement.
- Measured: the skills were reinstalled 3 times as the branch changed them, so the two review runs used different bundles:

| Review run | Skill bundle hash | Installed from |
| --- | --- | --- |
| 1, both groups | `d24ffb589994ebff9ed69169768232c0a76f3324233920afd294d6381ff4516a` | `04cf3801` |
| 2, both groups | `0bef26e1909acd5503e04a8e3369c5176527ee54989c1378fb3e0bc218c78559` | `190339ed` |

## Exceptions

1. Each review group ran with 1 reviewer instead of the 4 the trunk sets.
2. Nobody signed off on a review, and none was needed, since both groups reviewed the final commit.
3. The branch recorded that no boundary moves in `design-method`. The reason is in `exceptions/design-method/boundary.md`.
4. Auto-approve was on from 2026-12-15T14:24:06Z, before the last plan review pass. The PR body lists the decisions the agent made under it.
5. `plan.md` still has the earlier wording of two sentences that the review fixes changed. The shipped skill has the final wording.
6. Two of #1219's acceptance criteria were verified another way. A review of the diff replaced a permanent test, and the marks in `design.md` replaced a scan file.

## Open obligations

| What is open | Issue |
| --- | --- |
| The design record `1219-boundary-guidance-in-steps` is still `proposed` on `main` | None filed |
| No agent has exercised the microkernel guidance. Only tests cover it | None filed |
| The walkthroughs used one agent per case, so how often agents follow the guidance, and whether it improves designs, is unknown | None filed for this skill. #1038 and #1062 cover evaluation in general |
| The timing test that failed CI on `main` allows only 1 second, so a slow machine can fail it again | None found |
| The release note is on `main` and waits for the release after v0.33.0 | None needed |
| The other work packages of the domain-driven design epic | #1096 |
| The choice of formal verification methods, which this guidance leaves out | #1079 |

#1219 also has no parent in the tracker, although it's the third work package of #1096.

## What the measurement covers

- Measured: 292 model calls, 288,706 output tokens, and 40 minutes of agent time.
- Measured, with a limit: 59m 58s of agent effort is a lower bound, since the wait before a subagent's first reply isn't recorded.
- Measured, with a limit: 8h 42m of waiting is an upper bound on a person's effort. About 5h 12m of it came after the merge, between the last reply at 16:24Z and the request for this measurement at 21:35Z.
- Measured, with a limit: the totals include 10 calls and 4,289 output tokens from the session after the PR was ready. The rest of that session, including the work on this file, came after the cutoff and isn't counted.
- Inferred: the split of tokens by stage. No call was recorded against a stage, 98% of output tokens were placed by rule, and 5,433 tokens have no stage.
- Missing from `measurement.md`: when the PR opened, because wfctl looks only for an open PR. GitHub gives 2026-12-15T15:34:33Z.
- Missing: the tokens each review run used, how long each plan review took, and the cost of fixing each finding.
- Missing: whether the second round of code, security, and plan findings came from earlier fixes.
- Missing: how the context window was divided, and how long a person actively worked.
