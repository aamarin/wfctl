# Test plan: Preserve agent conversations

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | d54b11a3303deefc40c83520bc920adc7be5a6a8 |
| spec.md | ce0331657cd4e8add0c40d6c7c2c53e0e160a575 |
| agreed-scope.md | ffc477c1249e0b7861cb92bb75f137db44e022c5 |
| docs/architecture/conversation-copies-need-permission.md | f580e4566a02308aa801be6f8ec7c6f0ac4f9775 |
| docs/architecture/removal-keeps-last-evidence.md | 5e1de7a58bb2df1381d458f631876d9a03fdb10c |
| docs/architecture/design/1400-copy-keeps-raw-lines.md | 516a2c68d4b7ad42edae262d8646f5de056cb2b0 |
| docs/architecture/design/1400-one-reader-per-cli.md | 4d76d7aadae24da4059677b576b3703f5d887879 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

- `docs/architecture/testing-policy.md`. No exemption is claimed. Each behavior change commits its failing test before the code.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001, AC5 | With copying off, a session start and a removal write no copy | integration | planned | C1 |
| O2 | FR-002, conversation-copies-need-permission L1 | One approval covers a second worktree, one created later, and a restart, with no new prompt | integration | planned | C2 |
| O3 | FR-003, conversation-copies-need-permission I1 and I2, AC5 | A permission copied to another clone, machine ID, or account grants nothing, and a clone with the same folder name has none | integration | planned | C3, C4 |
| O4 | FR-004, conversation-copies-need-permission I3 | A setting in `wfctl.json` on a branch or the trunk turns nothing on | unit | planned | C5 |
| O5 | FR-001, FR-005, conversation-copies-need-permission E1 to E3 | The three commands get ask rules, and every wrapped or `uv run` form, and every host that can't ask, is refused | unit | planned | C6, C7 |
| O6 | FR-006 | With no readable machine ID, turning on is refused with the reason | unit | planned | C8 |
| O7 | FR-007 | Turning on prints the folder, the expiry, the secrets warning, the backup warning, and that earlier sessions aren't imported | unit | planned | C9 |
| O8 | FR-008, Q1 answered (maintainer, session 2026-12-26) | The default is 90, a whole number above zero is accepted, anything else is refused, and changing it needs approval | unit | planned | C10, C6 |
| O9 | FR-009, FR-012, AC2 | Merged, failed, interrupted, resumed, and trunk sessions are all saved at a session start | integration | planned | C11 |
| O10 | FR-010, FR-034, AC1, AC2 | Every saved line equals the original byte for byte, reads back in order with its speaker, and includes its separate tool result | integration | planned | C12, C13 |
| O11 | FR-011, AC6 | A session that spans the permission is saved from that point, and the list says so | unit | planned | C14 |
| O12 | FR-013, AC4 | An interrupted save leaves the last good copy, never reads as saved, and the next save finishes with no duplicate | integration | planned | C15 |
| O13 | FR-013 | Two saves of one session at once leave one complete copy | integration | planned | C16 |
| O14 | FR-014 | A failed save prints one line, and the session starts | integration | planned | C17 |
| O15 | FR-015, AC3 | A project with a similar path is left out, and a removed worktree's sessions are found | integration | planned | C18, C19 |
| O16 | FR-016, conversation-copies-need-permission I4 to I6 and T1, AC5 | No message text reaches the state repository, the spec store, or a log. The folder is the user's alone, and a link or repository that would expose it is refused | integration | planned | C20, C21 |
| O17 | FR-017 | A subagent conversation is counted and not saved | unit | planned | C22 |
| O18 | FR-018, FR-019, AC6 | At 90 and at 180 days, a copy and its tool results stay on the last day and are deleted the day after. A new message restarts the count, and reading doesn't | unit | planned | C23 |
| O19 | FR-019, AC6 | A failed deletion shows as pending, and the next run deletes it once | integration | planned | C24 |
| O20 | FR-020, conversation-copies-need-permission I7, AC6 | An expired session that is resumed or forked brings back no old message, also after a change from 90 to 180 days, and its entry holds no text | integration | planned | C25 |
| O21 | FR-021, AC6 | A hold keeps a copy past its expiry. Releasing the last hold deletes an overdue copy, and releasing one of two doesn't | unit | planned | C26 |
| O22 | FR-022, AC6 | Turning off stops new copies, existing ones expire, and turning on again doesn't import the gap | integration | planned | C27 |
| O23 | FR-023, AC6 | A finding and a measurement are unchanged after the copy they came from expires | integration | planned | C28 |
| O24 | FR-024, FR-026, removal-keeps-last-evidence, AC4 | Outside the worktree, a failed save, an incomplete copy, or a session still being written warns, names the save command, and exits 0 | integration | planned | C29, C30 |
| O25 | FR-024, FR-027, removal-keeps-last-evidence, AC4 | Inside the worktree, a failed save, an incomplete copy, or a session that is active or can't be checked exits 1, and a retry with an ended session and a checked copy exits 0 | integration | planned | C31, C32, C49 |
| O26 | FR-025, FR-027, removal-keeps-last-evidence | A failure before the location is known stops the removal, and one after it's known to be outside only warns | integration | planned | C33 |
| O27 | FR-025, AC4 | A branch with a Claude Code session outside and a Bob Shell session gets a warning or a save for one and a stop for the other | integration | planned | C34 |
| O28 | FR-012, removal-keeps-last-evidence, AC4 | After a removal, with no session ever started again, the save command run from the main checkout saves the rest with no duplicate | integration | planned | C35 |
| O29 | FR-012, removal-keeps-last-evidence | The removal of another worktree saves what an earlier removal left | integration | planned | C36 |
| O30 | FR-028 | An accepted loss lets the removal continue, and a session recorded afterward stops it again | integration | planned | C37 |
| O31 | FR-029, removal-keeps-last-evidence, AC4 | A removal that saves or leaves a conversation says the copies are on this machine only | integration | planned | C29, C38 |
| O32 | FR-030, removal-keeps-last-evidence, AC4 | The state deletion check refuses when a copy that passed at the removal is now missing or damaged. It allows a checked copy, an accepted loss, and an expired session | unit | planned | C39 |
| O33 | FR-031 | With copying off, every existing removal test passes unchanged | integration | reused | C40 |
| O34 | FR-032, FR-033, AC3, AC4 | The list shows each of the eight states with its reason, the count expiring within 14 days, and the last run | unit | planned | C41 |
| O35 | FR-035 | The shipped instructions say copying doesn't permit reading, analyzing, or publishing | walkthrough | planned | C42 |
| O36 | FR-036, AC1 | A Bob Shell session is recorded and listed as Unknown, and no output says it was saved | integration | planned | C34, C43 |
| O37 | conversation-copies-need-permission L2, FR-010 | The CLI's own files are byte for byte the same after a save, an expiry, and a removal | integration | planned | C44 |
| O38 | 1400-one-reader-per-cli | Every agent wfctl installs for has a reader entry, and the store works with a made-up reader | unit | planned | C45 |
| O39 | design.md, first two assumptions to validate | A synthetic Claude Code fork keeps message IDs and times, and a line names its separate tool result | walkthrough | planned | C46 |
| O40 | FR-026, design.md | An export left inside the worktree never counts as a checked copy | integration | planned | C32 |
| O43 | FR-025, FR-027, SC-008, removal-keeps-last-evidence, AC4 | The policy gives the record's result for every combination of location, activity, copy, and accepted loss, with no CLI integration loaded | unit | planned | C47 |
| O44 | FR-037, FR-039, SC-008, removal-keeps-last-evidence, AC4 | The Claude Code integration reports the location inside, outside, and through a link, and reports active, ended, or Unknown from `claude agents --json`. It never returns a removal result | unit | planned | C48 |
| O45 | FR-038, removal-keeps-last-evidence | A session that is still listed counts as active however old its file is, and an old file with an unreadable list is Unknown | unit | planned | C48, C49 |
| O46 | FR-024, removal-keeps-last-evidence | A session resumed after its copy passed the check makes the copy incomplete, and the removal stops if the conversation is inside the worktree | integration | planned | C50 |
| O47 | FR-036, FR-037, SC-008, removal-keeps-last-evidence, AC4 | The Bob Shell integration reports Unknown for the location, the activity, and the copy, and nothing it could read from `bob --list-tasks` changes that | unit | planned | C51 |
| O48 | FR-040, E3 answered (maintainer, session 2026-12-26) | A Codex, Copilot, or unnamed session prints one warning line, saves nothing, and exits 0, also beside a Claude Code session that is saved | integration | planned | C52 |
| O49 | FR-041 | A session start records the CLI and, for Claude Code, its conversation folder, including one set by `CLAUDE_CONFIG_DIR` | integration | planned | C53 |
| O50 | spec.md assumptions, FR-039 | A real synthetic session in a `CLAUDE_CONFIG_DIR` inside a worktree is listed while open and idle, and isn't listed after a normal exit or after its process is killed | walkthrough | planned | C54 |
| O51 | FR-042, E4 answered (maintainer, session 2026-12-26) | With a large backlog, a full disk, or a read or a write that never returns, saving adds at most 2 seconds of elapsed time, and the session starts | integration | planned | C55, C56 |
| O52 | FR-042 | A session start with nothing new reads no conversation again | integration | planned | C57 |
| O53 | FR-043, SC-010, AC4 | Work left at the limit is listed with its reason and counted in one line. A second start, a removal, and the save command each continue it with no duplicate, until nothing waits | integration | planned | C58 |
| O54 | FR-044 | The oldest conversation is saved first, and one too large to finish in the time doesn't keep the others waiting | integration | planned | C59 |
| O55 | FR-045, FR-027, FR-030, removal-keeps-last-evidence, AC4 | A removal and the state deletion check take longer than 2 seconds when they need to. A conversation still waiting stops a removal that could destroy it, and stops the state deletion | integration | planned | C60 |
| O56 | FR-042, SC-009, E4 answered (maintainer, session 2026-12-26) | Measured startup times before and after the change show at most 2 seconds added in every workload | walkthrough | planned | C61 |
| O41 | AC7, AC5 | — | end-to-end | escalated | E1 |
| O42 | AC1 | — | walkthrough | escalated | E2 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: copying off writes nothing at a session start or a removal | O1 | |
| C2 | new: one approval covers a second worktree, a later one, and a restart | O2 | yes |
| C3 | new: a permission copied to another clone, machine ID, or account grants nothing (one row for each) | O3 | yes |
| C4 | new: two clones with one folder name keep separate permissions and copies | O3 | yes |
| C5 | new: a `conversations` key in `wfctl.json` turns nothing on | O4 | |
| C6 | new: each approved command, and turning on with a new number of days, has an ask rule | O5, O8 | yes |
| C7 | new: `env`, a chained form, `uv run`, auto mode, and Bob Shell are each refused, and `wfctl conversations list` is allowed | O5 | yes |
| C8 | new: an unreadable machine ID refuses with the reason | O6 | yes |
| C9 | new: turning on prints all five facts | O7 | yes |
| C10 | new: 1, 90, and 180 are accepted, and 0, -1, 1.5, text, and a damaged settings file are refused with a message | O8 | yes |
| C11 | new: sessions with each outcome, and one on the trunk, are saved | O9 | yes |
| C12 | new: a resumed session reads back in order, and each line matches the original | O10 | yes |
| C13 | new: a separate tool result is saved, and a missing one shows as a gap | O10 | yes |
| C14 | new: a session that spans the permission is saved from that point | O11 | yes |
| C15 | new: a save stopped partway keeps the good copy, and a retry finishes it | O12 | yes |
| C16 | new: two saves at once leave one complete copy | O13 | yes |
| C17 | new: a full disk prints one line, and the session starts | O14 | yes |
| C18 | new: `a/b-c` and `a-b/c`, which share a log folder name, aren't mixed | O15 | yes |
| C19 | new: a removed worktree's sessions are still listed and saved | O15 | yes |
| C20 | new: a marker string in a synthetic message appears nowhere outside the private folder after a save, a store, and a removal | O16 | yes |
| C21 | new: another account can't read a copy, and a link at a copy's name or a state dir that holds the private folder is refused | O16 | yes |
| C22 | new: subagent files are counted and not copied | O17 | yes |
| C23 | new: the last day, the day after, a new message, and a read, at 90 and at 180 days | O18 | yes |
| C24 | new: a failed deletion is pending, then deleted once | O19 | yes |
| C25 | new: a resume and a fork after expiry bring back nothing old, also after a change to 180 days | O20 | yes |
| C26 | new: a hold, two holds, and each release | O21 | yes |
| C27 | new: off, a message, then on again leaves the gap out | O22 | yes |
| C28 | new: a finding and `measurement.json` don't change when a copy expires | O23 | |
| C29 | new: outside the worktree, a failed save warns, names the command and the machine limit, and exits 0 | O24, O31 | yes |
| C30 | new: outside the worktree, an original that grows during the save warns as still being written | O24 | yes |
| C31 | new: `CLAUDE_CONFIG_DIR` inside the worktree with a failed save, then a retry that works | O25 | yes |
| C32 | new: inside the worktree, a growing original, a truncated copy, and an export in the worktree each stop the removal | O25, O40 | yes |
| C33 | new: a reader that fails before and after it knows the location | O26 | yes |
| C34 | new: one branch with both CLIs gets one result for each | O27, O36 | yes |
| C35 | new: a removal leaves messages unsaved, and the save command from the main checkout finishes with no session start | O28 | yes |
| C36 | new: a second worktree's removal saves what the first one left | O29 | yes |
| C37 | new: an accepted loss, then a new session | O30 | yes |
| C38 | new: a removal that saves everything still says the copies are on this machine only | O31 | yes |
| C39 | new: the state deletion check with a missing copy, a damaged one, a checked one, an accepted loss, and an expired session | O32 | yes |
| C40 | tests/test_worktree_remove.py::test_a_clean_worktree_copies_its_spec_files_and_saves_untracked_files, and the rest of that file | O33 | |
| C41 | new: one synthetic session in each state | O34 | yes |
| C42 | walkthrough: read the installed instructions and check them against the commands | O35 | |
| C43 | new: a Bob Shell session start is recorded, listed as Unknown, and never as saved | O36 | yes |
| C44 | new: hashes of the CLI's files match before and after each action | O37 | |
| C45 | new: a reader entry for every agent, and the store with a made-up reader | O38 | yes |
| C46 | walkthrough: inspect a fork and a large tool result from a synthetic Claude Code session | O39 | |
| C47 | new: one row for each combination of the three facts, with and without an accepted loss, and no reader imported | O43 | yes |
| C48 | new: a stand-in `claude` command that lists the session, omits it, lists a session with no ID, fails, times out, prints text that isn't JSON, or is missing, and a check that it was asked about the conversation's own folder | O44, O45 | yes |
| C49 | new: inside the worktree, a file untouched for a day whose session is still listed stops the removal | O25, O45 | yes |
| C50 | new: the session is absent before the copy and listed after it | O46 | yes |
| C51 | new: a recorded Bob Shell session, with a stand-in `bob` that reports its task as `completed` | O47 | yes |
| C52 | new: Codex, Copilot, and unnamed sessions, alone and beside a Claude Code session | O48 | yes |
| C53 | new: session starts under each CLI name, with and without `CLAUDE_CONFIG_DIR` | O49 | yes |
| C54 | walkthrough: open, exit, and kill a synthetic Claude Code session, and read the list each time | O50 | |
| C55 | new: a session start with a large synthetic backlog stays within the limit and starts the session | O51 | yes |
| C56 | new: a full disk, a read that never returns, and a write that never returns each stay within the limit, and no partial copy reads as saved | O51 | yes |
| C57 | new: a second start with no change opens no conversation file | O52 | yes |
| C58 | new: a start that runs out of time, then a second start, a removal, and the save command (one row for each) | O53 | yes |
| C59 | new: conversations with different last messages, with one too large to finish | O54 | yes |
| C60 | new: a removal and a state deletion check with a conversation left waiting, inside and outside the worktree, and a save slower than the limit | O55 | yes |
| C61 | walkthrough: measure `wfctl start` before and after the change, as "Startup measurements" below says | O56 | |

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
| P1 text check misses alternate forms | C7, C18 |
| P2 silence reads as success | C13, C17, C29, C33, C48, C56, C58 |
| P3 presence or a count stands in for the condition | C15, C32, C39, C49, C60 |
| P4 two components compute one fact | C6, C18, C47 |
| P5 a gate trusts input its actor can change | C3, C5, C32 |
| P6 a fallback inherits another's state | C4, C18 |
| P7 a shipped step can't be invoked | C7, C42 |
| P8 a second host behaves like the first | C7, C34, C43, C51, C52 |
| P9 an install leaves state behind | C6, with the existing tests in `tests/test_prompted_rules.py` |
| P10 a wrongly typed value crashes | C10 |
| P11 instructions contradict the environment | C42 |

