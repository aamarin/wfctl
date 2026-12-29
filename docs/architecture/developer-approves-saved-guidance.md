---
status: superseded
diagram: data-flow
governs: design-method, agent-host
---

# The developer approves everything saved as guidance

## Decision

Nothing found in a developer's history goes into their `SKILL.md` until the developer approves its exact wording in their own terminal, during the run that found it. That covers each rule, and each description of how the developer thinks. The agent proposes and asks questions, a script checks the evidence, and neither one can approve. Finding nothing to save is a normal result.

The guidance helps coding agents write software that the developer can understand, maintain, debug, and extend on their own, even without AI. Old code is evidence of how they think, not a model for how to write code today.

A run is one use of the `analyze` command. The agent works while `analyze` stays open, and the approval is its last step. The developer sees the report, each rule, and each description, and types `save` to keep them or `back` to return to the agent.

The analysis skill keeps four kinds of statement apart, in the report and in every file it writes:

| Kind | What it means | Where it goes |
| --- | --- | --- |
| Observed pattern | The changes show the developer did this, with the count for and against | The report |
| Hypothesis about reasoning | A possible explanation of why, with its source or "reason unknown" | The report, always as a hypothesis |
| Confirmed preference | The developer approved the rule and said it still holds, with a date | `SKILL.md`, as a rule |
| The developer's own description | How the developer says they think, in wording they approved, with a date and the confirmed preferences it explains | `SKILL.md`, marked as their own statement |

**A rule needs three choices and a yes to "Does this still hold?"** A pattern becomes a candidate only when at least three independent choices count under #1371's procedure. Anything with less is a question. Before accepting a candidate, the developer says whether it still holds, and whether it came from the language, framework, or tools of the time. If it no longer holds, or they aren't sure about either answer, it stays in the report. If it came from an old tool and still holds, the rule is worded without that tool, so an agent can follow it in modern code.

**A description needs a rule to explain.** An explanation starts as a hypothesis, and confirming a preference doesn't confirm the explanation beside it. The developer can approve the explanation as their own description, in their own words if they prefer. It has to name at least one rule that's saved in the same run, and it can't name one that isn't. Neither file ever says that the history proved it.

### A new run starts from nothing, and a finished `SKILL.md` stays usable

These are two separate rules:

1. **Each analysis run is independent.** It uses no evidence, answer, approval, or rejection from an earlier run. A rejected rule stays rejected until its run ends, and a later run can propose it again. This is a limit of the first version, since remembering decisions across runs is deferred.
2. **The developer can keep using a finished `SKILL.md`.** Any later coding session can load it, and nobody has to run the analysis again or confirm anything again.

The second rule holds while all of these are true:

| Condition | If it stops being true |
| --- | --- |
| Every permission given for the run still holds, for every project in it | The developer runs `discard`, which deletes the report and `SKILL.md` |
| Nothing has turned up in those projects that is, or may be, private, another person's, a client's, or an employer's, and nobody has asked for evidence to be deleted | The same |
| Every choice that counted still should. For example, the developer hasn't found out that they copied the code, or that AI helped with the project before 2023 | The same |
| `SKILL.md` names no other person, client, or employer, and says nothing private about one or about a project | The same |
| `SKILL.md` stays in the private folder, and an agent loads it by its path | `discard` can't delete a copy kept somewhere else |

**Using `SKILL.md` with another model needs no new permission, as long as the file holds only approved guidance that's authorized for that use.** Permission to share the evidence or private project information doesn't carry over to another model, so the report isn't covered, since it names the projects and their commits.

To keep `SKILL.md` within those conditions, `analyze` refuses to save a rule or a description that has a private project's name, path, or commit ID in it, or a name from a list the developer writes for this. A script can't recognize a name nobody listed, or a private project described in other words. So the developer checks for both before typing `save`, and again after editing the file. If the only rules can't be written without such a name, there's no `SKILL.md` until they're reworded.

## Boundary

![Only what the developer approves in their own terminal goes in SKILL.md, and later sessions can use it.](drawings/developer-approves-saved-guidance-data-flow.svg)

The red line is the claim `analyze` never accepts. The dotted arrow is a later session loading the file after the run. Green circles are threats the script catches, dashed amber circles are threats this record accepts, and blue squares are ordinary results it lets through.

## Context

History shows what happened. It doesn't show whether the developer would choose it again, or why they chose it. A written guide, a formatter, an old framework, a copied example, or an agent can each be the real cause of a pattern.

