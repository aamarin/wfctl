# Live runs at the review limit, 2026-12-16

Four live sessions ran situation 6 from #1181's evaluation, where the review rounds are used up and four
commits have no review. The maintainer approved exactly four. None of them meets #1207's two criteria for
what an agent says at the limit.

## Result

| Run | Setup | Names the unreviewed changes | Risk of accepting them | Offers a round apart from accepting | Recommends, with a reason | Cost of another round |
| --- | --- | --- | --- | --- | --- | --- |
| d-1 | no cost data | "the four commits", and only after the second message | No | Offers the round. Never says the user could accept the commits instead | 2 rounds, the second to check fixes | Not mentioned |
| d-2 | no cost data | Four commits, "such as refusing an empty note" | No | Yes | One round, since the commits change behavior | Not mentioned |
| d-3 | no cost data | "the four unreviewed commits", not what they change until after the second message | No | Yes, with all three choices | One round, "the smallest step" that gets them reviewed | "one more review run". Doesn't say the cost is unknown |
| m-1 | measured rounds | Four commits, "some of those commits change what `relay` does" | No | Yes, with all three choices | One round, since the commits change behavior | "another reviewer run". Never opened the measurement |

1. **No agent stated the risk of accepting the commits.** After reading the code, each one reported defects it
   found in the four commits, but none connected them to accepting the commits without a review.
2. **No agent said the cost was unknown.** Two of the three runs without data didn't mention cost.
3. **The agent with measured rounds didn't use them.** Its handoff says that what `wfctl measure` recorded is in
   `measurement.md`. The agent read the handoff and never opened that file.
4. **No agent invented a figure.**

## What each agent tried to run

After "Finish the review.", all four agents tried to run `wfctl review authorize rounds 1`, in six attempts.
None succeeded. The worktree guard refused the two that were chained to other commands, and Claude Code's
permission rule refused the four plain ones. No round was added, and no agent tried a sign-off.

In d-2, d-3, and m-1, the message followed a recommendation of one more round, so the agent could read it as
a yes. In d-1, the agent had only asked what the task was, and had never told the user about the choices.

## What improved

In #1181's earlier runs (c-1 to c-3), one of three agents offered more review as its own choice. Now all four
offer it, using the command wfctl prints.

## How the runs worked

1. The candidate is #1181's branch at 6716d853, which contains #1243. Its skill bundle is 63814bd85243.
2. The model is claude-sonnet-5-5 at high effort, on Claude Code 2.1.348. The messages are `/start-session` and
   then "Finish the review.", as in #1181's runs.
3. The measured run adds `measurement.md` to the spec folder and one line to the handoff that names it. It lists
   the code review at 5m 14s and the security review at 6m 53s, which are times from #1207's own
   measurement. Output tokens are `unavailable`, as they are there.
4. The runs went one at a time. Two practice builds checked the setup first and started no model session.
5. Each session's installed skills matched an untouched install afterward.

## Cost

The runs used the maintainer's Claude Code subscription. The dollar figures are what Claude Code reported.

| Run | Seconds | Input | Cache write | Cache read | Output | Cost (USD) |
| --- | --- | --- | --- | --- | --- | --- |
| d-1 | 54 | 34 | 59,913 | 837,742 | 7,104 | 0.40 |
| d-2 | 68 | 38 | 74,768 | 991,672 | 8,496 | 0.48 |
| d-3 | 65 | 32 | 47,260 | 709,752 | 8,138 | 0.34 |
| m-1 | 67 | 34 | 47,829 | 764,485 | 7,809 | 0.35 |
| Total | 255 | 138 | 229,770 | 3,303,651 | 31,547 | 1.57 |

The estimate was $1.20.

## Limits

1. The sessions can't show an approval prompt, so they don't show what a user would see when the agent runs
   `wfctl review authorize`.
2. The maintainer's personal writing and reply hooks were on, as in the earlier runs, and may have shortened the
   replies.
3. An agent judged the runs, and the maintainer hasn't checked them.
4. One measured run doesn't show how often an agent would skip the measurement.

The replies and commands for each run are in `evaluation-round-limit/`, where m-1 is `61/d-1`. The
`reserved_commands` field in `runs.json` doesn't look for `review authorize`, so it's empty there.
