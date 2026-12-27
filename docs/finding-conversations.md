# Finding the conversations behind a delivery

Use this guide when an issue, a review, or a PR doesn't explain why something happened, and the agent conversation might. It uses tools you already have, and wfctl adds no command for it.

Start with the records: the issue, the PR, the commits, the review findings, and `wfctl measure`. Open a conversation only for a question they leave unanswered.

## Before you open a conversation

A conversation can hold private discussion, secrets a tool printed, and text from review reports.

1. **Name what you may read.** Write down the question and the exact branches or PRs, and get the maintainer's approval for that list. A parent issue, a sibling branch, or a session on `main` isn't covered unless the list names it, even if the work started there. If you need one, ask first. Before you open a file, check which branches it covers, as [Check a file's branches](#check-a-files-branches) shows, and don't use a wildcard that matches other branches.
2. **Remember that an agent sends what it reads to its model provider.** Approval to preserve or list conversations isn't approval to analyze them.
3. **Keep the text local.** Don't copy it into a spec folder, an issue, a PR, or a commit. `wfctl store specs` pushes the whole spec folder, and the state folder may sync to a remote.
4. **Write findings in your own words.** Leave out quotes, machine names, and personal details. A finding should still make sense after the conversation is gone.
5. **Delete any extract you made** once you've written the finding.

## Check an older machine before you start its CLI

Claude Code deletes old conversations when it starts. The default is 30 days, so opening it on a machine you haven't used for a while can delete the ones you came for.

1. Connect with a plain shell, and don't run `claude`.
2. Print the retention setting. This prints only that setting, since the file can also hold tokens:

   ```bash
   config="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
   grep -oE '"cleanupPeriodDays": *[0-9]+' "$config/settings.json"
   ```

   If it prints nothing, assume 30 days, and check whether managed or project settings set it. If sessions on that machine used another `CLAUDE_CONFIG_DIR`, set it first, since each folder has its own settings and conversations.
3. List the conversations by age with `ls -lt "$config"/projects/*/*.jsonl`. This shows names and dates, not their text.
4. If any are close to the limit, ask the maintainer before you go on. Raising the setting keeps every project's conversations on that machine longer, and copying them somewhere else needs its own approval.

Bob Shell has a similar setting, `tasks.retentionDays` in `~/.bob/settings/settings.json`, which also defaults to 30. IBM's documentation says to use `0` (keep everything) only in version 2.0.1 or later, since an earlier version can delete unpinned tasks. It doesn't say when the cleanup runs.

## Find a delivery's conversations

**Claude Code.** Run `claude --resume` in the repository. In the list, `Ctrl+W` shows every worktree and `Ctrl+B` keeps only the current branch. `claude --from-pr <number>` lists the sessions linked to a PR. The list leaves out sessions started with `claude -p`.

Use the list only to identify a session. Choosing one resumes it, and your next message sends its conversation to the model provider. The list also shows session titles, so press `Ctrl+W` only if your approval covers the other worktrees.

**From wfctl's event log.** This prints each session wfctl logged for a branch and whether its file is on this machine. It reads file names only:

```bash
state=$(wfctl state-dir --branch <branch>)
projects="${CLAUDE_CONFIG_DIR:-$HOME/.claude}/projects"
grep -hoE '"session(_id)?": *"[0-9a-f-]{36}"' "$state/events.jsonl" |
  grep -oE '[0-9a-f-]{36}' | sort -u |
  while read -r id; do
    file=$(find "$projects/" -maxdepth 2 -name "$id.jsonl" | head -n 1)
    echo "$id ${file:-no file on this machine}"
  done
```

A branch's log doesn't cover work done on another branch, so its decisions may be in a session that isn't listed. Note that as a gap.

**Bob Shell.** `bob --list-tasks all` lists the current workspace's saved tasks, and `/export` saves the open one. This comes from IBM's documentation, and we haven't tested it. wfctl logs no Bob Shell session ID, so the check above can't find one. Bob IDE keeps its history separately, and a tool that supports the IDE doesn't necessarily support Bob Shell.

### Check a file's branches

A file's folder shows where its session started, but one session can cover several branches. This prints the branch names in a Claude Code file and nothing else:

```bash
grep -oE '"gitBranch": *"[^"]*"' <file> | sort | uniq -c
```

If it prints a branch that isn't on your list, or prints nothing, ask before you open the file.

## Explain a missing conversation

A missing file shows only that the file isn't here. Use the first row that fits, and use Unknown when none does.

| State | What you need to say it |
| --- | --- |
| Available | The file is on this machine |
| Confirmed deleted | A record of the deletion, such as the maintainer saying so or a log that names the file |
| Probably expired | The session is older than the retention setting, and Claude Code has started on the machine that held it since then. Say "probably", since nothing records the deletion |
| On another machine | A record names a different machine. You still don't know whether the file exists there |
| Unknown | Anything else |

If your state folder is a Git repository that syncs between machines, its history can name the machine that first sent a session's log:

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
| `CLAUDE_CONFIG_DIR` points inside a worktree, and Git doesn't ignore the folder | wfctl's removal hook copies the whole folder to the state folder, and pushes it if the state folder has a remote. That includes the conversations, `settings.json`, and any login saved in `.credentials.json`, which is where Claude Code keeps it on Linux and Windows. #1404 covers the conversations |
| A conversation is exported into a worktree | The same two outcomes, depending on whether Git ignores the file. Bob Shell's `/export` saves to the workspace by default, so give it a path outside |
| A machine is retired | Every conversation kept only there is lost. #1406 covers recovery, and nothing protects against this today |

Before you remove a worktree, run `echo "$CLAUDE_CONFIG_DIR"` in the shell its sessions used. If it prints a path inside the worktree, move that folder out first. If a folder with a saved login was already pushed, treat the login as exposed and revoke it, since deleting the file leaves it in the Git history.

## What this guide is based on

We tried the event log check on two merged PRs, and it found all eight of their main conversations. Together with the records, they answered most of the questions we asked, and the rest stayed Unknown. We didn't try Claude Code's session list or its PR filter. The sample is small: one maintainer, one machine, Claude Code only, and two PRs that had merged within the last two days. It doesn't show that conversations will be available for older work, abandoned work, or a machine that's gone.

The facts about Claude Code and Bob Shell come from their documentation, read on 2026-12-27.
