# History analysis skill

Contexts: design-method, agent-host

## Problem Statement

A developer can point an agent at development history they're allowed to share, see which engineering choices they made repeatedly, and keep only the preferences they confirm in a private, editable `SKILL.md`.

## Three separate things

| | What it is | Who owns it |
| --- | --- | --- |
| The analysis skill | Reusable instructions and commands that any developer can run on history they're allowed to share. It holds nobody's preferences | #1438 |
| The personalized skill | The private `SKILL.md` that one run produces for one developer. It holds only what they confirmed | The developer. #1305 produces the first real one |
| Activation | Deciding which skills an agent loads, and when | wfctl, in its own issue |

#1438 builds only the first. Every personalized skill made here comes from made-up history, and exists to test the analysis skill.

## Recommended Direction

An agent reads the changes under fixed rules, with a small script before and after it. The research in `docs/architecture/scans/1438-evaluation.md` found no proven method to adopt. An agent with plain instructions already found every planted pattern, but it also read a confidential file and saved preferences nobody had confirmed. The scripts close those two gaps.

The first version reads whole personal projects, in one run, from one command that stays open until the end. The developer goes through five steps:

1. **List the projects.** They name each personal project, who owns it, who contributed, whether it ever held client or employer material, and the four permissions.
2. **Approve what gets sent.** `analyze` copies the projects, checks them on this machine, and lists what it found, what would be sent, and how many commits could qualify. It waits for them to type `send`, and then starts the agent.
3. **Let the agent analyze.** The agent reads only the prepared material, and proposes candidates and questions.
4. **Answer in the conversation.** They say which choices were theirs, and accept, narrow, reject, or defer each candidate.
5. **Approve what's kept.** When the agent ends, `analyze` checks the evidence and shows the report and each rule beside their own words. They type `save`, or `back` to return to the agent. `analyze` then deletes everything else from the run.

A second command, `discard`, deletes a finished report and `SKILL.md` if a permission ends or private content is noticed later.

The maintainer approved the first design on 2026-12-28, with its three limits, and added two requirements. They're covered under "When a run ends" and "How we'll know it works". `design-draft.md` is the text they approved. Later that day, they adopted a narrower first version, and this document follows it.

## What changed since the approved draft

1. **Sources are whole personal projects.** The draft let a project mix shared and private folders. The maintainer deferred that, along with professional history.
2. **Each run starts from nothing.** The draft remembered rejections and reused evidence. The maintainer deferred that too.
3. **The evidence is deleted when the run ends.** The draft kept it until a storage date. Only the report and `SKILL.md` stay, and neither one holds copied source text.
4. **One command covers the whole run.** The draft had `prepare` and `finish`. If the developer closed the terminal between them, nothing would be running to delete the evidence.
5. **`discard` is new,** for a run that has already finished.
6. **The agent's sessions are saved in the private folder.** Otherwise the scripts can't delete them.
7. **A question no longer counts as a success in validation.** The draft passed a run if each planted preference appeared "as a candidate or a question".
8. **Validation takes ten agent runs instead of nine.** The extra one is a developer with too little history, where the right answer is no rules.

## Boundaries and Ownership

1. **The developer** decides what may be shared, whether it may still be kept, and what's a preference. A file doesn't show who owns it, and history doesn't show whether they'd choose the same thing again.
2. **#1371's procedure** decides what counts as evidence, and what a lost permission does to it. The analysis skill uses those rules and doesn't write its own.
3. **The scripts** decide whether a quote is real, whether a choice is allowed to count, and whether a run's evidence is gone. The agent would be checking its own work.
4. **The agent** proposes patterns, hypotheses, and questions, and records the developer's words. It can't approve anything.

The two records below hold these decisions with their threat models. The first is proposed. The maintainer accepted the second on 2026-12-28, and it replaces `developer-confirms-history-preferences.md`, which described the broader version:

- `docs/architecture/history-use-follows-permission.md`
- `docs/architecture/developer-confirms-run-preferences.md`

## When a run ends

Nothing from a run outlives it except the report and `SKILL.md`. `history-use-follows-permission.md` has what's guaranteed in each case, and the alternatives. In short:

1. When the developer types `save`, `analyze` deletes the copies, notes, sessions, and answers. The two files become available only once that succeeds. The source list goes too, since it holds answers and other people's addresses.
2. If private content turns up, a permission ends, someone asks for evidence to be deleted, or a copy can't be read, `analyze` deletes the whole run. Ctrl-C and closing the terminal do the same.
3. After a crash, the next start deletes what's left before it does anything else. The maintainer approved this as the only exception.
4. If something comes up after the run finished, the developer runs `discard`.
5. The scripts keep the date and kind of reason for each discarded run, and the next report lists them.
6. After a deletion for private content or an ended permission, the command lists what it can't remove, such as what the model provider received and copies made elsewhere.

An agent that the developer starts by hand doesn't need its own rule. The folder it would read exists only while a run is open or after a crash, and it's deleted either way.

## Using the result after the run

Starting from nothing applies to the analysis. The developer can keep using a finished `SKILL.md` in later coding sessions, with no new run and no new confirmation. These are the limits, and they follow #1371's step 8:

