---
status: proposed
governs: evidence-and-derivation, session-continuity, agent-host
---

# Each CLI has its own conversation reader

## Context

Claude Code and Bob Shell keep conversations in different places and formats, and each changes on its own schedule. Bob Shell's format is Unknown until a live check. The rules for permission, expiry, and removal are the same for both.

wfctl already has a Claude Code reader in `_measure`. It exists to count, and its records hold no message text, since they're stored with the specs and pushed.

`agent-facts-stay-per-context` requires an entry for every agent, and `contexts-are-packages` lets the removal hook import `wfctl.evidence` but not a module inside it.

## Verified

- `READERS` in `wfctl/evidence/_measure/__init__.py` has an entry for `claude`, `codex`, `bob`, and `copilot`, and only `claude` names a module.
- `_Reader` in `_measure/_claude.py` keeps one branch's lines and turns them into counts and flags. It keeps no text.
- `wfctl hook worktree-remove` runs its checks before it writes, and exits 0 on an error it didn't expect.
- `checkout_id` in `wfctl/core/_private.py` gives each clone an ID, and a clone copied with `cp` gets a different one.

## Assumed

- Bob Shell's reader can offer the same functions. If a task can be exported only by hand, its reader takes the exported file instead of finding it, and the rest stays the same.

## Direct baseline

Add the text to `_measure/_claude.py`, and branch on the agent's name in the save, list, and removal code. It adds no package. Each of those three places then knows both CLIs, and the reader whose output is pushed also handles private text.

## Decision

A new package, `wfctl/evidence/_conversations/`, has one reader module for each CLI and one store.

1. A reader says which folders its CLI uses, lists the conversation files in each one, and yields each line with its ID, time, and speaker.
2. Saving, expiry, and the removal check are three modules. None of them imports another or names a CLI, and the store under them holds the copies and the lock.
3. The removal check in `removal-keeps-last-evidence` is one function. It takes the worktree's path, the files a reader found, and the accepted losses, and returns the files that stop the removal. It reads no file, so a test can run every case without either CLI.
4. A `READERS` table lists every agent. Codex and Copilot say `unsupported`, since #1400 leaves them out, so their sessions only warn. Bob Shell also only warns until its live check, tracked in #1400.
5. The session start and the removal hook call only functions that `wfctl.evidence` exports.

The Claude Code reader takes the rule for naming a log folder from `_measure`, so that rule stays in one place. It also asks Git which clone the working directory written in the file belongs to, because two paths can produce the same folder name, and a worktree can hold another repository.

## Diagram

```
          baseline                              decision

stable                                          ┌─────────────┐
                                                │ store (new) │
                                                └─────────────┘
                                                 ▲    ▲     │ calls
                                                 │    │     ▼
                                                 │    │  ┌──────────────┐
                                                 │    │  │ READERS (new)│
                                                 │    │  └──────────────┘
                                                 │    │     │        │
════ evidence → session continuity (R6) ═════════╪════╪═════╪════════╪════
                                                 │    │     ▼        ▼
volatile  ┌──────┐ ┌──────┐ ┌─────────┐   ┌───────┐ ┌───────┐ ┌──────┐ ┌─────┐
          │ save │ │ list │ │ removal │   │ start │ │removal│ │claude│ │ bob │
          └──────┘ └──────┘ └─────────┘   └───────┘ └───────┘ │ (new)│ │(new)│
            │  │     │  │     │  │                            └──────┘ └─────┘
            ▼  ▼     ▼  ▼     ▼  ▼
          claude and bob formats
```

The divider is the arrow the Context Map already has. The change this absorbs is a new format from one CLI. In the baseline, six arrows reach the two formats, and a Bob Shell change touches three of them. In the decision, it touches one.

## Considered

- **One `if agent ==` in each place.** This is the direct baseline. With one CLI, it would be the better choice. We didn't choose it because #1400 needs both, and Bob Shell's half will change after its live check.
- **A removal rule inside each reader.** We didn't choose this because the rule is the same for every CLI, and two copies of it could drift apart.
- **A plugin interface other CLIs can register with.** We didn't choose this because the approved scope asks for no general framework.
- **A new bounded context for conversations.** We didn't choose this because "what happened, and can we prove it" is already what evidence and derivation answers.

## Consequences

1. Two modules read Claude Code's files, and a format change can affect both. They read different fields, and only the folder rule is shared.
2. The removal check needs its own error handling. The hook lets a removal continue after an unexpected error, but `removal-keeps-last-evidence` stops one for any conversation inside the worktree. The reader finds the files before it reads any message, so one it can't read is still checked.
3. Bob Shell ships first as an entry with no reader, so its sessions show in the list before wfctl can save them.

## Verification

- A test fails when an agent in the install list has no `READERS` entry.
- A test runs the store with a made-up reader, which shows the store depends on no CLI.
- A test runs the removal check on files inside and outside the worktree, with and without an accepted loss, and with no reader at all. Separate tests check what each reader reports.
- `.github/scripts/check_imports.py` passes with no new baseline line and no new arrow.
- A removal stops for a conversation inside the worktree when the hook fails before the check. With copying never turned on, it continues.

## Log

- 2026-12-26  proposed  — #1400 level 3, where each CLI's reader lives
- 2026-12-26  revised   — #1400: the removal policy is one function, and each reader only reports facts
- 2026-12-26  revised   — #1400: one function says which sessions are covered, and turning preservation off keeps the removal check
- 2026-12-26  revised   — #1400: the smaller scope. Saving, expiry, and the removal check are separate modules, and a reader no longer reports whether a session is open
