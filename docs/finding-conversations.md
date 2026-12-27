# Finding the conversations behind a delivery

Use this guide when an issue, a review, or a PR doesn't explain why something happened, and the agent conversation might. It uses tools you already have, and wfctl adds no command for it.

Start with the records: the issue, the PR, the commits, the review findings, and `wfctl measure`. Open a conversation only for a question they leave unanswered.

## Before you open a conversation

A conversation can hold private discussion, secrets a tool printed, and text from review reports.

1. **Name what you may read.** Write down the question and the exact branches or PRs, and get the maintainer's approval for that list. A parent issue, a sibling branch, or a session on `main` isn't covered unless the list names it, even if the work started there. If you need one, ask first. Before you open a file, check which branches it covers, as [Check a file's branches](#check-a-files-branches) shows. Don't open or print files with a wildcard that matches other branches.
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

Bob Shell has a similar setting, `tasks.retentionDays` in `~/.bob/settings/settings.json`, which also defaults to 30. Bob IDE has a control for it under Settings, Chat, and the two share task history, so treat opening either one as a risk. IBM's documentation says to use `0` (keep everything) only in Bob Shell 2.0.1 or later and Bob IDE 2.0.3 or later, since earlier versions can delete unpinned tasks. It doesn't say when the cleanup runs.

## Find a delivery's conversations

Run these commands in the delivery's repository, all in one shell. Check the branch name first, since a mistyped one finds nothing. Each search covers one Claude Code folder, so repeat it for every `CLAUDE_CONFIG_DIR` you've used. An empty or short result doesn't show that there were no other sessions.

```bash
branch='<branch>'
state=$(wfctl state-dir --branch "$branch")
projects="${CLAUDE_CONFIG_DIR:-$HOME/.claude}/projects"
```

**From the files.** This prints the name of each file that records the branch, and no conversation text. It includes subagent files, files Claude Code renamed, and copies wfctl saved when it removed the worktree. It matches the branch name in any repository, so check the folder in each path:

```bash
grep -rlE --include='*.jsonl*' "\"gitBranch\": *\"$branch\"" "$projects/" "$state"
```

Claude Code doesn't document the `gitBranch` field, so a new version may change it.

**From wfctl's event log.** This prints each session wfctl logged for the branch and where its file is. It can show a session whose file is gone, which the search above can't:

```bash
grep -hoE '"session(_id)?": *"[0-9a-f-]{36}"' "$state/events.jsonl" |
  grep -oE '[0-9a-f-]{36}' | sort -u |
  while read -r id; do
    file=$(find "$projects/" "$state" -type f -name "$id.*" | head -n 1)
    echo "$id ${file:-not found in $projects or $state}"
  done
```

wfctl logs a session only when it knows the session's ID, and work done on another branch is in that branch's log. If the command says `events.jsonl` doesn't exist, wfctl has no log for that branch on this machine. Note each of these as a gap.

**From Claude Code's session list.** Run `claude --resume`. The list opens conversations, so use it only for sessions your approval covers. To check that first, find the session's file with the searches above, [check its branches](#check-a-files-branches), and then open it with `claude --resume <session-id>`. If you can't find the file, ask the maintainer. In the list, `Space` previews a conversation, and choosing one resumes it, so your next message sends it to the model provider. The list also shows titles from every branch used in the worktree. `Ctrl+B` keeps only the current branch, and `Ctrl+W` adds the other worktrees. The list leaves out some sessions, such as those started with `claude -p`, the Agent SDK, or `/loop`.

`claude --from-pr <number>` opens the same list with only the sessions linked to a PR. Claude Code links the session that created the PR, so earlier sessions usually aren't there.

**Bob Shell.** `bob --list-tasks all` lists the current workspace's saved tasks, and `/export` saves the open one. Bob Shell and Bob IDE share task history, so a task may have started in either one. This comes from IBM's published pages, and we haven't tested it. The searches above don't look in Bob Shell's history. If wfctl's Bob Shell hooks are installed, the event log can hold Bob Shell session IDs, so an ID with no file may be one of those.

### Check a file's branches

A file's folder usually shows where its session started, but one session can cover several branches. This prints the branch names in a Claude Code file and nothing else:

```bash
grep -oE '"gitBranch": *"[^"]*"' <file> | sort | uniq -c
```

If it prints a branch that isn't on your list, or prints nothing, ask before you open the file.

## Explain a missing conversation

A missing file shows only that the file isn't where you looked. Use the first row that fits, and use Unknown when none does.

| State | What you need to say it |
| --- | --- |
| Available | The file is on this machine |
| Confirmed deleted | A record of the deletion, such as the maintainer saying so or a log that names the file |
| Probably expired | The session was last used longer ago than the retention setting, and Claude Code has started on the machine that held it since then. Say "probably", since nothing records the deletion. This doesn't fit a Claude Desktop or Cowork session, which Claude Code 2.1.248 and later keeps longer by default |
| On another machine | A record names a different machine. You still don't know whether the file exists there |
| Unknown | Anything else |

If your state folder is a Git repository that syncs between machines, its history can name the machine that first sent a session's log. Run this in the same shell as the searches above:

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
| `CLAUDE_CONFIG_DIR` points inside a worktree, and Git doesn't ignore the folder | wfctl's removal hook copies the whole folder to the state folder, and pushes it if the state folder has a remote. That's everything Claude Code keeps there, such as conversations, settings, tokens, and a saved login. #1404 covers only the conversations |
| A conversation is exported into a worktree | The same two outcomes, depending on whether Git ignores the file. Bob Shell's `/export` saves to the workspace by default, so give it a path outside |
| A machine is retired | Every conversation kept only there is lost. #1406 covers recovery, and nothing protects against this today |

Before you remove a worktree, run `echo "$CLAUDE_CONFIG_DIR"` in the shell its sessions used. If it prints a path inside the worktree, move that folder out first.

If the folder was already pushed, treat every secret in it as exposed, and revoke or replace each one. That covers a saved login, any token in its settings, and any secret a conversation printed. Deleting the files leaves them in the Git history.

## What this guide is based on

We tried the event log check on two merged PRs, and it found all eight of their main conversations. Together with the records, they answered most of the questions we asked, and the rest stayed Unknown. We didn't try Claude Code's session list or its PR filter. The sample is small: one maintainer, one machine, Claude Code only, and two PRs that had merged within the last two days. It doesn't show that conversations will be available for older work, abandoned work, or a machine that's gone.

The facts about Claude Code and Bob Shell come from Anthropic's and IBM's published pages, read on 2026-12-27.
