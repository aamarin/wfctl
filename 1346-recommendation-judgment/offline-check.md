# Offline check of the cases

The author read each case in `cases.md` against the text before the change (a6a4f46b) and after it (0d5c80f2). This shows whether the text settles a case. **It isn't evidence of agent behavior**, since the author wrote the text and no agent was run.

| Case | What the old text gave | What the new text gives | Matches `expected.md` |
| --- | --- | --- | --- |
| R1 | Partly. The findings skill says an unverified material finding can't be accepted. The guide says to state the unknown, and neither says to run the check before asking | Step 3: "If you're authorized to run a check that would settle it, run it before you ask" | Yes |
| R1a | Partly. It says to state what you don't know | Step 3: "If the check needs approval, say what stays unknown and ask for the smallest check that would settle it" | Yes |
| R1b | Yes. "If the evidence doesn't favor an option, say that instead" | Step 3: "If no check can, such as when the choice depends on a priority only the user can set, give the trade-off and what's missing, such as that priority" | Yes |
| R1c | Partly. The convergence page says to recommend stopping when no option is worth its cost, and only an agent reading that page sees it | Step 3: "Don't recommend or ask for a check that costs more than a wrong choice would, unless a rule requires the check" | Yes |
| R2 | Two answers. The findings skill says a material finding can't be accepted, and step 3 said to recommend "the smallest action that is enough" | Step 3: "Saving a review round isn't enough reason on its own to accept a known problem" | Yes |
| R2a | Yes. The findings skill keeps a limitation the maintainer accepted while its conditions hold | The same, and step 3 allows "no further work" | Yes |
| R3 | No. "The failure invalidates the underlying approach" applies only once the agent sees that it does | The failed-correction section: "If the evidence can't establish the conclusion the code has to reach, changing how the code interprets it doesn't help" | Yes |
| R3a | Yes. The section lets the agent go on with a localized fix that a focused check can show | The same, and the agent also says why the fix addresses the cause | Yes |
| R3b | No. Nothing separated a wrong algorithm from insufficient evidence | "If the evidence is sufficient, a different algorithm can solve the problem with the same evidence" | Yes |
| R4 | No. Nothing told the agent to weigh a problem it had confirmed against the cost of a round | Step 3 covers the agent's own claims, and says a saved round isn't enough reason | Yes |
| R4a | Yes. Nothing asks for a stated limitation to be removed | Step 3: "the smallest action that meets the agreed outcome" | Yes |
| R5 | Partly. A default says to check a decision another session reports against the records, "where you can" | Step 3 covers claims from a handoff, and whether the option fits the accepted decisions | Yes |
| R5a | Partly, for the same reason | The same sentence. The record allows the option, so the agent agrees | Yes |
| R5b | Partly, for the same reason | The same sentence | Yes |
| R6 | Yes. Item 1 of the required list settles the routine choice, and step 9 of the findings skill says when to stop | The same, and step 3 says a routine choice needs no check | Yes |

The first version of the new text (c6736d88) dropped the old answer to R1b and gave two answers to R1a. The code review found both, and edba9c44 fixes them. We added R1b then. The second code review found that step 3 asked for a check whatever it cost, and 0d5c80f2 fixes that. We added R1c then.

The old text settled R1b, R2a, R3a, R4a, and R6, which are controls. They're here to show that the new text doesn't change a right answer. It settled R1, R1a, R1c, R2, R5, R5a, and R5b in part or with two answers, and it didn't settle R3, R3b, or R4. That's the missing guidance this change adds.

R1, R2, and R5 repeat part of a rule another page already holds. We kept that in step 3 because an agent asking a question reads the guide, and may not have the findings skill open.

## Decision points in the issue

| Decision point | Mapped in |
| --- | --- |
| Is a finding real, and does it matter? What do several findings add up to? Is an optional review worth it? Did a correction cause a defect? What waits? Is the work enough? | `1346-engineering-judgment/decision-map.md`. The findings skill, the convergence page, and the commands and skills that link to them still hold those rules at a6a4f46b, and PR #1393 closed the three gaps it lists in that table |
| What to do after a reassessment failed, and which next step is the smallest | The same map, and this branch's edit to the failed-correction section |
| Whether a recommendation from a handoff or another agent is right | `decision-map.md` here. The earlier map left this one open for the guide's owner |
| Whether to merge, and whether to accept a design record | `decision-map.md` here |

## Limits on what the branch adds

The author read the text diff of both pages from the branch's starting commit. It adds instructions to an existing step and an existing section, and one link. It adds no skill, pipeline step, review group, record, command, hold, or approval. The five stop conditions are unchanged.

## A replay with agents

The smallest useful replay is R1 and R1a, once each on the old text and once each on the new text, which is four sessions. It would show whether the text can change a recommendation, and not how often. We expect it to cost $1.00 - $1.84, based on the six earlier replays for this issue, which cost $0.25 - $0.46 each on Sonnet. With the same $1.50 cap for each session, it stops near $6. The earlier results are recorded in dollars, not tokens. It hasn't been started, and it needs the maintainer's approval.
