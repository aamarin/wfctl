# History analysis skill

> **Replaced on 2026-12-29.** The maintainer changed #1438's scope after approving this design. The current design is in `spec.md` and `plan.md`. The text below is unchanged and kept for #1461.

Contexts: design-method, agent-host

## Problem Statement

A developer can point an agent at development history they're allowed to share, see which engineering choices they made repeatedly, and keep only the preferences they confirm in a private, editable `SKILL.md`.

That guidance helps coding agents write software the developer can understand, maintain, debug, and extend on their own, even without AI. Old code is evidence of how they think, not a model for how to write code today.

## Three separate things

| | What it is | Who owns it |
| --- | --- | --- |
| The analysis skill | Reusable instructions and commands that any developer can run on history they're allowed to share. It holds nobody's preferences | #1438 |
| The personalized skill | The private `SKILL.md` that one run produces for one developer. It holds only what they approved | The developer. #1305 produces the first real one |
| Activation | Deciding which skills an agent loads, and when | wfctl, in its own issue |

#1438 builds only the first. Every personalized skill made here comes from made-up history, and exists to test the analysis skill.

## Lasting rules, first-version limits, and evaluation limits

#1371's procedure was approved for one evaluation, and developers will keep using the analysis skill after it. The design keeps three kinds of rule apart:

| | What it covers | How it changes |
| --- | --- | --- |
| **Lasting rules of the analysis skill** | Explicit permission before anything is sent, no credit for doubtful authorship, Unknown for a missing reason, the developer's approval before anything is saved, and private output | A new architecture record |
| **Limits of the first version** | Linux, projects nobody else wrote in, work from before 2023 with no AI help, whole projects, no transcripts, and nothing carried over between runs | A later version can widen each one, with its own decision and evidence rules |
| **Limits of #1305's evaluation** | At most two runs that send anything to a model, an approved source list for each, and what may be published | They end with that evaluation. The scripts don't enforce them |

One module applies the first-version limits, so a later version changes them in one place. A developer can run the analysis skill as many times as they like.

## Recommended Direction

An agent reads the changes under fixed rules, with a small script before and after it. The research in `docs/architecture/scans/1438-evaluation.md` found no proven method to adopt. An agent with plain instructions already found every planted pattern, but it also read a confidential file and saved preferences nobody had confirmed. The scripts close those two gaps.

The first version reads whole personal projects that nobody else wrote in, up to the end of 2022. One command stays open for the whole run. The developer goes through five steps:

1. **List the projects.** For each personal project, they say whether anyone else wrote anything in it, whether AI helped before 2023, and whether it ever held client or employer material. They also grant the four permissions. "Not sure" leaves the project out.
2. **Approve what gets sent.** `analyze` copies the projects and lists every account that wrote in them, what it found, what would be sent, and how many changes are left. The developer says whose each account is. If one is or may be another person's, the run is deleted. Otherwise, they type `send` to start the agent, or `finish` if there's too little to go on.
3. **Let the agent analyze.** The agent can open only the prepared material and its own files, since the operating system blocks the rest. It proposes candidates and questions.
4. **Answer in the conversation.** They say which parts they wrote, whether they shaped the choice, and whether anything required it. They accept, narrow, reject, or defer each candidate, and say whether it still holds. They can also approve a description of how they think.
5. **Approve what's kept.** When the agent ends, `analyze` checks the evidence and shows the report, and each rule and description beside their own words. They type `save`, or `back` to return to the agent. `analyze` then deletes everything else from the run.

A second command, `discard`, deletes a finished report and `SKILL.md`, for example if a permission ends, or if a choice that counted turns out not to be the developer's own.

The maintainer approved the first design on 2026-12-28, with its three limits, and added two requirements. They're covered under "When a run ends" and "How we'll know it works". `design-draft.md` is the text they approved. Later that day, they adopted a narrower first version and changed five of the criteria. On 2026-12-29, they approved #1371's procedure at `ba5eee4a`, four more criteria, and the protection around the agent. This document follows all of them.

## What changed since the approved draft

1. **Sources are whole personal projects.** The draft let a project mix shared and private folders. The maintainer deferred that, along with professional history and projects that anyone else wrote in.
2. **Each run starts from nothing.** The draft remembered rejections and reused evidence. The maintainer deferred that too.
3. **The evidence is deleted when the run ends.** The draft kept it until a storage date. Only the report and `SKILL.md` stay, and neither one holds copied source text.
4. **One command covers the whole run.** The draft had `prepare` and `finish`. If the developer closed the terminal between them, nothing would be running to delete the evidence.
5. **`discard` is new,** for a run that has already finished.
6. **The agent's sessions are saved in the private folder.** Otherwise the scripts can't delete them.
7. **A question no longer counts as a success in validation.** The draft passed a run if each planted preference appeared "as a candidate or a question".
8. **Only work from before January 1, 2023 is read.** The draft used an AI start date for each project.
9. **`SKILL.md` can hold descriptions of how the developer thinks,** which they approve and which explain a confirmed rule. The draft kept them in the report.
10. **Validation has a second developer with too little history,** where the right answer is no rules. It still takes nine agent runs, since the two on the research's histories are gone.
11. **The operating system limits what the agent can open.** The draft only told the agent to stay in its folder.
12. **Likely passwords and keys are removed before the developer sees the list.** The draft showed them and left the decision to the developer.
13. **A discarded run shows what the model may have received.** The draft didn't say.
14. **The report and `SKILL.md` are in separate folders,** so an agent that's given one doesn't get the other.

