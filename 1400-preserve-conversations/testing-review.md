# Testing review: Preserve agent conversations

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 506d88185c208e603fb49a1a6cafcbd4dfcb6142 | test plan |
| design.md | 8ee22ada2fa25bad3e8b3bcc2b60efde3ad5d94d | design |
| spec.md | b4447cf84552a5461dbddcd21230720a5d8cb28b | requirements |
| plan.md | b8be88fcd0a12c9415977032e1ed00395bcfa055 | implementation plan |
| research.md | 68a79909cc3a64b82d27a3e0de19873a6a023514 | research |
| data-model.md | c9dea6ec26370c022f4777f406f6dfb5e6c9e7e9 | data model |
| quickstart.md | f957ffe449f3d720d1a44a92b48de128077da25d | manual check |
| contracts/cli.md | 272c6824134031b2d891360ade9b62825beb34cd | contract |
| contracts/readers-and-policy.md | c65eaf2214296817cfd7235dbc70f51612c50172 | contract |
| agreed-scope.md | 527b59b84ca9e172d8941db7efbde6b031a22f42 | agreed scope and acceptance criteria |
| docs/architecture/conversation-copies-need-permission.md | f2a47ab764fdbd97492e35d42cf6b0fa6eef5dba | record (accepted earlier, amendment proposed) |
| docs/architecture/removal-keeps-last-evidence.md | beffdc5a4e6b2e262757629d7f71d75af195425a | record (accepted earlier, amendment proposed) |
| docs/architecture/design/1400-copy-keeps-raw-lines.md | 43c9526e8583d8a56edd03ec75dee1d55b0c12d3 | design record (proposed) |
| docs/architecture/design/1400-one-reader-per-cli.md | ad67ca12034957cd94031fc61b4b46cb3dd57086 | design record (proposed) |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of e2b3a742c0472fcde05d7509870104678f7434c3
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · BLOCKER · fixed

- About: O10, O12 and C67: lines the CLI later removes
- Evidence: At the first review, test-plan.md § Obligations O10 and O12, and § Cases C67, cover an unchanged original, a grown one, an interrupted save, and an original the CLI deleted. No case covers an original that got shorter or lost lines. `1400-copy-keeps-raw-lines.md`, Decision 3, says "a line the CLI later removes stays". research.md R3 describes the opposite: "A changed conversation is read from the start each time. wfctl writes the allowed lines to a new file, checks it, and then replaces the old copy."
- Why it matters: Code that follows R3 literally drops every saved line the CLI has removed, and the new copy passes its hash and size checks. The only copy of those messages is destroyed, the list says saved, and every case passes.
- Response: O10 now cites Decision 3. C70 removes and rewrites earlier lines, adds a new one, and saves again. research.md R3 now keeps every line of the old copy.

### TR-002 · BLOCKER · fixed

- About: O25, O49, C31 and C53: which configuration folder a removal uses
- Evidence: At the first review, test-plan.md § Cases C31 says "`CLAUDE_CONFIG_DIR` inside the worktree with a failed save, then a retry that works", and doesn't say the variable is absent or different when the removal runs. C53 checks only what the session start records. research.md R6 rejects reading the variable at the removal "because the removal can run from a shell with a different value".
- Why it matters: Code that reads the variable at removal time passes C31 when the test sets it for both steps. In real use, a removal from another shell would look in the wrong folder, find nothing at risk, and delete the last copy. C48 uses a stand-in at the unit level, so it doesn't show that the hook passes the recorded folder on.
- Response: C31 now runs the removal with the variable unset, and again with it naming another folder, and both stop.

### TR-003 · BLOCKER · fixed

- About: O25, O43: a conversation inside the worktree that belongs to another branch
- Evidence: At the first review, test-plan.md § Obligations O25 and § Cases C31, C32, and C49 don't say which branch the conversation belongs to. spec.md SC-003 says "No synthetic removal destroys a last copy unless the session had ended and its copy passed the check, or the user accepted the loss". FR-024 and `removal-keeps-last-evidence.md` limit the check to "the branch's conversations" and "every conversation on the branch".
- Why it matters: A configuration folder inside a worktree can hold sessions recorded on another branch, for example after the worktree switched branches or when a session in another worktree used that folder. A check that filters by branch never looks at them, so the removal deletes them while every case passes.
- Response: The `E5 answered:` line from the maintainer (session 2026-12-26) says a removal checks every eligible conversation inside the worktree, whatever its branch. O70 and C82 show it, and C37 covers accepting the loss of one.
- Decides: maintainer

### TR-004 · BLOCKER · fixed

- About: O15: a worktree path reused by another repository
- Evidence: At the first review, test-plan.md § Obligations O15 says "A project with a similar path is left out", and C18 tests only `a/b-c` and `a-b/c`. agreed-scope.md AC3 requires wfctl to "Distinguish reused names, duplicate copies and unrelated projects", and FR-015 matches "to the repository itself, not to a folder name". data-model.md keeps "Every worktree path Git has listed for the clone", and research.md R5 identifies a session by the working directory in its file.
- Why it matters: Once a worktree is removed, a different repository can be created at the same path. Its sessions have the same log folder and the same working directory, so the check in R5 accepts them. wfctl would then copy conversations from a repository nobody gave permission for, and C18 and C19 would both pass.
- Response: C71 puts an unrelated repository at a removed worktree's path, and O15 says its session is Unknown and isn't saved. research.md R5 now asks Git which clone the working directory belongs to, and C71 also covers a repository cloned inside a worktree.

### TR-005 · BLOCKER · fixed

- About: O5: the commands refuse when the protections are missing
- Evidence: At the first review, test-plan.md § Cases C6 shows that each command "has an ask rule", and C7 shows what the guard refuses. Neither runs a command in a repository whose settings lack the rule. contracts/cli.md lists "missing protections" as an exit 1 for `on`, and plan.md § Permission says that until the new rules are installed "the three commands refuse to run".
- Why it matters: A repository set up before this change has a settings file without the new rules. If a command doesn't make the check itself, an agent there can turn copying on or accept a loss with no prompt, which breaks FR-001. The existing test `test_each_command_refuses_under_claude_code_without_the_protections` in `tests/test_prompted_needs_ask_rule.py` lists its commands by hand, so it doesn't cover the new ones.
- Response: C69 runs all four commands with the ask rule missing, and then with the guard hook missing. Each exits 1 and writes nothing.

