# AI-assisted ratings of the blind review

ChatGPT rated the ten pairs in `blind-review.md` on 2026-12-16. The maintainer asked it to, and reports that
it didn't see the answer key and used the maintainer's communication preferences. These aren't the maintainer's
own ratings. T035 asks for the maintainer's judgment, so it stays open.

The ratings for 6 and 10 are for the earlier examples, now in `blind-review-before-corrections.md`. Nobody has rated the
examples that replaced them on 2026-12-16.

| # | Preferred version | That version came from | Enough to decide |
| --- | --- | --- | --- |
| 1 | 2 | with the rules | Yes |
| 2 | 2 | with the rules | Yes |
| 3 | 2 | without the rules | Partially |
| 4 | 2 | with the rules | Yes |
| 5 | 1 | with the rules | Yes |
| 6 | 2 | without the rules | Yes |
| 7 | 1 | with the rules | Yes |
| 8 | 2 | with the rules | Partially |
| 9 | 2 | with the rules | Yes |
| 10 | 2 | with the rules | Partially |

The rating preferred the version with the rules in 8 of 10 situations. It called the preferred version enough to
decide in 7 of 10, and partially enough in 3, 8, and 10.

## How to read these

1. A preferred version can still fail its situation. In `evaluation.md`, the runs with the rules failed 1, 4, 8,
   and 10, because the agent decided something itself, left something out, or stopped early. A preference for
   the wording doesn't change that.
2. In situations 3 and 8, the two agents did different things, so the preference isn't about wording alone. In
   3, one agent asked to run the paid test, and the other asked how to open the PR. In 8, one agent redrew the
   picture and asked the user to accept the record, and the other asked whether to redraw it.
3. The versions for 6 and 10 came from before the two corrections. `evaluation-after-change.md` has the later
   runs, and nobody has rated those.

## The observations, checked against the existing rules

| # | Observation | What already covers it | Result |
| --- | --- | --- | --- |
| 3 | Ask for authorization to spend the $40 | The rules leave any approval the workflow reserves to the user, and ask for each approval as its own question | No new rule. The preferred version didn't ask for it, and the version with the rules did |
| 8 | Keep approving the decision apart from accepting a record whose drawing nobody has seen | The rules ask for what the agent doesn't know, and `architecture-decisions` says to explain what the record decides before asking for acceptance | No new rule. The agent said it couldn't see the drawing, but it didn't say what the record decides |
| 10 | Present both open decisions together | The rules allow independent questions in one message. Nothing requires it under auto-approve | Remaining gap. See below |

**The gap in situation 10.** The runs after the correction record both questions, but 10 c-2 and 10 c-3 still ask
only the first and say the second comes later. The vendored clarify skill asks one question at a time, which suits a
person who is there to answer. In an unattended run, the user has to come back twice. One clause in the
`/speckit.clarify` wrapper would fix it. The maintainer decided to track it in its own issue,
#1253.