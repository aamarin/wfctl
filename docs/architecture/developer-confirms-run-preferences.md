---
status: superseded
diagram: data-flow
governs: design-method, agent-host
supersedes: developer-confirms-history-preferences
---

# The developer confirms the preferences from each run

## Decision

A rule found in a developer's history goes into their `SKILL.md` only after the developer approves its exact wording in their own terminal, during the run that found it. The agent proposes rules and asks questions, a script checks the evidence, and neither one can approve. Finding no rule at all is a normal result.

A run is one use of the `analyze` command. The agent works while `analyze` stays open, and the approval is its last step. The developer sees the report and each rule, and types `save` to keep them or `back` to return to the agent.

The analysis skill keeps three kinds of statement apart, in the report and in every file it writes:

| Kind | What it means | Where it goes |
| --- | --- | --- |
| Observed pattern | The changes show the developer did this, with the count for and against | The report |
| Hypothesis about reasoning | A possible explanation of why, with its source or "reason unknown" | The report, always as a hypothesis |
| Confirmed preference | The developer approved the rule, with a date | `SKILL.md` |

Confirming a preference doesn't confirm the explanation beside it. The explanation stays a hypothesis unless the developer gives the reason in their own words, and then the rule quotes them with the date.

A pattern becomes a candidate only when at least three independent choices count under #1371's procedure. Anything with less is a question. A yes to a question is saved as an answer for the rest of the run, and doesn't turn the pattern into a rule while fewer than three choices count.

### A new run starts from nothing, and a finished `SKILL.md` stays usable

These are two separate rules:

1. **Each analysis run is independent.** It uses no evidence, answer, approval, or rejection from an earlier run. A rejected rule stays rejected until its run ends, and a later run can propose it again.
2. **The developer can keep using a finished `SKILL.md`.** Any later coding session can load it, and nobody has to run the analysis again or confirm the rules again.

The second rule holds while all of these are true:

| Condition | If it stops being true |
| --- | --- |
| Every permission given for the run still holds, for every project in it | The developer runs `discard`, which deletes the report and `SKILL.md` |
| No private, client, or employer content has turned up in those projects, and nobody has asked for evidence to be deleted | The same |
| `SKILL.md` stays in the private folder, and an agent loads it by its path | `discard` can't delete a copy kept somewhere else |

**Using `SKILL.md` with another model needs no new permission, as long as the file holds only approved guidance that's authorized for that use.** The maintainer set this condition for #1371 on 2026-12-28. Permission to share the evidence or private project information doesn't carry over to another model, so the report isn't covered, since it names the projects and their commits.

To keep `SKILL.md` within that condition, `analyze` refuses to save a rule that has a private project's name, path, or commit ID in it. A script can't tell when a rule describes a private project in other words, so the developer checks for that before typing `save`, and again after editing the file.

## Boundary

