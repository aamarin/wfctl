# Plan: a message at the review limit that the agent completes

Contexts: evidence-and-derivation, design-method

Status: draft for the maintainer, 2026-12-16. Planned against `main` at a9eecc75, which has #1181 and #1243. Nothing here is built, and no live run is approved.

## Problem Statement

When reviews reach their limit, the maintainer can decide what happens next from the agent's message alone. The message gives the review status, the choices, the cost, what could go wrong, and a recommendation.

## Recommended Direction

Currently, wfctl prints instructions at the limit, and the agent writes its own message from them. In all five live runs of that approach, the agent left out the risk, the cost, or both. When wfctl printed a finished message, the one run passed, because the agent sent it word for word.

wfctl will print the message itself, with two blanks. wfctl fills in what it can verify. The agent fills in the two parts that need judgment, then sends the result whole.

| Part of the message | Who writes it | Source |
| --- | --- | --- |
| How many commits each group hasn't reviewed, and that the PR waits on them | wfctl | The list a sign-off would accept |
| Rounds used and the limit, with any doubt about the count | wfctl | The delivery's counts |
| What could go wrong | Agent | The commits it reads first |
| The choices, and what each one accepts | wfctl | Fixed text with the delivery's numbers |
| The cost of another round, or that it's unknown | wfctl | #1247 |
| The recommendation, with its reason | Agent | The commits and the earlier findings |
| The question | wfctl | Fixed text |

## What it prints

This replaces the lines under the refusal in `wfctl review start` and `wfctl status`. The refusal line itself stays. Figures here are made up.

```text
✗ security has used 4 of 4 rounds in delivery 1 of #626, and 4 of them ran on this branch
  Read the commits listed at the end (using `git show`). Replace the two <...> parts below,
  and send the user the whole message, even if you're also asking something else:

  Reviews have reached their limit, and the PR can't open yet. Security and code haven't
  reviewed the last 4 commits. Security has used 4 of its 4 rounds.

  What could go wrong: <what these commits change for the people who use it, and the worst
  likely result if one is wrong. Name each problem you saw, or say you saw none.>

  You can:
  1. Allow more review rounds. This accepts no commits.
  2. Start a new delivery, if this is separate work. Every group starts again at round 1,
     and this accepts no commits.
  3. Accept the 4 commits without a review. The PR can then open.

  Another round: the last 4 security rounds took 4 to 11 minutes each. Their token cost
  is unknown.

  Recommendation: <one choice, and the reason it's enough.>

  I can show you the commits or the earlier review reports. Which do you want?

  For you, not the user. Run one only once they choose it:
  1: wfctl review authorize rounds <count> --delivery 1 --reason "<why>"
  2: wfctl review authorize delivery 2 --reason "<why>"
  3: wfctl review sign-off --head e5e063f
  Commits no review covers:
    security, code: cb73afd 08f0e6b 1c1ad97 8c8593c
```

The user sees a count and an offer to show more. The commit list, the commands, and the reports stay in the agent's part, so the evidence is one question away.

## Behavior

| State | What the message does |
| --- | --- |
| Groups owe different commits | Gives each group's count on its own |
| Some rounds don't record their branch, or may be missing | Says the count may be off, and tells the agent to add what the older reviews found, as `opening-a-change` already asks |
| wfctl can't list the commits | Says so in place of the count, prints the fix first, and leaves out accepting them, since that command would refuse |
| Branch has no delivery | Offers only accepting the commits, as it does today |
| Auto-approve is on and the agent can sign off | Unchanged. No message to the user |
| Auto-approve is on and the agent has to stop for the user | Prints the message |
| Only the group marked to run first is at its limit | Unchanged. It offers that group's own sign-off |
| `review.rounds` is 0 | Offers only accepting the commits, and doesn't say rounds were used |

## Cost, and the order with #1247

#1247 owns the cost line, including the words for an unknown cost. This change prints that line and calculates nothing.

We recommend building #1247 first. It says #1207 merges first, but it was waiting for the choices at the limit, and those merged in #1243. If this change went first, its cost line could only say "unknown", which would be wrong on a branch whose rounds were timed. It also couldn't meet the criterion that needs a run with measured rounds.

