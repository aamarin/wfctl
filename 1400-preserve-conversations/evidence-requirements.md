# Evidence requirements for #1400

On 2026-12-27 the maintainer ended this delivery without building the design below. `existing-tools-proposal.md` has the outcome. An earlier version of this file said that Claude Code had deleted the older conversations. That was never confirmed, and it's corrected here.

The maintainer approved a smaller first delivery on 2026-12-26, after this file was written. Where it describes holds, a check before a state deletion, or whether a session is open, `spec.md` and `scope-reassessment.md` are current. The evidence and the comparison of 90 and 180 days still apply.

Status: public version, revised on 2026-12-26. The approval covers the design and synthetic testing only. It doesn't cover implementation, paid runs, infrastructure, or opening, copying, or moving real conversations. This isn't `design.md`, and it chooses no storage provider. The counts and measurements taken on the maintainer's machine are kept privately, so this file gives only the conclusions drawn from them.

## Recommendation

wfctl automatically preserves every eligible conversation in the repositories the maintainer authorizes, starting with wfctl, for a rolling 90 days. Choosing what to analyze is a separate, later step that needs its own approval.

Methodology problems often show up after several deliveries have finished. If we saved only chosen deliveries, the earlier ones needed to tell a systemic problem from a one-off would already be gone.

The work ships in three steps, and we choose a destination only before the third:

1. **Find.** wfctl lists every session in an authorized repository, for Claude Code and Bob Shell, and marks each one available, missing, excluded, or Unknown.
2. **Save and read back.** wfctl keeps a checked copy on the same machine and shows it in order.
3. **Move off the machine.** wfctl sends the copy to an approved private destination, and a second machine recovers it with the source offline.

Step 2 protects against a CLI deleting its own history. Only step 3 protects against losing the machine, so #1400 stays open until it ships.

## Preserving and analyzing are separate

| | Preserve | Analyze |
| --- | --- | --- |
| What it covers | Every eligible conversation in an authorized repository | The deliveries a research question needs |
| Who starts it | wfctl, automatically | The maintainer, for each question |
| What approval allows | Keeping a private copy until it expires | Reading the named deliveries for the named question |
| When it ends | 90 days after the session's last message | When the question is answered |

**Authorizing a repository.** The maintainer turns preservation on for one repository, on one machine, under their own user account. A new worktree or a restart needs no further approval. A second clone, another machine, or another account does, even if someone copies the settings over. The permission stays out of `wfctl.json`, because that file is shared, and turning it on there would start copying the conversations of everyone who works in the repository.

#1403 looks at carrying preferences to a new machine. The design leaves room for it by keeping the preference (how many days) apart from the permission (this account, machine, and repository). A preference can travel later, and the permission never does.

**What counts as eligible.** Every main conversation in an authorized repository counts, whatever its outcome. That includes merged, abandoned, interrupted, and resumed work, and sessions on `main` that belong to no delivery. wfctl never filters by outcome, since a sample of failures alone would bias the analysis. It matches the repository itself, not a folder name, so similarly named projects stay out.

**When a copy expires.** The clock starts at the session's last message. We didn't use the merge date because abandoned work never merges. An expired session stays in the list as expired, so a gap is never mistaken for a session that didn't happen. The number of days is a setting, and the default is 90.

**Keeping evidence longer.** The maintainer can hold named sessions past 90 days for an active investigation. A hold records the question, the sessions, who authorized it, and when to review it. Ending the hold returns the sessions to the normal clock. A hold extends retention only, and doesn't permit analysis.

## What each initiative needs

| Question | Owner | What wfctl already keeps | What only the conversation adds |
| --- | --- | --- | --- |
| Why did a decision need a second explanation, and did the agent stay within the reply? | #1181, #1267, #1043 | Sign-offs, record approvals, auto-approve changes, and questions asked with `wfctl ask` in an unattended run | The first explanation, the follow-ups, the maintainer's exact reply, and what the agent tried next |
| When did the agreed outcome change? | #1377, #1183, #1255, #1147 | The issue, spec, plan, their Git history, and the PR | Who introduced an assumption, and whether the maintainer saw it before it became a requirement |
| Why did work repeat, and was another attempt justified? | #1346, #1298, #873 | Review runs, finding records with their dispositions and reasons, commits, and correction history | The alternatives offered, the recommendation, and any reassessment that wasn't written down |
| Which planning or late security reviews changed the work, and at what cost? | #1039, #696, #1045, #1038, #1062 | Review rounds, findings, commits, and token measurements | Little. Existing records come first here, and the conversation settles only unclear causes |
| Did a resumed session understand what came before? | #434, #619, #1181 | The latest handoff, session starts, restarts, and the next command | What the new session read, what it said, and what it did first |