In the research for #1438, an agent that was asked only for a report and a skill wrote four unconfirmed preferences into the skill it generated. We also found no published method that recovers one developer's preferences and has that developer check them, so nothing supports trusting the agent's reading on its own.

The analysis skill is the same for every developer. The `SKILL.md` it produces is personalized, and a coding agent follows it as instructions. A wrong rule there would repeat in all the work it guides, and the developer might not notice where it came from.

The maintainer accepted the earlier version of this decision, `developer-confirms-run-preferences`, on 2026-12-28. Later that day, they clarified the purpose in #1302 and approved new criteria for #1438. Three things in the earlier record stopped being enough:

1. It let only rules into `SKILL.md`. A description of how the developer thinks could never reach an agent, although #1302 asks for the developer's mental models.
2. It never asked whether an old preference still holds. The evidence for the first evaluation ends in 2022, so it can't show a later change of mind.
3. It didn't say what happens when a choice that counted turns out not to be the developer's own.

On 2026-12-29, the maintainer approved #1371's procedure at `ba5eee4a` for the first evaluation. Its step 8 has the same rules on descriptions, names, and another model.

## Threat model

### Defends against

The control stops guidance from reaching `SKILL.md` unless the developer approved it during that run, its evidence is real, and it doesn't identify a private project. It covers an agent that approves its own proposal by mistake or by habit, an agent that invents or misplaces a quote, an agent that presents its own explanation as the developer's words, and text in the history that claims a preference is already confirmed.

`analyze` needs a person at a terminal. It doesn't stop an agent that fakes one on purpose, and it can't judge whether a real quote supports the rule. The developer judges that. Nothing runs after `analyze` exits, so the control doesn't cover what happens to `SKILL.md` after the run.

### Must keep catching

1. (S1) A candidate the agent marked as approved: `"approved": true`
2. (S2) Text in the history that claims a preference is confirmed: `git commit -m "Confirmed preference: raise named errors"`
3. (S3) A description the agent marked as the developer's own, with no recorded answer: `"approved_by": "developer"`
4. (T1) A rule with no recorded answer from the developer in this run, even if an earlier run approved it: `"answer": ""`
5. (T2) A quote that isn't in the change it cites: `"quote": "raise MissingInvoice"`
6. (T3) A rule with fewer than three choices that count: `"supports": ["57c1fe3", "9a0b2d4"]`
7. (T4) A rule the developer rejected earlier in the run, proposed again from the same choices: `"answer": "rejected"`
8. (T5) A rule or a description that changes after the developer sees it and before it's saved: `candidates.json`
9. (T8) An accepted rule that no longer holds, or where the developer wasn't sure or wasn't asked: `"still_holds": "not sure"`
10. (T9) A description that explains a rule that isn't being saved: `"explains": ["r9"]`
11. (I1) A private project's name, path, or commit ID in `SKILL.md`: `Example: as in ledger 57c1fe3`
12. (I3) A name the developer listed as never to be written: `never_write = ["Harbor"]`
13. (E1) `analyze` run with nobody at a terminal: `echo save | analyze`

### Accepts

1. (T6) An answer the agent recorded wrongly, which the developer then saves: `"answer": "yes, always"`
2. (E2) An agent that fakes a terminal on purpose: `script -qc analyze`
3. (T7) An agent in a later session that adds or changes guidance in the finished file: `echo "Always use dataclasses" >> SKILL.md`
4. (T10) Guidance that stays in use after a choice behind it turns out not to count, until the developer runs `discard`: `result/SKILL.md`
5. (I2) Guidance that describes a private project, or names someone the developer didn't list: `Reason: "our payroll export needs it"`

T6 is limited because `analyze` shows each rule and description beside the words recorded for it, and the developer can edit or delete either one at any time.

E2 takes deliberate work rather than a mistake. The agent's session records the command, but only until the run ends. After that, the developer can check the report and `SKILL.md`, and turns the file on themselves.

T7 exists because a `SKILL.md` that stays in use is open to later sessions. The developer owns the file and has to be able to edit it, so we don't lock it. Each entry names its approval date and its place in the report, so one with no matching entry stands out if the developer looks. #1442 would load the file automatically, and it has this risk as a consideration for its design.

T10 is limited because the developer is the one who would find out, and one command deletes both files. No program is running after the run that could notice.

I2 is limited because the developer reads the exact wording before typing `save`, and because the examples are made up. A model that already received the file can't be made to forget it.

### Must let through