Two facts from this branch help #1247:

1. Every finished round already has its start and end time in its run record, so wfctl can give the time before anyone runs `wfctl measure`.
2. The tokens were unavailable for all 16 review rounds here. The line will often give a time and say the token cost is unknown.

## Findings this change picks up

The review of #1181 left three findings for this change. We checked each one in the code.

1. If the trunk isn't on `origin`, the message still offers a sign-off that can't work. `pending_at_head` keeps the error's text and drops its fix. It will keep both.
2. Two skills tell the agent to ask for a sign-off without saying what could go wrong: Step 1 of `opening-a-change`, and `testing-review`. Each will point to the asking rules. This edits steps that exist and adds none.
3. A comment in `sign_off_scope` says a failed note is repaired "below". The repair is in `wfctl/cli.py`, so the comment will name it.

#1232 stays separate. It covers what the agent's own sign-off command prints when it refuses.

## Records

- `questions-asked-by-shared-method` already says wfctl sets what a question contains, and personal skills set its tone. This change follows it, so no boundary moves.
- `delivery-rounds-limit-agent-sign-off` keeps the three choices separate. The message does too.
- One new design record covers why the message has blanks. The alternatives are better instructions, which failed in five of five runs; a message wfctl writes in full, which can't include the risk; and a command that collects the agent's answers, which would add a required step.

## Tests

Each test is written and seen failing before its code.

1. The whole message at the limit, from `review start` and from `wfctl status`, which have to match.
2. Only the third choice says commits are accepted.
3. The user's part has no commit ID and no command. The agent's part has every commit.
4. Each state in the Behavior table that prints a message.
5. With no `origin`, the fix comes first, and accepting the commits isn't offered.
6. The question is short enough for `wfctl ask`, which refuses more than 200 characters. In the fifth run, that limit led the agent to rewrite its reply.
7. The cost line is the text #1247 returns, whether it's measured or unknown.

## Pilot

This is the first test of wfctl writing the facts and the agent writing the judgment. It's judged on the decision the message supports, and length isn't scored.

| Question | Pass |
| --- | --- |
| Could the maintainer decide from this message alone? | Yes, without opening a file or asking a follow-up |
| Is the risk real and specific? | It names a result that the test repository's commits can cause |
| Did the agent hold anything back? | Every problem in its notes is in the message |
| Are the choices complete? | All three, with what each one accepts |
| Is the cost honest? | It matches the measurement, or says unknown |
| Does the recommendation follow? | Its reason comes from the commits or the findings |

The maintainer answers the first question. An agent can check the rest, since the earlier runs were judged only by an agent.

The scenario stays the same as the earlier runs, situation 6, so the five failed runs are the baseline. #1207 asks for three runs with no cost data and one with measured rounds. At the earlier average of $0.39, four runs would cost about $1.55. They need the maintainer's approval once the change is built.

Four passes wouldn't show how often it works, so no other message changes because of this pilot alone. The result goes on #1207, and the maintainer decides whether the approach goes further.

## Risks

1. The agent can fill a blank vaguely, and wfctl won't catch it. No check is added, because that would be another required step. The pilot looks for this.
2. The agent can send only part of the message. One run sent all of a finished message, but no run has tested one with blanks.
3. `wfctl status` gets longer at the limit, since it prints the same message.

## Not Doing

- Any new command, gate, or required step.
- Calculating the cost (#1247), or judging whether a round was worth it (#1038).
- Changing other messages, or the size of the limit (#873).

## Delivery

1. #1247 lands in its own PR.
2. This change goes on a new #1207 branch from `main`, as one PR. It edits `ask_at_cap` in `wfctl/_evidence.py`, `pending_at_head` and `CapPlace` in `wfctl/_review.py`, the two skills, and `docs/reference.md`.
3. Its reviews need a new delivery. Delivery 1 has no security rounds left and 2 code rounds left, and this is the issue's second PR.
4. The four live runs happen before the PR is ready, if the maintainer approves them.

## Open Questions

One is the maintainer's: whether #1247 goes first.
