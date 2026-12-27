# Existing tools and the end of #1400

Status: the maintainer approved ending this delivery with findings and a guide on 2026-12-27. The same day, they approved the deferrals below. It replaces the recommendation in `reduced-scope.md`. The guide is `docs/finding-conversations.md` on the branch, and it isn't merged.

## Recommendation

End #1400 with these findings and a short guide, and write no code. For the two PRs that #1181 studied, wfctl's event log and Claude Code's own files were enough to find all 8 main conversations. The study's conclusions didn't depend on any missing conversation.

The facts about the four tools come from public documentation read on 2026-12-27. We didn't install or run any of them, so these are the vendors' claims and not observed results.

## How far the evidence goes

The conclusion holds for the questions tested so far. The sample is two merged PRs and eight main conversations, from one maintainer, on one machine, with Claude Code only. Both PRs had merged within the last two days, so retention was never tested. It says nothing about Bob Shell, older work, abandoned work, or a machine that's gone.

## What works today

| Need | What does it today | Limit |
| --- | --- | --- |
| Find a delivery's conversations | Claude Code's session picker filters by branch, worktree, and PR (using `claude --from-pr`). `wfctl measure` finds a branch's conversation files, including after the worktree is removed | `wfctl measure` counts usage and doesn't list the sessions |
| Read them in order | Claude Code's own files, `claude --resume`, and `/export` | The file format is internal and can change |
| Notice a missing conversation | Compare the session IDs in wfctl's event log with the files on the machine | It's a manual check |
| Tell another machine from a deletion | The state repository's sync commits name the machine that sent each log | It works only if the state folder is synced. It shows which machine sent the log, not where the session ran |
| Find Bob Shell conversations | `bob --list-tasks all` lists the workspace's saved tasks, and `/export` saves the current one | We haven't tested either one. wfctl logs no Bob Shell session ID |

## The four tools

| | Entire | CASS | Claude Code Insights | IBM Labs Bob Insights |
| --- | --- | --- | --- | --- |
| What it does | Captures sessions and links them to commits | Indexes and searches local history | Reports patterns across recent sessions | Scores Bob conversations for friction |
| Finds a delivery's sessions | Yes, when a session led to a commit. It can also import the past month's sessions, without a commit link | By folder. We found no branch filter in its README | Not documented | Not documented |
| Explains a missing session | Not documented | Partly. It flags an indexed session whose file is gone, but can't know about one it never indexed | Not documented | Not documented |
| Bob Shell | Not listed | Not listed | No | No. It reads only Bob IDE's folders, on Windows and macOS |
| Runs locally | Capture does. Search needs Entire's servers | Yes. It also checks GitHub for updates, which can be turned off | The report is local. The analysis goes to the current model provider and uses the plan's tokens | The server is local. Bob does the analysis |
| Privacy | By default, it pushes conversations to the same repository as the code, and this one is public. A setting turns that off | It keeps its own copies and never expires its archive automatically | Reports follow Claude Code's retention setting | Its suggested setup runs the latest code from GitHub each time |
| License | MIT | MIT with a rider that bars Anthropic, OpenAI, and anyone acting for them | Part of Claude Code | BSD-3-Clause in the license file, MIT in the README |
| Maintenance | Active. Search depends on one vendor's service | Active | Anthropic maintains it | Archived. The last change was in June 2026 |
| For #1400 | Don't adopt. #1406 and #1156 can still consider it | Don't adopt | Optional, unchanged | Don't adopt |

The CASS rider also bars giving those companies access to the software. It's unclear whether Claude Code running CASS counts, so that needs an answer from the author or a lawyer before any use.

## Each capability

| Capability | Recommendation |
| --- | --- |
| Finding and reading Claude Code conversations | Use unchanged |
| Checking for missing conversations and naming the cause | Adapt the manual check from the #1181 study into a guide |
| Listing sessions in `wfctl measure` | Defer |
| Logging the machine name at each session start | Defer to #1406, which can add it if recovery needs it |
| Bob Shell discovery | Defer until a delivery uses Bob Shell |
| Friction reports | Use Insights unchanged, when someone wants one |
| Automatic copies, their expiry, and a local archive | Remove |
| Keeping evidence for one investigation | Defer. We found no documented way to exempt one Claude Code session from cleanup, and the global retention setting isn't a substitute |

