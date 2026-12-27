---
status: proposed
diagram: data-flow
governs: evidence-and-derivation, session-continuity, agent-host
---

# Conversation copies need a person's permission and expire

## Decision

wfctl copies a repository's agent conversations only after the user turns it on for that repository, on that machine, under their own account. Copies stay in a private folder on the machine, and wfctl deletes each one a set number of days after the session's last message. A message is copied only if it was written while copying was on and is no older than that number of days.

The user approves two commands at Claude Code's permission prompt, the way `prompt-approves-person-commands` describes: turning copying on, and accepting that a removal loses a conversation. Turning copying on gives no permission to analyze, publish, or send a conversation anywhere.

## Boundary

![A person permits conversation copies, which stay in a private folder until they expire.](drawings/conversation-copies-need-permission-data-flow.svg)

A solid arrow is a call or a write, and a dotted arrow is a file read later. A red edge is refused. Each marker is a form from the threat model: a green circle is caught, a dashed amber circle is accepted, and a blue square is let through.

## Context

#1400 needs past conversations to find out why work repeated, when scope changed, and whether a decision was clear. Such questions often come up after several deliveries have finished, when it's too late to start saving. Claude Code deletes conversations after 30 days by default, and so does Bob Shell for unpinned tasks. As a result, conversations from earlier deliveries are often gone by the time someone needs them.

A conversation can hold anything a tool printed, including a secret, and Claude Code stores it as plain text. Copying conversations gathers up to a full retention period of them in one place and keeps them after the CLI deletes its own. That's why copying needs permission and an end date.

## Threat model

### Defends against

The control stops wfctl from copying conversations that nobody agreed to copy, from sending a copy off the machine, and from keeping a copy past its expiry. It covers settings copied from another machine or account, a branch that tries to turn copying on, and an agent that runs one of the two commands by mistake, by habit, or because a document told it to.

It doesn't stop a program or an agent that runs as the same user and sets out to read the files. Such a program can already read the CLI's own history. This extends threats T6 and T8 in `THREAT_MODEL.md` to one more set of person-only commands and one more local file.

### Must keep catching

1. (I1) A permission copied from another machine or account: `cp -r old-home/.local/state/wfctl-private ~/.local/state/`
2. (I2) A second clone, which has no permission of its own: `git clone https://github.com/o/r.git other`
3. (I3) A branch that tries to turn copying on for everyone: `{"conversations": {"preserve": true}}`
4. (E1) One of the two commands behind a runner: `env wfctl conversations on`
5. (E2) One of the two commands through the branch's own copy of wfctl: `uv run wfctl conversations on`
6. (E3) One of the two commands in a host or mode that can't ask: `wfctl conversations accept-loss s1`
7. (I4) A pinned state dir puts the private folder inside the state repository: `WFCTL_STATE_DIR=$XDG_STATE_HOME`
8. (I5) A store of the state, from the command or at worktree removal: `wfctl store state`
9. (I6) Another account on the machine reads a copy: `cat /home/me/.local/state/wfctl-private/r/conversations/s1.jsonl`
10. (T1) A link at a copy's name leads somewhere else: `ln -s $XDG_STATE_HOME/wfctl/notes.md s1.jsonl`
11. (I7) An expired session is resumed or forked, and its old messages would be copied again: `claude --resume s1`

### Accepts

1. (I8) A secret in a conversation is copied with it: `cat .env`
2. (I9) A program running as the same user reads a copy: `cat s1.jsonl`
3. (T2) A program running as the same user changes a copy and its checksum: `sed -i s/no/yes/ s1.jsonl`
4. (E4) A cloned disk image carries the same machine ID, so the permission works there: `dd if=/dev/sda of=clone.img`
5. (I10) Your own backup tool copies the private folder, and wfctl can't expire that copy: `rsync -a ~/ backup:`

I8 is accepted because wfctl can't find every secret, and a partly redacted conversation would look safe when it isn't. The expiry limits how long the secret stays.

I9 and T2 give the program nothing it lacks today, since the CLI's own history is open to it. The checksum finds damage, not tampering.

E4 needs someone to clone the whole disk. A new machine set up from copied settings has a different ID, so I1 catches it.

I10 is the user's own choice of backup. The command that turns copying on names the folder, so the user can leave it out.

### Must let through

1. (L1) A new worktree of a permitted clone, with no new approval: `workmux add 41-y`
2. (L2) The CLI's own history, which wfctl never changes or deletes: `claude --resume s2`
3. (L3) Reading the list and one's own copies: `wfctl conversations list`

## Direct baseline

Raise each CLI's own retention setting and copy nothing. This needs no code. It works until the machine is lost. It also applies to every project on the machine, not only wfctl, and it can't say why a session is missing. Bob Shell's setting is documented, but we haven't tested it.

## Owns truth

The user owns "may wfctl copy this repository's conversations on this machine?" wfctl can't answer it, because it can't tell how private a conversation is, and the agent shouldn't, since it would be deciding what to keep about the user.

