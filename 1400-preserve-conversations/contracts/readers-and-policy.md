# Contract: CLI readers and the three parts

These are internal to `wfctl.evidence`. Other parts of wfctl use only the names under "What the package offers".

## Reader

`READERS` has one entry for each agent the install knows:

| Agent | Entry |
| --- | --- |
| `claude` | The Claude Code reader |
| `bob` | Not supported yet. The live check is tracked in #1400 |
| `codex`, `copilot` | Not supported |

A supported reader answers three questions, and never decides whether a removal stops:

| Question | Claude Code |
| --- | --- |
| Where does this CLI keep conversations? | The default folder, the one `CLAUDE_CONFIG_DIR` names now, and each one in the clone's folder list |
| Which main conversations are in this folder? | Each session's own file, by its resolved path, with its session ID, size, and modified time. Subagent files are only counted |
| What is on this line? | Its ID, time, speaker, and any tool result file it names |

The first two read no message, so a conversation wfctl can't read still has a location.

## Removal check

One function takes the worktree's path, the conversation files a reader found, and the accepted losses. It returns the files that stop the removal. It imports no reader and reads no file.

| Where the file is, with links resolved | Accepted loss | Result |
| --- | --- | --- |
| Outside the worktree | — | Doesn't stop |
| Inside | None, or given before the file was last modified | Stops |
| Inside | Given after the file was last modified | Warns that the conversation is lost |

Two cases have no file to judge, and both stop the removal:

1. The folder list exists and can't be read. The message names the file and says that deleting it lets the removal go on without what it held.
2. A configuration folder inside the worktree can't be opened. The message names it, and says to fix its permissions or move it out.

A session from an unsupported CLI, from Bob Shell, or with no CLI recorded comes from the event log and never reaches this function. Each CLI gets one warning line.

## What the package offers

| Name | Used by | Does |
| --- | --- | --- |
| `record_folder` | `wfctl start` | Adds the folder `CLAUDE_CONFIG_DIR` names to the clone's list |
| `save_at_start` | `wfctl start` | Runs the helper within the limit and returns the line to print, or nothing |
| `save_all` | `conversations save` | Expires and saves with no limit |
| `save_worktree` | The removal hook | Saves one worktree's conversations with no limit, and returns a warning for each one that failed |
| `removal_stops` | The removal hook | Runs the removal check and returns what stops the removal |
| `list_sessions`, `read_copy` | `list`, `show` | Read only |
| `turn_on`, `turn_off`, `accept_loss` | The matching commands | Take the lock and write |

`save_all` and `save_worktree` take no time limit as a parameter, so no caller can apply the session start's limit to them by mistake. `removal_stops` doesn't use what `save_worktree` returned.
