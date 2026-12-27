---
status: proposed
diagram: sequence
governs: evidence-and-derivation, session-continuity, workmux, agent-host
---

# A removal stops for a conversation inside the worktree

## Decision

Once the user turns on conversation copies in a clone, a worktree removal stops if a supported CLI keeps a main conversation inside that worktree. It goes ahead when the user moves the conversation out or accepts losing it. A conversation kept anywhere else never stops a removal, and a failed save only warns.

The check depends on two facts: where each conversation file is, and what the user accepted. It doesn't depend on whether wfctl has a copy, whether copying is on now, which branch the conversation belongs to, or whether its session is open. If wfctl can't read the list of folders to check, or can't open one inside the worktree, the removal stops and says how to fix it.

Claude Code is supported first, and IBM Bob Shell follows once a live check shows how it keeps its conversations. Until then, a Bob Shell session gets a short warning and never stops a removal, the same as a session from any other CLI.

## Boundary

```mermaid
sequenceDiagram
  participant U as user
  participant H as removal hook
  participant C as CLI integration
  participant P as private copies
  U->>H: remove the worktree
  opt copying is on
    H->>P: save the worktree's conversations
    P-->>H: a warning for each one that failed
  end
  opt session from an unsupported CLI
    H--xP: warning, nothing is saved
  end
  H->>C: which conversation files are inside the worktree?
  C-->>H: each file and when it last changed
  alt a file is inside, and no accepted loss covers it
    H--xU: removal stops and names the folder and the session
    U->>H: move the folder out, or accept the loss, and retry
  else nothing is inside
    H-->>U: the removal goes ahead
  end
```

The first crossed arrow saves nothing, and the second one stops the removal. The result of a save never reaches the check.

## Context

The two CLIs keep conversations in different places. Claude Code keeps them in the user's home folder, so removing a worktree leaves them alone unless `CLAUDE_CONFIG_DIR` points inside the worktree. IBM doesn't document where Bob Shell keeps its tasks, or whether they can be listed once their folder is gone.

An earlier version of this decision let a removal continue when a conversation inside the worktree had a complete copy and its session had ended. To answer that, wfctl needed a shared definition of a protected session, a way to tell whether a session is open, and a result for every file it couldn't read. Most of the problems found in three plan reviews came from those rules, and they protected a setup few people use.

What each CLI documents, read on 2026-12-26:

| Fact | Claude Code | Bob Shell |
| --- | --- | --- |
| Location | Documented: `~/.claude/projects/`, or `projects/` inside `CLAUDE_CONFIG_DIR` | Unknown. No page gives the path |

## Direct baseline

Warn in every case and let the removal go ahead, as the hook does today when a measurement fails (`removal-hook-measures-branch`). That's right for a measurement, which can be repeated from `main`. A destroyed conversation can't be recreated.

## Owns truth

wfctl decides whether a removal would delete a conversation. The agent shouldn't decide it, because it's often the one that wants the worktree gone.

Each CLI is the source for where its conversations are.

The user decides whether a conversation is worth losing. wfctl can't, since it can't tell which conversations matter.

## Considered

- **Let the removal continue when a complete copy exists and the session has ended.** This would ask the user less often. We didn't choose it for the first delivery because it needs the three rules described under Context. It can be added later, since it only removes a stop.
- **Stop every removal whose save failed.** We didn't choose this because a Claude Code conversation normally survives the removal, so the stop would protect nothing.
- **Warn for every CLI.** This is the direct baseline. We didn't choose this because a conversation inside the worktree would be lost.
- **A separate removal rule for each CLI.** We didn't choose this because the rule about losing evidence is the same for both. Two copies of it could drift apart, and each would need its own tests.
- **Check only the branch's own conversations.** We didn't choose this because a worktree can hold conversations recorded on another branch, such as after it switched branches. The removal would delete them without a warning.
- **End the check when copying is turned off.** We didn't choose this because an agent whose removal was stopped could turn copying off and retry, and the user would lose a conversation without being asked.
- **Stop for unsupported CLIs too.** We didn't choose this because wfctl can't save those conversations, so the user would have to accept a loss on every removal.

## Consequences

