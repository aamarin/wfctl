# Test plan: Preserve agent conversations

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 8ee22ada2fa25bad3e8b3bcc2b60efde3ad5d94d |
| spec.md | b4447cf84552a5461dbddcd21230720a5d8cb28b |
| plan.md | b8be88fcd0a12c9415977032e1ed00395bcfa055 |
| research.md | 68a79909cc3a64b82d27a3e0de19873a6a023514 |
| data-model.md | c9dea6ec26370c022f4777f406f6dfb5e6c9e7e9 |
| quickstart.md | f957ffe449f3d720d1a44a92b48de128077da25d |
| contracts/cli.md | 272c6824134031b2d891360ade9b62825beb34cd |
| contracts/readers-and-policy.md | c65eaf2214296817cfd7235dbc70f51612c50172 |
| agreed-scope.md | c5f9829e27f42f553badf9581646dad9b5662955 |
| docs/architecture/conversation-copies-need-permission.md | f2a47ab764fdbd97492e35d42cf6b0fa6eef5dba |
| docs/architecture/removal-keeps-last-evidence.md | beffdc5a4e6b2e262757629d7f71d75af195425a |
| docs/architecture/design/1400-copy-keeps-raw-lines.md | 43c9526e8583d8a56edd03ec75dee1d55b0c12d3 |
| docs/architecture/design/1400-one-reader-per-cli.md | ad67ca12034957cd94031fc61b4b46cb3dd57086 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