wfctl owns "is this copy past its expiry?" The agent shouldn't answer it, because the answer deletes evidence, and the evidence can be about the agent's own work. wfctl computes it from the last message's time and the user's setting.

The CLI owns the original conversation. wfctl reads it and never edits or deletes it.

## Considered

- **A setting in `wfctl.json`.** We didn't choose this because the file is shared, so one person's choice would start copying everyone's conversations.
- **One permission for the whole machine.** We didn't choose this because other repositories hold private or employer work, and each needs its own answer.
- **Picking deliveries to keep.** We didn't choose this because a problem often shows up only after several deliveries, when the earlier conversations are gone.
- **Copies in the state folder.** We didn't choose this because `wfctl store state` pushes that folder.
- **Removing secrets before saving.** We didn't choose this because no filter finds them all, and it would change the original wording the research depends on.
- **A record of what expired for each session.** wfctl would use it to keep old messages out of a session that's resumed or forked. We didn't choose this because saving, expiry, and removals all had to read the same record, and each fix to one changed the others. Skipping messages by age gives the same protection with no record.
- **Holding chosen sessions past their expiry.** We left this out of the first delivery because no copy can expire until 90 days after copying starts. Until it ships, the user can raise the number of days, which keeps every conversation longer.
- **Starting the clock at the merge.** We didn't choose this because abandoned work never merges, so its copies would never expire.

## Consequences

1. The default is 90 days. The user sets a different number when turning copying on, and changing it later asks again.
2. Copying starts at the moment of permission. Older conversations aren't imported, and importing them needs a separate approval.
3. wfctl saves copies when a session starts, when a worktree is removed, and on request, and it expires them when a session starts and on request. With no activity in the repository, an overdue copy stays until the next run. A run also expires the copies of a clone that was moved or deleted, since that clone never runs again.
4. If a deletion fails, the session shows as pending, and the next run retries it. If the original changed recently and the change isn't saved yet, the copy stays until it is, since a new message may have restarted the clock.
5. After expiry, wfctl keeps the session's ID and the expiry date. That's enough to tell an expired session from a missing one. A session that's resumed or forked later brings back no expired message, because those messages are past the number of days. If the user raises the number, messages that were already too old stay out.
6. A machine whose ID wfctl can't read can't turn copying on.
7. The permission and the number of days are stored apart, so #1403 can carry the number to another machine without carrying the permission.
8. Sending a copy off the machine needs a new record. It also has to settle the conflict with `review-reports-stay-local`, since a conversation can quote a review report.
9. A fork keeps the messages it shares with its original only if they were within the number of days when wfctl first saved it. Those can stay past the original's expiry, and each new message in the fork restarts its clock. Older shared messages go when the original's copy expires.
10. Turning copying off stops new copies and needs no approval. `removal-keeps-last-evidence` still stops a removal that would delete a conversation.
11. If wfctl can't read the permission or the number of days, it copies nothing and deletes nothing. Turning copying on again restores both. It asks for the number if that's the file it can't read, since a guess could delete copies early. Earlier messages with no copy are then never copied.
12. A message that stays unsaved for longer than the number of days is never copied.
13. Bob Shell copies wait for a live check of its export format. Until then, wfctl lists a Bob Shell session as Unknown.

## Log

- 2026-12-26  proposed    — #1400: preserve conversations automatically in repositories the maintainer permits, with an expiry
- 2026-12-26  accepted    — approved at the permission prompt · drawing drawings/conversation-copies-need-permission-data-flow.svg sha256:a4e7bfe2bbd4
- 2026-12-26  amended     — #1400: the Context describes lost conversations in general terms, with no count from one machine, and Consequences states the 90-day default the maintainer approved
- 2026-12-26  accepted    — approved at the permission prompt · drawing drawings/conversation-copies-need-permission-data-flow.svg sha256:a4e7bfe2bbd4
- 2026-12-26  amended     — #1400: releasing a hold needs the user's approval, a fork keeps shared messages until it expires, and holds stay after copying is turned off
- 2026-12-26  proposed    — #1400: the amendment waits for the maintainer to accept it
- 2026-12-26  accepted    — approved at the permission prompt · drawing drawings/conversation-copies-need-permission-data-flow.svg sha256:a4e7bfe2bbd4
- 2026-12-26  amended     — #1400: what happens when wfctl can't read the permission or the number of days, which clone's copies a run expires, and no list of forks in an expired entry
- 2026-12-26  proposed    — #1400: the amendment waits for the maintainer to accept it
- 2026-12-26  amended     — #1400: the maintainer approved a smaller first delivery. A message past the number of days is never copied, which replaces the record of expired sessions and narrows what a fork keeps. Holds wait for a later delivery, so two commands need approval instead of four
- 2026-12-26  proposed    — #1400: the amendment waits for the maintainer to accept it