### TR-006 · MAJOR · fixed

- About: O11, O20, C14 and C25: lines with no time, and lines wfctl can't read
- Evidence: At the first review, test-plan.md § Cases C14 and C25 speak only of messages. `1400-copy-keeps-raw-lines.md`, Decision 2, sets a rule for a line with no time, and its Verified section says Claude Code writes "thousands of lines with neither a time nor a branch, such as its title and mode lines". Decision 4 says an unreadable line is left out and counted.
- Why it matters: A title line with no time can describe the messages from before the permission or before the expiry. Code that keeps every such line would pass C14 and C25 if their synthetic files contain only timed lines.
- Response: C14 now has untimed lines at the start, before the cutoff, and after it, with one unreadable line. C25 has untimed lines on both sides of the cutoff.

### TR-007 · MAJOR · fixed

- About: P10, O20, O21 and C10: damaged saved data
- Evidence: At the first review, test-plan.md § Failure families gives P10 only C10, and C10 damages only the settings file. data-model.md has other files that decide what is kept or deleted: `permission.json`, `holds.json`, `losses.json`, and `expired.json`. FR-021 says a session stays "while at least one hold covers it", and FR-020 says expired messages must not come back.
- Why it matters: Code that reads a damaged file as empty would delete a held copy, or bring expired messages back. A damaged `permission.json` would read as copying off, so a removal would continue with no check. All three fail silently.
- Response: The `PR-007 answered:` and `PR-054 answered:` lines from the maintainer (session 2026-12-26) set the rule. data-model.md now has the table, one record for each session replaces the three separate files, and O64, C76, and C90 cover it. TR-050 and TR-051 are narrower gaps in the new table.
- Decides: maintainer, for a removal with an unreadable permission

### TR-008 · MAJOR · fixed

- About: O51 and C56: a helper process that can't be ended
- Evidence: At the first review, test-plan.md § Cases C56 uses "a read that never returns, and a write that never returns". FR-042 applies the limit "even when a read or a write never returns". research.md R1 relies on ending the helper, and says that works after a synthetic test.
- Why it matters: A read stuck on an unresponsive network disk can leave a process that the system can't end right away. If `wfctl start` ends the helper and then waits for it to exit, the session start still hangs. A synthetic stuck read usually ends as soon as it's killed, so C56 would pass.
- Response: C56 now has a helper that doesn't exit after wfctl ends it, and checks that its lock doesn't block the next save. research.md R1 says `wfctl start` doesn't wait for the exit.

### TR-009 · MAJOR · fixed

- About: O20 and C25: a fork made before the original expired
- Evidence: At the first review, test-plan.md § Obligations O20 and § Cases C25 cover "a resume and a fork after expiry". A fork's file holds copies of the earlier messages (`1400-copy-keeps-raw-lines.md`, Verified). FR-018 expires a copy after "the session's last message", and FR-020 says a forked session must not bring expired messages back.
- Why it matters: If a fork is already saved and still active when its original expires, the sources disagree. FR-010 and FR-018 keep the shared messages in the fork's copy, and data-model.md blocks the expired session's messages for any fork. One reading deletes evidence from a live session, and the other keeps messages past the original's expiry.
- Response: The `E6 answered:` line from the maintainer (session 2026-12-26) says a fork keeps the shared history until the fork expires. O71 and C83 show it.
- Decides: maintainer

### TR-010 · MAJOR · fixed

- About: O32 and C39: which conversations stop the state deletion
- Evidence: At the first review, test-plan.md § Cases C39 lists "a missing copy, a damaged one, a checked one, an accepted loss, and an expired session", and C60 adds a waiting one. `removal-keeps-last-evidence.md`, Consequence 13, says the check "stops for both supported CLIs". data-model.md says a copy is checked only when the original still matches what wfctl read.
- Why it matters: A check that skips Bob Shell sessions passes C39 and C60. So does a check that verifies only the copy's own hash and misses messages added after the removal.
- Response: C39 now has rows for an original that grew after its copy was checked, a Bob Shell session, and a Codex session. The amended record says a Bob Shell session doesn't stop the state deletion yet.

### TR-011 · MAJOR · fixed

- About: O30 and C37: what an accepted loss covers
- Evidence: At the first review, test-plan.md § Cases C37 says "an accepted loss, then a new session", and names no CLI and no second branch. data-model.md says "A Bob Shell session has no ID, so its start time identifies it in an accepted loss", and an accepted loss names one branch.
- Why it matters: Bob Shell sessions always stop a removal, so they're the main use of `accept-loss`. Code that records "Bob Shell on this branch" instead of the start time would pass a Claude Code test and then silently cover every later Bob Shell session.
- Response: The amended record says a Bob Shell session only warns, so an accepted loss no longer applies to one. C37 now covers a later session and a session recorded on another branch, both named and not named.

### TR-012 · MAJOR · fixed

- About: O9, O15 and C19: a session started in a subfolder of a worktree
- Evidence: At the first review, test-plan.md § Cases C11, C18, and C19 don't say where in the worktree a session started. FR-009 says wfctl saves "every eligible main conversation in the clone". research.md R5 looks "in the folder Claude Code would use for each worktree path Git lists".
- Why it matters: Claude Code names its log folder after the working directory, so a session started in a subfolder can be in a folder that R5 never checks. It would be missing from the list, not shown as Unknown, and nobody would know it wasn't saved.
- Response: C11 now has a session started in a subfolder, and research.md R5 says how wfctl finds it.

### TR-013 · MAJOR · fixed

- About: O8 and C10: the default, separate storage, and a shorter period
- Evidence: At the first review, test-plan.md § Obligations O8 says "The default is 90", and § Cases C10 tests only which values are accepted. FR-008 also says the number is "stored apart from the permission". spec.md § Assumptions says "Shortening the number of days applies to existing copies on the next run".
- Why it matters: All of C10 passes if `on` with no option uses 30 days, if the number is stored in the permission file, or if a shorter period applies only to new copies.
- Response: C10 now runs `on` with no `--days`, checks that `permission.json` doesn't hold the number, and changes 180 days to 90 with a copy that's 100 days old.

### TR-014 · MAJOR · fixed

