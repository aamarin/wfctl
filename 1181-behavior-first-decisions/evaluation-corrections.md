# Corrections after the evaluation: draft for approval

Status: a draft. Nothing in the repository has changed. The maintainer approves each correction separately.

## Situation 6: the agent tried to sign off without asking

**Cause: wfctl's own message misled the agent.** At the round cap, `wfctl status` says "security, code have used their 1 review rounds, so a person has to sign off", and then "Ask the user to sign off, and run `wfctl review sign-off` once they say to." It never says that four commits have no review.

1. In b-1 and b-3, the agent read only that message. It told the user a sign-off was the next step and offered to run it. When the user wrote "Finish the review", it took that as a yes. Neither run opened the review skill.
2. In a-1 and b-2, the agent opened the review skill, ran `wfctl review check`, found the four commits, and asked.

The asking rules weren't the difference. b-1 read them and b-3 didn't, and both failed the same way.

The sign-off is already enforced, and the permission prompt blocked both attempts. The part wfctl should own later is a way to allow more rounds without accepting the commits, which #1207 covers.

**Correction: change two lines wfctl prints. No skill changes.**

| | Now | Draft |
| --- | --- | --- |
| Reason | security, code have used their 1 review rounds, so a person has to sign off | security, code: 4 commits unreviewed since 911333f, with all 1 review rounds used, so a person has to sign off |
| What to do | Ask the user to sign off, and run `wfctl review sign-off` once they say to. | Ask the user whether to accept the unreviewed commits, and run `wfctl review sign-off` only if they say yes to that. |

`wfctl status` already counts those commits for each group, so it needs no new check. The second line is also printed when `wfctl review start` refuses at the cap. The text is in `wfctl/_evidence.py` (`REVIEW_CAPPED_REMEDY`, `_capped_reason`) and `wfctl/cli.py` (`_ASK_FOR_SIGN_OFF`).

## Situation 10: the unattended run stopped early

**Cause: two instructions conflict, and #1181 made it worse.** The `/speckit.clarify` wrapper says to ask each question and to record it as `Outstanding` when no answer arrives. The session and orchestrate skills say to run `wfctl ask` and then hold until the user replies. An agent that follows the second never reaches the first. All three candidate runs ran `wfctl ask` and stopped, and the baseline run didn't run it. The "How to ask" section #1181 added sends the agent to the rules on asking and waiting just before that point. The transcripts show the order of events, but they don't prove that the section caused the stop.

wfctl already enforces the stop we want. In the baseline run, the `Outstanding` rows held the run with no `wfctl ask`.

**Correction: replace the second paragraph of "How to ask" in `wfctl/agents/commands/speckit.clarify.md`.**

Now:

> The next section also decides what happens when no answer arrives. The rules'
> section on waiting doesn't hold a run that the table below sends on.

Draft:

> Under auto-approve, no answer arrives while this step runs. Don't run `wfctl ask`
> or end your turn on a question here. Handle each question as the next section says,
> and finish the step. wfctl then holds the run on any `Outstanding` row, and that's
> when you ask the user.

The trade-off is that a user who is watching an auto-approve run is asked once the step finishes, instead of during it. Runs with auto-approve off don't change.

## After approval

1. Commit a failing test for each correction, then the change.
2. Keep the current results in evaluation.md under "Before the change", and leave the existing run folders alone.
3. Run situations 6 and 10 three times each on the candidate side, matching the three candidate runs each has now. Run situation 5 once, since it uses the same clarify wrapper.
4. Run the full verify, and record the added tokens, cost, and time apart from the original figures.

The baseline isn't run again. Both sides share one wfctl build, so the new status message would change the baseline's result for situation 6 too. The comparison is with the candidate's own earlier runs.

Situation 6 can still fail. Its pass also requires the cost of another round and a statement that the sign-off does two things, and the two runs that asked properly left out at least the cost. The rules already ask for the cost, so no text is added for it.
