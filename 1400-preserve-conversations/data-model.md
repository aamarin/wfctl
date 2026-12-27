# Data model: Preserve agent conversations

The private folder for a clone is `$XDG_STATE_HOME/wfctl-private/<project>/.conversations/<clone ID>/`, readable only by the user. The clone ID is `core.checkout_id`, so two clones with one folder name stay apart. `wfctl store state` never pushes this folder.

## Files

| File | Holds | Written by | Read by |
| --- | --- | --- | --- |
| `permission.json` | The clone's Git folder, the machine's hashed ID, the account, and the periods when copying was on | `on`, `off` | Save, expiry, list |
| `settings.json` | The number of days, and `not_before` | `on` | Save, expiry, list |
| `copies/<cli>-<session>/` | One session's copy, or the date it expired | Save, expiry | Expiry, `list`, `show`, and the text of a removal's stop |
| `losses.json` | Each accepted loss: the session's ID and the time of the approval | `accept-loss` | The removal check |
| `seen.json` | What the last look found in each conversation file. It's a cache | Save | Save, list |
| `trying` | The conversation being read now | Save | Save |
| `last-run.json` | When wfctl last finished, and what's waiting | Every run | List |
| `lock` | Nothing. The system releases the lock on it when the process ends | — | Every command that writes |

Three things are kept elsewhere:

1. `<git folder>/wfctl/conversations` is a marker that holds the clone ID. `on` writes it, and nothing removes it. It grants nothing. A session start reads it to know there may be work, and a removal reads it to know copying was turned on at some point.
2. `<git folder>/wfctl/conversation-folders` lists each folder `CLAUDE_CONFIG_DIR` has named at a session start or `on`, one path per line. Git never pushes it.
3. The event log gets a `cli` line that names the CLI, the branch, and the session's own ID if it has one. It holds no path. With `WFCTL_AGENT` unset, the line says the CLI is unknown.

Every file is written whole under a temporary name and then renamed into place. The folder list is the one exception: a session start adds a line to its end.

## Permission

| Field | Rule |
| --- | --- |
| `clone`, `machine`, `account` | All three must match where wfctl runs. If one doesn't, wfctl copies nothing |
| `periods` | A list of start and end times. `on` opens a period and `off` closes it |

## Number of days

| Field | Rule |
| --- | --- |
| `days` | A whole number above zero. 90 unless the user gives another |
| `not_before` | No message before this time is copied. Empty at first. When `on` raises the number of days, it becomes the date the old number reached, so a message that was already too old stays out. It never moves back |

## Save: which messages are copied

A message goes into the copy when all three hold at the moment wfctl reads it:

1. It was written inside a period.
2. It isn't older than `days`.
3. It isn't before `not_before`.

The rule reads only the message's time and the two files above. It's the same for a session that was resumed, forked, or expired, so none of them needs a record. `1400-copy-keeps-raw-lines` says what happens to a line with no time.

A message already in the copy stays until the copy is deleted.

## Copy

A session's folder holds a version folder, with `conversation.jsonl` and `tool-results/`, and a `copy.json` that names it. `copy.json` also holds the first and last message times, the CLI's version, the working folder, the branches, the version of the original it was made from (path, size, modified time, and file number), the number of lines that couldn't be read, the missing tool results, the size and SHA-256 hash of each file, and when it was saved.

A save writes a new version folder, checks its hashes, and then replaces `copy.json`. The old version folder is deleted after that. A version folder `copy.json` doesn't name is left over from an interrupted run, and the next save deletes it.

A copy is **complete** when its files are there with their recorded sizes, no line was unreadable, no named tool result is missing, and the original hasn't changed since the copy was made. `show` checks the hashes too. A copy that starts at the permission can still be complete. The list gives the time it starts from.

If a copy is damaged, the next save builds a new version from the lines it can still read and the original's allowed messages, and the session shows as saved in part. If `copy.json` can't be read, wfctl works out the times from the lines, and uses the folder's modified time if it can't.

## Expiry: when a copy is deleted

A copy is deleted when its last message is older than `days`. There's one exception. If copying is on, and the original changed since the copy was made and was modified within `days`, the copy stays until the change is saved, because a new message may have restarted the clock. An original that can't be read holds up the deletion only until its own modified time is older than `days`.

wfctl deletes the version folder first, and then replaces `copy.json` with one that holds only the session's ID and the expiry date. If the deletion stops partway, the old `copy.json` is still there and still overdue, so the next run finishes it.

## Removal check: when a removal stops

The check runs only if the marker exists. It looks in the default configuration folder, the one `CLAUDE_CONFIG_DIR` names now, and each one in the folder list. A main conversation file whose resolved path is inside the worktree stops the removal, unless `losses.json` names its session with an approval time after the file was last modified.

It reads neither the permission nor the number of days.

## The cache

`seen.json` holds, for each conversation file, its size, modified time, and file number at the last look, its last message's time, its branches, whether Git tied it to this clone, and whether an earlier run stopped while reading it. It also holds each worktree path Git has listed, so a removed worktree's conversations can still be found. It saves reading a file twice, and nothing is deleted because of it. If it can't be read, wfctl looks at every file again. A session whose worktree is gone then needs a `cli` line or a copy to be found and matched again.

## A file wfctl can't read

| File | What happens | How the user restores it |
| --- | --- | --- |
| `permission.json` or `settings.json`, damaged, or missing when the marker holds this clone's ID | wfctl copies nothing and deletes nothing in this clone, and each session start says so. Listing and removals go on | `on --days N` for the number of days, or `on` for the permission. `on` without `--days` refuses if the number can't be read. Either one sets `not_before` to now, so earlier messages with no copy are never copied. Copies already made keep their dates. `on` prints this before it changes anything |
| The folder list | A removal stops. Everything else goes on with the other two folders | Delete the file. The next session start adds its folder again |
| `losses.json` | It counts as empty, so a removal stops | `accept-loss` writes a new one |
| A copy | The session shows as saved in part | The next save, if the original is still there |
| The branch's event log | A removal prints one warning that wfctl can't tell which other CLIs ran. The list says the same | Fix or move the file |

A missing folder list, `losses.json`, or event log is normal and means there's nothing in it. `seen.json`, `trying`, and `last-run.json` decide nothing, so wfctl writes them again.

## Session states

| State | When |
| --- | --- |
| pending deletion | The copy is overdue and hasn't been deleted yet |
| saved in part | A copy exists, and a line, a tool result, or a newer message is missing from it |
| original gone | A copy exists, and the CLI has deleted the conversation. The list says the copy goes up to its last message, since wfctl can't tell whether anything came later |
| saved | A complete copy exists |
| local only | The CLI has the conversation with a message wfctl may copy, and there's no copy. The reason can be "waiting: the session start ran out of time" |
| expired | The copy was deleted on schedule |
| left out | A subagent conversation, or one with no message wfctl may copy, with the reason |
| Unknown | wfctl can't find or read the conversation, or can't tie it to the clone |

If more than one applies, the first one in this table wins. An expired session that was resumed is listed by its new messages.
