---
status: proposed
governs: evidence-and-derivation
---

# A conversation copy keeps the CLI's own lines

## Context

`conversation-copies-need-permission` sets two rules that a copy of the whole file can't follow:

1. Copying starts at the moment of permission, and a session can span that moment.
2. An expired session can be resumed or forked, and its old messages must not come back.

In both cases, the CLI's file holds messages wfctl may keep beside messages it may not. The research also depends on the original wording, and Claude Code's format changes between versions, so a copy has to stay readable after wfctl's reader is fixed.

## Verified

- Claude Code writes one JSON object per line, and `_log` in `wfctl/evidence/_measure/_claude.py` reads each line's `timestamp`.
- Some lines have no time. The comment in `_log` says Claude Code writes "thousands of lines with neither a time nor a branch, such as its title and mode lines".
- A forked session's file holds copies of the earlier messages. `tests/test_measure_claude.py` covers this for calls, prompts, and compactions.

## Assumed

- A copied message in a fork keeps its original ID and time. A synthetic fork made with a current Claude Code version would show otherwise.
- A separate tool result file is named in the line that refers to it. A synthetic session with a large tool result would show otherwise.
- Bob Shell's format fits this rule. It's Unknown until a live check, and a format with no ID or time for each message would need its own record.

## Direct baseline

Copy the CLI's whole file each time it changes, and keep a checksum. It takes one `shutil.copy2` and no parsing. A session that spans the permission is either copied with its earlier messages or not copied at all, and a resumed session brings its expired messages back.

## Decision

A copy holds the CLI's lines byte for byte, and wfctl chooses which lines go in:

1. A line with a time goes in when it was written while copying was on, is no older than the number of days, and isn't before the clone's earliest date. wfctl sets that date when the user raises the number of days, so a message that was already too old stays out.
2. A line with no time follows the last line before it that has one. If there is none, it follows the first line after it that has one.
3. A line already in the copy isn't added again, and a line the CLI later removes stays.
4. A line wfctl can't read is left out and counted, and the session shows as saved in part.

A separate tool result file is copied when a kept line names it. wfctl writes the new copy beside the old one, checks it, and then replaces the old one, so an interrupted save leaves the last good copy.

## Diagram

```
          baseline                              decision

stable    ┌──────────────┐                      ┌──────────────┐
          │ copy (whole  │                      │ copy (chosen │
          │ file)        │                      │ lines)       │
          └──────────────┘                      └──────────────┘
                 ▲ writes                              ▲ writes
          ┌──────────────┐                      ┌──────────────┐
          │ save         │                      │ save         │
          └──────────────┘                      └──────────────┘
                 │ reads file                     │ reads      │ reads
                 │                                ▼            ▼
                 │                       ┌─────────────┐  ┌────────────┐
                 │                       │ line reader │  │ permission,│
                 │                       │ (new)       │  │ days       │
                 │                       └─────────────┘  └────────────┘
                 ▼                                │ reads
          ┌──────────────┐                        ▼
volatile  │ CLI's file   │                      ┌──────────────┐
          └──────────────┘                      │ CLI's file   │
                                                └──────────────┘
```

The decision adds one component, the line reader, and two arrows. The change it absorbs is a new rule about which messages may be kept. In the baseline, no part of the code can apply such a rule, since a file is copied or it isn't. In the decision, the rule changes only what `save` asks before it writes a line.

## Considered

- **Convert each message to wfctl's own format.** Every CLI's copy would then look the same. We didn't choose this because a mistake in the reader would be permanent once the CLI deletes its file.
- **Keep whole files and hide the lines that aren't allowed.** We didn't choose this because the expired messages would still be on the disk.
- **A cutoff for each session.** A fork would keep every message it shares with its original. We didn't choose this because wfctl then needs a record for each session that saving, expiry, and removals all agree on, and plan review kept finding places where they didn't.

## Consequences

1. wfctl has to read a line's ID and time before it can save it, so a format change can reduce what's saved. The list then says `saved in part` with the count of unread lines, rather than `saved`.
2. Claude Code can summarize a long session when it compacts it. If a session is resumed after its copy expired, a new summary can describe old messages. It's a new message, so it's saved.
3. A fork's copy starts at the messages that were within the number of days when wfctl first saved it. Older ones exist only in the original's copy, until that expires.
4. A copy isn't a file `claude --resume` can open. Resuming a recovered session is out of scope for #1400.

## Verification

- A synthetic session that spans the permission is saved from that point, and every saved line equals the original line byte for byte.
- A synthetic session is expired, then resumed and forked. Neither copy has an old message, at 90 days and after a change to 180. A fork first saved before the expiry keeps the shared messages that were within the number of days.
- A save that stops partway leaves the earlier copy readable, and the next save finishes with no duplicate.

## Log

- 2026-12-26  proposed  — #1400 level 3, what a copy holds
- 2026-12-26  revised   — #1400: a line's time has to be inside a period when copying was on, and one cutoff for each session replaces the list of forks
- 2026-12-26  revised   — #1400: the smaller scope. A message's age replaces the cutoff for each session, and one date for the clone covers a higher number of days
