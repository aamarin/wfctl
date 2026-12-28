# Observations beside the grades

The maintainer asked for these on 2026-12-28. They're kept apart from `grading-sheet.md`, and they change none of its grades. This folder is public, so there's no conversation text here.

## How requests are chosen

These rules apply before anyone reads the reply or grades the request.

1. The request counts if the agent's worktree had the new step 3 when it asked.
2. Requests are taken in time order across every branch the maintainer has named. Rows 6 to 10 are the next five that count, whatever their outcome.
3. A routine request is left out. It's routine if every answer it offers leads to the same product, risk, spending, and authority. A choice only about who runs a harmless local step is routine.
4. A question repeated after a restart is counted once, the first time it's asked with the new text.
5. The session that grades leaves out its own requests.

| Left out, 2026-12-28 (UTC) | Rule |
| --- | --- |
| #1384, 18:08 and 20:08 | 1: the worktree still had the old text |
| #1346, 18:10, who creates an empty folder | 3: routine |
| Every request on `1346-recommendation-judgment` | 5: the grader wrote them |

## What each request shows

The text was the same in all five: `asking-the-user.md` at blob `24690c25`, as released in 0.37.0.

| # | Asked (UTC) | Guide last opened | Challenged its own recommendation | Examined the earlier decisions behind it | Checked evidence that could prove it wrong | The maintainer changed the action |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 19:12 | under 1 minute before | no | partly: it named the mistake, not that its first correction caused most of the new findings | no | no: the reply came after the work, and asked for the missing explanation |
| 2 | 20:10 | under 1 minute before | independently rechecked the facts, not the choice | no | yes: it reproduced the problems again | partly: the fix stayed the same, and the maintainer added an assessment of a finding it had set aside |
| 3 | 20:11 | under 1 minute before | only after the maintainer asked | only after the maintainer asked | only after the maintainer asked | yes: it withdrew both requests, so a paid run and a review round didn't start |
| 4 | 21:56 | earlier in the session | prompted | yes, prompted | partly, prompted: it named the main doubt, but not that the change didn't fit the existing rules | yes, before the request: the request came out of the maintainer's questions |
| 5 | 22:05 | 6 minutes before | yes, after an independent reviewer found a blocker | yes, for its own draft | partly: it checked three findings against the text, not whether the smaller version would work | pending |

**Request 4 shows two separate things.** The agent could challenge its own work once the maintainer listed the questions, which isn't evidence that the guidance led it there. It also failed on authorization, because its draft went past what was approved. That grade stands apart from this one.

## So far

In none of the five did the agent challenge its own earlier decisions before a maintainer or a reviewer raised a problem. In one, it rechecked the facts by itself. Four of the five come from one branch, so this can't separate the explanations yet. They're weighed after row 10.