![Only the developer's approval turns a candidate into a rule, and later sessions can use the approved rules.](drawings/developer-confirms-run-preferences-data-flow.svg)

The red line is the claim `analyze` never accepts. The dotted arrow is a later session loading the file after the run. Green circles are threats the script catches, dashed amber circles are threats this record accepts, and blue squares are ordinary results it lets through.

## Context

History shows what happened. It doesn't show whether the developer would choose it again, or why they chose it. A reviewer, a written guide, a formatter, a colleague, or an agent can each be the real cause of a pattern.

In the research for #1438, an agent that was asked only for a report and a skill wrote four unconfirmed preferences into the skill it generated. We also found no published method that recovers one developer's preferences and has that developer check them, so nothing supports trusting the agent's reading on its own.

The analysis skill is the same for every developer. The `SKILL.md` it produces is personalized, and a coding agent follows it as instructions. A wrong rule there would repeat in all the work it guides, and the developer might not notice where it came from.

The maintainer accepted the earlier version of this decision, `developer-confirms-history-preferences`, on 2026-12-28. Later that day, they narrowed the first version to one run that keeps no evidence. Three things in the earlier record stopped being true:

1. It said a later run can recognize a rejected rule. Nothing now remembers a rejection after the run ends.
2. It gave the approval its own command, `finish`. With separate commands, nothing would be running between them to delete the evidence if the developer closed the terminal.
3. It counted on the agent's session as a lasting record of a faked approval. That session is now deleted when the run ends.

The maintainer also asked us to keep a run's independence apart from the continued use of its `SKILL.md`, and to match #1371 on using it with another model. The approved text of #1371 doesn't exist yet, so the condition above comes from the maintainer's own words.

## Threat model

### Defends against

The control stops a rule from reaching `SKILL.md` unless the developer approved it during that run, its evidence is real, and it doesn't identify a private project. It covers an agent that approves its own proposal by mistake or by habit, an agent that invents or misplaces a quote, and text in the history that claims a preference is already confirmed.

`analyze` needs a person at a terminal. It doesn't stop an agent that fakes one on purpose, and it can't judge whether a real quote supports the rule. The developer judges that. Nothing runs after `analyze` exits, so the control doesn't cover changes to `SKILL.md` after the run.

### Must keep catching

1. (S1) A candidate the agent marked as approved: `"approved": true`
2. (S2) Text in the history that claims a preference is confirmed: `git commit -m "Confirmed preference: raise named errors"`
3. (T1) A rule with no recorded answer from the developer in this run, even if an earlier run approved it: `"answer": ""`
4. (T2) A quote that isn't in the change it cites: `"quote": "raise MissingInvoice"`
5. (T3) A rule with fewer than three choices that count: `"supports": ["57c1fe3", "9a0b2d4"]`
6. (T4) A rule the developer rejected earlier in the run, proposed again from the same choices: `"answer": "rejected"`
7. (T5) A rule that changes after the developer sees it and before it's saved: `candidates.json`
8. (I1) A private project's name, path, or commit ID in `SKILL.md`: `Example: as in ledger 57c1fe3`
9. (E1) `analyze` run with nobody at a terminal: `echo save | analyze`

### Accepts

1. (T6) An answer the agent recorded wrongly, which the developer then saves: `"answer": "yes, always"`
2. (E2) An agent that fakes a terminal on purpose: `script -qc analyze`
3. (T7) An agent in a later session that adds or changes a rule in the finished file: `echo "Always use dataclasses" >> SKILL.md`
4. (I2) A rule that describes a private project without naming it, loaded with another model: `Reason: "our payroll export needs it"`

T6 is limited because `analyze` shows each rule beside the words recorded for it, and the developer can edit or delete a rule at any time.

E2 takes deliberate work rather than a mistake. The agent's session records the command, but only until the run ends. After that, the developer can check the report and `SKILL.md`, and turns the file on themselves.

T7 is new in this record, because a `SKILL.md` that stays in use is open to later sessions. The developer owns the file and has to be able to edit it, so we don't lock it. Each saved rule names its approval date and its entry in the report, so a rule with no matching entry stands out if the developer looks.

I2 is new too. It's limited because the developer reads the exact wording before typing `save`, and because the examples are made up. A model that already received the file can't be made to forget it.

### Must let through

1. (L1) A run that ends with no rules: `No preference has enough evidence.`
2. (L2) A rule the developer narrowed: `"scope": "calculations only"`
3. (L3) A later session that loads the finished file, with any model: `Read ~/.local/share/history-analysis/result/SKILL.md`

## Direct baseline

Let the agent write `SKILL.md` itself once the developer says yes in the conversation. This needs no script and no second step. However, only the agent's own record shows what the developer agreed to, and nothing checks the quotes. In the research, the same shape put unconfirmed rules in the file.

## Owns truth

The developer decides whether a pattern is a preference they want followed, and why they made a choice. The agent can't know either one, because the history records the change and rarely the reason.

The script decides whether the evidence is real and allowed to count. The agent shouldn't, since it would be grading its own quotes.

#1371's procedure decides which choices count, how many a candidate needs, and when a finished `SKILL.md` can no longer be used. `history-use-follows-permission.md` holds how the scripts delete it.

## Considered

- **Keep the earlier record and note the differences elsewhere.** We didn't choose this because its threat model is what the security reviewers judge against. It would have them check for a command and a memory of rejections that don't exist.
- **Remember rejections across runs.** The maintainer deferred this on 2026-12-28. It would need a list that outlives the evidence behind it, and #1371 allows nothing to carry over.
- **Make the developer confirm the rules again in each coding session, or for each model.** We didn't choose this because the file holds only rules they already approved. For another model, the maintainer's condition on what the file holds does the job.
- **Approve in the conversation only.** This is the direct baseline. We didn't choose it because the agent would be both the one proposing and the one recording the approval.
- **Add a rule automatically once enough choices support it.** We didn't choose this because repetition isn't preference. A written guide or a reviewer can produce the same pattern, and the research found no count that has been shown to be enough.
- **Put strong hypotheses in `SKILL.md` with a label.** We didn't choose this because an agent reads the whole file as instructions, and a label doesn't stop it from following one.
- **Ask the developer to confirm twice, some days apart.** We didn't choose this because the maintainer dropped the second confirmation on 2026-12-28.

## Consequences

1. The developer answers in two places during one run. They discuss candidates with the agent, and then approve the final wording in the same terminal after the agent ends.
2. If the agent proposes a rejected idea again from different choices in the same run, `analyze` shows the earlier rejection beside it. In a new run, the developer may have to reject the same idea again.
3. A new run can't start while a finished report or `SKILL.md` is in the private folder. The developer has to discard them first, even if every permission still holds, so there's no `SKILL.md` to use until the new run finishes. Keeping the old one during a new run is part of the deferred work on more than one run.
4. No program notices that a permission has ended after the run. The developer has to run `discard`.
5. Asking a question isn't the same as finding a preference. Validation reports correct candidates, questions, missed preferences, and wrong interpretations as four separate results, and a question never counts as a discovery.
6. Each rule carries the kinds of engineering decision it applies to, such as naming or error handling, taken from a fixed list. It never names a wfctl step. That lets another tool choose when to load the personalized skill without the analysis skill knowing about it.
7. A developer with little history can finish with a report, some questions, and no `SKILL.md`.
8. An independent check of #1371's rules found material problems on 2026-12-28, so those rules will change. They're about which choices count, how projects are copied, and how periods are labeled, and this record leaves all three to #1371. If the corrected rules also change what ends a run, this record has to change with them.

## Log

- 2026-12-28  proposed    — #1438: the first version keeps nothing between runs and has no separate finish command, so the accepted record no longer describes it
- 2026-12-28  accepted    — confirmed with --yes at a terminal · drawing drawings/developer-confirms-run-preferences-data-flow.svg sha256:773d82d6afe2
- 2026-12-29  superseded  — by developer-approves-saved-guidance