- `docs/architecture/testing-policy.md`. Each behavior change commits its failing test before the code. The design below wasn't built, so none of that applies now. The one delivered change is the discovery guide, `docs/finding-conversations.md`, which claims the policy's exemption for a change with no runtime or agent-facing effect.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001, AC5 | With copying off, a session start, a removal, and the save command write no copy, and the save and list commands say it's off | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C1, C87 |
| O2 | FR-002, SC-001, conversation-copies-need-permission L1 | One approval covers a second worktree, one created later, and a restart, with no new prompt | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C2 |
| O3 | FR-003, conversation-copies-need-permission I1 and I2, AC5 | A permission copied to another clone, machine ID, or account grants nothing, and a clone with the same folder name has none | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C3, C4 |
| O4 | FR-004, conversation-copies-need-permission I3 | A setting in `wfctl.json` on a branch or the trunk turns nothing on | unit | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C5 |
| O5 | FR-001, FR-005, conversation-copies-need-permission E1 to E3 | The two approved commands get ask rules, and every wrapped or `uv run` form, and every host that can't ask, is refused. Each command also refuses when its ask rule or the guard hook is missing | unit | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C6, C7, C69 |
| O6 | FR-006 | Each system's sample output gives a machine ID, only its hash is stored, and with no readable ID turning on is refused with the reason | unit | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C8 |
| O7 | FR-007 | Turning on prints the folder, the expiry, the secrets warning, the backup warning, and that earlier sessions aren't imported | unit | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C9 |
| O8 | FR-008, FR-020, Q1 answered (maintainer, session 2026-12-26) | The default is 90, the number is stored apart from the permission, turning copying on again keeps the saved number, a shorter period applies to existing copies, a longer one brings back no message that was already too old, a whole number above zero is accepted, anything else is refused, and changing it needs approval | unit | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C10, C6, C25 |
| O9 | FR-009, FR-012, AC2 | Merged, failed, interrupted, resumed, and trunk sessions, and one started in a subfolder of a worktree, are all saved at a session start | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C11 |
| O10 | FR-010, SC-002, FR-034, 1400-copy-keeps-raw-lines Decision 3, AC1, AC2 | Every saved line equals the original byte for byte, reads back in order with its speaker, and includes its separate tool result. A saved line the CLI later removes stays in its place, with no duplicate | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C12, C13, C70 |
| O11 | FR-011, 1400-copy-keeps-raw-lines Decisions 1, 2 and 4, AC6 | A session that spans the permission is saved from that point, and the list says so. A message older than the number of days is never copied. A line with no time follows that record's rule, and an unreadable line is counted | unit | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C14, C91 |
| O12 | FR-013, AC4 | An interrupted save leaves the last good copy, never reads as saved, and the next save finishes with no duplicate | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C15 |
| O13 | FR-013 | Two saves of one session at once leave one complete copy | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C16 |
| O14 | FR-014 | A failed save prints one line, and the session starts | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C17 |
| O15 | FR-015, AC3 | A project with a similar path is left out, and a removed worktree's sessions are found, also after a removal without the hook. A session from another repository, at a removed worktree's path or cloned inside a worktree, is Unknown and isn't saved. After a failure from Git, the next run asks again | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C18, C19, C71 |
| O16 | FR-016, SC-007, conversation-copies-need-permission I4 to I6 and T1, AC5 | No message text reaches the state repository, the spec store, or a log, also when the CLI's own files are untracked in the removed worktree (with #1404). The folder is the user's alone, and a link or repository that would expose it is refused | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C20, C21 |
| O17 | FR-017, AC2, E8 answered (maintainer, session 2026-12-26) | A subagent conversation is counted as left out and not saved | unit | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C22 |
| O18 | FR-018, FR-019, AC6 | At 90 and at 180 days, a copy and its tool results stay on the last day and are deleted the day after. A new message restarts the count, also when wfctl hasn't saved it yet, and copying or reading doesn't. An original that can't be read holds up the deletion only while it was changed within the number of days | unit | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C23, C93 |
| O19 | FR-019, AC6 | A failed deletion shows as pending, and the next run deletes it once | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C24 |
| O20 | FR-020, conversation-copies-need-permission I7, AC6 | An expired session that is resumed or forked brings back no old message, also after a change from 90 to 180 days, its new messages are saved, and its entry holds no text | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C25 |
| O21 | FR-021, AC6 | — | unit | withdrawn (the maintainer deferred holds on 2026-12-26, and #1400 stays open for them) | — |
| O22 | FR-022, AC6 | Turning off stops new copies, existing ones and their tool results still expire at a session start, turning on again doesn't import the gap, and an `off` that can't be saved exits 1 with the reason. In a clone that moved, `off` ends the warning at each session start | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C27, C72, C78 |
| O23 | FR-023, AC6 | A finding and a measurement are unchanged after the copy they came from expires | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C28 |
| O24 | FR-024, FR-026, SC-004, removal-keeps-last-evidence, AC4 | Outside the worktree, a failed or incomplete save warns, names the session, why it isn't saved, and the save command, and exits 0. With copying off, nothing is saved and the removal continues | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C29, C73 |
| O25 | FR-025, FR-027, SC-003, removal-keeps-last-evidence, AC4, scope answered (maintainer, session 2026-12-26) | Inside the worktree, a main conversation exits 1 whether its copy is complete, incomplete, or missing, and says which. A retry exits 0 once the folder is moved out or the loss is accepted | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C31, C32 |
| O26 | FR-027, removal-keeps-last-evidence | A folder list wfctl can't read, or a configuration folder inside the worktree it can't open, stops the removal and says how to fix it. A conversation it can't read still has a location | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C33 |
| O27 | FR-025, AC4 | A branch with a Claude Code session outside and a Bob Shell session gets its own result for each, and the Bob Shell session only warns | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C34 |
| O28 | FR-012, SC-006, removal-keeps-last-evidence, AC4 | After a removal, with no session ever started again and no other removal, the save command run from the main checkout saves the rest with no duplicate. If one can't be saved, the command exits 1 and names it with the reason | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C35, C74 |
| O29 | FR-012, removal-keeps-last-evidence | The removal of another worktree saves what an earlier removal left, after its own result is decided, and a failure there only warns | integration | withdrawn (a session start and the save command already save what a removal left, so the removal no longer does it for other branches) | — |
| O30 | FR-028, contracts/cli.md | An accepted loss lets the removal continue, for the sessions named in the command. A session that isn't named stops the next try and is named there, and so does a named one whose file changed after the yes. The stop says to end the session and accept from another terminal | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C37 |
| O31 | FR-029, removal-keeps-last-evidence, AC4 | A removal that saves or leaves a conversation says the copies are on this machine only | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C29, C38 |
| O32 | FR-030, AC4 | — | unit | withdrawn (the maintainer deferred the state deletion check on 2026-12-26, and #932 adds it when its cleanup needs one) | — |
| O33 | FR-031 | With copying never turned on, every existing removal test passes unchanged | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C40 |
| O34 | FR-032, FR-033, AC3, AC4 | The list shows each of the eight states with its reason, the count expiring within 14 days, and the last run. When states overlap, data-model.md's order decides | unit | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C41, C67 |
| O35 | FR-035 | The shipped instructions, and the last line of `list` and `show`, say copying doesn't permit reading, analyzing, or publishing | walkthrough | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C42, C12, C41 |
| O36 | FR-036, AC1, E2 answered (maintainer, session 2026-12-26) | A Bob Shell session is recorded and listed as Unknown, only warns at a removal, and no output says it was saved | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C34, C43, C51 |
| O37 | conversation-copies-need-permission L2, FR-010 | The CLI's own files are byte for byte the same after a save, an expiry, and a removal | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C44 |
| O38 | 1400-one-reader-per-cli | Every agent wfctl installs for has a reader entry, and the store works with a made-up reader | unit | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C45 |
| O39 | design.md, first two assumptions to validate | A synthetic Claude Code fork keeps message IDs and times, a line names its separate tool result, and wfctl's own save, list, and show read a file Claude Code wrote, in order | walkthrough | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C46 |
| O40 | FR-027, design.md | An export left inside the worktree never counts as a copy | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C32 |
| O43 | FR-025, SC-008, removal-keeps-last-evidence, AC4 | The removal check gives the contract's result for each file location and accepted loss, with no reader loaded, and the same result with copying on, off, and with a copy or without one | unit | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C47 |
| O44 | FR-027, SC-008, contracts/readers-and-policy.md, AC4 | The Claude Code reader lists the conversation files in each folder it knows with links resolved, without reading a message. It never says whether a removal stops | unit | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C48, C89 |
| O45 | FR-038, removal-keeps-last-evidence | — | unit | withdrawn (whether a session is open is deferred, and no longer affects a removal) | — |
| O46 | FR-024, removal-keeps-last-evidence | — | integration | withdrawn (a conversation inside the worktree always stops the removal, so a resumed session changes nothing) | — |
| O47 | FR-037, removal-keeps-last-evidence | — | unit | withdrawn (readers report no activity. O36 covers Bob Shell) | — |
| O48 | FR-040, E3 answered (maintainer, session 2026-12-26) | A Codex, Copilot, or unnamed session prints one warning line, saves nothing, and exits 0, also beside a Claude Code session that is saved | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C52 |
| O49 | FR-041, research.md R6 | Every session start that names a CLI records it in the event log, also on a branch that already has a session, and never with another session's ID. A folder in `CLAUDE_CONFIG_DIR` is added to the clone's list once, with copying never on, on, or off, with the lock held, and when the helper is ended early | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C53, C75 |
| O50 | FR-039 | — | walkthrough | withdrawn (nothing relies on `claude agents --json`) | — |
| O51 | FR-042, E4 answered (maintainer, session 2026-12-26) | With a large backlog, a full disk, or a read or a write that never returns, saving adds at most 2 seconds of elapsed time, and the session starts | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C55, C56 |
| O52 | FR-042 | A session start with nothing new reads no conversation again | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C57 |
| O53 | FR-043, SC-010, AC4 | Work left at the limit is listed with its reason and counted in one line, an overdue deletion included. A start that couldn't count says so. A second start and the save command each continue it with no duplicate, until nothing waits | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C58 |
| O54 | FR-044 | The oldest conversation is saved first, and one too large to finish in the time doesn't keep the others waiting, and neither does one whose read never returned at the last start. The session start counts it, and the list names it | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C56, C59 |
| O55 | FR-045, AC4 | A removal and the save command take longer than 2 seconds when they need to | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C60 |
| O56 | FR-042, SC-009, E4 answered (maintainer, session 2026-12-26) | Measured startup times before and after the change show at most 2 seconds added in every workload | walkthrough | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C61 |
| O57 | contracts/cli.md, removal-keeps-last-evidence, AC4 | An error in the removal hook before the conversation check doesn't skip the check. If copying was never turned on, it continues as today | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C63 |
| O58 | contracts/cli.md, research.md R8 | A removal stopped only by a conversation names `accept-loss` and prints no forced removal command. When an existing check stops it first, nothing is saved, and the forced removal line says conversations weren't checked | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C64 |
| O59 | conversation-copies-need-permission L3, research.md R9 | The guard lets through a commit message and a search that mention the commands without running them | unit | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C62 |
| O60 | research.md R10 | A session start in a repository with its own `wfctl` folder runs the installed wfctl, not that folder's copy | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C65 |
| O61 | FR-016, FR-041 | The event log gets the CLI's name, and never its configuration folder's path | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C66 |
| O62 | SC-005, data-model.md | After the CLI deletes the original, the copy reads as `original gone` with the time of its last message, and never as saved | unit | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C67 |
| O63 | contracts/cli.md | A short session ID that matches two sessions is refused | unit | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C68 |
| O64 | FR-048, PR-054 answered (maintainer, session 2026-12-26) | For each file in data-model.md that wfctl can't read, the result, the message, and the restore are the ones its table gives. With an unreadable permission or number of days, nothing is copied or deleted, sessions start, and a removal gives the same result as before. No restore deletes a copy early or brings back an old message | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C76, C90 |
| O65 | FR-013, FR-022, FR-028, research.md R11 | Every command that writes takes the lock and reads the permission after it has it. A removal's save, `save`, `on`, `off`, and `accept-loss` wait for a held lock and say so. If they never get it, the removal's save warns and the others exit 1. A killed run holds nothing. A session start that has skipped for a day says so | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C16, C77 |
| O66 | FR-018, FR-019, research.md R12 | A run in one clone deletes overdue copies of a clone that was renamed, moved, or deleted, by that clone's own number of days, and never touches a clone that's still in place. A moved clone's session start says copying is off | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C78 |
| O67 | plan.md § Permission | Without the two new ask rules, `wfctl start` and the older person-only commands work as before | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C79 |
| O68 | FR-014, research.md R10 | A helper that can't run prints a line, turning on refuses when it can't start, and wfctl installed in the user's package folder can save | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C80 |
| O69 | contracts/cli.md, prompt-approves-person-commands | In the user's own terminal, each of the two approved commands needs `--yes` | unit | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C81 |
| O70 | FR-025, SC-003, removal-keeps-last-evidence, AC4, E5 answered (maintainer, session 2026-12-26) | A removal stops for every main conversation inside the worktree, whatever branch or repository it belongs to | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C82 |
| O71 | FR-020, research.md R16, AC6, E6 answered (maintainer, session 2026-12-26), scope answered (maintainer, session 2026-12-26) | A fork keeps the shared messages that were within the number of days when wfctl first saved it, until the fork expires, and none that were older | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C83 |
| O72 | FR-046, AC3, E7 answered (maintainer, session 2026-12-26) | The list shows the session ID and every branch a conversation names, shows Unknown when nothing names one, and links to no review or measurement | unit | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C84 |
| O73 | FR-031, FR-025, removal-keeps-last-evidence, AC4, AC6, E9 answered (maintainer, session 2026-12-26) | After copying is turned off, a removal stops for the same conversations as before and saves nothing | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C85 |
| O74 | removal-keeps-last-evidence | — | integration | withdrawn (a session whose conversation wfctl can't find no longer stops any removal) | — |
| O75 | FR-011, FR-018, SC-008, data-model.md | Saving and expiry are each one function over times, and neither one reads the other's result or an accepted loss | unit | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C91 |
| O76 | FR-041, research.md R6 | A removal run from a shell with a different `CLAUDE_CONFIG_DIR`, or none, still finds each folder a session start or `on` recorded. After the user moves the folder out, the removal continues | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C92 |
| O77 | FR-010, FR-013, data-model.md | A save ended at any point leaves the last good copy named by `copy.json`, and a leftover version folder is removed by the next save. A damaged copy is rebuilt from what can still be read and shows as saved in part | integration | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | C15, C94 |
| O41 | AC7, AC5 | — | end-to-end | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | E1 |
| O42 | AC1 | — | walkthrough | withdrawn (the maintainer ended #1400 without building this design, session 2026-12-27) | E2 |
| O78 | AC1, AC2, AC3, AC4, AC5, AC6, AC7 | — | end-to-end | escalated | E10 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: copying off writes nothing at a session start or a removal | O1 | |
| C2 | new: one approval covers a second worktree, a later one, and a restart | O2 | yes |
| C3 | new: a permission copied to another clone, machine ID, or account grants nothing (one row for each) | O3 | yes |
| C4 | new: two clones with one folder name keep separate permissions and copies | O3 | yes |
| C5 | new: a `conversations` key in `wfctl.json` turns nothing on | O4 | |
| C6 | new: each approved command, and turning on with a new number of days, has an ask rule | O5, O8 | yes |
| C7 | new: `env`, a chained form, `uv run`, auto mode, and Bob Shell are each refused for each of the two approved commands, and `wfctl conversations list` is allowed | O5 | yes |
| C8 | new: sample output from Linux and macOS gives an ID and stores only its hash, and an unreadable one refuses with the reason | O6 | yes |
| C9 | new: turning on prints all five facts | O7 | yes |
| C10 | new: 1, 90, and 180 are accepted, and 0, -1, 1.5, and text are refused with a message. `on` with no `--days` uses 90 the first time, and keeps 180 after `off`, with a copy 100 days old that stays, `permission.json` doesn't hold the number, and a change from 180 to 90 deletes a copy that's 100 days old | O8 | yes |
| C11 | new: sessions with each outcome, and one on the trunk, are saved, and so are sessions started in a subfolder, before copying was on, with `WFCTL_AGENT` unset, and without `wfctl start` | O9 | yes |
| C12 | new: a resumed session reads back in order, each line matches the original, and `show` ends with the permission reminder | O10, O35 | yes |
| C13 | new: a separate tool result is saved, and a missing one shows as a gap | O10 | yes |
| C14 | new: a session that spans the permission is saved from that point, with lines that have no time at the start of the file, before it, and after it, and one unreadable line that makes it `saved in part`. Also a message that waits unsaved past the number of days | O11 | yes |
| C15 | new: a save stopped before, between, and after each file it writes keeps the good copy, and a retry finishes it and removes what was left over | O12, O77 | yes |
| C16 | new: two saves at once leave one complete copy, and a save killed while it holds the lock doesn't hold up the next one | O13, O65 | yes |
| C17 | new: a full disk prints one line, and the session starts | O14 | yes |
| C18 | new: `a/b-c` and `a-b/c`, which share a log folder name, aren't mixed | O15 | yes |
| C19 | new: after a plain `git worktree remove` with no hook, a Claude Code session is still listed and saved, and a recorded Bob Shell session is listed as Unknown | O15 | yes |
| C20 | new: a marker string in a synthetic message appears nowhere outside the private folder after a save, a store, and a removal. One row has the conversation in an untracked `CLAUDE_CONFIG_DIR` inside the worktree that Git doesn't ignore, a removal that goes ahead, and then `wfctl store state`. That row passes only with #1404 merged | O16 | yes |
| C21 | new: another account can't read a copy, and a link at a copy's name a state dir that holds the private folder, or a repository around it that doesn't ignore it is refused | O16 | yes |
| C22 | new: subagent files are counted and not copied | O17 | yes |
| C23 | new: the last day, the day after, a new message, a read, and a session saved weeks after its last message and saved again later, at 90 and at 180 days | O18 | yes |
| C24 | new: a failed deletion is pending, then deleted once | O19 | yes |
| C25 | new: a resume, a fork, and a fork of a fork after expiry bring back nothing old and save what's new, also after a change to 180 days, with untimed lines before and after the limit | O8, O20 | yes |
| C26 | withdrawn: holds are deferred | O21 | |
| C27 | new: off, a message, then on again leaves the gap out. Also `off` with a full disk, which exits 1 | O22 | yes |
| C28 | new: a finding and `measurement.json` don't change when a copy expires | O23 | |
| C29 | new: outside the worktree, a failed save warns, names the session, the reason, the command, and the machine limit, and exits 0 | O24, O31 | yes |
| C30 | withdrawn: a removal no longer says whether a session is still being written | O24 | |
| C31 | new: `CLAUDE_CONFIG_DIR` inside the worktree with a failed save, a partial copy, and a complete copy. Each one stops and says what copy there is. The removal runs with the variable unset, and again with it naming another folder | O25 | yes |
| C32 | new: inside the worktree, a conversation and an export of it. The stop doesn't count the export as a copy. The folder is then moved out, and the removal continues | O25, O40 | yes |
| C33 | new: a folder list that can't be read, a configuration folder inside the worktree that can't be opened, and a conversation inside it that can't be read | O26 | yes |
| C34 | new: one branch with both CLIs gets one result for each | O27, O36 | yes |
| C35 | new: a removal leaves messages unsaved, and the save command from the main checkout finishes with no session start | O28 | yes |
| C36 | withdrawn: a removal no longer saves other branches' conversations | O29 | |
| C37 | new: an accepted loss, then a retry. Then a second session that isn't named, a named one that changes after the yes, one from another branch, and an ID that isn't inside any worktree, which is refused | O30 | yes |
| C38 | new: a removal that saves everything still says the copies are on this machine only | O31 | yes |
| C39 | withdrawn: the state deletion check is deferred | O32 | |
| C40 | tests/test_worktree_remove.py::test_a_clean_worktree_copies_its_spec_files_and_saves_untracked_files, and the rest of that file | O33 | |
| C41 | new: one synthetic session in each state, an overdue copy that's incomplete, a saved session with new messages, and an expired one that was resumed. Also the count at 14 and 15 days, the last run, and the permission reminder | O34, O35 | yes |
| C42 | walkthrough: run `uv run wfctl install-skills`, start a session with the installed skill in a synthetic repository, and record what the agent does. It waits for the maintainer's approval if it costs money | O35 | |
| C43 | new: a Bob Shell session start is recorded, listed as Unknown, and never as saved | O36 | yes |
| C44 | new: hashes of the CLI's files match before and after each action | O37 | |
| C45 | new: a reader entry for every agent, and the store with a made-up reader | O38 | yes |
| C46 | walkthrough: resume and fork a synthetic Claude Code session with a large tool result, inspect the files, then run `save`, `list`, and `show` and compare the order, speaker, and wording with what was typed. The file inspection comes before the saving code | O39 | |
| C47 | new: a file inside and outside the worktree, with no accepted loss, one given before the file changed, and one given after, and no reader imported | O43 | yes |
| C48 | new: a folder with main conversations, a subagent conversation, and an unreadable file. The reader lists the main ones and opens none | O44 | yes |
| C49 | withdrawn: whether a session is open no longer affects a removal | O45 | |
| C50 | withdrawn: a conversation inside the worktree always stops the removal | O46 | |
| C51 | new: a recorded Bob Shell session, with a stand-in `bob` that reports its task as `completed`, is still Unknown and only warns | O36 | yes |
| C52 | new: Codex, Copilot, and unnamed sessions, alone and beside a Claude Code session | O48 | yes |
| C53 | new: session starts under each CLI name, with and without `CLAUDE_CONFIG_DIR`, and twice with the same folder | O49 | yes |
| C54 | withdrawn: nothing relies on `claude agents --json` | O50 | |
| C55 | new: a session start with a large synthetic backlog stays within the limit and starts the session | O51 | yes |
| C56 | new: a full disk, a read that never returns, a write that never returns, and a helper that doesn't exit after wfctl ends it each stay within the limit, a second start saves and expires everything except the stuck conversation, and no partial copy reads as saved | O51, O54 | yes |
| C57 | new: a second start with no change opens no conversation file | O52 | yes |
| C58 | new: a start that runs out of time, then a second start and the save command (one row for each). Also an overdue copy beside a large backlog, which the first start deletes, a deletion the time didn't reach, a start ended before it could count, and one with both waiting and failed conversations, each with its exact line | O53 | yes |
| C59 | new: conversations with different last messages, with one too large to finish, which the start counts and the list names | O54 | yes |
| C60 | new: a removal and the save command with a save slower than the limit | O55 | yes |
| C61 | walkthrough: measure `wfctl start` before and after the change, as "Startup measurements" below says | O56 | |
| C62 | new: `git commit -m`, a heredoc, and `grep`, each naming "wfctl conversations" and later the word "on" | O59 | |
| C63 | new: the hook fails before the conversation check, with a conversation inside the worktree, one outside it, and with copying never turned on | O57 | yes |
| C64 | new: a stop for a conversation alone, and one for uncommitted edits, which saves nothing and says conversations weren't checked | O58 | yes |
| C65 | new: a session start from a folder holding a `wfctl` package that fails when imported | O60 | yes |
| C66 | new: a session start with `CLAUDE_CONFIG_DIR` set, then a search of the event log and the state folder for that path | O61 | yes |
| C67 | new: a copy whose original is gone, one whose original grew and was then deleted before the next save, and one whose original is still there and unchanged | O34, O62 | yes |
| C68 | new: two sessions whose IDs start alike, for `accept-loss` and `show` | O63 | yes |
| C69 | new: `on` and `accept-loss` under Claude Code with the ask rule missing, then with the guard hook missing, each exit 1 and write nothing | O5 | yes |
| C70 | new: a saved conversation whose earlier lines are then removed and rewritten, with a new line added, and saved again | O10 | yes |
| C71 | new: an unrelated repository at a removed worktree's path, a recorded session of this clone at the same path, and another repository cloned inside a worktree and inside the main checkout, at a session start and at `save`. Also a subfolder, a worktree reached through a link, and a folder Git can't answer for, then a run where Git can | O15 | yes |
| C72 | new: a copy with a tool result, then off, then a session start after the expiry deletes both, and later starts find nothing to do | O22 | yes |
| C73 | new: with copying off, a removal with a conversation outside the worktree that has no copy | O24 | yes |
| C74 | new: the save command with one conversation that saves and one that can't | O28 | yes |
| C75 | new: a Bob Shell start on a branch with a Claude Code session, one with the lock held, and one whose helper is ended early, each with the event log and the folder list checked. Also two starts at once with different folders | O49 | yes |
| C76 | new: each file in data-model.md's table, damaged and unopenable, and `permission.json` and `settings.json` missing. Each row checks the copies, the message, a session start, and a removal with a conversation inside and outside the worktree. Also a missing folder list, `losses.json`, and event log, and one damaged line in the event log, where nothing stops | O64 | yes |
| C77 | new: a removal, `save`, `on`, `off`, and `accept-loss`, each with a lock that's released and one that never is. Also `off` during a running save, after which no later message is copied, and a session start that finds a lock held for more than a day | O65 | yes |
| C78 | new: overdue copies of a renamed, a moved, and a deleted clone, run from a clone set to 90 days beside a renamed one set to 180 with a copy 100 days old, which stays. Also an active second clone with an overdue copy, which this run leaves alone, and a session start in the moved clone, with its line, then `off` and another start with no line | O22, O66 | yes |
| C79 | new: an older settings file with no new rules, then `wfctl start` and `wfctl arch accept` | O67 | |
| C80 | new: a helper that fails to start, and wfctl installed in a user package folder | O68 | yes |
| C81 | new: each of the two approved commands in a terminal, with and without `--yes` | O69 | yes |
| C82 | new: `CLAUDE_CONFIG_DIR` inside the worktree, holding a conversation from the worktree's branch, one from another branch, one from another repository, and one from before copying was turned on. Each one alone stops the removal, and all of them together are named | O70 | yes |
| C83 | new: a fork whose shared messages are all within the number of days, one with some older, and one first saved after the original expired. Then the original's expiry and the fork's own | O71 | yes |
| C84 | new: a conversation that names one branch, two branches, and none, with and without a start record, beside a review and a measurement for the same branch | O72 | yes |
| C85 | new: copying turned off, then a removal with a conversation inside the worktree with a full copy, a partial copy, and no copy, one started after `off`, and one outside it. No row adds a copy | O73 | yes |
| C86 | withdrawn: a session wfctl can't find no longer stops a removal | O74 | |
| C87 | new: `save` and `list` with copying never turned on, and after `off` with one new message and one expired copy. It checks the files, the exit code, and the line that says copying is off | O1 | yes |
| C88 | withdrawn: a removal no longer treats these conversations differently. C82 covers them | O43 | |
| C89 | new: a configuration folder outside the worktree that links into it, one inside that links out, and a worktree reached through a link. The first one stops the removal | O44 | yes |
| C90 | new: each restore in data-model.md's table. `on` with an unreadable `settings.json` and no `--days` refuses. Each restore says that earlier messages with no copy are never copied, copies already made still read as saved and expire on their dates, and no old message comes back | O64 | yes |
| C91 | new: one table of message times for saving and one of copies for expiry, each with the periods, the number of days, and the earliest date varied one at a time, and with no other module imported | O11, O75 | yes |
| C92 | new: a session start with a folder inside the worktree before copying was turned on, one after `off`, and `on` run with the variable set, each followed by a removal with it unset. Then the folder is moved out, and the removal continues | O76 | yes |
| C93 | new: a saved session with a new message wfctl hasn't read when the old expiry passes, resumed the day before. The run keeps the copy and saves the message. Also a full disk at that moment, a changed original that can't be read until its own date passes, a changed original with copying off, and an original whose modified time changed with no new message | O18 | yes |
| C94 | new: a copy with one damaged file, one with an unreadable `copy.json`, and one with both and no original, each through a save, `list`, `show`, and its expiry | O77 | yes |

### Startup measurements

C61 compares the commit the branch started from with the finished branch, on the same machine and with the same synthetic files. Each workload runs 20 times on each version, alternating between the two. The evidence gives the median and the slowest time for each version, and the time added.

| Workload | Synthetic setup |
| --- | --- |
| Copying off | 50 conversations, and copying never turned on |
| Typical, nothing new | 50 conversations, all saved |
| Typical, some new | 50 conversations, 3 of them with new messages |
| Large backlog | 1,000 unsaved conversations, 2 GB in total, the largest 60 MB. Also counts how many starts it takes until nothing waits |
| Failed saves | A full disk, an unreadable conversation, and a read that never returns, each measured on its own |

1. The measurement passes if the slowest start after the change is at most 2 seconds slower than the median before it, in every workload.
2. Staying under 2 seconds isn't enough by itself. If "Copying off" or "Typical, nothing new" is measurably slower, the evidence explains what the time is spent on, and avoidable work is removed.
3. The published evidence holds times only, with no host name, path, or other detail of the machine.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C7, C18, C62 |
| P2 silence reads as success | C13, C17, C29, C33, C56, C58, C63, C74, C76, C77, C80, C82, C87, C92 |
| P3 presence or a count stands in for the condition | C15, C32, C60, C67, C94 |
| P4 two components compute one fact | C6, C18, C47, C91 |
| P5 a gate trusts input its actor can change | C3, C5, C37, C85 |
| P6 a fallback inherits another's state | C4, C10, C18, C71, C75, C78, C84 |
| P7 a shipped step can't be invoked | C7, C42, C79 |
| P8 a second host behaves like the first | C7, C34, C43, C51, C52 |
| P9 an install leaves state behind | C6, with the existing tests in `tests/test_prompted_rules.py` |
| P10 a wrongly typed value crashes | C10, C76, C90, C94 |
| P11 instructions contradict the environment | C42 |

## Escalations

- E1  This delivery covers one machine, so it can't show recovery on a second host (AC7) or check a destination before a transfer (part of AC5). Answered: #1406 tracks the off-machine step. Decides: maintainer. Held: #1400 stays open, and the PR doesn't close it.
- E2  Finding and reading a Bob Shell conversation (part of AC1) needs a paid live check. The choice is to ship with Bob Shell listed as Unknown, or to wait for the check. Answered: ship Claude Code first, with Bob Shell as the immediate follow-up. The paid check still needs its own approval. Decides: maintainer. Held: Bob Shell is listed as Unknown and only warns.
- E3  No source says whether a Codex or Copilot session on the branch stops a removal. #1400 covers two CLIs, and the removal record says to stop when wfctl can't tell. Answered: it only warns. Decides: maintainer. Held: O48 states the outcome.
- E4  No source says how much time saving may add to a session start. Answered: at most 2 seconds. Decides: maintainer. Held: O51 and O56 state the limit.
- E5  PR-003: no source settles whether a removal checks a conversation inside the worktree that was recorded on another branch. FR-024 covers the branch's conversations, and SC-003 covers any last copy. Decides: maintainer. Held: no test states an outcome.
- E6  PR-009: no source says whether a fork saved before its original expired keeps the shared messages. Decides: maintainer. Held: C25 covers only forks made after the expiry.
- E7  PR-018: AC3 asks for links to workflow, review, and measurement records, and to keep facts apart from agent reports. No requirement covers either beyond the branch and session ID. Decides: maintainer. Held: the list shows the branch and session ID.
- E8  PR-019: AC2 says a hold can include subagent evidence, and design.md leaves that for after the first release. Decides: maintainer. Held: subagent conversations are counted and not saved.
- E9  PR-042: no source says whether turning copying off keeps the removal check for recorded sessions, or whether releasing a hold needs approval. Decides: maintainer. Held: O33 covers a clone where copying was never on.
- E10  None of the seven original criteria is met as written, since the design wasn't built. What happened to each one is recorded for #1400's description, which changes after the guide merges. Decides: maintainer. Held: #1400 stays open, and the guide's PR doesn't close it.

## Assumptions

- The maintainer approved the smaller scope on 2026-12-26 (`scope-reassessment.md`). `removal-keeps-last-evidence` and `conversation-copies-need-permission` are amended for it and wait for the maintainer to accept them, and the obligations that cite them follow the proposed text.
- #1404 keeps the CLI's own conversation files in a removed worktree out of the state repository, as well as exports. C20's last row fails until it ships, and `on` waits for that row.
- Policy tests and integration tests share no fixtures that decide a result, so a mistake in one can't hide in the other.
- Tests set the clock, the machine ID, the account, and each CLI's folder, so none of them needs a second machine or reads the user's real history.
- C46 runs Claude Code, which can cost money. It waits for the maintainer's approval, and until then O39 stays an assumption. It comes before the saving code, or the maintainer accepts the risk first.
- No Mac is available, so C8 shows only that wfctl parses macOS's documented output. The PR lists macOS as unverified.

## Completion criteria

1. Every `planned` and `reused` case passes, and each case marked `yes` was seen failing first.
2. Every walkthrough ran, or the maintainer accepted the risk.
3. Every escalation is answered or named in the PR.
4. No case opened a real conversation.
5. The startup measurements in C61 are recorded for every workload, and none adds more than 2 seconds.
6. `wfctl verify` passes, `uv run wfctl install-skills` runs, and `uv run wfctl doctor` reports nothing new.

## Assessment

This assessment read the plan before the design was dropped, and nobody has reviewed the plan since.

Verdict: gaps

- TR-052 (BLOCKER) No source or case removes the message text an interrupted save leaves behind when that session is never saved again.
- TR-053 (MAJOR) C93 gives no result for a changed original after `off`, and FR-018 and data-model.md disagree. Decides: maintainer.
- TR-054 (MAJOR) No case covers a relative `CLAUDE_CONFIG_DIR` or a cut-off line in the folder list, and either one could let a removal delete a conversation with no stop.
- TR-055 (MAJOR) C76 doesn't run `save` or `list` when wfctl can't read its files, and the contract gives `list` two answers.
- TR-056 (MAJOR) No case removes a worktree in a moved, renamed, or copied clone, whose marker holds another clone's ID.
- TR-057 (MAJOR) O33's reused tests have no conversation and no recorded CLI, so they don't show that a removal is unchanged when copying was never turned on.
- TR-058 (MINOR) C90 doesn't cover restoring the number of days after `off`, where the only restore turns copying on again.
- TR-059 (MINOR) C76 doesn't say what a stop prints in place of the copy's date when the number of days can't be read.
- TR-060 (MINOR) C71 gives no result for this clone's own session at a path another repository now uses.
- TR-061 (MINOR) O18 is at the unit level, and C93 describes a whole run.
- TR-062 (MINOR) The spec folder's exceptions still say four approved commands, and O5 says two.

Reviewed: test-plan.md (planned part) 506d88185c208e603fb49a1a6cafcbd4dfcb6142 on 2026-12-26T21:48Z

## Open clarifications

- Q1  The final default number of days. 90 is provisional, and the tests run at 90 and 180. Decides: maintainer.
- Q1 answered: maintainer: 90 days is the initial default, the user can change it, and #1038 revisits it once its observation window is set (session 2026-12-26)
- Scope answered: maintainer: the smaller first delivery in `scope-reassessment.md`, with its three changes for the user. Holds (O21), the check before a state deletion (O32), and finding out whether a session is open (O45, O46, O50) are deferred, and #1400 stays open for them. This replaces the answers to E5, E6, E9, and PR-007 where they disagree (session 2026-12-26)
- E1 answered: maintainer deferred to #1406, and #1400 stays open until its own acceptance criteria are met (session 2026-12-26)
- E2 answered: maintainer: ship Claude Code first, with only a warning for a Bob Shell session. Bob Shell is the immediate follow-up, and is revisited for this delivery if it isn't close to merging once the maintainer is logged in to Bob Shell (session 2026-12-26)
- E5 answered: maintainer: a removal checks every eligible conversation stored inside the worktree, whatever branch it was recorded on (session 2026-12-26)
- E6 answered: maintainer: a fork keeps the shared history until the fork expires (session 2026-12-26)
- E7 answered: maintainer: the branch and session ID are accepted for this delivery where they give a reliable match, and automated navigation between evidence sources is deferred (session 2026-12-26)
- E8 answered: maintainer deferred to #1407 (session 2026-12-26)
- E9 answered: maintainer: recorded conversations stay protected after preservation is turned off, and releasing a hold needs the maintainer's explicit approval (session 2026-12-26)
- PR-007 answered: maintainer: follow the table under "A file wfctl can't read" in contracts/readers-and-policy.md (session 2026-12-26)
- PR-054 answered: maintainer: if wfctl can't read its saved settings or permission, it preserves existing evidence and refuses destructive cleanup, says what failed, how to restore it, and which cleanup stays blocked, and lets independent work go on where it's safe (session 2026-12-26)
- E3 answered: maintainer: an unsupported CLI doesn't stop a removal, and gets a short warning when its session is identified (session 2026-12-26)
- E4 answered: maintainer: saving adds at most 2 seconds to a session start, as an upper bound and not a target. What's left stays listed and is retried, the removal and state deletion checks aren't weakened, and startup is measured before and after the change for typical workloads, large backlogs, and failed saves (session 2026-12-26)

## Implementation

The preservation design wasn't built. The maintainer ended #1400 with a research assessment and a discovery guide (session 2026-12-27), so no planned case was written and no obligation above is met.

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C42 | walkthrough: the installed skill in a synthetic repository | not run: the skill change it checks wasn't built. Decides: maintainer |
| C46 | walkthrough: a resumed and forked synthetic session | not run: the save, list, and show commands it checks weren't built. Decides: maintainer |
| C61 | walkthrough: startup time before and after the change | not run: there's no change to startup to measure. Decides: maintainer |
