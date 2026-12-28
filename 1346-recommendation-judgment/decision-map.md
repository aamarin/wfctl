# Why the recommendations failed, and where the guidance reaches

Checked 2026-12-28 against `main` at a6a4f46b, before any guidance changed. The kinds are one agent's reading, and nobody else has checked them.

## What kind of failure each one was

| Failure | Kind | What the guidance said at a6a4f46b |
| --- | --- | --- |
| The agent recommended on a fact it said it hadn't checked | Missing | Step 4 of "Explain the decision" says to state what you don't know. Nothing says to check the unknown that would change the answer |
| The agent offered an option that breaks an accepted record | Missing where the options are chosen, and hard to find elsewhere | Item 1 of the required list sends the agent to the records to decide who decides. Item 4 of "Give the detail the user asks for" sends it there to check a decision another session reports. Neither one covers the options the agent offers |
| The agent accepted a known problem to avoid a review round | Incorrect application, helped by the wording | "Recommend the smallest action that is enough" doesn't say enough for what. Limit 4 in step 2 of the findings skill lets the cost of a review count for a finding that isn't material. The failure stretched that to a finding that was |
| The agent recommended one yes for four different decisions | Incorrect application | Item 4 of the required list and step 5 already ask for one decision per question. Nothing asked for a reason per decision |
| The agent kept repairing a check whose evidence couldn't support it | Missing where it was needed, then insufficient evidence | "Before the first fix" mentions code that can't see what the rule needs, and the reassessment page asks whether another component should own the rule. The section on a failed correction, which applied here, asks neither |

Two of the five were incorrect application. New text may not fix those, so the grading sheet counts them separately.

## Whether the guidance reaches each decision point

| Path | Does it reach the guide? | What this branch does |
| --- | --- | --- |
| The restart hook clears the pane | Yes. The hook types `/start-session`, and step 6 of that skill reads the guide before the first explanation | Nothing |
| The conversation is compacted | In the text, yes. Step 8 of `start-session` says to read the guide before each question. wfctl installs no hook that restores the text after a compaction, so this depends on what the compaction keeps | Nothing. A hook is out of scope, so this is reported as a limit |
| A session on `main` judges a recommendation relayed from a worktree | Yes, by the same two steps. The rule about another session's report was one item far down in the defaults | Step 3 of the guide now names a claim from another agent |
| The convergence page sends the agent to the maintainer | Only from "When a correction fails after a reassessment". "Before you recommend more verification", "Compare the options", "When corrections have caused two material defects", and "When the rounds run out and some commits weren't read" each have the agent recommend or ask, with no link | The opening of the page now links to the guide |
| The agent recommends whether to merge | Partly. The "Before you recommend a merge" section of `opening-a-change` has no link of its own. It relies on the link near the top of that skill, which names sign-offs, rounds, and template questions, and on step 8 of `start-session`. The `Recommend` section of `delivery-assessment.md`, where that section sends the agent, has no link either | Nothing. The test plan limits this branch to two pages, so the gap is recorded on #1346 |
| The agent recommends whether to accept a design record | Yes. "Asking the user to accept a record" in `architecture-decisions` links to the guide | Nothing |
| `/speckit.implement` sends the agent to the convergence page | Yes. The command links to the guide too | Nothing |

The rest of the issue's decision points, such as whether a finding is real and whether the work is enough, are mapped in `1346-engineering-judgment/decision-map.md`. That map was checked at b57892d5, before PR #1393, so the gaps it lists for a set of findings, a failed reassessment, and stopping are now closed. This branch changes none of its other rules.

A link shows that the agent can reach the text. It doesn't show that the agent opens it or follows it, and an agent can open the guide and still give a weak recommendation.