1. If a permission for any project in the run ends, private, client, or employer content turns up in one, or someone asks for evidence to be deleted, the developer runs `discard` and stops using the file. No program notices this for them.
2. Using the file with another model needs no new permission if it holds only approved guidance that's authorized for that use. The report, the evidence, and private project information aren't covered. `analyze` refuses a rule that has a private project's name, path, or commit ID in it, and the developer checks for anything a script can't recognize.
3. The file stays in the private folder, and an agent loads it by its path.
4. A new run needs the finished files discarded first, so there's no `SKILL.md` to use until it finishes. The new run can also fail or end with no rules. `discard` says so before it deletes anything, and waits for the developer to type `discard`. Keeping both is part of the deferred work on more than one run.

## What a rule says about where it applies

Each rule in `SKILL.md` has a fixed ID, the kinds of engineering decision it applies to, when it applies, and when it doesn't. The kinds come from one short list: naming, domain modeling, decomposition, responsibility, state, error handling, and tests.

The maintainer wants wfctl to load the right personalized skill at each workflow step later. That needs a rule to say what it's about, and nothing more. The file names no wfctl step, because the steps can change and other tools may read the file. Deciding what loads, and when, belongs to wfctl and is outside this issue.

## Reasoning and mental models

| What the history shows | What the report says |
| --- | --- |
| The developer wrote a reason once | A hypothesis in plain words, with the commit ID, and a question |
| The developer gave the same reason for three or more separate decisions | A candidate about how they decide |
| A pattern with no written reason | The pattern, "reason unknown", and a question |
| Someone else gave the reason first | Nothing about the developer |

A report asks up to ten questions, starting with those whose answers would change a candidate, and lists the rest as deferred. An explanation stays a hypothesis, even after the developer confirms the preference beside it.

## How we'll know it works

**Tests in code** cover the permissions, #1371's examples, each way a run can end, and every form the two threat models list. They're free to run.

**An independent case checks the method.** A separate agent writes a new history in TypeScript and its answer key, and never sees the method. The report gives four results separately:

1. Correct candidates.
2. Questions that need the developer.
3. Missed preferences.
4. Wrong interpretations.

A question about a preference the method should have found counts as a question, never as a discovery. The spec has the definitions and the bar.

## Key Assumptions to Validate

- [ ] The agent stays in the prepared folder when told to. Check its session in every validation run, before typing `save`.
- [ ] The new reasoning step doesn't make the pattern results worse. Run it on the two earlier histories.
- [ ] Ten questions is a reasonable limit. #1305 finds out with a real developer.
- [ ] Personal projects have enough history. `analyze` counts the commits before anything is sent, and #1305 reads the count.
- [ ] `analyze` can end a real agent and delete its sessions before anything is saved again. The tests use a stand-in, and the first approved run checks it.
- [ ] An agent can save its sessions in the private folder. Claude Code documents a setting that moves its settings and session history, and nobody has tested it. #1371's procedure doesn't allow a run on real history without it, so `analyze` refuses an agent until a made-up run shows that its sessions stay in the folder and are deleted at the end. If it doesn't work, the permissions record goes back to the maintainer.

## MVP Scope

**In:** whole personal projects from local Git history, GitHub pull requests from exports the developer makes, Gerrit reviews in the made-up example only, the two commands, the agent's instructions, a made-up example, a usage guide, and tests.

**Out:** everything under "Not Doing".

## Not Doing (and Why)

- **Tools that mine patterns or refactorings.** The agent found every planted pattern without one. We'd add one only if a real run shows the agent can't read everything.
- **Analyzing real history.** #1305 owns the first run on the maintainer's own history, with its own approval.
- **Collecting history from GitHub or Gerrit.** Their own tools export it, and the guide gives the commands.
- **Professional history, mixed sources, and evidence reuse across runs.** The maintainer deferred these on 2026-12-28, and asked us not to build for them early. No setting, unused field, or command waits for them. Each one needs its own decision, and #1302's long-term goal still includes them.
- **Agent transcripts.** They're the likeliest place for someone else's content to hide.
- **Scheduled cleanup.** Evidence doesn't outlive a run, and the maintainer asked for none at this stage.
- **Sources without storage permission.** An agent session saves what it reads.
- **Publishing, syncing, or installing the results.** They're private. #1302 has a later issue for sharing the method.
- **Finding copies outside the private folder.** The scripts would have to read files the developer never listed.
- **Activation.** wfctl would own that, in its own issue. Here, the developer turns the personalized skill on by giving an agent the file's path. An agent in a later session could change the file without the developer's approval, and loading it automatically would repeat that change in every session. #1442 has this as a consideration for that work.
- **Any claim that the personalized skill makes code better or work faster.** Nobody has measured it.

## Software design decisions

- docs/architecture/design/1438-history-analysis-own-folder.md — the analysis lives in its own top-level folder, outside the installed package

## Open Questions

- #1371 rewrote its procedure and script to the same scope (`b2cd1f10`), and this design follows them. An independent check found material problems in it on 2026-12-28, so it will change, and it still needs the maintainer's approval. The analysis skill keeps those rules in one module, and isn't released until the two agree.
- The maintainer still has to accept `history-use-follows-permission.md`, which waits until #1371's problems are settled and they approve its procedure.

