# Preserve agent conversations as evidence

Contexts: evidence-and-derivation, session-continuity, agent-host, workmux, install-and-drift, worktree-guard

## Problem Statement

We can see where our engineering workflow loses time, repeats work, or needs the maintainer more than it should, and improve it without lowering quality. To find that evidence, a maintainer can go back to the conversations behind recent work, including work that finished weeks ago, and see why it repeated, when its scope changed, and whether a decision was clear.

The reasoning, the evidence for each need, and the 90 or 180 day comparison are in `evidence-requirements.md`, beside this file.

## Recommended Direction

The maintainer turns preservation on once for a clone. From then on, wfctl saves every eligible conversation to a private folder on that machine and deletes each copy 90 days after the session's last message. Analysis stays a separate step with its own approval.

The work ships in three steps:

1. **Find.** wfctl lists every session and says what it knows about each one.
2. **Save and read back.** wfctl keeps checked copies, expires them, and shows a conversation in order.
3. **Move off the machine.** This is a separate delivery, #1406. It waits for its own decision record and a destination.

This design covers steps 1 and 2. #1400 stays open until its own acceptance criteria are met, which needs #1406 and the parts under "Not Doing" that move to a later delivery.

Saving, expiry, and the check before a removal are three separate parts. Each one reads only its own few facts, and none of them depends on another's result. `scope-reassessment.md` explains why, and the maintainer approved it on 2026-12-26.

## Behavior

### Commands

| Command | What it does | Your approval at the prompt |
| --- | --- | --- |
| `wfctl conversations on [--days N]` | Turns copying on for this clone, or changes the number of days | Yes |
| `wfctl conversations accept-loss <session>…` | Lets a removal delete a conversation kept inside the worktree | Yes |
| `wfctl conversations off` | Stops new copies. Existing ones still expire, and a removal still stops for a conversation inside the worktree | No |
| `wfctl conversations list` | Shows each session's state | No |
| `wfctl conversations save` | Saves and expires now | No |
| `wfctl conversations show <session>` | Prints a saved conversation in order | No |

`show` prints private text into the terminal, and into the agent's conversation if an agent runs it. Preserving a conversation doesn't authorize analyzing it, so an agent runs `show` only for a question the maintainer approved.

### Turning it on

```
$ wfctl conversations on
✓ copying on for ~/wfctl, on this machine, for your account
  copies: ~/.local/state/wfctl-private/wfctl/.conversations/
  each copy is deleted 90 days after the session's last message
  copies can hold any secret a tool printed. Leave this folder out of your backups to let them expire
  120 earlier sessions are not imported
```

### The list

```
$ wfctl conversations list
1400-preserve-conversations
  3f0a11d2  claude  saved, expires 2027-03-26
  91c0be12  claude  saved from 2026-12-26 on, earlier messages not saved
  c44d0a7f  claude  saved in part, 3 lines couldn't be read
40-example
  0be1f7aa  claude  original gone, the copy goes up to 2027-01-04
  5512ce90  claude  local only, not saved: disk full
  e02b7c11  claude  deletion pending since 2027-03-27: disk busy, retries on the next session start
  19ad3c55  claude  expired 2027-03-27
  aa7710ce  claude  Unknown: recorded on 2026-12-08, no conversation found on this machine
  (no ID)   bob     Unknown: a Bob Shell session ran here, and wfctl can't read its conversations yet

left out: 12 subagent conversations, 4.1 MB
12 sessions expire within 14 days. Last run: 2026-12-26 03:40
These copies are on this machine only. Losing it loses them.
```

With copying off, the list still shows what wfctl can find, and opens with `copying is off for this clone`. It never says `saved` for a session that has no complete copy.

### Starting a session

A session start prints nothing when every save worked. A failure prints one line, and the session starts either way:

```
⚠ 1 conversation couldn't be saved: disk full. Run `wfctl conversations list`
```

Saving adds at most 2 seconds to a session start. That's an upper bound, not a target, so a start with nothing new to save reads no conversation again. When the time runs out, the rest waits:

```
⚠ 14 conversations are waiting to be saved. The next session start continues, or run `wfctl conversations save`
```

The list shows each waiting conversation with the reason. wfctl saves the one with the oldest last message first, since the CLI deletes that one soonest. The limit applies only to a session start. A removal and the save command finish their work.

