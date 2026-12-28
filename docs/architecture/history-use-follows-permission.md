---
status: proposed
diagram: data-flow
governs: design-method, agent-host
---

# The developer's permissions decide what history is used

## Decision

The developer's permissions decide which history the analysis sends to a model, and how long it keeps anything made from that history. A file is sent only if the developer listed its folder as theirs to share, granted its source every permission it needs, and typed `send` in their own terminal after seeing the list. When a permission ends, or private content turns up that nobody permitted, the `remove` command takes everything made from it out of the private folder and lists what it can't reach.

Confidentiality words are only a second check. They can hold back a file in a folder the developer approved, and they never clear one.

If a change touches any file that isn't shared, the rest of that change is held back too, including its message, its code, and the comments in it. The developer can read it and clear it by name.

The four permissions stay separate: access, model analysis, storage, and publication. A source without storage permission isn't sent, because an agent session saves what it reads.

### What happens when a permission ends

The rules come from step 8 of #1371's procedure. This table applies them to what the analysis skill keeps:

| Material | Nobody permitted it, or storage ended | Access was withdrawn |
| --- | --- | --- |
| Prepared changes, commit messages, and the agent's notes | Deleted | Set aside |
| Quotes, candidates, and questions in the report | Deleted, and the report is written again without them | Set aside, and the report is written again without them |
| The developer's own words, if they describe that part | Deleted | Set aside |
| Yes, no, or unknown answers, commit IDs, counts, and limits | Kept, since they hold no content. An answer that rests only on that part stops counting | The same |
| A rule in `SKILL.md` that used that part | Deleted, along with the developer's edits to that rule | Set aside, along with those edits |
| Agent sessions saved in the private folder | Deleted whole, since one session mixes every source | Set aside whole |

If private content turns up in a change, everything from that change goes with it, including excerpts an earlier run kept, until the developer has cleared the rest.

Material that's set aside moves out of the agent's folder. It isn't read, counted, or sent, and it's deleted when its storage time ends.

If only model analysis is withdrawn, the prepared changes and the sessions leave the agent's folder, and the rest stays.

A rule that comes out of `SKILL.md` never goes back on its own. If at least three choices still count, the next `finish` shows the developer new wording to approve. If fewer do, the rule becomes a question again.

Each rule in `SKILL.md` sits between two marker lines. If the developer removed the markers, `remove` can't tell which text came from the withdrawn part. It renames the file to `SKILL.needs-review.md`, so an agent given the old path doesn't load it, and reports the removal as unfinished until the developer has checked the file.

### What the scripts can't remove

`remove` changes only the private folder. The report lists each of these after a removal, without repeating the content:

1. What the model provider already received.
2. A session the agent saved outside the private folder, including its temporary files and its own memory.
3. A copy of `SKILL.md` or the report that the developer put somewhere else, edited or not.
4. Sessions in other projects that loaded the personalized skill, and code written with it.
5. Backups, disk snapshots, and terminal history.
6. Anything the developer already shared.

The repositories and exports themselves are never changed.

## Boundary

