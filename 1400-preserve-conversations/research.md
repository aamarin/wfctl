# Research: Preserve agent conversations

Each decision below settles one open point in the plan. Timings come from a throwaway script on made-up files. They show whether an approach is feasible, and they don't replace the measurements in C61. A number that's missing here belonged to a decision the smaller scope removed.

## R1. How a session start stays within 2 seconds

- **Decision**: `wfctl start` runs the saving in a helper process. The helper stops taking new work after 1.5 seconds. `wfctl start` stops waiting at 1.8 seconds, ends the helper, prints one line, and returns. It doesn't wait for the helper to exit, since a read stuck on a network disk can keep an ended process in place.
- **The lock**: Every command that writes takes a system lock with `fcntl.flock`, as other parts of wfctl already do. The system releases it when the process ends, so a killed save or removal leaves nothing behind and no rule has to guess whether a lock is abandoned. We checked this by killing a process that held one. If a helper is stuck in a read the system can't interrupt, its lock stays until the disk answers. Session starts then say when conversations were last saved.
- **Rationale**: Python can't interrupt a read that never returns, and reading one very long line can block every thread in the process. Ending a separate process works in both cases. In a synthetic test, a helper stuck on a read was ended on time, and starting a helper took about 0.03 seconds.
- **Alternatives considered**:
  - A thread in the same process. We didn't choose this because one long line can hold up the main thread past the limit.
  - A background process that keeps saving after the session starts. We didn't choose this because nobody would see a failure, and it could still be writing while a worktree is removed.
  - Checking the clock between files. This is the simplest option, and we didn't choose it because a stuck read would never reach the next check.

## R2. How a session start does as little as possible

- **Decision**: If copying was never turned on, `wfctl start` checks for one marker file in the clone's Git folder and starts no helper. Otherwise the helper compares each conversation file's size, modified time, and file number with `seen.json`, and opens only the ones that changed. It doesn't open a new file that was last modified before copying was turned on, or longer ago than the number of days, since no message in it can be copied.
- **Rationale**: `wfctl start` already depends on the Git folder, so a private folder on a disk that stopped responding can't delay it.
- **The marker stays.** `on` writes it and nothing removes it. After `off`, each session start runs the helper, which deletes overdue copies and takes about 0.03 seconds.
- **The marker grants nothing.** It holds the clone's ID. If the ID isn't this clone's, the clone was moved to another disk or copied. A session start then says copying is off here, and `off` ends that message.
- **Alternatives considered**: Reading the permission directly in `wfctl start`. We didn't choose this because that read can hang.

## R3. How a copy is written

- **Decision**: A changed conversation is read from the start each time. wfctl writes a new version folder that holds every line of the old copy and each allowed line that isn't in it yet, checks the files, and then replaces `copy.json`, which names the current version. `data-model.md` gives the order.
- **Order and duplicates**: Lines are matched by their exact bytes, in order and one for one. A saved line the CLI has since removed stays after the saved line that came before it. A line the CLI rewrote counts as a new line, so both versions are kept, and `show` marks the second one as changed.
- **Rationale**: This is what `1400-copy-keeps-raw-lines` describes, and it's fast enough. Saving and checking 5 MB took about 0.06 seconds, and 60 MB took about 0.85 seconds. A copy has several files, and one rename can't replace them together, so `copy.json` decides which version counts.
- **Alternatives considered**: Saving only the new lines. We didn't choose this because it needs a way to detect that the earlier part changed, and the timings don't call for it. If C61 shows that rereading takes most of the added time, we revisit this first.

## R4. Which conversation goes first

- **Decision**: The helper sorts by the last message's time in `seen.json`, or by the file's modified time when there is none, with the oldest first. Before wfctl opens a conversation, it writes its name to `trying`, and it clears it afterward. If a run finds `trying` already filled, the earlier run stopped on that conversation, so `seen.json` marks it, and it goes last until it's saved.
- **Rationale**: The CLI deletes the oldest one soonest. Moving a slow or stuck one to the end keeps it from using up every start. The name is written before the read, so it also covers a read that never returns.

## R5. How wfctl finds a clone's conversations