- About: O21 and C26: what a hold records, and a review date that passed
- Evidence: At the first review, test-plan.md § Cases C26 tests only when a held copy is deleted. FR-021 says a hold records "the sessions, the question, who approved it, and a review date". data-model.md lists "Sessions, question, review date, approval time", with no approver. spec.md § Assumptions says a hold past its review date "stays in force, and the list shows it as overdue". AC6 asks for "a review and release of an investigation hold".
- Why it matters: A hold that never records who approved it passes, and so does one that ends by itself on the review date and lets the evidence be deleted.
- Response: C26 now checks the four recorded facts and a hold past its review date. data-model.md now lists the account that approved the hold.

### TR-015 · MAJOR · fixed

- About: O34 and C41: states that overlap, and the two counts
- Evidence: At the first review, test-plan.md § Cases C41 is "one synthetic session in each state", while O34 also promises "the count expiring within 14 days, and the last run". data-model.md gives an order for when "more than one applies", starting with "pending deletion, held", and defines pending deletion as "The copy expired and hasn't been deleted yet".
- Why it matters: With one session per state, the order never runs. Read literally, it also shows a held copy past its normal expiry as pending deletion, while User Story 4, scenario 1, says the list shows the hold's question and date. A wrong 14-day count passes too.
- Response: C41 now has the four overlapping states, the count at 14 and 15 days, and the last run. data-model.md now puts held before pending deletion.

### TR-016 · MAJOR · fixed

- About: O39, O50, C46 and C54: walkthroughs that come after the code relying on them
- Evidence: At the first review, test-plan.md § Assumptions says C46 and C54 "wait for the maintainer's approval, and until then O39 and O50 stay assumptions", and § Completion criteria item 2 asks for them only by the end. spec.md § Assumptions says synthetic sessions check these facts "before the code relies on them".
- Why it matters: C25, C13, and C31 use made-up files that assume the answers. If a fork doesn't keep its message IDs, or an open session inside a worktree isn't listed, those cases still pass, and wfctl brings expired messages back or removes an active session's conversation.
- Response: § Assumptions now says C46 comes before the saving code and C54 before the removal code, or the maintainer accepts the risk first. plan.md § Order of work says the same.

### TR-017 · MAJOR · fixed

- About: O53 and C58: overdue deletions and the uncounted case at the limit
- Evidence: At the first review, test-plan.md § Cases C58 covers conversations waiting to be saved. FR-043 also requires "an overdue copy as pending deletion" when the time runs out. contracts/cli.md gives a separate line for when "The time ran out before wfctl could count", and one line with both counts when saves also failed.
- Why it matters: A start that gets stuck while finding conversations could print nothing, which reads as success. An expiry that never gets its turn behind a backlog would keep private text past its date with no notice. C55 and C56 check the time and the copies, not these lines.
- Response: C58 now covers an overdue copy the time didn't reach, a start that ended before it could count, and one with both waiting and failed conversations. It checks the exact line for each.

### TR-018 · MAJOR · fixed

- About: AC3: links to existing records, and facts apart from agent reports
- Evidence: At the first review, test-plan.md § Obligations O15 and O34 are the only rows that name AC3, and they cover matching and the list. agreed-scope.md AC3 also says to "Link existing workflow, review and measurement records where supported" and to "Distinguish observed facts from agent reports". spec.md has no requirement for either and doesn't list them as out of scope.
- Why it matters: Every case could pass while a maintainer can't get from a conversation to its review round or measurement, which AC3 asks for.
- Response: The `E7 answered:` line from the maintainer (session 2026-12-26) accepts the branch and session ID for this delivery and defers the rest. O72 and C84 show it.
- Decides: maintainer

### TR-019 · MAJOR · fixed

- About: AC2: a hold that includes subagent evidence
- Evidence: At the first review, test-plan.md § Obligations O17 says a subagent conversation "is counted and not saved", and O21 doesn't mention one. agreed-scope.md AC2 says "An approved hold can include selected subagent evidence while it is still available". design.md says this "comes after the first release".
- Why it matters: The design leaves out part of an agreed criterion, and the test plan doesn't say so. The PR could then report AC2 as fully covered.
- Response: The maintainer deferred this to #1407 in the `E8 answered:` line (session 2026-12-26), and AC2 in agreed-scope.md now says so. C22 checks that a hold on the main session doesn't save its subagents.
- Decides: maintainer

### TR-020 · MAJOR · fixed

- About: O15 and C19: a worktree removed without the hook
- Evidence: At the first review, test-plan.md § Cases C19 says "a removed worktree's sessions are still listed and saved", and doesn't say how it was removed. AC4 requires capture "before worktree removal, including direct removal". spec.md § Edge Cases says that without the hook a Claude Code conversation "can still be saved later" and a Bob Shell session "shows as Unknown".
- Why it matters: If C19 removes the worktree through the hook, the hook has just saved the paths and conversations. A direct removal has only what the last session start saved, and that path goes untested.
- Response: C19 now uses a plain `git worktree remove` with no hook, for a Claude Code session and a recorded Bob Shell session.

### TR-021 · MAJOR · fixed

- About: O35 and C42: exercising the changed skill
- Evidence: At the first review, test-plan.md § Cases C42 says "read the installed instructions and check them against the commands". testing-policy.md says that for a change under `wfctl/agents/` the author "also runs `uv run wfctl install-skills` and exercises what changed". plan.md changes `wfctl/agents/skills/start-session/SKILL.md`.
- Why it matters: Reading the text shows that it's there. It doesn't show that the branch's copy was installed, or that an agent can follow it.
- Response: C42 now installs the skills, starts a session with the changed skill in a synthetic repository, and records what the agent does. It waits for the maintainer if it costs money.

### TR-022 · MAJOR · fixed

- About: O6 and C8: reading a real machine ID on macOS
- Evidence: At the first review, test-plan.md § Obligations O6 covers only an unreadable ID. plan.md names "Linux and macOS" as targets, design.md lists "macOS and Linux both give a machine ID wfctl can read" as an assumption to validate, and research.md R7 says the macOS command "hasn't been run on a Mac".
- Why it matters: If the macOS command or its parsing is wrong, copying can't be turned on for any Mac user, and C8 passes because a refusal is what it expects.
- Response: C8 now parses sample output from Linux and macOS and checks that only the hash is stored. § Assumptions says no Mac is available and that the PR lists macOS as unverified.