One gap can't be closed. An exchange the maintainer had in another tool is in neither CLI's history, so it stays Unknown.

## What to preserve

For each eligible session:

1. The full main conversation, including sessions with no decision request.
2. The original wording, speaker, time, and order of each message.
3. The agent's tool calls and their results, since they show what it attempted and what it had read. Claude Code keeps large results in separate files beside the conversation, so those files are saved too.
4. The CLI and its version, session ID, repository, branch, worktree path, and host.
5. A checksum, and a list of what is missing, excluded, or uncertain.

Subagent conversations are deferred. The list still names each one with its size and dates, so a reader can see what was left out.

The copy keeps each CLI's own file unchanged. The readable version is built from it, so a reader that misinterprets a new format can be fixed without losing the original.

## What wfctl can already find

wfctl's event logs already record the session IDs of most branches for Claude Code. Many of the older conversations aren't on the machine we checked, and we don't know why. The missing piece is a check of whether each conversation still exists.

wfctl records no session ID for Bob Shell.

## Claude Code

Sources: the [sessions](https://code.claude.com/docs/en/sessions), [.claude directory](https://code.claude.com/docs/en/claude-directory), and [hooks](https://code.claude.com/docs/en/hooks) pages, read on 2026-12-25, and wfctl's own reader in `wfctl/evidence/_measure/_claude.py`.

1. **Finding sessions.** Each session is one file named by its ID, in a folder named after the working directory. Removing a worktree leaves it in place. Hooks receive the file's path and the session ID.
2. **Continuing.** Resuming adds to the same session. `/clear` starts a new one, and wfctl's restart does too. Branching a session copies the earlier messages into a new file, so a reader has to remove duplicates.
3. **Limits.**
   1. The file format is internal and changes between versions.
   2. The file is written with a delay, so the last messages can be missing when a hook runs.
   3. If two terminals resume one session, messages can be missing.
   4. Files are deleted after 30 days by default.
   5. Users have reported deletions before the limit ([claude-code#62272](https://github.com/anthropics/claude-code/issues/62272), closed 2026-08-19). We haven't confirmed that here.
   6. Files are plain text and can hold any secret a tool printed.

## IBM Bob Shell

Sources: the [interactive](https://bob.ibm.com/docs/shell/getting-started/start-bobshell-interactive), [non-interactive](https://bob.ibm.com/docs/shell/getting-started/start-bobshell-non-interactive), [configuring](https://bob.ibm.com/docs/shell/configuration/configuring), [lifecycle hooks](https://bob.ibm.com/docs/shell/configuration/lifecycle-hooks), [subagents](https://bob.ibm.com/docs/shell/features/subagents), and [changelog](https://bob.ibm.com/docs/shell/changelog) pages, read on 2026-12-25. Nothing here has been tested.

Documented:

1. `bob --list-tasks all` lists the workspace's saved tasks as JSON, with each task's ID, workspace path, status, and last update.
2. `--resume <task-id>` continues a task.
3. `/export json` saves the current task to a file, from version 2.0.6. It runs inside an interactive session.
4. `bob run --format stream-json` prints every message and tool call of a non-interactive run as it happens.
5. Hooks receive a session ID and the working directory. The changelog adds a `SessionEnd` hook in 2.1.0, but the hooks page doesn't list it.
6. Tasks that aren't pinned are deleted after 30 days by default. Setting the limit to 0 before version 2.0.1 can delete them.

Unknown until someone tests it:

1. Whether a hook's session ID is the task ID that `--list-tasks` and `--resume` use.
2. What the JSON export contains, and whether it includes tool results, times, and subagents.
3. Whether an export after `/compact`, `/rollback`, or `/undo` still has the earlier messages.
4. Whether a saved task can be exported without opening it by hand. No documented command does this.
5. Whether tasks from a removed worktree can still be listed.
6. Where tasks are stored. No page we read gives the path, and copying the store directly would rely on undocumented behavior.

This means Bob support is plausible and unproven. Automatic capture may not be possible through documented commands, and a manual export may be the supported route.

### What a live check needs

| Need | Minimum |
| --- | --- |
| Machine | macOS or Linux, 4 GB of memory, 500 MB of disk, and Node.js 24 or later. One machine is enough for these checks. #1400's final test needs two |
| Version | 2.1.0, the first with a `SessionEnd` hook. We recommend 2.2.0, the version these docs describe |
| Account | An IBMid login, or an API key for non-interactive runs |
| Setup | A separate user account with no earlier Bob history, and an empty synthetic repository marked as trusted, since project hooks don't run in an untrusted folder |
| Bobcoins | Unknown, since IBM publishes no cost for each prompt. `bob run --max-cost` enforces a limit on non-interactive runs. The maintainer approves any spending first |

About six short synthetic conversations would settle the unknowns above: a normal one, a resumed one, an interrupted one, a compacted one, one with a subagent, and one whose worktree is removed.

Until then, we can test our reader on synthetic files in an assumed format. That doesn't show that Bob writes that format. Results from them are labeled as synthetic, and Bob support stays Unknown. Claude Code design and testing goes ahead without waiting.

## Does leaving out subagents lose material evidence?

It does for one question in #1038. For the other three issues, the main conversation holds most of what we need, because the main agent assigns each subagent its work, receives its reply, and makes the recommendation.

| Issue | What the kept records and main conversation show | What is lost without the subagent's conversation | Gap |
| --- | --- | --- | --- |
| #1346: why another iteration was recommended | The findings, the alternatives the main agent stated, its recommendation, and the maintainer's reply | Why a subagent held its view, if its report doesn't say. This matters when the main agent repeats a subagent's recommendation | Small, and larger in that case |
| #1298: whether agents follow the findings guidance | How the main agent classified, explained, and settled each finding | How a reviewer checked a finding before reporting it | Small |
| #1062: what the pilot should change | What triggered a review, the context the reviewer was given, its report, and token counts | What the reviewer read beyond that context | Moderate |
| #1038: how well reviews perform | Findings, dispositions, rounds, and token counts | Why a reviewer missed a defect that surfaced later: whether it never opened the file, or saw the problem and dropped it | Material |

Even a complete copy has a limit. It shows the reasons an agent stated, and those may not be all of its reasoning.

The maintainer deferred subagent conversations to #1407, including under a hold. #1407 first works out what evidence the existing research needs, together with #1038, #1062, and #1155. Including every subagent would roughly double the storage.

## Removing a worktree

A warning is enough only when the removal can't destroy the last recoverable evidence. That differs between the two CLIs.

| Case | What removal can destroy | Behavior |
| --- | --- | --- |
| Claude Code, normal setup | Nothing. The conversation is outside the worktree | Warn, record the gap, and retry before Claude Code's own deletion date |
| Claude Code, with `CLAUDE_CONFIG_DIR` inside the worktree | The only copy | Refuse until the session has ended and a checked copy exists outside, or the maintainer accepts the loss |
| Bob Shell, session recorded on the branch | Unknown. We don't know where tasks are stored or whether they can be listed once the folder is gone. An exported file is saved in the worktree by default | Refuse until the maintainer accepts the loss, since wfctl can't check a Bob Shell copy yet |
| Codex, Copilot, or another unsupported CLI | Not checked, since #1400 leaves these CLIs out | Warn in one line and continue |
| Either CLI, on a machine about to be retired | Everything on that machine | wfctl can't detect this. The removal says the copies are on this machine only, and step 3 adds the protection |

The Bob rule applies only when wfctl recorded a Bob session on that branch, so nobody else's removal is held up. wfctl records no Bob session today, and step 1 adds that. If a live check shows that Bob tasks survive a removal, the rule can relax to a warning.

wfctl finishes its checks before the removal, because workmux has no hook that runs after one. If a session is still writing, its copy is incomplete. That's a warning when the original is outside the worktree, and it stops the removal otherwise. What's left can be saved when a session starts, when another worktree is removed, or with `wfctl conversations save`. Deleting a branch's saved state checks again, and it's refused for both CLIs until the copy is checked or the maintainer accepts the loss. wfctl has no command that deletes it today, and #932 owns adding one.

### What each CLI can report about a session

One policy decides every removal, and each CLI only supplies the facts. A file that stopped changing isn't evidence that a session ended, because an open session can wait for hours and then write again. This table comes from the documentation read on 2026-12-26: Claude Code's [agent view](https://code.claude.com/docs/en/agent-view), [sessions](https://code.claude.com/docs/en/sessions), and [hooks](https://code.claude.com/docs/en/hooks) pages, and Bob Shell's [non-interactive](https://bob.ibm.com/docs/shell/getting-started/start-bobshell-non-interactive), [lifecycle hooks](https://bob.ibm.com/docs/shell/configuration/lifecycle-hooks), and [changelog](https://bob.ibm.com/docs/shell/changelog) pages.

| Fact | Claude Code | IBM Bob Shell |
| --- | --- | --- |
| Where a conversation is kept | Documented. It's in `~/.claude/projects/`, or `projects/` inside `CLAUDE_CONFIG_DIR` | Unknown. No page gives the path |
| Whether a session is active | Documented. `claude agents --json` is the supported way to read session state, and it lists every session with a running process | Unverified. `bob --list-tasks` gives `active`, `completed`, or `paused`, and no page says whether `completed` means the session closed |
| When a session ends | A `SessionEnd` hook runs. It also runs on `/clear` and when switching sessions, and a crash can skip it | Unverified. The changelog describes a `SessionEnd` hook, and the hooks page doesn't list it |
| Which conversation a session ID names | Documented. The file is named after the session ID | Unverified. No page says a hook's session ID is the task ID |
| A complete copy | wfctl can copy and check the file. Its format is internal and can change in any release | Unverified. No documented command exports a saved task without opening it |

What we checked with Claude Code 2.1.358:

1. `claude agents --json` listed the running sessions with a session ID, working folder, and status.
2. With `CLAUDE_CONFIG_DIR` set to an empty folder, the list was empty. As a result, asking about the wrong folder looks the same as an ended session, so wfctl has to pass the folder that holds the conversation.

Still unverified for Claude Code:

1. Whether a session kept in a config folder inside a worktree appears in the list and leaves it after a normal exit and after a crash. A synthetic session can show this.
2. What happens when several machines or containers share one config folder. The documentation says a running session can be missing from the list, and wfctl can't detect that setup.

We add nothing to work around what Bob Shell doesn't report. It stays Unknown, and the policy handles Unknown.

## Exported conversations and the state repository

#1404 covers what happens to a conversation exported into a worktree. Until it ships, exports shouldn't be saved inside a worktree. This design keeps its own copies outside the state repository.

## How much storage this needs

Plan for a few gigabytes of compressed copies for a repository in heavy use over 90 days. Doubling the window doubles the storage, and including subagent conversations roughly doubles it again. Holds add to the total. A single conversation file can reach tens of megabytes, so the startup limit has to work with files of that size.

## What changes in the design

| Earlier assumption | Revision | Why |
| --- | --- | --- |
| The maintainer picks deliveries to save | wfctl saves every eligible conversation in an authorized repository | The need for older evidence appears after the fact |
| A copy expires 90 days after the merge | It expires 90 days after the session's last message | Abandoned work never merges |
| The main conversation file is enough | Its separate tool results are saved too | Without them, we can't see all of what the agent had read |
| A failed save only warns | It warns for Claude Code and refuses for Bob Shell | Bob's behavior after a removal is Unknown |
| Steps 1 and 2 raise no privacy question | Step 2 needs its own record and threat model | It gathers up to 90 days of conversations, which can hold secrets, in one place |

Each CLI still gets its own small reader, and both produce the same ordered list. We build no general framework.

Deferred: comprehensive subagent preservation, searching several hosts from one place, resuming a recovered session, other CLIs, and analysis tools.

## Reconciling with the design records

| Record or issue | Effect |
| --- | --- |
| `review-reports-stay-local` | Step 2 fits, since the copy stays on the machine. Step 3 conflicts, because conversations can quote review reports. The maintainer decides before step 3 |
| `removal-hook-measures-branch` | It fits. That record stops a removal only for work that would be lost, and the Bob rule covers evidence we can't show is safe |
| `state-commit-needs-own-repo` | #1404 adds the exception that keeps conversation exports out of the state repository |
| `session-identity-from-named-agent` | It needs a Bob entry once a live check shows which ID to use. Until then, wfctl records that Bob ran, with the ID Unknown |
| `agent-facts-stay-per-context` | It fits. Each CLI's facts stay in a small table |
| `local-review-overrides` | It's the precedent for a person's setting on one machine, approved at Claude Code's prompt |
| #1403 | It owns carrying preferences to another machine. This design keeps the permission local |
| `plan-walkthrough-is-private` (proposed) | Walkthrough answers also appear in conversations, so the new record has to cover them |
| #1358 | It owns the check that a destination is private, which step 3 needs |
| #932 | Its cleanup calls the check from this work before it deletes saved state |

Two records follow from this:

1. `conversation-copies-need-permission` covers who turns preservation on, where copies live, and when they expire. It carries the threat model.
2. `removal-keeps-last-evidence` covers when a worktree removal has to stop.

The maintainer accepted both on 2026-12-26.

## 90 or 180 days

The maintainer accepted 90 days as the initial default on 2026-12-26, and the user can change it. The comparison below supports it as the shortest window that covers the planned research, with a hold for any planned comparison that runs longer.

The evidence has four limits:

1. The repository is about five months old, so no record shows how often work needs older evidence.
2. The defect catalog names a cause for 21 of its 66 defects, and it covers 90 days, so it couldn't show a longer gap.
3. We don't know why older conversations weren't available. Nothing confirms that Claude Code deleted them. Others may be on another machine. So the lack of an investigation that used one doesn't show whether anyone needed it.
4. #1038 hasn't set its observation window, so the 104-day comparison below is our example.

We revisit the default through #1038 once it sets that window.

What the records show about timing:

| Activity | Time it takes | Source |
| --- | --- | --- |
| A PR, from opening to merge | 3.6 days at most, over 383 PRs | GitHub, 2026-12-26 |
| An issue, from opening to close | Half within 2 days, 90% within 28 days, 96 days at most, over 421 issues | GitHub, 2026-12-26 |
| One merged PR to the next | Half within about 2.5 hours, 5.7 days at most, over 383 PRs since 2026-08-01 | GitHub, 2026-12-26 |
| A merged defect to the PR that fixed it | Half within 3 days, 43 days at most, over the 21 defects whose cause was recorded | `871-defect-catalog.md`, 2026-12-26 |
| First retrospective to the second | 16 days (2026-12-24 to 2027-01-09), then about monthly | #1062 |
| Start of the pilot to the last planned check | About 54 days (2026-12-08 to late January) | #1062 |
| The change in guidance to the review of conversations after it | Days. The sample is the two most recently merged PRs | #1181 |
| Before-and-after comparison of deliveries | No length set. It asks for equal observation windows after each merge | #1038 |

The defect row has two limits. The catalog names no cause for 45 of its 66 defects, and it covers 2026-08-30 to 2026-11-28, so it couldn't have shown a gap longer than 90 days. The repository's first merged PR is from 2026-08-01, so no wfctl record can show how often work needs evidence older than about five months.

How each window handles the planned research:

| Need | 90 days | 180 days |
| --- | --- | --- |
| Second retrospective, and the late January check of December's work | Covered | Covered |
| A 30-day before and 30-day after comparison, plus 2 weeks to analyze (74 days) | Covered | Covered |
| Explaining a defect that surfaces 43 days after its merge, the longest gap seen, plus 2 weeks to analyze (57 days) | Covered | Covered |
| The before-and-after comparison with 30 more days to watch for later defects (104 days) | Loses the first 2 weeks, unless they're held | Covered |
| A question nobody expected, about work 91 to 180 days old | Lost | Covered |

The 104-day comparison is the only one here that 90 days would lose. #1038 hasn't set its window, so 104 days is our example, not its plan. A hold prevents the loss, because the comparison's dates are known before it starts, so the "before" sessions can be held then.

A hold can't help with the last row. We don't know how often it comes up. No recorded investigation has needed a conversation that old. That proves little, since we can't tell whether one was available. The December retrospective also found that a small historical baseline was enough for its questions.

The longer window costs twice as much storage. The larger cost is privacy. Every secret that a tool printed would stay in the copies for twice as long.

We would reconsider 180 days if any of these happens:

1. An investigation needs a conversation that has already expired.
2. A planned comparison loses evidence because nobody placed a hold in time.
3. #1038 sets an observation window that needs more than 90 days for most of its deliveries, since holding most sessions would no longer be an exception.

To make the second less likely, the list shows how many sessions expire within 14 days.

## What outlives the conversations

Approved findings, measurements, and engineering decisions stay where they are today: scans, issues, design records, and `measurement.json`. They keep their own privacy and retention rules, and wfctl adds no new store for them.

A finding has to stand on its own once its conversation expires. It states the conclusion, the counts behind it, and the session IDs it came from. It doesn't quote private exchanges or tool output.

## What the maintainer sees

`wfctl conversations list` gives each session one of these states:

| State | What it says |
| --- | --- |
| Saved | `saved, expires 2027-03-26` |
| Saved in part | `saved from 2026-12-26 on, earlier messages not saved` |
| Held | `held for "why reviews repeat", review by 2027-04-01` |
| Only the CLI has it | `local only, not saved: <reason>` |
| Deletion failed | `deletion pending since 2027-03-27: disk busy, retries on the next session start` |
| Expired | `expired 2027-03-27` |
| Left out | `excluded: subagent, 1.2 MB` |
| Can't tell | `Unknown: recorded on 2026-12-08, no conversation found on this machine` |

"Saved" means saved on this machine. Until step 3 ships, the list ends with `These copies are on this machine only. Losing it loses them.`

wfctl saves and expires copies when a session starts in the repository and when a worktree is removed. `wfctl conversations save` does the same on request. If nobody works in the repository, nothing runs, so an expired copy can stay on disk until the next session. The list shows when the last run was.

Turning preservation off stops new copies, and existing ones still expire on their normal date. Turning it back on saves only messages written after that. A session resumed after it expired is also saved only from the first new message.

## Synthetic evaluation

A throwaway model ran these rules on made-up conversation files, at 90 and at 180 days. All 17 checks passed at both settings. It isn't wfctl code, and it doesn't show how either CLI behaves.

1. **Permission.** Messages from before permission aren't saved. A session that spans the start is saved from that point.
2. **Expiry.** Merged, abandoned, and resumed sessions follow the same clock. A new message restarts it, and reading a copy doesn't.
3. **Resuming after expiry.** Only new messages are saved. A copy of the session made under a new ID (a fork) after the expiry doesn't bring the old messages back. The model didn't cover a fork made before it.
4. **Holds.** A held session stays past the window. Releasing it applies the original clock, so an overdue copy is deleted on the next run.
5. **Failed deletion.** The session shows as pending, and the retry deletes it once.
6. **Turning off.** Nothing new is saved, copies still expire, and turning it back on doesn't import what was missed.
7. **Findings.** An approved finding remains after its conversation expires.

The model expects each message to have an ID and a time. We still have to confirm that for Claude Code with synthetic files, and it's Unknown for Bob Shell.

## How the destination will be judged

A destination has to meet these before we compare providers:

1. wfctl can confirm it's private before each transfer, and refuses when it can't tell.
2. A deleted or expired conversation is gone, including from history.
3. An interrupted transfer can be repeated without duplicates, and each copy can be checked.
4. A second authorized machine can read it while the first is offline.
5. The maintainer controls who can read it.
6. It holds several gigabytes that turn over every 90 days, with single files of tens of megabytes before compression.

The rolling window makes the second point matter more, since copies expire continuously. A Git repository is weak there, because its history keeps deleted files. No provider has been evaluated.

## Decisions for later

1. Before preservation is turned on: whether to import earlier sessions. The design starts from the moment of permission, so importing them needs its own approval.
2. When #1038 sets its observation window: whether 90 days is still the right default.
3. In #1406, which owns step 3: the destination, and whether conversations that quote private review reports may leave the machine.
4. For Bob Shell: a paid live check, and the machine to run it on.