- **Where it looks**: Each configuration folder it knows, which is the default one, the one `CLAUDE_CONFIG_DIR` names now, and every one in the clone's folder list. In each, it reads the log folder for every worktree path Git lists or `seen.json` remembers, and the log folders whose names start with that name, since a session started in a subfolder gets its own. It opens no other project's folder. When `seen.json` is missing, it also looks for a file named after each session ID the event logs recorded.
- **Which clone it belongs to**: wfctl asks Git which repository the working directory inside the file belongs to, and compares its Git folder with this clone's, with links resolved on both sides. Another repository cloned inside a worktree gives a different answer, and so does one at a removed worktree's path.
- **When the folder is gone**: The session belongs to this clone only if an earlier run already matched it, or a session start in this clone recorded its ID. Any other session is Unknown and isn't saved.
- **When Git fails**: The session is Unknown for this run, and the next run asks again. Only an answer from Git is remembered. One answer took about 2 milliseconds.
- **What this leaves out**: A session that no run saw and no session start recorded, in a worktree that's already gone, isn't found.
- **What a found file proves**: A file in Claude Code's own log folder is a Claude Code session, even if `wfctl start` never ran or `WFCTL_AGENT` wasn't set. "No CLI recorded" applies only to a session wfctl knows from the event log.
- **Which branch it belongs to**: Every branch its lines name. If no line names one, the branch comes from the event log, and with neither, the list shows the branch as Unknown.
- **Alternatives considered**: Matching by folder, with the date Git last listed each path. We didn't choose this because it accepted a repository cloned inside a worktree, and each new way to reuse a path needed another rule.

## R6. How a removal knows which folders to check

- **Decision**: When `CLAUDE_CONFIG_DIR` names a folder, `wfctl start` adds its path to a list in the clone's Git folder, unless it's there already. It does this before the helper starts, without the lock, and whether or not copying is on. `on` does the same. A removal checks each folder in the list, the default one, and the one the variable names now.
- **Rationale**: The removal can run from a shell with a different value, so it has to be written down. The Git folder is on the disk `wfctl start` already uses, Git never pushes it, and it already holds the path of every worktree. Writing it with copying off covers a session that began before copying was turned on.
- **What each run adds**: One short line, written in one call, so two session starts at once can't mix their lines. A line that names a missing folder is ignored.
- **The event log**: It still gets a `cli` line with the CLI, the branch, and the session's own ID. That's what the warnings for Bob Shell and the unsupported CLIs read. It's pushed with the state folder, so it holds no path.
- **Why not the `start` line**: `wfctl start` usually adds no `start` line on a branch that already has a session, and one it does add can carry the previous session's ID.
- **What this leaves out**: A folder no session start or `on` recorded, such as when nobody ran `wfctl start` in it.
- **Alternatives considered**:
  - The word `inside` or `outside` in the event log. We didn't choose this because wfctl couldn't tell a conversation the user had moved out from one it couldn't find.
  - The private folder. We didn't choose this because it isn't there before copying is turned on, and it can be on a disk that doesn't respond.
  - Searching the worktree for files that look like conversations. We didn't choose this because it guesses at a format.

## R7. How a permission is tied to a machine

- **Decision**: The permission holds the clone's `checkout_id`, the user's account number, and a SHA-256 hash of the machine's ID. Linux gives the ID in `/etc/machine-id`, and macOS gives `IOPlatformUUID` through `ioreg`.
- **Rationale**: `checkout_id` in `wfctl/core/_private.py` already tells a copied clone from the original. The systemd documentation asks programs not to expose the machine ID, so wfctl keeps only a hash.
- **To confirm while building**: the macOS command, which hasn't been run on a Mac. If wfctl gets no ID, it refuses to turn copying on (FR-006).

## R8. How the removal hook stops

- **Decision**: The conversation check runs after the hook's existing checks pass and before it copies or saves anything else. It has its own error handling.
- **Rationale**: Two parts of today's hook would weaken the rule if we left them alone:
  1. An error the hook doesn't expect lets the removal continue. If the error comes before the conversation check, a conversation inside the worktree could be destroyed. So the error path runs the check too.
  2. A stopped removal prints a "Remove anyway" line with `git worktree remove --force`. That line would skip `accept-loss`. When a conversation stops the removal, the hook prints the `accept-loss` command instead. When an existing check stops it first, no conversation has been checked or saved. The hook then keeps the "Remove anyway" line and adds that conversations weren't checked, so forcing the removal can lose one kept inside the worktree.