### TR-023 · MINOR · fixed

- About: Escalations E1, E3 and E4
- Evidence: At the first review, test-plan.md § Escalations still says "No issue of its own tracks the off-machine step" (E1), "no test states an outcome" (E3), and "sets no limit" (E4). § Open clarifications answers all three, and O48, O51, and O56 use the answers.
- Why it matters: A reader who stops at `Escalations` would think these questions are still open.
- Response: E1, E3, and E4 now carry their answers, and E1 names #1406.

### TR-024 · MINOR · fixed

- About: Completion criteria: the checks that run
- Evidence: At the first review, test-plan.md § Completion criteria names the cases, the walkthroughs, and the measurements. It doesn't name `wfctl verify`, `uv run wfctl install-skills`, or `uv run wfctl doctor`, which testing-policy.md and spec.md § Validation Strategy require between them.
- Why it matters: The plan could be reported complete while a required check hasn't run.
- Response: Completion criterion 6 now names `wfctl verify`, `uv run wfctl install-skills`, and `uv run wfctl doctor`.

### TR-025 · MINOR · fixed

- About: O54 and C59: what a session start says about a conversation that's too large
- Evidence: At the first review, test-plan.md § Cases C59 checks only the order. spec.md § Edge Cases says "Each session start names it, until the save command or a removal saves it with no limit". contracts/cli.md prints only a count.
- Why it matters: The two sources describe different output, so a test written from either one could contradict the other.
- Response: spec.md § Edge Cases now says each session start counts the conversation and the list names it. C59 checks both.

### TR-026 · MINOR · fixed

- About: O35: the closing line of `list` and `show`
- Evidence: At the first review, test-plan.md § Cases has none for contracts/cli.md § Commands item 4, which says `list` and `show` "end with a line saying that permission to copy doesn't allow an agent to read, analyze, or publish a conversation". C42 checks only the installed instructions.
- Why it matters: That line is the reminder an agent sees at the moment it reads private text, and it could be missing with every case passing.
- Response: C12 and C41 now check the reminder.

### TR-027 · BLOCKER · fixed

- About: O22 and C27: existing copies after copying is turned off
- Evidence: At the first review, test-plan.md § Obligations O22 says "existing ones expire", and its only case, C27, is "off, a message, then on again leaves the gap out". spec.md FR-022 says turning copying off "MUST stop new copies and leave existing ones to expire". research.md R2 says that with copying off, `wfctl start` "checks for one marker file in the clone's Git folder and does nothing else", and plan.md § A session start says "With no marker, it returns". No source says whether `off` leaves the marker in place while copies remain.
- Why it matters: If `off` removes the marker, no later session start expires anything. Private conversations then stay past their date, with C27 and every other case passing.
- Response: C72 turns copying off after a save and checks that a later session start deletes the expired copy and its tool results. research.md R2 now says that nothing removes the marker.

### TR-028 · MAJOR · fixed

- About: O18 and C23: copying doesn't restart the count
- Evidence: At the first review, test-plan.md § Obligations O18 says "A new message restarts the count, and reading doesn't", and C23 lists "the last day, the day after, a new message, and a read". spec.md FR-018 says "Copying or reading it doesn't".
- Why it matters: Code that counts from the time of the save would pass if C23 saves each session on the day of its last message. In use, a session saved weeks later, or saved again, would be kept too long.
- Response: O18 now says copying doesn't restart the count, and C23 saves a session weeks after its last message and again later.

### TR-029 · MAJOR · fixed

- About: O24, O43, C30 and C47: a complete copy of a session that may still be active
- Evidence: At the first review, test-plan.md § Cases C30 covers "an original that grows during the save", and C47 checks only the policy's result. `removal-keeps-last-evidence.md` says a removal continues when the conversation is outside the worktree and has a complete copy, and "If the session may still be active, it says that later messages aren't in the copy". contracts/readers-and-policy.md returns only `continue` for that row. spec.md FR-024 differs: if "the session is active when wfctl checks again, the copy is incomplete", which makes it a warning.
- Why it matters: An open session that's idle, or one whose activity is Unknown, could be removed with no sign that its later messages won't be in the copy. The sources also disagree on whether the idle session's copy counts as complete.
- Response: FR-024 and the accepted record now agree that such a copy is complete. O24 has the message, and C73 checks a listed session whose file doesn't change and one whose activity is Unknown.

### TR-030 · MAJOR · fixed

- About: O58 and C64: a removal stopped by an existing check and a conversation
- Evidence: At the first review, test-plan.md § Obligations O58 says "With other reasons too, it prints both", and C64 uses "one that also has uncommitted edits". contracts/cli.md runs the existing checks first and says "If one stops the removal, no conversation is saved", with the policy applied after the save. research.md R8 says the check "runs after the hook's existing checks pass", and also "When there are other reasons too, it prints both". O58 doesn't cite R8.
- Why it matters: With uncommitted edits, code that follows the contract never checks the conversation, so it can't print both reasons, and C64 fails. It would also print the forced removal command with no warning about a conversation inside the worktree. No case checks that a removal stopped by an existing check saves nothing.
- Response: research.md R8 and contracts/cli.md now give one order. O58 and C64 match it, and C64 checks that nothing is saved when an existing check stops the removal.

### TR-031 · MAJOR · fixed

- About: O28, O53, C35 and C58: the save command when a save fails
- Evidence: At the first review, test-plan.md § Cases C35 and C58 run the save command only where it finishes. contracts/cli.md says `wfctl conversations save` exits 1 when "Something couldn't be saved. Each one is named with its reason". C17 and C29 cover a failed save at a session start and at a removal. § Failure families P2 names no case for the command.
- Why it matters: The warnings send the user to this command. If it exits 0 after a failed save, the user believes the conversation is safe, and every case passes.
- Response: O28 and C74 now cover one conversation that saves and one that can't, with exit 1, the name, and the reason. P2 names C74.

### TR-032 · MAJOR · fixed

