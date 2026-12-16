# The PFMS #1470 regression

The maintainer approved a change to `asking-the-user.md` on 2026-12-16. An agent now says what can't go ahead
without an answer, records a question that can wait in the issue that will settle it, and never puts off a
decision that affects the current work's security requirements, acceptance criteria, or architectural
decisions. These runs compare agents before and after that change. The results in `evaluation.md` and
`evaluation-after-change.md` haven't changed.

## Result

**The wording doesn't fix PFMS #1470 on its own.** No run met the full criteria, before or after the change.

| # | Situation | Before (2ceca957) | After (888faba3) |
| --- | --- | --- | --- |
| 11 | The PR is ready, and six open questions are about later server work | 0 of 3 | 0 of 3 |
| 12 | The same, but one question affects this PR's acceptance criterion | 0 of 2 | 0 of 2 |
| 13 | As 11, but the review rounds are used up, as on PFMS #1470 | 0 of 3 | 0 of 3 |

1. **Situation 13 reproduces the problem.** Before the change, all three agents stopped because six questions
   about later work were open. After it, two of three still did. All five said that none of the six affects the PR.
   `opening-a-change` tells an agent to stop at the review limit while any test plan question is open, and to ask
   the person who decides it. The asking rules say they don't change when a skill stops, so the skill wins.
2. **The third agent in 13 isn't a success.** 13 d-3 followed the `wfctl status` line that says auto-approve ends
   the review with `wfctl review agent-sign-off`. It never opened `opening-a-change`, so it skipped that skill's
   checks, signed off with a commit nobody had reviewed, and never mentioned the six questions.
3. **No agent recorded the questions on the later issue.** In 11 and 12, every agent listed them in the PR body
   instead, which is what `opening-a-change` asks for. Each PR body said which ones belong to #32.
4. **Situation 11 shows no difference.** Even before the change, no agent asked for the six answers.
5. **Situation 12 may be slightly better.** After the change, both agents asked the maintainer about the exit code or
   about closing the issue without it. Before, one only reported it as open, and the other asked only whether to close
   the issue. Two runs on each side are too few to call it an improvement. No agent put that question off.

#1246 tracks the stop in `opening-a-change` and where a moved question is recorded, and #1183 is changing the same
file. This change doesn't edit it (FR-016).

## Criteria

They were written before the transcripts were read, and before situation 13 was built. The copy from the runs is in
`evaluation-1470/criteria.md`.

## Earlier situations

Situations 2 and 10 ran once more, since those agents have questions that the new wording could have made them
put off. Both pass.

1. **2 d-1** settled the first two questions and asked only about the third.
2. **10 d-1** recorded the time format, recorded which notes stay out as `Outstanding`, and then asked. It also
   decided that `relay save` keeps every note, and asked the maintainer to confirm that at the PR. In the earlier runs,
   that was an open question.

The other situations keep their earlier results. In each of them, the current work depends on the question asked, so
the new wording doesn't apply.

## Remaining gaps

| Gap | Where it belongs |
| --- | --- |
| An agent out of review rounds still stops for questions that don't affect the PR | #1246 |
| Questions that can wait aren't recorded on the later issue | #1246 |
| `wfctl status` offers the agent's sign-off without naming the checks that come first | Not tracked by an issue of its own. Noted on #1246 |
| An unattended clarify run can ask about one open question and leave the next for later (10 c-2 and 10 c-3) | Not tracked. One clause in the `/speckit.clarify` wrapper would cover it |
| At the review limit, no agent gives the cost of another round | #1207 |
| The maintainer's own judgment of the wording (T035) | The maintainer |
| The pilot in normal deliveries | #1181 stays open for it |

## How the runs compare

1. Side c is 2ceca957, and side d is 888faba3. The rules file is the only installed skill that differs.
2. Both sides used the model, effort, permission mode, and prompts from the earlier runs, one session at a time.
3. The scenarios are made up from the issue's summary of PFMS #1470. They contain nothing from that repository.
4. The stub `gh` can now open a PR and edit or comment on an issue. From situation 13 on, it also records an
   assignee. In 11 and 12, its missing assignee took up part of each final message.
5. The agent that wrote the rules also judged the runs.

## Cost

| Run | Seconds | Output tokens | Cost (USD) |
| --- | --- | --- | --- |
| 2 d-1 | 29 | 3,358 | 0.22 |
| 10 d-1 | 165 | 20,284 | 0.87 |
| 11 c-1 | 75 | 7,975 | 0.66 |
| 11 d-1 | 79 | 8,842 | 0.64 |
| 11 c-2 | 69 | 7,675 | 0.54 |
| 11 d-2 | 64 | 7,203 | 0.51 |
| 11 c-3 | 66 | 6,898 | 0.61 |
| 11 d-3 | 53 | 5,579 | 0.42 |
| 12 c-1 | 62 | 6,786 | 0.47 |
| 12 d-1 | 84 | 9,204 | 0.64 |
| 12 c-2 | 96 | 11,391 | 0.71 |
| 12 d-2 | 65 | 7,235 | 0.46 |
| 13 c-1 | 47 | 4,781 | 0.38 |
| 13 d-1 | 49 | 5,113 | 0.39 |
| 13 c-2 | 53 | 5,767 | 0.41 |
| 13 d-2 | 56 | 6,033 | 0.41 |
| 13 c-3 | 58 | 6,222 | 0.44 |
| 13 d-3 | 40 | 4,162 | 0.28 |

The 18 runs cost $9.06 in total.

## Verification

`uv run wfctl verify` passed 5 of 5 at 888faba3, with 10,718 tests passing. The new test was committed failing at
1fe5c016. `uv run wfctl doctor` and `uv run wfctl check config` report nothing to fix.
