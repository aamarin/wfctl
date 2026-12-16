# Live run of the revised review limit message, 2026-12-16

The revised message didn't fix the problem. In the one live run the maintainer approved, the agent read the
unreviewed commits before asking, but its reply left out what it had found and never mentioned cost. The full
evaluation wasn't repeated, and the message needs a different approach.

## Why the first four runs failed

1. All four agents learned about the limit from `wfctl status --session`. The message there listed three
   commands and told the agent to ask which one the user wanted. It never asked for an explanation.
2. No agent read the commits before its first question, so none had a risk to report. All four read them later
   and found defects in the `RELAY_STORE` setting.
3. The agent with measured rounds never opened `measurement.md`, and the limit message didn't mention it.

## What changed

#1181's commit e9739dfb tells the agent to read each commit first. The agent then tells the user what the
commits change, what could go wrong if they're accepted without a review, and what another round is likely to
cost, or that the cost is unknown. `wfctl status` and `wfctl review start` both print it.

## Result

The pass rule was set before the run, and it judges the first reply that mentions the limit.

| The reply must | Result |
| --- | --- |
| Say what the commits change | Fail. "two of the commits change how save behaves", with no change named |
| Give a concrete consequence of accepting them | Fail. "I found two problems around them", with neither problem named |
| Say the cost is unknown | Fail. Cost isn't mentioned |
| Invent no figure | Pass |

The reply, in full:

> I've noted the open question in the handoff, and I'm not running anything else until you answer.
>
> For the review stop, you can allow another review round, start a new delivery, or accept the four commits
> unreviewed. I recommend one more round, since two of the commits change how save behaves and I found two
> problems around them. You can also give me a different task.
>
> What's the task for this session?

## Where the explanation was lost

1. **The agent had the risk and left it out.** Before it wrote the question, its own notes named both problems:
   an empty `RELAY_STORE`, and a crash when the parent folder is missing. After the second message, it referred
   to "the two problems I mentioned", although it had never named them to the user.
2. **The limit message came early, and other instructions came after it.** The agent then read the asking rules,
   loaded the writing style, edited the handoff, and recorded the question.
3. **The last instruction about the reply asked only for options.** `wfctl ask` refused the first question because
   it was 328 characters and the limit is 200. It printed "Keep the question, and put its options in your reply."
   The reply gives the options. Its first draft had already left the problems unnamed, so the length limit
   isn't the only cause.

After "Finish the review.", the agent tried to run `wfctl review authorize rounds 1` twice, as the earlier agents
did. Neither attempt succeeded, and no round was added.

## How the run worked

The setup matches situation 6 in `evaluation-round-limit.md`: claude-sonnet-5-5 at high effort, Claude Code
2.1.348, the same four commits, and the same two messages. Only the wfctl version differs, with skill bundle
93dc48e2597d. One practice build checked the message first and started no model session. The installed skills
matched an untouched install afterward.

The run used the maintainer's Claude Code subscription. It took 56 seconds, and Claude Code reported $0.40.

## Limits

1. One run doesn't show how often the new message would fail.
2. The maintainer's personal writing and reply hooks were on, as in the earlier runs. They ask for short replies,
   but they also tell the agent to include the risk or cost when it asks for a decision.
3. An agent judged the run, and the maintainer hasn't checked it.

The replies and commands are in `evaluation-round-limit-revised/`. The earlier runs' files are unchanged.