## Boundaries and Ownership

1. **The developer** decides what may be shared, whether it may still be kept, and what's a preference. A file doesn't show who owns it, and history doesn't show whether they'd choose the same thing again.
2. **#1371's procedure** decides what counts as evidence, and what a lost permission does to it. It's approved for the first evaluation. The analysis skill uses those rules and doesn't write its own.
3. **The scripts** decide whether a quote is real, whether a choice is allowed to count, and whether a run's evidence is gone. The agent would be checking its own work.
4. **The agent** proposes patterns, hypotheses, and questions, and records the developer's words. It can't approve anything.

The two records below hold these decisions with their threat models. The maintainer accepted both on 2026-12-29. The second one replaces `developer-confirms-run-preferences.md`, which they accepted on 2026-12-28, before the criteria changed:

- `docs/architecture/history-use-follows-permission.md`. A replacement, `agent-reads-only-approved-history.md`, waits for the maintainer's acceptance, because the protection around the agent changes the threat model
- `docs/architecture/developer-approves-saved-guidance.md`

## When a run ends

Nothing from a run outlives it except the report and `SKILL.md`. `agent-reads-only-approved-history.md` has what's guaranteed in each case, and the alternatives. In short:

1. When the developer types `save`, `analyze` deletes the copies, notes, sessions, and answers. The two files become available only once that succeeds. The source list goes too, since it holds answers and other people's addresses.
2. If content turns up that is or may be private or someone else's, a permission ends, someone asks for evidence to be deleted, or a copy can't be read, `analyze` deletes the whole run. Ctrl-C and closing the terminal do the same.
3. After a crash, the next start shows what was sent, and deletes what's left before it does anything else. The maintainer approved this as the only exception.
4. If a sign of early AI help turns up during a run, only that project is left out. The same goes for one choice that shouldn't count.
5. If something comes up after the run finished, the developer runs `discard`. That includes AI help before the cutoff, and a choice that counted and shouldn't have.
6. The scripts keep the date and kind of reason for each discarded run, and the next report lists them.
7. After a deletion like that, the command lists what it can't remove, such as what the model provider received and copies made elsewhere. If anything was sent, it also shows the names of the projects and the IDs of the changes. The private report holds that list until the developer discards it, and nothing keeps it after that.

An agent that the developer starts by hand doesn't need its own rule. The folder it would read exists only while a run is open or after a crash, and it's deleted either way.

## What the agent can open

Two separate rules keep the agent to what the developer approved:

1. **The run's folder holds only approved material by the time the agent starts.** `analyze` deletes the project copies first, and the agent never sees the source list. This is one of the acceptance criteria.
2. **The operating system blocks the rest of the disk,** including the original projects. The maintainer approved this as a separate decision. `analyze` tests it before it reads any project and again before the agent starts, and refuses if it doesn't hold.

For example, an agent that looks for `~/ledger/.env` finds nothing there. The earlier design only told it not to look.

This needs bubblewrap, which an administrator has to install. It hasn't been tried with an agent yet, and the first approved run checks it.

## Using the result after the run

Starting from nothing applies to the analysis. The developer can keep using a finished `SKILL.md` in later coding sessions, with no new run and no new confirmation. These are the limits, and they follow #1371's step 8:

1. The developer stops using the file and runs `discard` if a permission ends for any project in the run, if content turns up in one that is or may be private or someone else's, if someone asks for evidence to be deleted, or if a choice that counted turns out not to be the developer's own or to have had AI help. No program notices this for them.
2. Using the file with another model needs no new permission if it holds only approved guidance that's authorized for that use. The report, the evidence, and private project information aren't covered. The file names no other person, client, or employer. `analyze` refuses a rule or a description with a private project's name, path, or commit ID in it, or a name the developer listed. The developer checks for anything a script can't recognize.
3. The file stays in the private folder, and an agent loads it by its path.
4. A new run needs the finished files discarded first, so there's no `SKILL.md` to use until it finishes. The new run can also fail or end with no rules. `discard` says so before it deletes anything, and waits for the developer to type `discard`. Keeping both is part of the deferred work on more than one run.

## What a rule says about where it applies

Each rule in `SKILL.md` has a fixed ID, the kinds of engineering decision it applies to, when it applies, and when it doesn't. The kinds come from one short list: naming, domain modeling, decomposition, responsibility, complexity, state, error handling, and tests. Naming covers ordinary variables and functions too. Complexity covers when the developer chooses a new abstraction over a simpler version.

