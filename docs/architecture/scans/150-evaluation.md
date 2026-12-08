# Evaluation scan for #150

This is an `evaluation`, the kind of scan file written when a branch runs no pipeline step. It records the acceptance trial for the `architecture-design` skill. The skill was run once, end to end, on a question nobody had answered: who keeps the knowledge of what each coding agent reads and can do (#159). The coverage rows below follow the skill's inputs and its six steps, with two rows for step 3, plus one row for problems with the method itself, and they were written down before step 1 ran. The trial's output is one record, `agent-facts-stay-per-context.md`, which the user accepted on 2026-12-08.

## Session 2026-12-08

- Verdict: satisfied
- Scope: one iteration of `architecture-design` on #159, from gathering inputs to handing a proposed record to `architecture-decisions`, at `d4fa45ae`.
- Ran against: the 56 accepted records, the domain page, the issue threads on #150, #159, #375, and #554, and a survey of every place in `wfctl/` that behaves differently by agent.
- Detail: the record is `docs/architecture/agent-facts-stay-per-context.md`, with its drawing in `drawings/`. The branch's only other artifact is its release note, `changes/150.none.md`.

The verdict is satisfied because #150's definition of done asks for a record a person accepted, and the user accepted `agent-facts-stay-per-context` at the permission prompt on 2026-12-08. The method ran every step and produced a proposal that names the property it preserves.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| A | Inputs: the current-state views and accepted records were read, or the affected boundary was established from checked code | Resolved (findings 1 and 2) |
| B | Step 1: one iteration goal and one decision | Clear |
| C | Step 2: drivers specific enough to disprove, ranked, with a property to preserve named | Resolved (findings 3 and 4) |
| D | Step 3: two or three approaches including the no-new-structure baseline, and whether a known solution fits | Resolved (finding 5) |
| E | Step 3: the claim that an interface inside one codebase doesn't need to be stable | Resolved (finding 6) |
| F | Step 4: who owns what and what crosses, plus a dependency count for the named future change, adding an agent | Partial: the count was made and the cost curve wasn't drawn (finding 7) |
| G | Step 5: drivers walked, checked claims separated from assumptions, and a fitness function named | Resolved (finding 8) |
| H | Step 6: each alternative carries its true reason, and the record is handed off and stopped at proposed | Resolved (finding 9) |
| I | Problems with the method: where the skill's text misled, cost more than it bought, or had no answer | Resolved (findings 3, 4, and 10) |

### Findings

#### 1. The issue named the wrong subject, and reading #159 caught it

The comment on #150 that picked the trial's subject framed it as "who owns tracker-specific knowledge". The tracker side is already abstracted. Each tracker is a JSON file mapping verbs such as `view` and `close` to commands, and a verb the file doesn't declare is skipped. #159 offers that design as evidence, not as an open question. The open question in #159 is about agents.

The user confirmed the agent question before the method ran. If the trial had run on trackers, it would have written up a settled answer, which is the demonstration the trial was meant to avoid.

#### 2. The views were out of date, so the affected boundary came from the code

`wfctl arch context` reported the system context and container views as stale, and the component view for install and drift as missing. The skill allows for this case: it says to establish only the affected boundary from checked repository evidence. A survey of `wfctl/` found about 22 places in 8 files that behave differently by agent, with 18 of them in `cli.py`. They include eight tables and ten `if agent == ...` branches. Several entries were spot-checked against the code, including `_AGENT_TARGETS`, `_merge_hooks`, `_managed_permissions`, `_protection_gaps`, and `AGENT_SESSION_VARIABLES`.

The survey also showed that the knowledge spans four contexts, not one: install and drift, session continuity, the worktree guard, and evidence and derivation. That shaped the decision.

#### 3. The user couldn't rank the drivers until one consequence was measured

Step 2 asks for a ranking and refuses to proceed without one. The two drivers were (1) never treating an agent that can't run a safety check as covered, and (2) showing every place a change to an agent needs. The user's first answer was that they couldn't tell. The cost of driver 2 was known, time and tokens, while the consequence of driver 1 was unknown.

The trial resolved this by checking the consequence. Codex and Copilot get no worktree guard hook, so as the main agent either one could write to another worktree or write a review note by hand, and CI trusts every review note. The user doesn't run either agent as the main one, but users of wfctl could. With that known, driver 1 ranked first.

The skill has the right instruction in the wrong place. "The cheapest way to resolve uncertainty" appears in step 3, for each approach, but the uncertainty here blocked step 2. Step 2 should say that when one driver's consequence is unknown, the agent measures or bounds it before asking for a ranking.

#### 4. The ranking question needed concrete scenarios, not the method's vocabulary

The first ranking question used the skill's terms, such as driver, customization point, and degrade. The user asked to go through them as use cases first. Three scenarios worked: adding a new agent, correcting a wrong fact about one (#554), and an agent that can't run a safety check.

The driver template already has the fields a scenario needs, `stimulus` and `condition`. The skill doesn't say to put them to the person in that form. Step 2 should say that a driver shown to a person for ranking opens with its scenario in plain words.

#### 5. Three approaches were compared, and the tracker's design fit only in part

The three approaches were the baseline (keep every branch and add a test listing them), one central profile per agent, and one table in each context with a completeness test. A fourth, one class per agent behind a factory, came from #159. The three-approach ceiling kept it out of the comparison, and the record lists it under Considered with #159's reason: two of the four agents can't honor a shared `install()`.

The known-solution check asked whether the tracker's design fits. It doesn't, because the direction is reversed. wfctl calls a tracker's commands, while an agent host reads files wfctl writes and calls wfctl's hooks. The tracker's `unsupported` answer for a missing verb is the same idea as the record's third value, and the record reuses it.

#### 6. The claim about interfaces inside one codebase was examined and adopted

The agent tables are internal to wfctl, so renaming one updates every caller in the same change. None of the claim's refutations applied: no consumer outside the package reads the tables, and no driver ranks understanding above the cost of refactoring. The record adopts the claim. The tables need to be easy to read and checked by a test, not stable, and that argued against the central profile's new shared package.

#### 7. The dependency count was made, and the cost curve wasn't drawn

For the named future change, adding an agent, the baseline touches about 22 places that nothing lists. The decision touches one table in each context, and the failing test lists them. The central profile touches one file.

The record names the point where the central profile becomes cheaper: when the tables share most of their fields, or when more than about five contexts grow one. That point is an assumption from the survey, not a measurement, and the curve the skill asks for wasn't drawn. This row is partial for that reason.

#### 8. Two fitness functions guard the property

The record names two checks:

1. A completeness test reads every registered agent table and fails when an agent has no entry.
2. A second check fails on an agent name compared as a string literal outside a registered table, such as `agent == "bob"`. A completeness test can't find a table nobody registered, and this check covers that gap.

Neither check exists yet. That both can be built is an assumption until the implementation under #159 builds them.

#### 9. The user accepted the record after checking it against the commit history

`wfctl arch check-accept agent-facts-stay-per-context` passed as a dry run, and `wfctl doctor` reported no warning for the record or its drawing. The skill stopped at proposed, which follows #150's rule that the method proposes and a person decides.

Before deciding, the user questioned why the record rejected one profile per agent, since a shared module is a normal way to group related facts. The deciding question was whether agent facts change one agent at a time across several contexts, or one context at a time across several agents. We checked the 29 merged commits that changed an agent name in `wfctl/`; no open PR or unmerged branch changes one:

1. Most change one agent in one context, almost always install and drift. Seven are Bob Shell fixes, most of them correcting an assumed fact about what Bob reads.
2. Two or three change one agent across several contexts, which is the case a profile per agent makes cheaper.
3. About four change one context across several agents, which is the case per-context tables make cheaper.

As a result, the single place to change that a central profile offers rarely mattered in practice, and the fixes the history shows would have been prevented by the four values and the completeness test, which both options share. The user accepted the record as written. The sample is small, and the search matched agent names written as string literals, so a change that named no agent was not counted.

The code review then found four slips in the record: the Codex example named no issue and misstated what Codex sets, the agent list included `none`, the drawing left out evidence and derivation, and the Context paragraph read as if 8 tables and 10 branches made 22 places. The record was amended without changing its decision, and the user accepted the amendment the same day. A later review round found two more slips: the Owns truth section named three of the four contexts' tables, and the drawing's red edge started inside the evidence and derivation box, so it read as that one context's claim. A second amendment fixed both.

The user didn't answer one question the trial asked: whether adding an agent should be a data-only change. The record leaves it open for #159 and states the consequence of the current decision, which is that adding an agent is a code change in each table.

#### 10. The trial cost one session and one subagent

The iteration ran in one session. The code survey ran as one read-only subagent, which used about 54,000 tokens. The two stalls in findings 3 and 4 cost two extra rounds of questions with the user, and both are the method problems this trial was run to find.

### Follow-ups

1. Edit step 2 of `architecture-design` for findings 3 and 4, tracked in #1071.
2. Implementing the record belongs to #159.
