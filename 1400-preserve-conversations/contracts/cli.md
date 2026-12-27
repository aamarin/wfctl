# Contract: commands and messages

## Commands

| Command | Approval | Exit 0 | Exit 1 |
| --- | --- | --- | --- |
| `wfctl conversations on [--days N]` | Asks | Copying is on, or the number of days changed | No machine ID, an unsafe private folder, missing protections, a helper that can't start, a host that can't ask, a number of days that can't be read and no `--days`, or a lock it never got |
| `wfctl conversations accept-loss <session>…` | Asks | The loss is recorded for those sessions, as they are now | No conversation with that ID is inside a worktree of this clone, or a lock it never got |
| `wfctl conversations off` | None | New copies stop | The change couldn't be saved, so copying may still be on. The reason is printed |
| `wfctl conversations list` | None | Always, also with copying off | The saved data can't be read |
| `wfctl conversations save` | None | Nothing is left unsaved | Something couldn't be saved. Each one is named with its reason |
| `wfctl conversations show <session>` | None | The conversation printed | No copy |

1. `--days` takes a whole number above zero. Anything else exits 2. Without it, `on` keeps the saved number and uses 90 only the first time. It prints the number either way.
2. A session can be given by the first characters of its ID. If two match, the command lists both and exits 1.
3. The stop message prints the whole `accept-loss` command with the session IDs, so the user sees them at the prompt.
4. In the user's own terminal, where no prompt appears, the two approved commands print what they're about to do and need `--yes`, as `wfctl arch accept` does.
5. The two approved commands refuse to run under Claude Code when their ask rules or the guard hook are missing. No other command checks for these two rules.
6. The two approved commands refuse `uv run`, wrapped, and chained forms, as the other person-only commands do.
7. With copying off, `save` makes no new copy and says that copying is off. It still deletes expired ones, and exits 0.
8. `off` works in a clone whose permission doesn't match, such as one that was moved. It writes a permission for this clone with no open period, so the warning at each session start ends.
9. `list` shows each branch a conversation names, or Unknown. It links to no review or measurement.
10. `list` and `show` end with a line saying that permission to copy doesn't allow an agent to read, analyze, or publish a conversation.
11. `on`, `off`, `accept-loss`, and `save` take the same lock as a session start (`research.md` R11).

## `wfctl start`

Saving never changes the exit code. It prints nothing when everything worked, and otherwise one line:

| What happened | Line |
| --- | --- |
| The time ran out | ``⚠ 14 conversations are waiting to be saved. The next session start continues, or run `wfctl conversations save` `` |
| A save failed | ``⚠ 1 conversation couldn't be saved: disk full. Run `wfctl conversations list` `` |
| Both | One line with both counts, naming `wfctl conversations list` |
| The time ran out before wfctl could count | ``⚠ conversations weren't checked in time. Run `wfctl conversations save` `` |
| An overdue copy couldn't be deleted in time | ``⚠ 2 expired copies are waiting to be deleted. The next session start continues, or run `wfctl conversations save` `` |
| The helper ended without a result | ``⚠ conversations weren't saved: the helper didn't run. Run `wfctl conversations save` `` |
| The marker holds another clone's ID, and no permission matches | ``⚠ conversation copying is off here: this clone was moved, renamed, or copied. Run `wfctl conversations on` to turn it on, or `wfctl conversations off` to stop this message`` |
| Another run holds the lock | Nothing. That run reports its own result. If no run has finished for a day: ``⚠ conversations were last saved on 2026-12-25: another run is still going`` |
| wfctl can't read the permission or the number of days | ``⚠ wfctl can't read how many days to keep conversations: settings.json is damaged. Nothing is saved or deleted until you run `wfctl conversations on --days <number>` ``. The permission's line names `wfctl conversations on` |

## `wfctl hook worktree-remove`

If the marker doesn't exist, copying was never turned on, and the output and the exit code don't change. Otherwise:

1. The existing checks run first. If one stops the removal, no conversation is checked or saved, and the "Remove anyway" line adds: `conversations weren't checked, so forcing this can lose one kept inside the worktree`.
2. With copying on, wfctl saves the worktree's conversations with no time limit. A failure becomes a warning and never decides whether the removal stops.
3. wfctl looks for main conversations inside the worktree. If it finds one with no accepted loss, or can't tell, the hook exits 1 before it copies or saves anything else.
4. When a conversation stops the removal, the hook prints the folder to move and the `accept-loss` command in place of the "Remove anyway" line.
5. If the hook fails before step 3, it still runs step 3.
6. A warning names the session, why it isn't saved, and `wfctl conversations save`.

The hook doesn't filter the untracked files it copies to the state folder. #1404 owns that step, including the CLI's own conversation files.

`design.md` shows the text of each message.