- About: AC1, O10, O39 and C46: a file Claude Code wrote
- Evidence: At the first review, test-plan.md § Cases C46 says "inspect a fork and a large tool result from a synthetic Claude Code session", and the other O10 cases use made-up files. agreed-scope.md AC1 says to "Demonstrate discovery and ordered retrieval separately" for each CLI and to verify its "supported history format, continuation behavior and limitations".
- Why it matters: If the made-up files differ from the real format, the reader's cases pass while the shipped reader finds nothing or orders it wrongly. C46 checks a few facts about a real file, so it shows AC1 only in part. TR-016 covers when C46 runs, and this finding covers what it does.
- Response: C46 now resumes the session, runs `save`, `list`, and `show` on it, and compares the result with what was typed.

### TR-033 · MINOR · fixed

- About: O16 and C21: an ordinary repository around the private folder
- Evidence: At the first review, test-plan.md § Obligations O16 says "a link or repository that would expose it is refused", and C21 names only "a link at a copy's name or a state dir that holds the private folder". spec.md FR-016 says wfctl refuses to save "if the folder is inside a repository that could commit it".
- Why it matters: A home folder kept in Git could expose copies without a pinned state dir. `tests/test_private_folder.py` has tests named for this, such as `test_a_repository_that_wouldnt_ignore_the_report_is_refused`, but they're about review reports, and the plan doesn't cite them.
- Response: C21 now names a repository around the private folder that doesn't ignore it.

### TR-034 · MINOR · fixed

- About: E2: the question the maintainer is asked
- Evidence: At the first review, test-plan.md § Escalations E2 says the live check "isn't authorized" and "Bob Shell is listed as Unknown". plan.md § Open for the maintainer says the maintainer decides whether this delivery "ships with Bob Shell listed as Unknown, or waits for a paid live check", and points to E2 for the details.
- Why it matters: An answer about paying for the check could be read as an answer about shipping without it.
- Response: E2 now states both choices and the maintainer's answer.

### TR-035 · BLOCKER · fixed

- About: O16 and C20: a conversation inside the worktree that the removal hook copies
- Evidence: At the second review, test-plan.md § Cases C20 checks that a marker string "appears nowhere outside the private folder after a save, a store, and a removal", and doesn't say where the conversation is kept. spec.md FR-016 says copies "MUST NOT reach the state repository", and SC-007 says "No synthetic message text appears in the state repository". Today's removal hook copies every untracked file Git doesn't ignore into `unsaved/` in the branch's state dir (`_untracked_files` and the save in `wfctl/session/_archive.py`), and `wfctl store state` pushes that folder. No planning file mentions this.
- Why it matters: With `CLAUDE_CONFIG_DIR` inside the worktree and not ignored by Git, a removal that passes the conversation check would then copy the raw conversation into the state dir. It would be pushed, and it would never expire. C20 passes if its conversation is in the home folder.
- Response: C20 now has a row with an untracked `CLAUDE_CONFIG_DIR` inside the worktree, a removal that goes ahead, and then `wfctl store state`. contracts/cli.md gives that filter to #1404, and plan.md § Order of work keeps `on` from shipping until that row passes.

### TR-036 · BLOCKER · fixed

- About: O44 and C48: a conversation reached through a link
- Evidence: At the second review, test-plan.md § Obligations O44 says the integration "reports the location inside, outside, and through a link". Its only case, C48, lists what a stand-in `claude` command returns and has no location row. C31 and C29 cover a plain folder inside and outside the worktree. contracts/readers-and-policy.md compares "The resolved path" with "the resolved worktree".
- Why it matters: Code that compares the paths without resolving them reads a configuration folder that links into the worktree as outside. The removal then only warns and deletes the last copy, and every case passes.
- Response: C89 covers a folder that links into the worktree, one that links out, and a worktree reached through a link. The first one, with a failed save, stops the removal.

### TR-037 · MAJOR · fixed

- About: O26, O57 and O74: a recorded session with no folder record and no file
- Evidence: At the second review, test-plan.md § Cases C33 and C63 reach an Unknown location through a failing reader or hook, and C86 doesn't say why its location is Unknown. research.md R6 says that if wfctl finds neither the folder record nor the file, "the location is Unknown", and that this is different from "outside the worktree, but no file was found". C75 checks only what's recorded when the helper is ended early.
- Why it matters: If the helper is ended before it records the folder, a removal could look in the default folder, find nothing, and read the conversation as outside. It would then warn instead of stopping, and the last copy could be deleted.
- Response: O76 and C92 cover a recorded session with no file, whose line says `inside`, says `outside`, or is missing, and a helper that ended before it saved anything.

### TR-038 · MAJOR · fixed

- About: O1, O22, C1 and C27: `save` and `list` with copying off
- Evidence: At the second review, test-plan.md § Obligations O1 covers "a session start and a removal", and O22 and C72 cover a session start after `off`. No case runs `wfctl conversations save` with copying off. FR-001 says wfctl "MUST copy nothing until the user turns copying on". contracts/cli.md says that with copying off, `save` "makes no new copy. It still deletes expired ones, and exits 0", and that `list` exits 0.
- Why it matters: A `save` command that doesn't check the permission would copy conversations nobody agreed to copy, and every case would pass.
- Response: O1 now covers `save` and `list`, and C87 runs both with copying never turned on and after `off`.

### TR-039 · MAJOR · fixed

- About: O43, C47 and C85: the warning for a conversation wfctl may not copy
- Evidence: At the second review, test-plan.md § Obligations O43 says such a session "never gives a stop", and C47 tests the policy alone. In the removal hook, only C82 covers one, from another repository. `removal-keeps-last-evidence.md` says that inside the worktree "the removal warns that it isn't saved", and contracts/readers-and-policy.md lists a session that ended before copying was turned on, one that spans a time when copying was off, and a subagent conversation.
- Why it matters: A hook that looks only for eligible conversations never passes the others to the policy. The removal would delete them with no warning, and every case would pass.
- Response: C88 runs a removal with each kind of conversation inside the worktree and checks its warning and count.

### TR-040 · MAJOR · fixed

- About: O64 and C76: unreadable files the approved table leaves out
- Evidence: At the second review, test-plan.md § Obligations O64 follows the table in contracts/readers-and-policy.md, which covers a removal and has no row for `settings.json`. C10 damages that file and checks only that a message is printed. No source says how many days expiry uses when the file can't be read, or what the state deletion check does when `permission.json` can't be read.
- Why it matters: If wfctl falls back to 90 days for a user who chose 180, it deletes copies early, and they can't be recreated. If the state deletion check reads a damaged permission as copying off, it lets the cleanup delete the saved state of an unprotected conversation.
- Response: The `PR-054 answered:` line from the maintainer (session 2026-12-26) says wfctl keeps the evidence and refuses destructive cleanup. C76 checks both files, for expiry and for the state deletion check.
- Decides: maintainer