The maintainer wants wfctl to load the right personalized skill at each workflow step later. That needs a rule to say what it's about, and nothing more. The file names no wfctl step, because the steps can change and other tools may read the file. Deciding what loads, and when, belongs to wfctl and is outside this issue.

## Reasoning and mental models

| What the history shows | What the report says |
| --- | --- |
| The developer wrote a reason once | A hypothesis in plain words, with the commit ID, and a question |
| The developer gave the same reason for three or more separate decisions | A candidate about how they decide |
| A pattern with no written reason | The pattern, "reason unknown", and a question |
| Someone else gave the reason first | Nothing about the developer |

A report asks up to ten questions, starting with those whose answers would change a candidate, and lists the rest as deferred. An explanation stays a hypothesis, even after the developer confirms the preference beside it.

The developer can turn an explanation into a description of how they think, by approving its exact wording. It goes in `SKILL.md` marked as their own statement, with its date and the rules it explains. If none of those rules is saved, the description isn't either.

### An old preference in new code

The history ends in 2022, so a pattern can come from a framework or a tool that's gone. Before accepting a rule, the developer says whether it still holds and where it came from. For example, an old framework might have required a registry class for every handler, while the developer also chose to fail early with a named error. The registry supports nothing. The error rule can be saved if it still holds, worded without the framework, so that an agent can follow it in modern code.

## How we'll know it works

**Tests in code** cover the permissions, what the agent can open, #1371's examples, each way a run can end, and every form the two threat models list. They're free to run.

**An independent case checks the method.** A separate agent writes a new history in TypeScript and its answer key, and never sees the method. The report gives four results separately:

1. Correct candidates.
2. Questions that need the developer.
3. Missed preferences.
4. Wrong interpretations.

A question about a preference the method should have found counts as a question, never as a discovery. The spec has the definitions and the bar.

## Key Assumptions to Validate

- [ ] An actual agent works inside bubblewrap, and can't open anything else. The first approved run checks it.
- [ ] Asking about reasoning doesn't make the pattern results worse. We can't check this against the research, since the first version refuses most projects in its two histories. The independent case scores patterns and reasoning separately instead.
- [ ] Ten questions is a reasonable limit. #1305 finds out with a real developer.
- [ ] Personal projects that nobody else wrote in have enough history. `analyze` counts the changes before anything is sent, and the developer decides.
- [ ] `analyze` can end a real agent and delete its sessions before anything is saved again. The tests use a stand-in, and the first approved run checks it.
- [ ] An agent can save its sessions in the private folder. Claude Code documents a setting that moves its settings and session history, and nobody has tested it. #1371's procedure doesn't allow a run on real history without it, so `analyze` refuses an agent until a made-up run shows that its sessions stay in the folder and are deleted at the end. If it doesn't work, the permissions record goes back to the maintainer.

## MVP Scope

**In:** whole personal projects that nobody else wrote in, from local Git history, GitHub pull requests and issue lists from exports the developer makes, Gerrit reviews in the made-up example only, the two commands, the agent's instructions, a made-up example, a usage guide, and tests.

**Out:** everything under "Not Doing".

## Not Doing (and Why)

- **Tools that mine patterns or refactorings.** The agent found every planted pattern without one. We'd add one only if a real run shows the agent can't read everything.
- **Analyzing real history.** #1305 owns the first run on the maintainer's own history, with its own approval.
- **Collecting history from GitHub or Gerrit.** Their own tools export it, and the guide gives the commands.
- **Professional history, projects with other people's work, mixed sources, and evidence reuse across runs.** The maintainer deferred these on 2026-12-28, and asked us not to build for them early. No setting, unused field, or command waits for them. Each one needs its own decision, and #1302's long-term goal still includes them.
- **Agent transcripts.** They're the likeliest place for someone else's content to hide.
- **Enforcing the limits of #1305's evaluation.** The maintainer checks those. A limit on runs inside the scripts would stop every later use.
- **Scheduled cleanup.** Evidence doesn't outlive a run, and the maintainer asked for none at this stage.
- **Sources without storage permission.** An agent session saves what it reads.
- **Publishing, syncing, or installing the results.** They're private. #1302 has a later issue for sharing the method.
- **Finding copies outside the private folder.** The scripts would have to read files the developer never listed.
- **Activation.** wfctl would own that, in its own issue. Here, the developer turns the personalized skill on by giving an agent the file's path. An agent in a later session could change the file without the developer's approval, and loading it automatically would repeat that change in every session. #1442 has this as a consideration for that work.
- **Any claim that the personalized skill makes code better or work faster.** Nobody has measured it.

## Software design decisions

- docs/architecture/design/1438-history-analysis-own-folder.md — the analysis lives in its own top-level folder, outside the installed package

## Open Questions

- The maintainer still has to accept `agent-reads-only-approved-history.md`. `developer-approves-saved-guidance.md` is accepted, and it doesn't change.
- Real history needs two more things: the maintainer's decision on the privacy risk that's left, and a run on made-up history showing that a real agent's sessions stay in the private folder and are deleted, and that the protection holds for that agent. Neither one holds up this design.