## The seven original criteria

This delivery meets none of the seven as written. The guide covers part of the first and third, and the rest is removed or deferred. Every box in #1400 should stay unchecked.

| #1400 criterion | Delivered | Not delivered | Owner of the rest |
| --- | --- | --- | --- |
| 1. Discovery and ordered retrieval for each CLI | Steps for finding Claude Code conversations. The event log check was tried on two PRs, and the session list wasn't | Bob Shell, and a synthetic demonstration for either CLI | Deferred until a delivery uses Bob Shell |
| 2. Preserve eligible conversations automatically | Nothing | Removed. Conversations expire on the CLI's schedule | None needed unless a condition below reopens it |
| 3. Match sessions and mark what's uncertain | A manual check, and rules for when to say Unknown | wfctl does no matching or reporting of its own | Deferred until the manual check becomes routine. #1406 can add the machine name if recovery needs it |
| 4. Capture before a removal, and check before a state deletion | A list of the setups that lose conversations | Capture is removed. wfctl gives no warning | #1404 for removing a worktree, #932 for deleting a state folder, #1406 for retiring a machine |
| 5. Opt-in and a verified private destination | Nothing | All of it | #1406, with #1358 for checking the destination |
| 6. Expiry, holds, and findings that last | Nothing | Expiry of copies is removed. Holds are deferred. Showing that findings outlast the conversations is deferred | #1156 for findings. Holds are deferred until an investigation needs one |
| 7. Recovery on a second machine | Nothing | All of it, including the synthetic trace from a clarification to an action | #1406 |

Three items are deferred, and no issue owns them on purpose. Each one waits for a use case that justifies building it:

1. **Bob Shell discovery** waits for a delivery that uses Bob Shell.
2. **Automated gap reporting** waits until the manual check is routine enough that building it would cost less.
3. **Investigation holds** wait for a named investigation that would lose evidence without one. #1407 can propose its own rule for subagent conversations if its assessment shows a need.

## Conversations kept inside a worktree

Two issues share this, and they act at different times. We propose this split:

| | #1404 | #932 |
| --- | --- | --- |
| When it acts | A worktree is removed | A branch's state folder is deleted later |
| What it covers | Every conversation file inside the worktree, whether Git ignores it or only doesn't track it | Every conversation file already in the state folder, such as one an earlier removal copied to `unsaved/` |
| What it has to prevent | Pushing a conversation, or deleting it without asking | Deleting the last copy, or treating a push as the way to back it up |

Today, removing a worktree copies untracked files to the state folder, which may then be pushed. It deletes ignored files, unless `wfctl.json` lists them under `save_on_remove`.

## How to close #1400

We recommend closing it as a completed research and discovery assessment, after these steps. Each one needs the maintainer's approval.

1. Merge the guide.
2. Change the title and goal to match what was delivered. Under the current title, "completed" would claim that wfctl preserves conversations.
3. Keep the seven original criteria, leave every box unchecked, and add each one's disposition beside it.
4. Move #1406 and #1407 under #1156, and keep #1406 prioritized.
5. Remove #1407's dependency on #1400's hold rules, and #1406's on copies that wfctl saved.
6. Settle the split above in #1404 and #932.

## What would reopen this

1. We can't answer a named question because a conversation expired or couldn't be found.
2. We run the manual check often enough that building it into `wfctl measure` would cost less.
3. A delivery uses Bob Shell.
4. #1407 finds that subagent conversations change a decision.

## What stays from the earlier plan

The spec, plan, reviews, and decision history stay in this folder. The four architecture records from the branch are in `records/`, still marked `proposed`. They describe a design we didn't build, so they shouldn't merge.

## What #1406 needs

For each session, #1406 needs the CLI, session ID, machine, branch, first and last activity, and the conversation's files with their sizes. For Claude Code, the event log and the conversation files already give everything except the machine. The sync commits can supply that when the state folder is synced. Before a machine is retired, someone runs the check there and lists what exists only on that machine.