## Escalations

- E1  This delivery covers one machine, so it can't show recovery on a second host (AC7) or check a destination before a transfer (part of AC5). No issue of its own tracks the off-machine step. Decides: maintainer. Held: #1400 stays open, and the PR doesn't close it.
- E2  Finding and reading a Bob Shell conversation (part of AC1) needs a paid live check that isn't authorized. Decides: maintainer. Held: Bob Shell is listed as Unknown.
- E3  No source says whether a Codex or Copilot session on the branch stops a removal. #1400 covers two CLIs, and the removal record says to stop when wfctl can't tell. Decides: maintainer. Held: no test states an outcome.
- E4  No source says how much time saving may add to a session start. Decides: maintainer. Held: the plan measures it with a large synthetic backlog and sets no limit.

## Assumptions

- The maintainer accepted `removal-keeps-last-evidence` on 2026-12-26. O24 to O32 and O43 to O48 follow it.
- Policy tests and integration tests share no fixtures that decide a result, so a mistake in one can't hide in the other.
- Tests set the clock, the machine ID, the account, and each CLI's folder, so none of them needs a second machine or reads the user's real history.
- C46 and C54 run Claude Code, which can cost money. They wait for the maintainer's approval, and until then O39 and O50 stay assumptions.

## Completion criteria

1. Every `planned` and `reused` case passes, and each case marked `yes` was seen failing first.
2. Every walkthrough ran, or the maintainer accepted the risk.
3. E1 and E2 are answered or named in the PR.
4. No case opened a real conversation.
5. The startup measurements in C61 are recorded for every workload, and none adds more than 2 seconds.

## Assessment

Pending: plan review hasn't assessed this plan yet.

## Open clarifications

- Q1  The final default number of days. 90 is provisional, and the tests run at 90 and 180. Decides: maintainer.
- Q1 answered: maintainer: 90 days is the initial default, the user can change it, and #1038 revisits it once its observation window is set (session 2026-12-26)
- E1 answered: maintainer deferred to #1406, and #1400 stays open until its own acceptance criteria are met (session 2026-12-26)
- E3 answered: maintainer: an unsupported CLI doesn't stop a removal, and gets a short warning when its session is identified (session 2026-12-26)
- E4 answered: maintainer: saving adds at most 2 seconds to a session start, as an upper bound and not a target. What's left stays listed and is retried, the removal and state deletion checks aren't weakened, and startup is measured before and after the change for typical workloads, large backlogs, and failed saves (session 2026-12-26)

## Implementation

Pending: implementation hasn't started.