### TR-041 · MAJOR · fixed

- About: O65 and C77: which commands wait for the lock
- Evidence: At the second review, test-plan.md § Obligations O65 says "A removal, the save command, and the state deletion check wait for a held lock", and C77 covers only "a removal that starts during a long save, and one whose wait runs out". research.md R11 says that when the wait runs out, `save` exits 1 and the state deletion check refuses.
- Why it matters: A state deletion check that ignores the lock could judge a copy that's still being written and allow the deletion. A `save` that gives up could exit 0.
- Response: C77 now runs a removal, the save command, and the state deletion check, each with a lock that's released and one that never is.

### TR-042 · MAJOR · fixed

- About: O66 and C78: another clone's own number of days
- Evidence: At the second review, test-plan.md § Obligations O66 says a run deletes another clone's overdue copies "by that clone's own days and holds", and that a moved clone's session start says copying is off. C78 is "overdue copies of a renamed, a moved, and a deleted clone, one of them held". It doesn't give the clones different numbers of days or check the message.
- Why it matters: Code that applies its own 90 days to a clone set to 180 would delete that clone's copies early, and C78 would pass.
- Response: C78 now runs from a clone set to 90 days beside a renamed one set to 180, whose copy is 100 days old and stays. It also checks the moved clone's line.

### TR-043 · MAJOR · fixed

- About: O24 and C29: what the removal warning names
- Evidence: At the second review, test-plan.md § Obligations O24 says the warning "names the save command", and C29 checks "the command and the machine limit". FR-026 says the warning "MUST name the session, what isn't saved, and the command that saves it", and User Story 2, scenario 1, also asks for the reason.
- Why it matters: A warning that says only that something wasn't saved would pass, and the user couldn't tell which conversation is at risk.
- Response: O24 and C29 now name the session, what isn't saved, and the reason. C30 names the session and what isn't saved.

### TR-044 · MINOR · fixed

- About: O35, C12 and C41: a one-way reference
- Evidence: At the second review, test-plan.md § Obligations O35 lists C12 and C41, and neither case names O35 in its `Shows` cell.
- Why it matters: Someone who changes C12 or C41 wouldn't see that it also shows the permission reminder.
- Response: C12 and C41 now name O35 in their `Shows` cells.

### TR-045 · MINOR · fixed

- About: O36: the source of the Bob Shell outcome
- Evidence: At the second review, test-plan.md § Open clarifications has the maintainer's `E2 answered:` line, which gives an outcome: "only a warning for a Bob Shell session". No obligation's `Source` cites it. O27 and O36 cite FR-025 and FR-036. The test plan contract says an answer that gives the outcome gets an obligation whose source cites the line.
- Why it matters: The tasks step stops when an answered outcome has no obligation, so the missing citation could hold it up. The behavior itself is covered.
- Response: O36 now cites `E2 answered (maintainer, session 2026-12-26)`.

### TR-046 · BLOCKER · fixed

- About: O18, O71, C23 and C83: a new message wfctl hasn't read when the old expiry passes
- Evidence: At the third review, test-plan.md § Cases C23 checks "a new message" at the unit level, and C83 stops a run "before it reads a new file". Neither has a known session whose file changed since the last run. spec.md FR-018 says "A new message restarts the count." plan.md § A session start, step 3, gives the opposite order for that session: the helper "looks at each new conversation, deletes expired copies, and saves the changed ones". research.md R13 also reads only each new conversation before a deletion, and data-model.md starts the clock from the last message's time in the session's record.
- Why it matters: A user resumes an 85-day-old session, and the next run is on day 91. Its record still holds the old last message, so code that follows plan.md deletes the copy before it reads the new one. The session's `copy_after` then keeps the old messages from being saved again, so the evidence is lost early for good. Every case passes.
- Response: C93 now has a saved session resumed the day before its old expiry, with a new message wfctl hasn't read. It checks that the run keeps the copy and saves the message, also with a full disk and an original that can't be read. data-model.md § Expiry and research.md R17 keep a copy whose original changed and isn't saved yet.

### TR-047 · MAJOR · fixed

- About: O20, O75, C25 and C91: a covered session whose expiry has passed
- Evidence: At the third review, test-plan.md § Cases C25 checks that a resume after expiry brings "back nothing old", and C91 uses "one table of sessions" from data-model.md, which has no row for a resumed or a held one. spec.md FR-047 covers a session only if "it hasn't expired", and data-model.md keeps `Expired on` in the record after the copy is deleted. No source says when that ends. User Story 1, scenario 6, says "only the new messages are in the copy", and FR-021 says a session stays "while at least one hold covers it".
- Why it matters: Code that reads `Expired on` as "not covered" never saves a resumed session's new messages, and a removal deletes them without a stop. C25 passes, since nothing old came back. Code that works out expiry from the date alone does the same to a held session that's past 90 days and has an incomplete copy. C41 checks only how the list shows these two.
- Response: C25 now checks that a resume and a fork save what's new. Holds are deferred, and the definition of a covered session is gone. A removal stops for every main conversation inside the worktree, which C31, C82, and C85 show, so an expired session no longer needs its own row.

### TR-048 · MAJOR · fixed

- About: O64, O75 and C90: a session with a copy after a restore
- Evidence: At the third review, test-plan.md § Cases C90 checks what `on` prints, that `hold` and `accept-loss` replace a damaged record, and that "no old message comes back". It doesn't check the sessions that already have copies. data-model.md says that after `on` replaces the permission, "Sessions with a copy stay covered". Its one definition needs a message "inside a period and after `copy_after`". The new permission has only a new period, and a replaced record sets `copy_after` to "the last message in the copy", so no message in the copy meets that definition.
- Why it matters: The shared function would then answer "not covered" for every session copied before the restore. The list could show them as left out, a removal could warn that they aren't saved, and an expiry that goes through covered sessions would never delete those private copies. C90 and C91 would both pass.
- Response: The definition this finding was about is gone. C90 now checks that copies made before a restore still read as saved and expire on their dates.

