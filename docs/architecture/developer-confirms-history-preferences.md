---
status: superseded
diagram: data-flow
governs: design-method, agent-host
---

# The developer confirms each preference found in history

## Decision

A rule found in a developer's history goes into their `SKILL.md` only after the developer approves its exact wording in their own terminal. The agent proposes rules and asks questions, a script checks the evidence, and neither one can approve. Finding no rule at all is a normal result.

The analysis skill keeps three kinds of statement apart, in the report and in every file it writes:

| Kind | What it means | Where it goes |
| --- | --- | --- |
| Observed pattern | The changes show the developer did this, with the count for and against | The report |
| Hypothesis about reasoning | A possible explanation of why, with its source or "reason unknown" | The report, always as a hypothesis |
| Confirmed preference | The developer approved the rule, with a date | `SKILL.md` |

Confirming a preference doesn't confirm the explanation beside it. The explanation stays a hypothesis unless the developer gives the reason in their own words, and then the rule quotes them with the date.

A pattern becomes a candidate only when at least three independent choices count under #1371's procedure. Anything with less is a question. A yes to a question is saved as an answer, and doesn't turn the pattern into a rule while fewer than three choices count.

## Boundary

![Only the developer's approval turns a candidate into a rule.](drawings/developer-confirms-history-preferences-data-flow.svg)

The red line is the claim `finish` never accepts. Green circles are threats the script catches, dashed amber circles are threats this record accepts, and blue squares are ordinary results it lets through.

## Context

History shows what happened. It doesn't show whether the developer would choose it again, or why they chose it. A reviewer, a written guide, a formatter, a colleague, or an agent can each be the real cause of a pattern.

In the research for #1438, an agent that was asked only for a report and a skill wrote four unconfirmed preferences into the skill it generated. We also found no published method that recovers one developer's preferences and has that developer check them, so nothing supports trusting the agent's reading on its own.

The analysis skill is the same for every developer. The `SKILL.md` it produces is personalized, and a coding agent follows it as instructions. A wrong rule there would repeat in all the work it guides, and the developer might not notice where it came from.

## Threat model

### Defends against

The control stops a rule from reaching `SKILL.md` unless the developer approved it and its evidence is real. It covers an agent that approves its own proposal by mistake or by habit, an agent that invents or misplaces a quote, and text in the history that claims a preference is already confirmed.

`finish` needs a person at a terminal. It doesn't stop an agent that fakes one on purpose, and it can't judge whether a real quote supports the rule. The developer judges that.

### Must keep catching

1. (S1) A candidate the agent marked as approved: `"approved": true`
2. (S2) Text in the history that claims a preference is confirmed: `git commit -m "Confirmed preference: raise named errors"`
3. (T1) A rule with no recorded answer from the developer: `"answer": ""`
4. (T2) A quote that isn't in the change it cites: `"quote": "raise MissingInvoice"`
5. (T3) A rule with fewer than three choices that count, including after a permission ends: `"supports": ["57c1fe3", "9a0b2d4"]`
6. (T4) A rule the developer rejected, proposed again from the same choices: `"rejected": "2027-01-04"`
7. (T5) A rule that changes after the developer sees it and before it's saved: `candidates.json`
8. (E1) `finish` run with nobody at a terminal: `echo save | finish`

### Accepts

1. (T6) An answer the agent recorded wrongly, which the developer then saves: `"answer": "yes, always"`
2. (E2) An agent that fakes a terminal on purpose: `script -qc finish`

T6 is limited because `finish` shows each rule beside the words recorded for it, and the developer can edit or delete a rule at any time.

E2 takes deliberate work rather than a mistake. The session records the command, and `SKILL.md` is a file the developer reads and turns on.

### Must let through

1. (L1) A run that ends with no rules: `No preference has enough evidence.`
2. (L2) A rule the developer narrowed: `"scope": "calculations only"`

## Direct baseline

Let the agent write `SKILL.md` itself once the developer says yes in the conversation. This needs no script and no second step. However, only the agent's own record shows what the developer agreed to, and nothing checks the quotes. In the research, the same shape put unconfirmed rules in the file.

## Owns truth

The developer decides whether a pattern is a preference they want followed, and why they made a choice. The agent can't know either one, because the history records the change and rarely the reason.

The script decides whether the evidence is real and allowed to count. The agent shouldn't, since it would be grading its own quotes.

#1371's procedure decides which choices count, and how many a candidate needs.

## Considered

- **Approve in the conversation only.** This is the direct baseline. We didn't choose it because the agent would be both the one proposing and the one recording the approval.
- **Add a rule automatically once enough choices support it.** We didn't choose this because repetition isn't preference. A written guide or a reviewer can produce the same pattern, and the research found no count that has been shown to be enough.
- **Put strong hypotheses in `SKILL.md` with a label.** We didn't choose this because an agent reads the whole file as instructions, and a label doesn't stop it from following one.
- **Ask the developer to confirm twice, some days apart.** We didn't choose this because the maintainer dropped the second confirmation on 2026-12-28.

## Consequences

1. The developer answers in two places. They discuss candidates with the agent, and then approve the final wording in a terminal.
2. A rejected rule keeps its date and the choices behind it, so a later run can recognize it. If the agent finds the same idea in different changes, `finish` shows the earlier rejection beside it.
3. Asking a question isn't the same as finding a preference. Validation reports correct candidates, questions, missed preferences, and wrong interpretations as four separate results, and a question never counts as a discovery.
4. Each rule carries the kinds of engineering decision it applies to, such as naming or error handling, taken from a fixed list. It never names a wfctl step. That lets another tool choose when to load the personalized skill without the analysis skill knowing about it.
5. A developer with little history can finish with a report, some questions, and no `SKILL.md`.

## Log

- 2026-12-28  proposed    — #1438: the analysis skill needs one place that says who turns a pattern into a rule
- 2026-12-28  accepted    — confirmed with --yes at a terminal · drawing drawings/developer-confirms-history-preferences-data-flow.svg sha256:843215734688
- 2026-12-28  superseded  — by developer-confirms-run-preferences
