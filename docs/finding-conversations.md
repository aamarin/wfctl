# Finding the conversations behind a delivery

Use this guide when an issue, a review, or a PR doesn't explain why something happened, and the agent conversation might. It uses tools you already have, and wfctl adds no command for it.

Start with the records: the issue, the PR, the commits, the review findings, and `wfctl measure`. Open a conversation only for a question they leave unanswered.

## Before you open a conversation

A conversation can hold private discussion, secrets a tool printed, and text from review reports.

1. **Get approval to look for sessions.** Write down the question and the exact branches or PRs, and ask the maintainer before you inspect any conversation file. This approval covers session IDs, file paths, dates, and branch names, not what a conversation says. A parent issue, a sibling branch, or a session on `main` isn't covered unless the list names it, even if the work started there.
2. **Get approval to read.** Show the maintainer the sessions you found, as [Check the file before you open it](#check-the-file-before-you-open-it) describes. They can approve a named group of sessions for one research purpose in a single decision. A session outside that group, or a new purpose, needs a new approval. Don't open or print files with a wildcard that matches other sessions.
3. **Remember that an agent sends what it reads to its model provider.** Approval to preserve or list conversations isn't approval to analyze them.
4. **Keep the text local.** Don't copy it into a spec folder, an issue, a PR, or a commit. `wfctl store specs` pushes the whole spec folder, and the state folder may sync to a remote.
5. **Write findings in your own words.** Leave out quotes, machine names, and personal details. A finding should still make sense after the conversation is gone.
6. **Delete any extract you made** once you've written the finding.

## Check an older machine before you start its CLI

Claude Code deletes old conversations after it starts, without a message. Claude Code defaults to 30 days, but project settings and organizational policies can change the effective retention period. Treat it as unknown until verified. Don't start Claude Code on a machine you haven't used for a while until the maintainer decides what to do.

1. Connect with a plain shell, and don't run `claude`.
2. Get the maintainer's approval, since the next command lists every project's conversations. Then list them by age with `ls -lt "${CLAUDE_CONFIG_DIR:-$HOME/.claude}"/projects/*/*.jsonl`. This shows names and dates, not their text. If sessions on that machine used another `CLAUDE_CONFIG_DIR`, set it and list again, since each folder has its own conversations.
3. Tell the maintainer what's there, and let them decide what to do first. Changing the retention setting or copying the conversations needs its own approval.

Bob Shell has a similar setting, `tasks.retentionDays` in `~/.bob/settings/settings.json`, which also defaults to 30. Bob IDE has a control for it under Settings, Chat, and the two share task history, so treat opening either one as a risk. IBM's documentation says to use `0` (keep everything) only in Bob Shell 2.0.1 or later and Bob IDE 2.0.3 or later, since earlier versions can delete unpinned tasks. It doesn't say when the cleanup runs.

## Find a delivery's conversations

Run this in the delivery's repository. It prints the ID of each session wfctl logged for the branch, and the path of its Claude Code file, but no conversation text:

```bash
state=$(wfctl state-dir --branch '<branch>')
projects="${CLAUDE_CONFIG_DIR:-$HOME/.claude}/projects"
grep -hoE '"session(_id)?": *"[0-9a-f-]{36}"' "$state/events.jsonl" |
  grep -oE '[0-9a-f-]{36}' | sort -u |
  while read -r id; do
    file=$(find "$projects/" -maxdepth 2 -name "$id.jsonl")
    echo "$id ${file:-not found in $projects}"
  done
```

Check the branch name before you run it, because `wfctl state-dir` creates an empty folder for a mistyped one.

The result can be incomplete, so note each of these as a gap:

1. wfctl logs a session only when it knows the session's ID, so the list can leave some out.
2. Work done on another branch is in that branch's log.
3. The search covers one Claude Code folder. Repeat it for each `CLAUDE_CONFIG_DIR` you've used.
4. If the command says `events.jsonl` doesn't exist and the branch name is right, wfctl has no log for that branch on this machine.
5. Only IDs in the format Claude Code uses are listed. wfctl can log others, such as one passed to `wfctl start --session-id`.
6. Only main conversations are listed. A subagent's is in the `<session-id>/subagents/` folder beside the main file.
7. An ID with no file may belong to Bob Shell, or its file may have been renamed, or saved under `unsaved/` in the state folder when a worktree was removed.

### Check the file before you open it

One session can cover several branches. Once you have approval to inspect the file, this prints the branch names it finds and no conversation text:

```bash
grep -oE '"gitBranch": *"[^"]*"' '<path>' | sort | uniq -c
```

Use the exact path the first command printed. If it printed two paths for one ID, check both.

This is a discovery aid, not permission to read. It can show that a file includes a branch outside your list, but it can't show that the file holds only approved material. Claude Code doesn't document this field, so the command can miss a name, and a session can discuss other branches' work. Send the maintainer the session IDs and what the command printed, and open only the sessions they approve.

Once a session is approved, `claude --resume '<path>'` opens it, and your next message sends it to the model provider. Use the path rather than the ID, since Claude Code may not find an ID that's in two projects.

### Other places to look

**Claude Code's session list.** `claude --resume` lists sessions, and `claude --from-pr <number>` lists the ones linked to a PR, which is usually only the session that created it. The list shows titles from every branch used in the worktree, and `Space` previews a conversation, so open it only if your approval covers all of them. It starts with the current worktree's sessions, and `Ctrl+W` adds the repository's other worktrees. It leaves out some sessions, such as those started with `claude -p`.

**Bob Shell.** `bob --list-tasks all` lists the current workspace's saved tasks, and `/export` saves the open one. Bob Shell and Bob IDE share task history, so a task may have started in either one. This comes from IBM's published pages, and we haven't tested it.

## Explain a missing conversation

A missing file shows only that the file isn't where you looked. Use the first row that fits, and use Unknown when none does.

| State | What you need to say it |
| --- | --- |
| Available | The file is on this machine |
| Confirmed deleted | A record of the deletion, such as the maintainer saying so or a log that names the file |
| Probably expired | The session was last used longer ago than a retention period the maintainer confirmed, and Claude Code has started on the machine that held it since then. Say "probably", since nothing records the deletion. This doesn't fit a Claude Desktop or Cowork session, which Claude Code 2.1.248 and later keeps longer by default |
| On another machine | A record names a different machine. You still don't know whether the file exists there |
| Unknown | Anything else |

If your state folder is a Git repository that syncs between machines, its history can name the machine that first sent a session's log. Run this in the same shell as the search above, since it uses `$state`:

```bash
git -C "$state" log --reverse --format='%cI %s' -S'<session-id>' -- events.jsonl | head -n 1
```

`wfctl store state` puts the machine's name in the commit subject. That shows which machine sent the log, not where the session ran.

A session that logged only one event may never have had a conversation worth finding, so check what was logged before you call it lost.

## Setups that can lose conversations

wfctl doesn't support these setups, and it doesn't warn you about them.

| Setup | What happens |
| --- | --- |
| `CLAUDE_CONFIG_DIR` points inside a worktree, and Git ignores that folder | Removing the worktree deletes the conversations. Don't list the folder under `save_on_remove` in `wfctl.json` to keep them, since a listed folder is copied and pushed as in the next row |
| `CLAUDE_CONFIG_DIR` points inside a worktree, and Git doesn't ignore the folder | wfctl's removal hook copies every file in the folder that Git doesn't ignore to the state folder, and pushes them if the state folder has a remote. That can include conversations, settings, tokens, and a saved login. If Git ignores some of the folder, such as `projects/`, those files are deleted with the worktree. #1404 covers the conversations |
| A conversation is exported into a worktree | The same two outcomes, depending on whether Git ignores the file. Bob Shell's `/export` saves to the workspace by default, so give it a path outside |
| A machine is retired | Every conversation kept only there is lost. #1406 covers recovery, and nothing protects against this today |

Before you remove a worktree, run `echo "$CLAUDE_CONFIG_DIR"` in the shell its sessions used. If it prints a path inside the worktree, move that folder out first.

If the folder was already pushed, treat every secret in it as exposed, and revoke or replace each one. That covers a saved login, any token in its settings, and any secret a conversation printed. Deleting the files leaves them in the Git history.

## What this guide is based on

We tried the search of wfctl's log on two merged PRs, and it found all eight of their main conversations. Together with the records, they answered most of the questions we asked, and the rest stayed Unknown. We didn't try Claude Code's session list or its PR filter. The sample is small: one maintainer, one machine, Claude Code only, and two PRs that had merged within the last two days. It doesn't show that conversations will be available for older work, abandoned work, or a machine that's gone.

The facts about Claude Code and Bob Shell come from Anthropic's and IBM's published pages, read on 2026-12-27.