## R9. How the two approved commands are guarded

- **Decision**: Add two rows to `PROMPTED` and two entries to `_PERSON_COMMANDS`. The ask rules, the Codex rules, and the guard already read those lists.
- **Risk**: The word `on` is common. When the guard can't split a command, it looks for the words in order with anything between them, so a commit message that mentions "wfctl conversations" and later "on" could be refused. C62 covers this. If ordinary text is refused, the guard requires `on` right after `conversations` for this command.

## R10. What the helper process runs

- **Decision**: The helper starts with the same Python as `wfctl start`, in isolated mode (`-I`).
- **Rationale**: Without isolated mode, Python looks for modules in the current folder first. In wfctl's own repository, that would run the branch's copy of wfctl instead of the installed one.
- **What it needs to import**: Isolated mode also turns off the user's own package folder, so a wfctl installed there can't be found. `wfctl start` gives the helper the folder wfctl was installed in, and the helper imports only the standard library and wfctl's `core` and `evidence`.
- **When it can't run**: `on` starts the helper once and refuses if it doesn't answer. A session start whose helper ends without a result prints a line that says so.

## R11. What a command does while another one holds the lock

- **Decision**: One function takes the lock for a session start, a removal's save, `save`, `on`, `off`, and `accept-loss`. Each one reads the permission and the number of days after it has the lock. A session start skips its turn. The others wait, and say so after 1 second. After 5 minutes without it, a removal's save becomes a warning, and the other commands exit 1.
- **Rationale**: Without the lock on `off`, a save that had already read the permission could copy messages written after it. In the model, that was the most common failure when commands skipped the lock.
- **What needs no lock**: `list`, `show`, the removal check, and the line a session start adds to the folder list.
- **A read that never returns during `save` or a removal**: Neither has a time limit, so it waits. The user can stop it, and the system releases the lock.

## R12. How copies expire when their clone moved or is gone

- **Decision**: Each clone expires its own copies. A run also expires the copies of a clone that's gone, using that clone's own number of days, after it takes that clone's lock. A clone is gone when the Git folder in its `permission.json` no longer has its clone ID. If that file or `settings.json` can't be read, the run leaves the clone alone.
- **Rationale**: Renaming a clone's folder or moving it to another disk changes where wfctl looks, and a deleted clone never runs again. Without this, those copies would stay past the date the user was given. A clone that's still in place runs its own expiry, so no run ever touches the copies of a clone that's in use. An idle one keeps overdue copies until its next run, which `conversation-copies-need-permission` already accepts.
- **After a rename**: The renamed clone has a new private folder and needs its own `on`. Its list doesn't show the old copies, which expire on their own dates.
- **What's left**: If no clone on the machine runs wfctl with copying on, nothing deletes them. `on` says so.

## R16. Why saving skips old messages instead of tracking each session

- **Decision**: A message older than the number of days isn't copied. No session has a record of whether it expired, and nothing recognizes a fork.
- **Rationale**: When a copy expires, every message in it is past the limit, so none of them can be copied again from the original or from a fork. The one way back is a higher number of days, and `not_before` in `settings.json` closes it for the whole clone.
- **What it costs**: A fork first saved late has fewer shared messages, and a message that waits past the limit is never copied. The maintainer accepted both on 2026-12-26.
- **Alternatives considered**: A cutoff for each session. We didn't choose this because saving, expiry, holds, removals, and the state deletion check all had to agree on it, and most findings in review rounds 2 and 3 came from places where they didn't.

## R17. The order of a run

- **Decision**: A run deletes overdue copies, saves the changed conversations, and then looks for overdue copies again. Both looks keep a copy whose original changed and isn't saved yet, as `data-model.md` describes.
- **Rationale**: Deleting first means a large backlog can't use up the time and leave private copies past their date. The second look deletes a copy that was only waiting for its original to be read.
- **Evidence**: `model/model4.py` follows this order, and lets the CLI, the user, and other commands act between the steps. In 240,000 random orders over four seeds, it deleted no copy early, brought back no expired message, copied nothing without permission, and destroyed no conversation without a yes. With commands that skip the lock, it failed. The model covers the rules, not wfctl's code or what Claude Code does, and it assumes wfctl finds every folder.