1. A user who keeps `CLAUDE_CONFIG_DIR` inside a worktree is stopped at every removal, even when every conversation is saved. The stop says which ones have a complete copy and until when. Moving the folder outside the worktree ends the stops.
2. The check covers a conversation from another branch, from before copying was turned on, from after it was turned off, and from another repository, as long as the file is inside the worktree. Subagent conversations are stored beside their main one, so they're covered with it.
3. An accepted loss names its sessions and covers each one as it was at that moment. If the file changes afterward, the removal stops again. An open session writes to its own file, so the stop tells the user to end it first and accept the loss from another terminal.
4. When `CLAUDE_CONFIG_DIR` names a folder, each session start adds it to a list in the clone's Git folder, with copying on or off, because the removal can run from a shell with a different setting. Git never pushes that list. A folder that no session start recorded isn't checked, so a removal can delete a conversation there with no warning.
5. If a message is written between the check and the deletion, it can still be lost. No workmux hook covers that moment.
6. With copying on, the hook saves the worktree's conversations before the check. If a save fails, the warning names `wfctl conversations save`, which works from any checkout of the clone. A session start in any worktree saves the rest too. If neither happens, the original stays where the CLI keeps it until the CLI deletes it on its own schedule.
7. An incomplete copy never replaces an earlier good one.
8. If the hook fails before the check, it still runs the check.
9. A Bob Shell session only warns until its integration ships. The maintainer reports that Bob Shell doesn't keep conversations in the worktree, and a live check will confirm it. If that's wrong, a removal before then can lose a Bob Shell conversation, as it can today.
10. A session with no CLI recorded, such as one started with `WFCTL_AGENT` unset, warns and shows as Unknown. Stopping would hold up every removal in a setup that never names its agent.
11. This decision protects against removing a worktree, not against losing the machine. Each removal that saves a conversation or leaves one unsaved says the copies are on this machine only. Copying conversations off the machine is a separate delivery under #1400, and until it ships, retiring a machine loses its conversations.
12. Deleting a branch's saved state isn't covered here. The copies and the originals are both outside that state. #932 decides whether its cleanup needs a check.
13. A repository that never turned on conversation copies sees no change.
14. The removal hook already copies untracked files to the state folder, which can be pushed. #1404 owns keeping conversation files out of that copy, and copying can't be turned on until it ships.

## Log

- 2026-12-26  proposed    — #1400: decide the removal behavior separately for Claude Code and Bob Shell
- 2026-12-26  accepted    — approved at the permission prompt
- 2026-12-26  amended     — #1400: workmux has no hook after a removal, so the hook finishes its checks before it. Later saves don't depend on a new session starting, an incomplete copy counts as a failed save, a failed read warns when the original is outside the worktree, and state deletion checks again
- 2026-12-26  proposed    — #1400: the maintainer asked for a clarification before accepting the amendment, so the record waits for acceptance again. One policy covers every CLI and reads facts each integration reports, a conversation inside the worktree needs an ended session as well as a checked copy, and unsupported CLIs only warn
- 2026-12-26  accepted    — approved at the permission prompt
- 2026-12-26  amended     — #1400: Claude Code ships first, so a Bob Shell session only warns until its integration ships. A session wfctl may not copy never stops a removal, and a file wfctl can't read stops one only when the conversation is inside the worktree or its location is Unknown
- 2026-12-26  proposed    — #1400: the amendment waits for the maintainer to accept it
- 2026-12-26  amended     — #1400: the maintainer decided that a removal checks every eligible conversation inside the worktree, whatever its branch, and that turning copying off keeps the check for sessions already recorded
- 2026-12-26  accepted    — approved at the permission prompt
- 2026-12-26  amended     — #1400: one definition says which sessions are covered, everywhere. wfctl refuses destructive cleanup when it can't read its own files, an accepted loss covers messages up to that moment, a removal no longer saves other branches' conversations, and #1404 owns what the hook copies to the state folder
- 2026-12-26  proposed    — #1400: the amendment waits for the maintainer to accept it
- 2026-12-26  amended     — #1400: the maintainer approved a smaller first delivery. A conversation inside the worktree always stops the removal, even with a complete copy, and the check no longer reads copies, session activity, or a definition of a protected session. The check before a state deletion moves to #932
- 2026-12-26  proposed    — #1400: the amendment waits for the maintainer to accept it