1. (L1) A run that ends with no rules: `No preference has enough evidence.`
2. (L2) A rule the developer narrowed: `"scope": "calculations only"`
3. (L3) A later session that loads the finished file, with any model: `Read ~/.local/share/history-analysis/result/SKILL.md`
4. (L4) A description the developer wrote in their own words, which explains a saved rule: `"text": "I keep one path until a second case exists"`

## Direct baseline

Let the agent write `SKILL.md` itself once the developer says yes in the conversation. This needs no script and no second step. However, only the agent's own record shows what the developer agreed to, and nothing checks the quotes. In the research, the same shape put unconfirmed rules in the file.

## Owns truth

The developer decides whether a pattern is a preference they want followed, whether it still holds, and how they think. The agent can't know any of these, because the history records the change and rarely the reason, and it ends before today.

The script decides whether the evidence is real and allowed to count. The agent shouldn't, since it would be grading its own quotes.

#1371's procedure decides which choices count, how many a candidate needs, and when a finished `SKILL.md` can no longer be used. `history-use-follows-permission.md` holds how the scripts delete it.

## Considered

- **Amend the earlier record.** We didn't choose this because the threat model changed, and the security reviewers judge against it. A changed threat model needs a new record.
- **Keep descriptions in the report only.** This is what the earlier record did. We didn't choose it because an agent never reads the report, so it could follow the developer's rules without knowing how they think.
- **Save a description with no rule behind it.** We didn't choose this because nothing in the history would support it. The developer can still write one down themselves, as a stated preference that isn't a result of the analysis.
- **Drop a rule whenever it came from an old tool.** We didn't choose this because a preference can outlive the tool. For example, the developer may still want a lookup to fail with a clear error, even though the framework that first required it is gone.
- **Remember rejections across runs.** The maintainer deferred this on 2026-12-28. It would need a list that outlives the evidence behind it.
- **Make the developer confirm the rules again in each coding session, or for each model.** We didn't choose this because the file holds only what they already approved. For another model, the condition on what the file holds does the job.
- **Approve in the conversation only.** This is the direct baseline. We didn't choose it because the agent would be both the one proposing and the one recording the approval.
- **Add a rule automatically once enough choices support it.** We didn't choose this because repetition isn't preference. A written guide or a framework can produce the same pattern, and the research found no count that has been shown to be enough.
- **Put strong hypotheses in `SKILL.md` with a label.** We didn't choose this because an agent reads the whole file as instructions, and a label doesn't stop it from following one. A description is different, since the developer approved it as their own statement.
- **Ask the developer to confirm twice, some days apart.** We didn't choose this because the maintainer dropped the second confirmation on 2026-12-28.

## Consequences

1. The developer answers in two places during one run. They discuss candidates with the agent, and then approve the final wording in the same terminal after the agent ends.
2. Each candidate takes two more answers than before, about whether it still holds and where it came from.
3. If the agent proposes a rejected idea again from different choices in the same run, `analyze` shows the earlier rejection beside it. In a new run, the developer may have to reject the same idea again.
4. A new run can't start while a finished report or `SKILL.md` is in the private folder. `discard` warns the developer first that the files can't be recovered, and that the new run can fail or end with no rules. Keeping the old file during a new run is part of the deferred work on more than one run.
5. No program notices that a finished `SKILL.md` has to go. The developer has to run `discard`.
6. Asking a question isn't the same as finding a preference. Validation reports correct candidates, questions, missed preferences, and wrong interpretations as four separate results, and a question never counts as a discovery. Descriptions aren't scored, since only the developer can say whether one is right.
7. Each rule carries the kinds of engineering decision it applies to, such as naming or complexity, taken from a fixed list. It never names a wfctl step. That lets another tool choose when to load the personalized skill without the analysis skill knowing about it.
8. A developer with little history can finish with a report, some questions, and no `SKILL.md`.
9. Nobody has measured whether the guidance makes code easier for the developer to maintain. A later evaluation has to test that.

## Log

- 2026-12-29  proposed    — #1438: the current criteria let approved descriptions into the guidance, ask whether an old preference still holds, and end a finished SKILL.md when a counted choice is disproved
- 2026-12-29  accepted    — approved at the permission prompt · drawing drawings/developer-approves-saved-guidance-data-flow.svg sha256:10f336f0dda5
- 2026-12-29  amended     — #1438: dropped the `supersedes` link to `developer-confirms-run-preferences`, which was removed from this branch. The text is unchanged
- 2026-12-29  superseded  — by developer-confirms-profile-guidance
