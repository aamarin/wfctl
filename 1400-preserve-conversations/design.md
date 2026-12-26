# Preserve agent conversations as evidence

Contexts: evidence-and-derivation, session-continuity, agent-host, workmux, install-and-drift, worktree-guard

## Problem Statement

A maintainer can go back to the conversations behind recent work, including work that finished weeks ago, and see why it repeated, when its scope changed, and whether a decision was clear.

The reasoning, the evidence for each need, and the 90 or 180 day comparison are in `evidence-requirements.md`, beside this file.

## Recommended Direction

The maintainer turns preservation on once for a clone. From then on, wfctl saves every eligible conversation to a private folder on that machine and deletes each copy 90 days after the session's last message. Analysis stays a separate step with its own approval.

The work ships in three steps:

1. **Find.** wfctl lists every session and says what it knows about each one.
2. **Save and read back.** wfctl keeps checked copies, expires them, and shows a conversation in order.
3. **Move off the machine.** This is a separate delivery, #1406. It waits for its own decision record and a destination.

This design covers steps 1 and 2. #1400 stays open until its own acceptance criteria are met, which needs #1406.

## Behavior

### Commands

| Command | What it does | Your approval at the prompt |
| --- | --- | --- |
| `wfctl conversations on [--days N]` | Turns copying on for this clone, or changes the number of days | Yes |
| `wfctl conversations hold <session> --question "…" --review-by <date>` | Keeps a session past its expiry | Yes |
| `wfctl conversations accept-loss <branch>` | Lets a removal continue without a checked copy | Yes |
| `wfctl conversations off` | Stops new copies. Existing ones still expire | No |
| `wfctl conversations release <session>` | Ends a hold | No |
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
  0be1f7aa  claude  held for "why reviews repeat", review by 2027-04-01
  5512ce90  claude  local only, not saved: disk full
  e02b7c11  claude  deletion pending since 2027-03-27: disk busy, retries on the next session start
  19ad3c55  claude  expired 2027-03-27
  aa7710ce  claude  Unknown: recorded on 2026-12-08, no conversation found on this machine
  (no ID)   bob     Unknown: a Bob Shell session ran here, and wfctl can't read its conversations yet

left out: 12 subagent conversations, 4.1 MB
12 sessions expire within 14 days. Last run: 2026-12-26 03:40
These copies are on this machine only. Losing it loses them.
```

With copying off, the list still shows what wfctl can find, and opens with `copying is off for this clone`. It never says `saved` for a session that has no checked copy.

### Starting a session

A session start prints nothing when every save worked. A failure prints one line, and the session starts either way:

```
⚠ 1 conversation couldn't be saved: disk full. Run `wfctl conversations list`
```

Saving adds at most 2 seconds to a session start. That's an upper bound, not a target, so a start with nothing new to save reads no conversation again. When the time runs out, the rest waits:

```
⚠ 14 conversations are waiting to be saved. The next session start continues, or run `wfctl conversations save`
```

The list shows each waiting conversation with the reason. wfctl saves the one with the oldest last message first, since the CLI deletes that one soonest. The limit applies only to a session start. A removal, the save command, and the check before state deletion finish their work, and they treat a waiting conversation as unsaved.

### Removing a worktree

| Copying | Conversation | Save | What happens |
| --- | --- | --- | --- |
| Off | Any | Not tried | Nothing changes from today |
| On | Outside the worktree | Works | The removal continues |
| On | Outside the worktree | Fails, or the session is still being written | It warns, names what isn't saved, and continues |
| On | Could be destroyed, or wfctl can't tell where it is | Works, and the session has ended | The removal continues |
| On | Could be destroyed, or wfctl can't tell where it is | Fails, or the session is active or can't be checked | The removal stops |
| On | From an unsupported CLI, such as Codex or Copilot | Not tried | It warns in one line and continues |

One policy produces these results for every CLI. Each supported CLI's integration only reports where the conversation is, whether the session is active, and whether a complete checked copy exists. A file that stopped changing never counts as an ended session.

```
✗ removal stopped — this could destroy the last copy of a conversation
    bob, session ID unknown: wfctl can't save Bob Shell conversations yet
  To keep it, export it to a folder outside this worktree first. wfctl can't check that export, so then run:
    wfctl conversations accept-loss 40-example
```

An unsupported session gets one line:

```
⚠ codex session on this branch: wfctl doesn't save Codex conversations
```

A removal that only warns names the session and the command that saves the rest:

```
⚠ c44d0a7f (claude) is still being written, saved up to 14:02
    Claude Code keeps the rest outside this worktree. To save it: wfctl conversations save
  copies are on this machine only, so retiring it loses them