### Removing a worktree

Two things decide whether a removal stops: where the conversation is kept, and whether you accepted losing it.

| Copying | Conversation | What happens |
| --- | --- | --- |
| Never turned on | Any | Nothing changes from today |
| On | Outside the worktree, and its save works | The removal continues |
| On | Outside the worktree, and its save fails | It warns, names what isn't saved, and continues |
| Turned off | Outside the worktree | Nothing is saved, and the removal continues |
| On, or turned off | Inside the worktree | The removal stops until you move the conversation out or accept the loss |
| On, or turned off | From Bob Shell, until its follow-up ships, or from an unsupported CLI such as Codex | It warns in one line and continues |

Claude Code keeps conversations in your home folder, so most removals never stop. They stop only when `CLAUDE_CONFIG_DIR` points inside the worktree.

With copying on, wfctl saves the worktree's conversations before it checks. A complete copy doesn't let the removal continue, since wfctl can't tell whether the session is still open. The message says when there's a copy, so you know what you'd lose:

```
✗ removal stopped — this would delete 2 conversations kept inside the worktree
    5512ce90 (claude) has no complete copy: disk full
    3f0a11d2 (claude) has a complete copy until 2027-03-26
  To keep them, move this folder out of the worktree and retry:
    /home/me/wt/40-example/.claude-home
  To lose them instead, end those sessions and run this from another terminal:
    wfctl conversations accept-loss 5512ce90 3f0a11d2
```

Accepting a loss covers each named conversation as it was at that moment. If one changes afterward, the removal stops again. The check looks at every conversation inside the worktree, whatever branch it belongs to, since the removal deletes them all.

An unsupported session gets one line, and so does a Bob Shell session for now:

```
⚠ bob session on this branch: wfctl can't save Bob Shell conversations yet
⚠ codex session on this branch: wfctl doesn't save Codex conversations
```

A removal that only warns names the session and the command that saves the rest:

```
⚠ c44d0a7f (claude) isn't saved: 3 lines couldn't be read
    Claude Code keeps it outside this worktree. To try again: wfctl conversations save
  copies are on this machine only, so retiring it loses them
```

Two things save what a removal left behind, so it never depends on another session starting:

1. A session start in any worktree of the clone.
2. `wfctl conversations save`, run from any checkout of the clone.

If neither happens, the original stays in the CLI's own folder until the CLI deletes it. An incomplete copy never counts as saved and never replaces an earlier good one.

If someone removes a worktree without workmux, no hook runs. A Claude Code conversation outside the worktree is still in its own folder, so either save above can copy it.

### Which messages are copied

A message is copied if it was written while copying was on and it's no older than the number of days when wfctl saves it. That one rule covers sessions that were resumed, forked, or expired:

1. **Resumed after the copy expired.** The old messages are past the limit, so only the new ones are saved.
2. **Forked.** The fork keeps the shared messages that were within the limit when wfctl first saved it. Older ones go when the original's copy expires.
3. **Waiting too long.** A message that stays unsaved past the limit is never copied.

If you raise the number of days, messages that were already too old stay out.

### When wfctl can't read its own files

If wfctl can't read the permission or the number of days, it copies nothing and deletes nothing, and says how to fix it:

```
⚠ wfctl can't read how many days to keep conversations: settings.json is damaged
  Until that's fixed, nothing is saved and no expired copy is deleted.
  To fix it: wfctl conversations on --days <number>
```

Sessions still start, and a removal reads neither file, so it works as usual.

## Boundaries and Ownership

Two records settle who decides what:

1. `docs/architecture/conversation-copies-need-permission.md`: the user decides whether wfctl may copy, and wfctl computes when a copy has expired.
2. `docs/architecture/removal-keeps-last-evidence.md`: wfctl decides whether a removal would delete a conversation, and the user decides whether it's worth losing.

Where each fact is kept:

| Fact | Where | Why there |
| --- | --- | --- |
| The permission | The private folder, tied to the clone, the machine, and the account | One approval covers every worktree of the clone, since they share its Git folder. A copied folder doesn't match, so it grants nothing |
| The number of days | A separate file beside it | #1403 can carry the number to another machine without the permission |
| Copies and accepted losses | The private folder | `wfctl store state` never pushes it |
| What expired | The session's folder among the copies, with its ID and the date only | Tells an expired session from a missing one |
| Which folders `CLAUDE_CONFIG_DIR` has named | A file in the clone's Git folder | Git never pushes it, a session start can write it even when copying is off, and a removal can read it from a shell with a different setting |
| The original | The CLI's own folder | wfctl reads it and never changes it |

The folder is `.conversations`, with a leading dot, because the private folder names its other folders after branches. Git allows a branch called `conversations`, and it doesn't allow one that starts with a dot.

Claude Code keeps a folder of conversations for each path a session ran in. wfctl opens only the ones named after this clone's worktrees, including removed ones it saw before, so it reads no other project's conversations. It then asks Git which clone the working directory inside each file belongs to. The folder's name isn't enough, because two paths can produce the same name, and a worktree can hold another repository. If a worktree is gone, the session still counts if an earlier run matched it or a session start recorded it.

#1404 owns what the removal hook copies to the state folder. That includes the CLI's own files when `CLAUDE_CONFIG_DIR` is inside the worktree, since the same step copies them today. #1400 adds no second filter, and `on` doesn't ship until #1404 has.

Three contexts take on no new decision. The worktree guard and the install get the two approved commands as new rows in the table they already share (`prompt-approves-person-commands`). workmux keeps calling the same removal hook.

## Software design decisions

- docs/architecture/design/1400-copy-keeps-raw-lines.md — a copy holds the CLI's own lines, and wfctl chooses which ones go in
- docs/architecture/design/1400-one-reader-per-cli.md — each CLI has its own reader, and saving, expiry, and the removal check are separate

## Key Assumptions to Validate

- [ ] A forked Claude Code session keeps each message's original ID and time. Test it with a synthetic session.
- [ ] A line names its separate tool result file. Test it with a synthetic large result.
- [ ] A session start stays within the 2-second limit with a large backlog. Measure it before and after the change with synthetic files.
- [ ] macOS and Linux both give a machine ID wfctl can read. A machine without one can't turn copying on.
- [ ] Bob Shell's session ID, format, and storage. These stay Unknown until the live check.

## MVP Scope

In:

1. All six commands for Claude Code, on one machine.
2. Bob Shell sessions recorded, listed as Unknown, and warned about at a removal. Saving them is the immediate follow-up.
3. Synthetic tests for both settings, 90 and 180 days.

Out: step 3, saving Bob Shell conversations, and the first three items below.

## Not Doing (and Why)

- **Holds.** No copy can expire until 90 days after copying starts, so nothing needs one yet. Until they ship, a longer investigation raises the number of days, which keeps every conversation longer. #1400 stays open for them.
- **A check before a branch's saved state is deleted.** The copies and the originals are both outside that state. #932 adds the check when its cleanup needs one.
- **Finding out whether a session is open.** It would only let a removal continue when a conversation inside the worktree is fully copied. For now, that removal stops and asks.

- **Importing earlier sessions.** It needs its own approval.
- **Subagent conversations.** The list counts them. #1407 first decides what evidence the existing research needs.
- **Moving between evidence sources automatically.** The list shows the branch and session ID, and a reader uses those to find the matching review or measurement.
- **Removing secrets.** No filter finds them all, and a partly cleaned copy would look safe.
- **Analysis tools and summaries.** Preserving doesn't authorize analysis.
- **Resuming a recovered session.** #1400 asks for reading, not running.
- **Other CLIs and a general archive.** The approved scope is two CLIs.

## Open Questions

1. Settled on 2026-12-26: the maintainer accepted `removal-keeps-last-evidence`, and set 2 seconds as the most that saving may add to a session start.
2. Settled on 2026-12-26: the default is 90 days, and the user can change it. #1038 revisits it once its observation window is set.
3. Settled on 2026-12-26: the smaller first delivery in `scope-reassessment.md`. It replaces the earlier answers on forks, holds, and a copied conversation inside the worktree.
4. Whether to import the earlier sessions, before copying is turned on. Decides: maintainer.
5. The Bob Shell live check and its cost. Decides: maintainer.
6. The destination, and whether a conversation that quotes a review report may leave the machine, in #1406. Decides: maintainer.