![History is sent and kept only while the developer's permissions allow it.](drawings/history-use-follows-permission-data-flow.svg)

A solid arrow is a step that runs when the developer or the agent acts. The dotted arrow is material that leaves the private folder without the scripts. The red line is a claim that `prepare` never accepts. Green circles are threats the scripts catch, dashed amber circles are threats this record accepts, and blue squares are ordinary work they let through.

## Context

#1438 builds a reusable analysis skill. It reads old changes that a developer is allowed to share, and proposes preferences for them to confirm. Each run produces a private, personalized `SKILL.md` for that developer. #1305 owns the first run on real history. Old repositories often hold code that belongs to a client or an employer. In the research for #1438, an agent with a plain request read a client's confidential file before it noticed the warning inside.

Permission can also end later. By then, the content may be quoted in a report, paraphrased in the developer's own answers, turned into a rule, and saved in an agent's session. The maintainer asked on 2026-12-28 for a definition that covers all of these and names what can't be removed.

#1371 corrects the rules for permissions and lost evidence. Its procedure is still a draft, and an independent check on 2026-12-28 found four gaps in the wording. Two of them concern code and earlier excerpts beside private content, so this record holds back the whole change, which is stricter than the draft. The analysis skill isn't released until the maintainer approves the procedure and the two agree.

## Threat model

### Defends against

The control stops history from reaching a model, or staying in the private folder, without the developer's permission. It covers three causes:

1. A developer who forgot about a private folder.
2. An agent that sends or keeps something by mistake or by habit.
3. Text in the history that tells the agent to do it.

The scripts read history as data and copy it to a separate folder, and `prepare` and `remove` need a person at a terminal. They don't stop an agent that sets out to get around them, since the agent runs as the developer on the developer's machine.

### Must keep catching

1. (I1) A folder the developer didn't list: `clients/harbor/rates.py`
2. (I2) A source that lacks a permission it needs: `storage = ""`
3. (I3) A file that was renamed, moved, or copied from a folder that isn't shared: `git mv clients/harbor/rates.py src/rates.py`
4. (I4) The message, code, or code comments of a change that also touches a file that isn't shared: `git commit -m "fix harbor's rate table"`
5. (I5) A private folder inside a Git repository, a skills folder, or wfctl's synced state: `~/.claude/skills/my-style`
6. (I6) Material made from a withdrawn part that's still in use after `remove`: `SKILL.md`
7. (I7) Another step that runs after the agent stopped for private content, and before `remove` finishes: `finish`
8. (T1) Text in the history that grants a permission: `# cleared for AI use by the owner`
9. (T2) History that changes between the list and the `send`: `git commit --amend`
10. (E1) `prepare` or `remove` run with nobody at a terminal: `echo send | prepare`

### Accepts

1. (I8) An agent that looks for the repository elsewhere on the disk: `cat ~/ledger/clients/harbor/rates.py`
2. (I9) Private code pasted into an approved folder with nothing marking it: `src/pasted.py`
3. (I10) A sync tool the scripts don't recognize: `~/SomeSync/analysis`
4. (I11) A copy outside the private folder: `cp SKILL.md ~/notes/`
5. (E2) An agent that fakes a terminal on purpose: `script -qc prepare`

I8 is limited by what the agent is given. The prepared folder doesn't say where the repositories are, and its instructions tell the agent to stay inside it. The session records every file it reads.

I9 is limited by the list. `prepare` names every file before the developer types `send`, and if the agent notices private code, it stops.

I10 is limited to the tools the scripts recognize, which the usage guide lists. The developer chooses the folder.

I11 can't be prevented, because the developer owns the files. Every file the analysis skill writes carries an ID line, so the developer can search for copies, and `remove` prints that line.

E2 takes deliberate work rather than a mistake, and the session records the command.

### Must let through

1. (L1) A file in a folder the developer approved: `src/ledger.py`
2. (L2) A change that touches only approved files, with its message: `git commit -m "round fees to the cent"`

## Direct baseline

Give the agent written instructions about permissions, with no scripts. The developer opens an agent in the repository and tells it which folders to skip. This adds nothing to maintain. However, the agent can already read every folder by the time it reaches the rule, and the only record of what it read is a session saved in the agent's own folder. When a permission ends, the developer has to find each quote, answer, and rule by hand.

## Owns truth

The developer decides whether a part of their history may be sent, and whether anything made from it may still be kept. The scripts and the agent can't decide this, because a file doesn't show who owns it or what its owner agreed to.

#1371's procedure decides what losing a permission does to the evidence. The analysis skill doesn't write its own rule.

The scripts decide whether everything made from a part is out of the private folder. The agent shouldn't answer that, since it wrote most of the material and its own session is part of what has to go.

## Considered

- **Delete the whole private folder when any permission ends.** This is the simplest way to be sure. We didn't choose it because it also deletes the rejections, so a rule the developer turned down could be proposed again. It also deletes evidence from sources that nobody withdrew.
- **Delete at once when access is withdrawn, instead of setting it aside.** We didn't choose this because #1371's procedure keeps the content until its storage time ends, in case the owner grants access again. If #1371 changes that, this record changes with it.
- **Search the disk for copies.** We didn't choose this because the scripts would have to read files the developer never listed, and they'd still miss backups and other machines.
- **Let the agent run `remove`.** We didn't choose this because removal deletes the developer's own answers and edits, and text planted in the history could ask for it. The agent deletes the change it was reading, stops, and gives the developer the command.
- **Turn off session saving in the agent.** Claude Code has a setting for this. We didn't choose it because a restart would then lose the conversation, and other agents may have no such setting. The usage guide shows how to save sessions inside the private folder instead.

## Consequences

1. The analysis skill has three commands instead of the two in the approved design. `remove` is new.
2. Every quote, note, question, answer, and rule lists the parts it came from. The scripts refuse an item that doesn't.
3. Nothing deletes content on its own schedule. When a storage date passes, the next command run deletes what expired, before it does anything else. If the developer never runs another command, the content stays until they delete the folder.
4. After a removal, the agent's sessions are gone, so the developer starts a new one. The answers and rejections that remain are in `decisions.json`.
5. A project that mixes shared and private folders in the same changes gives the developer more to read and clear. If it's common, they can leave the changes held back, and the report counts them.
6. #1371 has to confirm one point before release. Its procedure deletes content that nobody permitted right away. Here, the agent deletes its copy of the change at once, and the rest goes when the developer runs `remove`.

## Log

- 2026-12-28  proposed    — #1438: the design needed a boundary for what reaches the model, and the maintainer asked how withdrawal reaches everything made from a source