```

Each of these saves what a removal left behind, so none of it depends on another session starting:

1. A session start in any worktree of the clone.
2. The removal of another worktree of the clone.
3. `wfctl conversations save`, run from any checkout of the clone.

If none of these happens, the original stays in the CLI's own folder until the CLI deletes it. An incomplete copy never counts as saved and never replaces an earlier good one.

Accepting a loss covers the sessions wfctl knew about at that moment. A session that starts afterward stops the removal again.

If someone removes a worktree without workmux, no hook runs. A Claude Code conversation is still in its own folder, so any of the three saves above can copy it. wfctl can't stop the loss of a Bob Shell conversation in that case, and the list shows it as Unknown.

## Boundaries and Ownership

Two records settle who decides what:

1. `docs/architecture/conversation-copies-need-permission.md`: the user decides whether wfctl may copy, and wfctl computes when a copy has expired.
2. `docs/architecture/removal-keeps-last-evidence.md`: wfctl decides whether a removal could destroy the last copy, and the user decides whether a conversation is worth losing.

Where each fact is kept:

| Fact | Where | Why there |
| --- | --- | --- |
| The permission | The private folder, tied to the clone, the machine, and the account | One approval covers every worktree of the clone, since they share its Git folder. A copied folder doesn't match, so it grants nothing |
| The number of days | A separate file beside it | #1403 can carry the number to another machine without the permission |
| Copies, holds, and accepted losses | The private folder | `wfctl store state` never pushes it |
| What expired | The private folder, with no message text | Tells an expired session from a missing one |
| The original | The CLI's own folder | wfctl reads it and never changes it |

The folder is `.conversations`, with a leading dot, because the private folder names its other folders after branches. Git allows a branch called `conversations`, and it doesn't allow one that starts with a dot.

wfctl finds sessions by the worktree paths Git lists. Each run saves those paths, so a removed worktree's sessions can still be found. It then checks the working directory inside each file, because two paths can produce the same folder name.

Three contexts take on no new decision. The worktree guard and the install get the three approved commands as new rows in the table they already share (`prompt-approves-person-commands`). workmux keeps calling the same removal hook.

## Software design decisions

- docs/architecture/design/1400-copy-keeps-raw-lines.md — a copy holds the CLI's own lines, and wfctl chooses which ones go in
- docs/architecture/design/1400-one-reader-per-cli.md — each CLI has its own reader, and one store applies the rules

## Key Assumptions to Validate

- [ ] A forked Claude Code session keeps each message's original ID and time. Test it with a synthetic session.
- [ ] A line names its separate tool result file. Test it with a synthetic large result.
- [ ] A session start stays within the 2-second limit with a large backlog. Measure it before and after the change with synthetic files.
- [ ] macOS and Linux both give a machine ID wfctl can read. A machine without one can't turn copying on.
- [ ] `claude agents --json` lists a synthetic session kept in a `CLAUDE_CONFIG_DIR` inside a worktree, and stops listing it after it ends. We confirmed only that an empty config folder gives an empty list, on version 2.1.358.
- [ ] Bob Shell's session ID, format, storage, and how it reports an ended session. These stay Unknown until the live check.

## MVP Scope

In:

1. All eight commands for Claude Code, on one machine.
2. Bob Shell sessions recorded and listed as Unknown, with the removal rule.
3. Synthetic tests for both settings, 90 and 180 days.

Out: step 3, and saving Bob Shell conversations.

## Not Doing (and Why)

- **Importing earlier sessions.** It needs its own approval.
- **Subagent conversations.** The list counts them. A hold can include them while they exist, which comes after the first release.
- **Removing secrets.** No filter finds them all, and a partly cleaned copy would look safe.
- **Analysis tools and summaries.** Preserving doesn't authorize analysis.
- **Resuming a recovered session.** #1400 asks for reading, not running.
- **Other CLIs and a general archive.** The approved scope is two CLIs.

## Open Questions

1. Settled on 2026-12-26: the maintainer accepted `removal-keeps-last-evidence`, and set 2 seconds as the most that saving may add to a session start.
2. Settled on 2026-12-26: the default is 90 days, and the user can change it. #1038 revisits it once its observation window is set.
3. Whether to import the earlier sessions, before copying is turned on. Decides: maintainer.
4. The Bob Shell live check and its cost. Decides: maintainer.
5. The destination, and whether a conversation that quotes a review report may leave the machine, in #1406. Decides: maintainer.