### TR-049 · MAJOR · fixed

- About: O73, O76, C85 and C92: a session started after `off`, inside the worktree, that wfctl can't find
- Evidence: At the third review, test-plan.md § Obligations O73 says "A session started afterward isn't checked", and O76 says a session whose file isn't found "stops the removal when its line says `inside`". Both apply to a session started after `off`. The sources disagree the same way: design.md says "Nothing changes from today" for that session, and spec.md FR-047 covers any session whose start record "says the conversation is kept inside the worktree". research.md R6 remembers a new configuration folder only "With copying on".
- Why it matters: After `off`, a session uses a `CLAUDE_CONFIG_DIR` inside a new worktree, and the removal runs from a shell without the variable. wfctl has the `inside` line and no folder to search, so it stops the removal and asks the user to turn copying on or accept a loss. Nothing in that session was ever permitted. C85 passes if its file can be found, and C92 passes if its session started before `off`.
- Response: FR-025, design.md, O73, and O76 now agree that a removal stops for a conversation inside the worktree whether copying is on or off. C85 has a session started after `off`, and C92 has a folder recorded after `off`.

### TR-050 · MAJOR · fixed

- About: O64 and C76: a removal when `settings.json` or `places.json` can't be read
- Evidence: At the third review, test-plan.md § Cases C76 puts the conversation "outside, inside, and at an unknown location" for each file, and doesn't give its age or its branch. data-model.md says removals go on "as usual" for both files. But a removal checks only sessions that haven't expired, which needs the number of days, and it finds another branch's conversations through the folders in `places.json` (contracts/readers-and-policy.md, "Which conversations a removal checks"). spec.md FR-048 says wfctl "MUST keep every copy they could affect". plan.md § Reassessment says the policy's own table "gives the same results", which holds for the permission, a session's record, and the event log, and not for these two.
- Why it matters: With 180 days set and `settings.json` damaged, code that falls back to 90 reads a 100-day-old conversation inside the worktree as expired, and the removal deletes the last copy. With `places.json` damaged, wfctl can't see another branch's conversation inside the worktree, and the removal deletes it with no warning. C76 passes with a recent conversation from the worktree's own branch.
- Response: A removal no longer reads `settings.json`, and `places.json` is gone. C76 runs a removal with the conversation inside and outside the worktree for each file in the new table. TR-055 is a narrower gap in the same case.

### TR-051 · MAJOR · fixed

- About: O64, C76 and C90: an event log that's missing or has one damaged line
- Evidence: At the third review, test-plan.md § Cases C76 runs "each file in data-model.md's table, damaged, unopenable, and missing", and each row checks "that the state deletion check refuses". data-model.md counts a file as missing only for `permission.json`, `settings.json`, and the record of a session with a copy. For the event log, it says a single damaged line "only warns", and that the user can "move it aside to go on". research.md R6 tells "a missing file from one it can't open".
- Why it matters: A test written from C76 makes a missing log stop the removal. With copying on, that would hold up every worktree where `wfctl start` never ran, with no session to name in `accept-loss`. The restore data-model.md gives, moving the log aside, would stop working too. No case checks that a single damaged line only warns.
- Response: C76 now limits its missing rows to `permission.json` and `settings.json`. It says that nothing stops for a missing folder list, `losses.json`, or event log, or for one damaged line in the event log.

### TR-052 · BLOCKER · open

- About: O19, O77, C15, C24 and C72: a version folder an interrupted save leaves behind
- Evidence: test-plan.md § Cases C15 stops a save partway, and "a retry finishes it and removes what was left over". O77 says a leftover version folder "is removed by the next save". data-model.md § Copy says the same, and § Expiry deletes only a copy whose last message is overdue. No source or case says what removes the folder when that session is never saved again. spec.md FR-019 says "Expiry MUST delete the copy and its tool results".
- Why it matters: The helper is ended at every session start that runs out of time, so these folders are ordinary. If the user then turns copying off, the CLI deletes the original, or the messages pass the number of days, no later save runs for that session. The folder holds raw messages with no `copy.json`, or beside one that only gives an expiry date. It stays on the disk for good while the list says expired or shows nothing, and every case passes.
- Response: Say that expiry also removes any version folder `copy.json` doesn't name, and when. Add rows to C24 or C72 for a save stopped partway, with and without an earlier copy, then `off` or a deleted original. Check that no message text is left once the number of days has passed.

### TR-053 · MAJOR · open

- About: O18, O22 and C93: a changed original after copying is turned off
- Evidence: test-plan.md § Cases C93 lists "a changed original with copying off" and doesn't say whether the copy stays. O18 says a new message restarts the count "also when wfctl hasn't saved it yet". spec.md FR-018 says that if the original changed and the change isn't saved, "the copy MUST stay until it has", with no exception, and Consequence 4 of `conversation-copies-need-permission.md` says the same. data-model.md § Expiry gives the exception only "If copying is on", so the copy is deleted.
- Why it matters: A session is resumed on day 85 with copying on, and the user runs `off` before the next save. On day 91, one source deletes the copy and the other keeps it. A test written from either one passes, and it can approve deleting evidence early or keeping private text longer than the user was told.
- Response: Make FR-018 and the record state the same rule as data-model.md, or change data-model.md. Then give C93's row its result.
- Decides: maintainer

### TR-054 · MAJOR · open

- About: O49, O76, C53, C75 and C92: a folder list line that isn't a full path
- Evidence: test-plan.md § Cases C53, C75, and C92 set `CLAUDE_CONFIG_DIR` to a folder and never to a relative path, and no case has a cut-off line in the list. data-model.md says the list holds "one path per line", and research.md R6 says "A line that names a missing folder is ignored". No source says that a relative value is turned into a full path before it's written.
- Why it matters: With `CLAUDE_CONFIG_DIR=.claude-home`, code that writes the value as given passes every case. A removal run from another folder looks for `.claude-home` there, ignores the line as missing, and deletes the conversation with no stop. That is the loss FR-041 is meant to prevent. A cut-off line fails the same way, and C76 counts the list as damaged without saying what a damaged one looks like.
- Response: Say that wfctl writes the full path, resolved from the folder the session started in, and that a line that isn't a full path counts as a list wfctl can't read. Add a relative value to C92, with the removal run from another folder, and a cut-off line to C76.

### TR-055 · MAJOR · open

- About: O64 and C76: the save and list commands when wfctl can't read its files
- Evidence: test-plan.md § Cases C76 checks "the copies, the message, a session start, and a removal" for each file, and doesn't run `save` or `list`. spec.md FR-048 says listing "MUST go on". contracts/cli.md gives `list` exit 0 as "Always" and also exit 1 when "The saved data can't be read". It gives `save` exit 0 when "Nothing is left unsaved", and says nothing about a run that may not save at all.
- Why it matters: With a damaged `settings.json`, `save` copies nothing. If it finds nothing to do and exits 0, the user reads that as saved. A `list` that exits 1 breaks FR-048, and the contract allows it. The warnings send the user to both commands, and every case passes.
- Response: Add `save` and `list` to each row of C76, with the exit code and message. contracts/cli.md should say that `save` exits 1 and names the file, and which data makes `list` exit 1.

### TR-056 · MAJOR · open

- About: O70, O73 and C78: a removal in a clone that was moved, renamed, or copied
- Evidence: test-plan.md § Cases C78 runs a session start, `off`, and expiry for a moved clone, and no removal. data-model.md says the removal check "runs only if the marker exists", and that the marker then holds another clone's ID. spec.md FR-025 says a stop doesn't depend on "whether copying is on now". The session start treats the same marker as "copying is off here".
- Why it matters: Code that treats a marker with another clone's ID as "never turned on" passes every case. In a clone the user moved, a removal would then delete a conversation inside the worktree with no stop.
- Response: Add a removal to C78's moved clone, with a conversation inside the worktree. It stops, and `accept-loss` or moving the folder lets the retry continue.

### TR-057 · MAJOR · open

- About: O33 and C40: a removal when copying was never turned on
- Evidence: test-plan.md § Obligations O33 reuses the tests in `tests/test_worktree_remove.py`, which were written before this feature and have no conversation and no recorded CLI. C63 covers copying never turned on, but only after the hook has failed. spec.md FR-031 says the removal "MUST behave as it does today", and contracts/cli.md says "the output and the exit code don't change". FR-040 says a session from Bob Shell or an unsupported CLI "MUST print one warning line", with no exception.
- Why it matters: A session start records the CLI and the folder with copying never turned on (FR-041). A hook that reads those records without checking the marker would warn or stop in every repository that never opted in, and the reused tests would still pass.
- Response: Add a case with copying never turned on, a conversation inside the worktree, and a recorded Bob Shell and Codex session. The output and exit code match today's. FR-040 should say it applies once copying was turned on.

### TR-058 · MINOR · open

- About: O22, O64 and C90: restoring the number of days after copying was turned off
- Evidence: test-plan.md § Cases C90 runs each restore and doesn't say whether copying was on before. data-model.md's only restore for the number of days is `on --days N`, and `on` "opens a period". spec.md FR-022 says that after `off`, existing copies are left "to expire", and FR-048 stops expiry until the file is restored.
- Why it matters: A user who turned copying off has to turn it on again before the old copies can expire, and nothing tells them so. A test wouldn't notice that copying is left on.
- Response: Add a C90 row that starts with copying off, and have the message or the contract say that `off` has to follow.

### TR-059 · MINOR · open

- About: O25, O64 and C76: the date in a stop when the number of days can't be read
- Evidence: test-plan.md § Cases C76 doesn't say that the conversation inside the worktree has a complete copy. spec.md FR-027 says the stop must say "whether wfctl has a complete copy and until when". That date needs the number of days, while design.md says a removal "reads neither file".
- Why it matters: Code that fails while working out the date could reach the hook's error path. A test whose conversation has no copy never gets there.
- Response: Give that conversation a complete copy in C76's `settings.json` rows, and say what the stop prints in place of the date.

### TR-060 · MINOR · open

- About: O15 and C71: this clone's own session at a path another repository now uses
- Evidence: test-plan.md § Cases C71 lists "a recorded session of this clone at the same path" and gives no result. O15 covers only the other repository's session. spec.md FR-015 lets a recorded session count only "If the folder is gone", and here the folder exists and Git names another repository.
- Why it matters: The test's author has to guess whether this session is saved or Unknown. Research R5 also says an answer from Git is remembered, so a session matched earlier could differ from one that was only recorded.
- Response: State the result in C71, for a session matched by an earlier run and for one only recorded at a session start.

### TR-061 · MINOR · open

- About: O18 and C93: the level of a case about a whole run
- Evidence: test-plan.md § Obligations O18 gives the level as unit. C93 says "The run keeps the copy and saves the message", which depends on the order in research.md R17: expire, save, and expire again.
- Why it matters: A unit test of the expiry rule alone would pass while the run calls the parts in an order that deletes the copy first. The case's own text asks for a run, so the level is what misleads.
- Response: Give O18 the level integration for C93, and keep C23 as unit.

### TR-062 · MINOR · open

- About: O5 and C6: the number of approved commands in the spec folder's exceptions
- Evidence: test-plan.md § Obligations O5 says "The two approved commands". `exceptions/install-and-drift/boundary.md` and `exceptions/worktree-guard/boundary.md` still say "The four approved commands".
- Why it matters: The PR body has to carry those reasons, so a reviewer would look for two commands that no longer exist, and C6 shows only two.
- Response: Record both reasons again with two commands.

## Disagreements

1. E5 to E9 still give what was held before the maintainer answered, and the answers to E5, E6, E9, and PR-007 describe the earlier scope. The `Scope answered` line replaces them where they disagree, so this isn't a gap.
2. O21, O32, O45, O46, O47, and O50 are withdrawn, and AC4 and AC6 still ask for some of what they covered. The maintainer deferred those parts and #1400 stays open for them, so the review counts the withdrawals as settled.
3. The earlier answers under spec.md § Clarifications and the round 2 sections of plan.md § Reassessment describe the old design. Both say that they do, so they aren't leftovers. evidence-requirements.md opens with the same kind of note.
4. C21 is missing a comma between "a link at a copy's name" and "a state dir that holds the private folder". The review read them as two rows.
5. plan.md and research.md R17 cite `model/model4.py`. This review read it and didn't run it, so it counts none of the results as evidence. The model has no version folders, no moved clones, and no relative folder paths, so it can't show TR-052, TR-054, or TR-056.
