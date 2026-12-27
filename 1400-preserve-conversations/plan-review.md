# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | b8be88fcd0a12c9415977032e1ed00395bcfa055 | technical strategy |
| spec.md | b4447cf84552a5461dbddcd21230720a5d8cb28b | requirements |
| design.md | 8ee22ada2fa25bad3e8b3bcc2b60efde3ad5d94d | design-record index |
| test-plan.md (planned part) | 506d88185c208e603fb49a1a6cafcbd4dfcb6142 | test plan |
| .specify/memory/constitution.md | absent | constitution |
| research.md | 68a79909cc3a64b82d27a3e0de19873a6a023514 | planning evidence |
| data-model.md | c9dea6ec26370c022f4777f406f6dfb5e6c9e7e9 | planning evidence |
| quickstart.md | f957ffe449f3d720d1a44a92b48de128077da25d | planning evidence |
| contracts/cli.md | 272c6824134031b2d891360ade9b62825beb34cd | contract |
| contracts/readers-and-policy.md | c65eaf2214296817cfd7235dbc70f51612c50172 | contract |
| scope-reassessment.md | 5c52b00e6e4aac415d6e43bc8d166fc4ac3bce59 | the smaller first delivery |
| agreed-scope.md | 527b59b84ca9e172d8941db7efbde6b031a22f42 | agreed criteria, unchanged since the earlier review |
| testing-review.md | 8a50e5ea5ff3688396f5c7bf7586dd77e36d2023 | testing review |
| docs/architecture/conversation-copies-need-permission.md | f2a47ab764fdbd97492e35d42cf6b0fa6eef5dba | record, with an amendment waiting for the maintainer |
| docs/architecture/removal-keeps-last-evidence.md | beffdc5a4e6b2e262757629d7f71d75af195425a | record, with an amendment waiting for the maintainer |
| docs/architecture/design/1400-copy-keeps-raw-lines.md | 43c9526e8583d8a56edd03ec75dee1d55b0c12d3 | design record (proposed) |
| docs/architecture/design/1400-one-reader-per-cli.md | ad67ca12034957cd94031fc61b4b46cb3dd57086 | design record (proposed) |
| docs/architecture/prompt-approves-person-commands.md | 372e5138f9bd82269b54132c62cf613f82a65b49 | accepted record, unchanged since the earlier review |
| docs/architecture/agent-facts-stay-per-context.md | 58d81f68e00a8bc29d8b2edabb4eb9c85a2caf7c | accepted record, unchanged since the earlier review |
| docs/architecture/session-identity-from-named-agent.md | 723681b9e22e1bdd43eb258938e760d7354d74e8 | accepted record, unchanged since the earlier review |
| docs/architecture/contexts-are-packages.md | ea2417c58f3a66d5876039016768e3656040a9c4 | accepted record, unchanged since the earlier review |
| docs/architecture/review-reports-stay-local.md | 3de8225db6d88daed1e80c71efad8320231aa659 | accepted record, unchanged since the earlier review |
| docs/architecture/settings-edit-asks-first.md | 1e1e3f8593adf808b334bfe4a9ee312e13a5baa9 | accepted record, unchanged since the earlier review |
| docs/architecture/domain/wfctl.md | 1ed924dd4bc439e37e8917e028cf69462dfd0733 | domain model and Context Map, unchanged since the earlier review |
| plan-review.plan.md | 71ad93dce572a64e39429f2c050c7e25ba176a31 | base of this re-review |

## Review scope

- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification, scope and simplicity, dependency and feasibility
- Conditional lenses: security and trust boundaries, and risk and recovery, both applied. The feature stores private text, adds commands only the user may allow, deletes evidence, and decides whether a removal goes ahead
- Changed since the earlier report: `plan.md`, `spec.md`, `design.md`, `test-plan.md`, `research.md`, `data-model.md`, `quickstart.md`, both contracts, `testing-review.md`, the two amended records, and the two proposed design records. Each was read in full, except that only the open findings of `testing-review.md` were read in full. The whole of `plan.md` was reviewed against them
- Unchanged since the earlier report, by identity: `agreed-scope.md`, and the records and domain page marked that way in the table. This review didn't read them again
- Not graded: the smaller first delivery itself, its deferrals, the rule that a conversation inside the worktree always stops the removal, and the two level-2 records waiting for the maintainer
- Existing code inspected: `wfctl/core/_private.py` (`checkout_id`, `private_dir`, `open_private_folder`) and `wfctl/cli.py` (`_refuse_unprotected`, and the first part of `worktree_remove_cmd`)
- Also read: the text of #1404, the two boundary exceptions, and `model/model4.py`. The model wasn't run, because the worktree guard refuses to run a file from the spec folder. This review counts none of its results as evidence
- Agreed criteria: `wfctl scope check` reports that 6 of 7 have an obligation and 3 wait on the maintainer. The `E1 answered:` and `E2 answered:` lines in `test-plan.md` record the answers, so this review treats them as settled
- Fixed findings keep the problem as it was first reported, and their evidence names the text that resolves it. The evidence of the ones the redesign affected was updated
- `Repeats` families: PR-004, PR-007, PR-040, and PR-066 each have three or more fixed findings. `plan.md §Reassessment` has a subsection under the first ID of the last three. PR-103 covers the first
- Not checked: how Claude Code or Bob Shell behaves, and the timings in `research.md`. No test ran, and no conversation file was opened
- Reviewers: the lenses above, run in sequence by one agent

## Summary

BLOCKER: 1
MAJOR: 9
MINOR: 10

PR-076 to PR-088 are fixed, and PR-001 to PR-075 stay fixed. None reopened. PR-089 to PR-099 carry TR-052 to TR-062, in the same order and at the same priority. PR-100 to PR-108 are this review's own findings.

The BLOCKER is message text that an interrupted save can leave on the disk for good (PR-089). Of the 20 open findings, 12 came from the last round's changes, 7 came partly from them, and 1 (PR-108) didn't.

**The findings don't share one cause in the design.** In round 3, saving, expiry, and removals needed one answer from one shared definition, so fixing one changed the others. No open finding here comes from that. Each one is about a single part or a single file, and this review found no suggested fix that changes another part's rule.

There are two small groups, and each has a cause of its own:

1. **How a removal knows where to look: PR-091, PR-093, and PR-100.** The check depends on a list of folder paths and on the marker, and it lets the removal continue when either one doesn't lead to the conversation. Each finding is a way to lose a conversation with no question, and each needs an unusual setup: `CLAUDE_CONFIG_DIR` inside the worktree, together with a relative path or a move. PR-102 is about the same list, but it doesn't delete anything.
2. **Which message restarts the clock: PR-090 and PR-101.** FR-018 counts the session's last message, and `data-model.md` counts the copy's. One sentence, used in both places, settles them.

The others are separate gaps, mostly a missing sentence or test row.

Two facts point the other way. The count rose from 13 to 20, and most of the findings again came from the latest changes. That's expected after a rewrite of this size, but it also means that this version has had only one review. And the first group is a real weakness: the removal check is only as good as its folder list. If fixing PR-091 and PR-100 needs more than how a line is written and read, that would be evidence of a design problem there.

## Findings

### PR-001: O10, O12 and C67: lines the CLI later removes

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `research.md` R3 now writes every line of the old copy and each allowed line that isn't in it yet. O10 cites Decision 3, and C70 removes and rewrites earlier lines, adds a new one, and saves again
- Finding: As first reported: Carried from TR-001. No case shows that a saved line stays after the CLI removes it, and research.md R3 describes a rewrite that would drop it.
- Why it matters: Code that follows R3 literally drops every saved line the CLI has removed, and the new copy passes its hash and size checks. The only copy of those messages is destroyed, the list says saved, and every case passes.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-002: O25, O49, C31 and C53: which configuration folder a removal uses

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C31 now runs the removal with `CLAUDE_CONFIG_DIR` unset, and again with it naming another folder, and both stop
- Finding: As first reported: Carried from TR-002. C31 can pass when the removal reads `CLAUDE_CONFIG_DIR` from its own shell instead of using the recorded folder.
- Why it matters: Code that reads the variable at removal time passes C31 when the test sets it for both steps. In real use, a removal from another shell would look in the wrong folder, find nothing at risk, and delete the last copy. C48 uses a stand-in at the unit level, so it doesn't show that the hook passes the recorded folder on.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-003: O25, O43: a conversation inside the worktree that belongs to another branch

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `spec.md` FR-025 and `removal-keeps-last-evidence.md §Decision` cover every main conversation inside the worktree, whatever its branch. The `E5 answered:` line and `plan.md §Open for the maintainer`, item 3, record the maintainer's answer. O70 and C82 check it
- Finding: As first reported: Carried from TR-003. No case covers a conversation inside the worktree recorded on another branch, and SC-003 conflicts with the record's branch-only scope.
- Why it matters: A configuration folder inside a worktree can hold sessions recorded on another branch, for example after the worktree switched branches or when a session in another worktree used that folder. A check that filters by branch never looks at them, so the removal deletes them while every case passes.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-004: O15: a worktree path reused by another repository

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `research.md` R5 now asks Git which clone the folder belongs to, so a repository at a removed worktree's path is Unknown and isn't saved. O15 and C71 check it
- Finding: As first reported: Carried from TR-004. C18 doesn't cover another repository reusing a removed worktree's path, so an unpermitted conversation could be copied.
- Why it matters: Once a worktree is removed, a different repository can be created at the same path. Its sessions have the same log folder and the same working directory, so the check in R5 accepts them. wfctl would then copy conversations from a repository nobody gave permission for, and C18 and C19 would both pass.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-005: O5: the commands refuse when the protections are missing

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C69 runs both approval-gated commands, `on` and `accept-loss`, with the ask rule missing, then with the guard hook missing. Each exits 1 and writes nothing
- Finding: As first reported: Carried from TR-005. No case shows that the three commands refuse to run when their ask rules or the guard hook are missing.
- Why it matters: A repository set up before this change has a settings file without the new rules. If a command doesn't make the check itself, an agent there can turn copying on or accept a loss with no prompt, which breaks FR-001. The existing test `test_each_command_refuses_under_claude_code_without_the_protections` in `tests/test_prompted_needs_ask_rule.py` lists its commands by hand, so it doesn't cover the new ones.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-006: O11, O20, C14 and C25: lines with no time, and lines wfctl can't read

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C14 has lines with no time at the start, before the permission, and after it, with one unreadable line. C25 has untimed lines on both sides of the cutoff
- Finding: As first reported: Carried from TR-006. C14 and C25 don't cover lines with no time or lines wfctl can't read, which have their own rules.
- Why it matters: A title line with no time can describe the messages from before the permission or before the expiry. Code that keeps every such line would pass C14 and C25 if their synthetic files contain only timed lines.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-007: P10, O20, O21 and C10: damaged saved data

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `data-model.md §A file wfctl can't read` gives a result for each file, and `contracts/readers-and-policy.md §Removal check` gives the two cases that stop a removal. O64 and C76 check them
- Finding: As first reported: Carried from TR-007. Only a damaged settings file is tested, while damaged hold, expiry, loss, or permission files could silently delete or expose evidence.
- Why it matters: Code that reads a damaged file as empty would delete a held copy, or bring expired messages back. A damaged `permission.json` would read as copying off, so a removal would continue with no check. All three fail silently.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-008: O51 and C56: a helper process that can't be ended

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `research.md` R1 says `wfctl start` doesn't wait for the helper to exit, and that a stuck helper's lock stays until the disk answers, with a line at later session starts. C56 has a helper that doesn't exit
- Finding: As first reported: Carried from TR-008. C56 doesn't cover a helper that stays alive after wfctl ends it, so a session start could still hang.
- Why it matters: A read stuck on an unresponsive network disk can leave a process that the system can't end right away. If `wfctl start` ends the helper and then waits for it to exit, the session start still hangs. A synthetic stuck read usually ends as soon as it's killed, so C56 would pass.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-009: O20 and C25: a fork made before the original expired

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `spec.md`, User Story 1, scenario 7, and `research.md` R16 now say which shared messages a fork keeps. The `Scope answered:` line in `test-plan.md` and `plan.md §Open for the maintainer`, item 9, record the maintainer's answer. O71 and C83 check it
- Finding: As first reported: Carried from TR-009. No source says what happens to shared messages in a fork that was saved before its original expired.
- Why it matters: If a fork is already saved and still active when its original expires, the sources disagree. FR-010 and FR-018 keep the shared messages in the fork's copy, and data-model.md blocks the expired session's messages for any fork. One reading deletes evidence from a live session, and the other keeps messages past the original's expiry.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-010: O32 and C39: which conversations stop the state deletion

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `spec.md §Deferred`: the state deletion check (FR-030) moved to a later delivery, so O32 and C39 are withdrawn
- Finding: As first reported: Carried from TR-010. C39 has no row for a Bob Shell session or for an original that grew after its copy was checked.
- Why it matters: A check that skips Bob Shell sessions passes C39 and C60. So does a check that verifies only the copy's own hash and misses messages added after the removal.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-011: O30 and C37: what an accepted loss covers

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/readers-and-policy.md §Removal check`: a Bob Shell session never reaches the check, so no loss has to be accepted for one. C37 covers a session that isn't named and one from another branch
- Finding: As first reported: Carried from TR-011. C37 doesn't show that an accepted loss for Bob Shell leaves out a later session, or that it stays on one branch.
- Why it matters: Bob Shell sessions always stop a removal, so they're the main use of `accept-loss`. Code that records "Bob Shell on this branch" instead of the start time would pass a Claude Code test and then silently cover every later Bob Shell session.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-012: O9, O15 and C19: a session started in a subfolder of a worktree

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `research.md` R5 searches log folders whose names start with a worktree's folder name, and C11 has a session started in a subfolder
- Finding: As first reported: Carried from TR-012. No case covers a session started in a subfolder, which the described search could miss without a message.
- Why it matters: Claude Code names its log folder after the working directory, so a session started in a subfolder can be in a folder that R5 never checks. It would be missing from the list, not shown as Unknown, and nobody would know it wasn't saved.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-013: O8 and C10: the default, separate storage, and a shorter period

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C10 now checks the default of 90, that `permission.json` doesn't hold the number, and a change from 180 to 90 days
- Finding: As first reported: Carried from TR-013. C10 doesn't show the 90-day default, the separate storage, or a shorter period applying to existing copies.
- Why it matters: All of C10 passes if `on` with no option uses 30 days, if the number is stored in the permission file, or if a shorter period applies only to new copies.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-014: O21 and C26: what a hold records, and a review date that passed

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `spec.md §Deferred`: holds (FR-021) moved to a later delivery, so O21 and C26 are withdrawn
- Finding: As first reported: Carried from TR-014. C26 doesn't show the hold's recorded facts or an overdue review date, and data-model.md leaves out who agreed to it.
- Why it matters: A hold that never records who agreed to it passes, and so does one that ends by itself on the review date and lets the evidence be deleted.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-015: O34 and C41: states that overlap, and the two counts

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `data-model.md §Session states` gives one order for states that overlap, and C41 covers them, the count at 14 and 15 days, and the last run
- Finding: As first reported: Carried from TR-015. C41 doesn't test overlapping states, the 14-day count, or the last run, and data-model.md's order can hide a hold.
- Why it matters: With one session per state, the order never runs. Read literally, it also shows a held copy past its normal expiry as pending deletion, while User Story 4, scenario 1, says the list shows the hold's question and date. A wrong 14-day count passes too.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-016: O39, O50, C46 and C54: walkthroughs that come after the code relying on them

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §Order of work` and `test-plan.md §Assumptions` put C46 before the saving code. C54 is withdrawn, since nothing relies on `claude agents --json`
- Finding: As first reported: Carried from TR-016. C46 and C54 aren't required before the code that relies on them, as spec.md says they must be.
- Why it matters: C25, C13, and C31 use made-up files that assume the answers. If a fork doesn't keep its message IDs, or an open session inside a worktree isn't listed, those cases still pass, and wfctl brings expired messages back or removes an active session's conversation.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-017: O53 and C58: overdue deletions and the uncounted case at the limit

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C58 covers an overdue copy, a start ended before it could count, and one with both kinds of problem, each with its exact line
- Finding: As first reported: Carried from TR-017. C58 doesn't cover an overdue deletion at the limit, or the warning when wfctl runs out of time before counting.
- Why it matters: A start that gets stuck while finding conversations could print nothing, which reads as success. An expiry that never gets its turn behind a backlog would keep private text past its date with no notice. C55 and C56 check the time and the copies, not these lines.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-018: AC3: links to existing records, and facts apart from agent reports

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `spec.md` FR-046 now states what the list shows, and O72 and C84 check it. The `E7 answered:` line and `plan.md §Open for the maintainer`, item 5, record the maintainer's answer
- Finding: As first reported: Carried from TR-018. Nothing traces AC3's links to workflow, review, and measurement records, or the split between facts and agent reports.
- Why it matters: Every case could pass while a maintainer can't get from a conversation to its review round or measurement, which AC3 asks for.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-019: AC2: a hold that includes subagent evidence

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `agreed-scope.md`, second acceptance criterion, moves subagent conversations to #1407. The `E8 answered:` line and `plan.md §Open for the maintainer`, item 6, record the maintainer's answer
- Finding: As first reported: Carried from TR-019. The plan doesn't say that AC2's hold on subagent evidence is deferred.
- Why it matters: The design leaves out part of an agreed criterion, and the test plan doesn't say so. The PR could then report AC2 as fully covered.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-020: O15 and C19: a worktree removed without the hook

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C19 now removes the worktree with plain Git and no hook, for both CLIs
- Finding: As first reported: Carried from TR-020. C19 doesn't say it covers a worktree removed directly with Git, which AC4 names.
- Why it matters: If C19 removes the worktree through the hook, the hook has just saved the paths and conversations. A direct removal has only what the last session start saved, and that path goes untested.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-021: O35 and C42: exercising the changed skill

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C42 now installs the skills, starts a session with the changed one, and records what the agent does
- Finding: As first reported: Carried from TR-021. C42 reads the changed skill but doesn't install and exercise it, as the testing policy requires.
- Why it matters: Reading the text shows that it's there. It doesn't show that the branch's copy was installed, or that an agent can follow it.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-022: O6 and C8: reading a real machine ID on macOS

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C8 parses sample output from both systems. `plan.md §Before implementation`, item 6, says macOS stays unverified until someone runs the command there
- Finding: As first reported: Carried from TR-022. Nothing checks that wfctl can read a machine ID on macOS, which the design lists as an open assumption.
- Why it matters: If the macOS command or its parsing is wrong, copying can't be turned on for any Mac user, and C8 passes because a refusal is what it expects.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-023: Escalations E1, E3 and E4

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Escalations` E1, E3, and E4 now carry their answers, and E1 names #1406
- Finding: As first reported: Carried from TR-023. E1, E3, and E4 still read as open, though the plan records their answers.
- Why it matters: A reader who stops at `Escalations` would think these questions are still open.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-024: Completion criteria: the checks that run

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Completion criteria`, item 6, now names the three checks
- Finding: As first reported: Carried from TR-024. The completion criteria don't name the checks that testing-policy.md and spec.md require.
- Why it matters: The plan could be reported complete while a required check hasn't run.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-025: O54 and C59: what a session start says about a conversation that's too large

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `spec.md §Edge Cases` and `contracts/cli.md` now agree that a session start prints a count and the list names the conversation. C59 checks both
- Finding: As first reported: Carried from TR-025. spec.md says a session start names a conversation that's too large, and the contract prints only a count.
- Why it matters: The two sources describe different output, so a test written from either one could contradict the other.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-026: O35: the closing line of `list` and `show`

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C12 and C41 now check the reminder
- Finding: As first reported: Carried from TR-026. No case checks the permission reminder that `list` and `show` must print.
- Why it matters: That line is the reminder an agent sees at the moment it reads private text, and it could be missing with every case passing.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-027: O22 and C27: existing copies after copying is turned off

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `research.md` R2 keeps the marker for good, and C72 checks that a session start after `off` deletes an expired copy and its tool results
- Finding: As first reported: Carried from TR-027. No case shows existing copies expiring after copying is turned off, and research.md R2 describes a session start that would skip them.
- Why it matters: If `off` removes the marker, no later session start expires anything. Private conversations then stay past their date, with C27 and every other case passing.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-028: O18 and C23: copying doesn't restart the count

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O18 now says copying doesn't restart the count, and C23 saves a session weeks after its last message and again later
- Finding: As first reported: Carried from TR-028. O18 and C23 leave out the rule that copying a session doesn't restart its expiry.
- Why it matters: Code that counts from the time of the save would pass if C23 saves each session on the day of its last message. In use, a session saved weeks later, or saved again, would be kept too long.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-029: O24, O43, C30 and C47: a complete copy of a session that may still be active

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `spec.md` FR-025 and `removal-keeps-last-evidence.md §Decision`: a complete copy no longer lets a removal continue, so whether the session is open doesn't matter. C31 checks it
- Finding: As first reported: Carried from TR-029. No case checks the message for a complete copy of a session that may still be active, and FR-024 and the record treat that copy differently.
- Why it matters: An open session that's idle, or one whose activity is Unknown, could be removed with no sign that its later messages won't be in the copy. The sources also disagree on whether the idle session's copy counts as complete.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-030: O58 and C64: a removal stopped by an existing check and a conversation

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `research.md` R8 and `contracts/cli.md §wfctl hook worktree-remove` now give one order, and C64 matches it
- Finding: As first reported: Carried from TR-030. O58 and C64 expect both reasons at once, and the contract's order of checks rules that out.
- Why it matters: With uncommitted edits, code that follows the contract never checks the conversation, so it can't print both reasons, and C64 fails. It would also print the forced removal command with no warning about a conversation inside the worktree. No case checks that a removal stopped by an existing check saves nothing.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-031: O28, O53, C35 and C58: the save command when a save fails

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O28 and C74 cover one conversation that saves and one that can't, with exit 1, the name, and the reason
- Finding: As first reported: Carried from TR-031. No case checks that the save command exits 1 and names what it couldn't save.
- Why it matters: The warnings send the user to this command. If it exits 0 after a failed save, the user believes the conversation is safe, and every case passes.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-032: AC1, O10, O39 and C46: a file Claude Code wrote

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C46 now resumes the session, runs `save`, `list`, and `show` on it, and compares the result with what was typed
- Finding: As first reported: Carried from TR-032. No case runs wfctl's own save, list, and show on a file that Claude Code wrote.
- Why it matters: If the made-up files differ from the real format, the reader's cases pass while the shipped reader finds nothing or orders it wrongly. C46 checks a few facts about a real file, so it shows AC1 only in part. TR-016 covers when C46 runs, and this finding covers what it does.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-033: O16 and C21: an ordinary repository around the private folder

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C21 now names a repository around the private folder that doesn't ignore it
- Finding: As first reported: Carried from TR-033. C21 doesn't name an ordinary repository that contains the private folder and could commit it.
- Why it matters: A home folder kept in Git could expose copies without a pinned state dir. `tests/test_private_folder.py` has tests named for this, such as `test_a_repository_that_wouldnt_ignore_the_report_is_refused`, but they're about review reports, and the plan doesn't cite them.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-034: E2: the question the maintainer is asked

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Escalations` E2 now states both choices
- Finding: As first reported: Carried from TR-034. E2 doesn't state the choice that plan.md sends the maintainer there to make.
- Why it matters: An answer about paying for the check could be read as an answer about shipping without it.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review

### PR-035: Whether this delivery ships with Bob Shell listed as Unknown has no answer

- Priority: BLOCKER
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Open for the maintainer`, item 1, and the `E2 answered:` line in `test-plan.md` record the maintainer's answer of 2026-12-26: Claude Code ships first, and a Bob Shell session only warns
- Finding: As first reported: The plan reserves this decision for the maintainer, and no answer is recorded with who gave it and where. This finding is about the missing answer. PR-034 is about how E2 words the question.
- Why it matters: If the maintainer chooses to wait, the Bob Shell reader, its storage format, and the order of work all change. Tasks written now would assume the other choice, and AC1 would be delivered only for Claude Code.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-036: A Bob Shell session can start without wfctl recording it

- Priority: BLOCKER
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §A session start`, step 1, and `research.md` R6 record the CLI in the event log outside the helper's limit and lock, and never with another session's ID. R6 names the event log as the one record the removal reads, and C75 checks both cases this finding asked for
- Finding: As first reported: Neither of the two records is guaranteed. On a branch where a session already started, a Bob Shell start usually adds no event. When `opens_a_new_sitting` does add one, the code copies the previous holder's session ID into it, so the line would pair Bob Shell's name with a Claude Code session's ID. The private record depends on a helper that can be ended early, or that can find the lock held. The plan also doesn't say which of the two records the removal reads.
- Why it matters: The removal stops for a Bob Shell session only when one was recorded (`removal-keeps-last-evidence`, Consequence 1). An unrecorded one gets no stop and no warning, so the removal can destroy the last copy of its conversation, which SC-003 rules out.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: adversarial implementation, risk and recovery

### PR-037: The removal policy has no result for expired sessions or sessions wfctl may not copy

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/readers-and-policy.md §Removal check`: the result depends only on the file's location and an accepted loss, so every session has one. C47 and C82 check it
- Finding: As first reported: The policy reads three facts and an accepted loss. An expired session and one from before the permission both look like "no checked copy", so either one kept inside the worktree stops the removal, although wfctl isn't allowed to save it. For a session that spans the permission, the removal continues and deletes the earlier messages, and nothing says so.
- Why it matters: Two implementers can reach different results here. One result makes the user accept a loss for a conversation that expired on schedule. The other removes a conversation with no message.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: architecture and boundaries, adversarial implementation

### PR-038: Nothing says how a conversation without a complete start record is found or matched

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `research.md` R5 now names the folders searched, what a found file proves about its CLI, and how a session gets its branch. C11 covers the three starting points
- Finding: As first reported: A conversation file can exist with no matching record: the session started before copying was on, `WFCTL_AGENT` was unset, or `wfctl start` never ran. The plan doesn't say which configuration folder to search then, whether a file in Claude Code's own folder counts as a session with no CLI recorded, or whether its branch comes from the start record or from the lines in the file.
- Why it matters: One reading saves nothing for a user who never set `WFCTL_AGENT`, while copying reads as on. Another gives these sessions an Unknown location, and then removals stop for conversations that are safely outside the worktree.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-039: The contract limits a removal to its own branch, and the plan says it continues the clone's waiting work

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/cli.md §wfctl hook worktree-remove`, step 2, and `spec.md` FR-012: a removal saves only its own worktree's conversations
- Finding: As first reported: The contract gives the removal hook no function that saves another branch's waiting conversations. It also doesn't say whether a failure on another branch's conversation can affect this removal.
- Why it matters: Code written from the contract misses FR-043. Code written from the plan has to choose the order, and whether a large backlog from other branches holds up this removal, which has no time limit.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: requirements and traceability

### PR-040: What a removal, the save command, and the deletion check do while another run holds the lock is undefined

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md` R11 names every command that takes the lock, how long each waits, and what it does when the wait runs out. C77 checks them
- Finding: As first reported: The plan doesn't say whether these three wait, for how long, or what they report. PR-008 covers a stuck helper's lock and the next save. This finding covers the removal, `save`, and `deletion_refusals`.
- Why it matters: A removal that skips a held lock can judge a copy another run is still writing. One that waits with no limit can hang behind a stuck process, and the user sees no reason. `save` could exit 0 with work still waiting.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: adversarial implementation, risk and recovery

### PR-041: Renaming, moving, or deleting a clone leaves its private copies with no expiry

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md` R12 expires the copies of a clone that's gone, and `contracts/cli.md §wfctl start` has a line for a clone that was moved or copied. C78 checks both
- Finding: As first reported: A renamed clone folder changes the project part of the path, and a move to another disk changes the clone ID. Either way, wfctl looks in a new, empty folder. The old folder's copies are never expired, and copying stops with no message. A deleted clone has no later run at all.
- Why it matters: Private conversations stay past the date the user was given. The spec's "No activity in the clone" edge case covers a delay until the next run, and here no run comes. The user also believes copying is still on.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: risk and recovery, security and trust boundaries

### PR-042: An agent can drop the protections with `off` or `release`, and nobody is asked

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `spec.md` FR-031 keeps the removal check after `off`, and `release` waits with holds. `plan.md §Open for the maintainer`, item 7, records the maintainer's answer. C85 checks it
- Finding: As first reported: An agent whose removal was stopped can run `wfctl conversations off` and try again. The second removal runs no conversation check, so it skips `accept-loss`. In the same way, `release` ends a hold past its normal expiry, and the next run deletes the copy. The plan and the threat model don't mention either route.
- Why it matters: The user would lose a conversation without being asked, which is what `accept-loss` and `hold` are there to prevent. The agent doesn't need to intend a bypass, since `off` looks like an ordinary way past a stop.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: security and trust boundaries, risk and recovery

### PR-043: Three new ask rules stop every session start until the settings file is updated

- Priority: MAJOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `plan.md §Permission` changes `_refuse_unprotected` so the two new rules count only for the two new commands, and C79 checks an older settings file
- Finding: As first reported: The plan names only the three new commands. In a repository that already has a Claude Code settings file, adding rows to `PROMPTED` also makes `wfctl start` exit 1 under Claude Code. That lasts until the user runs `install-skills` in their own terminal.
- Why it matters: Everyone who upgrades is affected, including those who never turn copying on. An unattended session stops at its first command.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: dependency and feasibility, architecture and boundaries

### PR-044: A helper that fails to run has no output, and isolated mode can make it fail

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md` R10 passes wfctl's own folder to the helper and has `on` try the helper once. `contracts/cli.md §wfctl start` has a line for a helper that ends without a result, and C80 checks both
- Finding: As first reported: Isolated mode turns off the user's own package folder and ignores `PYTHONPATH`. We checked that `python3 -I` reports the user package folder as off. If wfctl was installed there, `wfctl start` runs and its helper can't import wfctl. The contract gives no line for that, or for any other early failure of the helper.
- Why it matters: Copying would read as on while nothing is saved or expired, and no session start would say so. FR-014 requires a line for a failed save.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: dependency and feasibility, adversarial implementation

### PR-045: The prompt for `accept-loss` names a branch and not the sessions, and terminal use has no rule

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/cli.md §Commands`: `accept-loss` takes the session IDs, the stop message prints the whole command, and terminal use needs `--yes`. C37 and C81 check it
- Finding: As first reported: At the prompt, the user sees only the branch name. A session that starts after the stop message and before the yes is covered too, and the user never saw it. The contract also doesn't say how any of the three commands confirms in a terminal, where no prompt appears.
- Why it matters: The user could agree to lose a conversation they weren't told about. The accepted record settled the same problem for two other commands, and the plan doesn't say why this one differs.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: security and trust boundaries, architecture and boundaries

### PR-046: The accepted removal record says the saved state holds the session IDs

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `removal-keeps-last-evidence.md`, Consequence 12: deleting a branch's saved state isn't covered by the record anymore
- Finding: As first reported: The record gives a reason that the plan's storage no longer matches. The testing review notes the same difference under its disagreements, and says it isn't a test gap.
- Why it matters: The deletion check is required either way. A reader of the record would look for the IDs in the wrong place, and could think that deleting the state also deletes them.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: architecture and boundaries

### PR-047: Bob Shell's Unknown entry names no issue

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `contracts/readers-and-policy.md §Reader` now says the live check is tracked in #1400
- Finding: As first reported: The reader table is a new agent table under that record, and the contract leaves out the issue number the record requires.
- Why it matters: The table's completeness test would fail, or be written without the rule.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: architecture and boundaries

### PR-048: The list of changed files leaves out documents that name the person-only commands

- Priority: MINOR
- Category: Enhancement Suggestion
- Status: fixed
- Evidence:
  - `plan.md §Source Code` now lists `AGENTS.md` and `README.md`
- Finding: As first reported: Both documents would be out of date once three more commands join the table.
- Why it matters: `AGENTS.md` is what an agent reads to learn which commands wait for the user.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: architecture and boundaries

### PR-049: O16 and C20: a conversation inside the worktree that the removal hook copies

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C20 checks that a marker string "appears nowhere outside the private folder after a save, a store, and a removal", and doesn't say where the conversation is kept
  - `spec.md` FR-016 and SC-007: no message text reaches the state repository
  - `wfctl/session/_archive.py`, `_untracked_files` and `save`: the removal hook copies every untracked file Git doesn't ignore into `unsaved/` in the branch's state dir, and `wfctl store state` pushes that folder
  - Now: `test-plan.md §Cases` C20 has a row with "an untracked `CLAUDE_CONFIG_DIR` inside the worktree that Git doesn't ignore", and `plan.md §Conversation files in the worktree` says `on` doesn't ship until #1404 has
- Finding: Carried from TR-035. No planning file says that today's removal hook copies untracked files, and C20 can pass with a conversation that was never inside the worktree.
- Why it matters: If `CLAUDE_CONFIG_DIR` is inside the worktree and Git doesn't ignore it, a removal that goes ahead copies the raw conversation into the state dir. It would then be pushed, and it would never expire.
- Suggested response: C20's new row covers the leak, and turning copying on waits for it. #1404's text still names exports only. See Assumptions challenged.
- Corroborated by: the testing review, security and trust boundaries

### PR-050: O44 and C48: a conversation reached through a link

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O44 says the integration "reports the location inside, outside, and through a link", and its only case, C48, has no location row
  - `contracts/readers-and-policy.md §Reader`: "The resolved path, compared with the resolved worktree"
  - Now: `test-plan.md §Cases` C89 covers a folder that links in, one that links out, and a worktree reached through a link
- Finding: Carried from TR-036. No case reaches a conversation through a link.
- Why it matters: Code that compares paths without resolving them reads a configuration folder that links into the worktree as outside. The removal then only warns and deletes the last copy, and every case passes.
- Suggested response: Fixed by C89.
- Corroborated by: the testing review

### PR-051: O26, O57 and O74: a recorded session with no folder record and no file

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `research.md` R6 and `test-plan.md` O74: a session with no file no longer stops a removal, so it needs no location. The folder list replaced the folder record
- Finding: Carried from TR-037. No case covers a session named in the event log that has no folder record and no file.
- Why it matters: If the helper is ended before it records the folder, a removal could look in the default folder, find nothing, and read the conversation as outside. It would warn instead of stopping, and the last copy could be deleted.
- Suggested response: Fixed by R6 and C92.
- Corroborated by: the testing review

### PR-052: O1, O22, C1 and C27: `save` and `list` with copying off

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O1 covers "a session start and a removal", and O22 and C72 cover a session start after `off`. No case runs `save` with copying off
  - `spec.md` FR-001, and `contracts/cli.md §Commands`, item 8: with copying off, `save` makes no new copy, still deletes expired ones, and exits 0
  - Now: `test-plan.md §Cases` C87 runs `save` and `list` with copying never turned on and after `off`
- Finding: Carried from TR-038. No case runs `save` or `list` with copying off.
- Why it matters: A `save` that doesn't check the permission would copy conversations nobody agreed to copy, and every case would pass.
- Suggested response: Fixed by C87.
- Corroborated by: the testing review

### PR-053: O43, C47 and C85: the warning for a conversation wfctl may not copy

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/readers-and-policy.md §Removal check`: whether wfctl may copy a conversation no longer changes the result. C82 replaces C88
- Finding: Carried from TR-039. No removal case checks the warning for these three.
- Why it matters: A hook that looks only for eligible conversations never passes the others to the policy. The removal would delete them with no warning, and every case would pass.
- Suggested response: Fixed by C88.
- Corroborated by: the testing review

### PR-054: O64 and C76: unreadable files the contract's table leaves out

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O64 follows the table in `contracts/readers-and-policy.md`, which covers a removal and has no row for `settings.json`. C10 damages that file and checks only that a message is printed
  - No source says how many days expiry uses when `settings.json` can't be read, or what the state deletion check does when `permission.json` can't be read
  - Now: `plan.md §Open for the maintainer`, item 8, records the maintainer's answer of 2026-12-26, and `data-model.md §A file wfctl can't read` has a row for both files
- Finding: Carried from TR-040. Two results are missing from the sources, and the maintainer decides them.
- Why it matters: If wfctl falls back to 90 days for a user who chose 180, it deletes copies early, and they can't be recreated. If the state deletion check reads a damaged permission as copying off, it lets the cleanup delete the saved state of an unprotected conversation.
- Suggested response: Fixed by the recorded answer, FR-048, C76, and C90. What a removal does with these files is a separate gap, in PR-080.
- Corroborated by: the testing review
- Repeats: PR-007 (a file wfctl can't read)

### PR-055: O65 and C77: which commands wait for the lock

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C77 runs a removal, `save`, `on`, `off`, and `accept-loss`, "each with a lock that's released and one that never is"
- Finding: Carried from TR-041. C77 doesn't run the save command or the state deletion check against a held lock.
- Why it matters: A state deletion check that ignores the lock could judge a copy that's still being written and allow the deletion. A `save` that gives up could exit 0.
- Suggested response: Fixed by C77.
- Corroborated by: the testing review
- Repeats: PR-040 (what a held lock does)

### PR-056: O66 and C78: another clone's own number of days

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O66 says a run deletes another clone's overdue copies "by that clone's own days and holds", and that a moved clone's session start says copying is off
  - `test-plan.md §Cases` C78 is "overdue copies of a renamed, a moved, and a deleted clone, one of them held"
  - Now: `test-plan.md §Cases` C78 runs a clone set to 90 days beside one set to 180 "with a copy 100 days old, which stays", and checks the moved clone's line
- Finding: Carried from TR-042. C78 doesn't give the clones different numbers of days or check the message.
- Why it matters: Code that applies its own 90 days to a clone set to 180 would delete that clone's copies early, and C78 would pass.
- Suggested response: Fixed by C78.
- Corroborated by: the testing review
- Repeats: PR-041 (expiry for a clone that moved or is gone)

### PR-057: O24 and C29: what the removal warning names

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O24 says the warning "names the save command", and C29 checks "the command and the machine limit"
  - `spec.md` FR-026: the warning "MUST name the session, what isn't saved, and the command that saves it". User Story 2, scenario 1, also asks for the reason
  - Now: `test-plan.md §Cases` C29 checks the session, what isn't saved, and the reason
- Finding: Carried from TR-043. No case checks that the warning names the session, what isn't saved, and the reason.
- Why it matters: A warning that says only that something wasn't saved would pass, and the user couldn't tell which conversation is at risk.
- Suggested response: Fixed by O24, C29, and C30.
- Corroborated by: the testing review

### PR-058: O35, C12 and C41: a one-way reference

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O35 lists C12 and C41, and neither case names O35 in its `Shows` cell
  - Now: `test-plan.md §Cases` C12 and C41 name O35
- Finding: Carried from TR-044. The reference between O35 and its cases goes one way.
- Why it matters: Someone who changes C12 or C41 wouldn't see that it also shows the permission reminder.
- Suggested response: Fixed in C12 and C41.
- Corroborated by: the testing review

### PR-059: O36: the source of the Bob Shell outcome

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Open clarifications` has the maintainer's `E2 answered:` line, and no obligation's `Source` cites it. O27 and O36 cite FR-025 and FR-036
  - Now: `test-plan.md §Obligations` O36 cites `E2 answered (maintainer, session 2026-12-26)`
- Finding: Carried from TR-045. No obligation cites the answer to E2.
- Why it matters: The tasks step stops when an answered outcome has no obligation, so the missing citation could hold it up. The behavior is covered.
- Suggested response: Fixed in O36.
- Corroborated by: the testing review

### PR-060: A session in another repository inside a worktree is accepted as this clone's

- Priority: BLOCKER
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md` R5: wfctl looks at log folders whose names start with a worktree's folder name, then checks that the working directory inside the file "is that worktree or a folder in it"
  - `spec.md` FR-015: wfctl matches sessions "to the repository itself, not to a folder name", and doesn't save an uncertain match
  - `docs/architecture/conversation-copies-need-permission.md §Considered`: other repositories hold private or employer work, "and each needs its own answer"
  - `test-plan.md` C71 covers another repository only at a removed worktree's path, and C82 covers one only in a removal, which the policy expects wfctl to recognize
  - Now: `research.md` R5 asks Git which repository the working directory belongs to, and `test-plan.md §Cases` C71 has a repository cloned inside a worktree and inside the main checkout
- Finding: R5 matches by folder. A different repository cloned inside a worktree or the main checkout has its own Git folder, and a session started there passes R5's check. The reused-path rule doesn't help, since it applies only once Git no longer lists the path.
- Why it matters: wfctl would copy conversations from a repository nobody gave permission for, and list them as this clone's. No case would fail.
- Suggested response: Fixed by R5, FR-015, and C71.
- Corroborated by: requirements and traceability, security and trust boundaries
- Repeats: PR-004 (another repository's session accepted as this clone's)

### PR-061: A partial copy counts as complete once the CLI deletes the original

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `data-model.md §Session states`: once the CLI deletes the original, the session reads as "original gone" and never as saved. C67 checks it
- Finding: If a conversation is saved, then grows, and the CLI deletes it before the next save, the old copy meets all three conditions. The list shows it as saved, although wfctl may have already seen the longer file.
- Why it matters: The user would trust a copy that's missing its ending. The state deletion check would also pass it, so the cleanup could delete the saved state on the strength of a partial copy.
- Suggested response: Fixed by that rule and C67.
- Corroborated by: adversarial implementation, requirements and traceability

### PR-062: Turning copying on again can reset the number of days and delete copies early

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/cli.md §Commands`: `on [--days N]` turns copying on or changes the number of days, and nothing says what a plain `on` does to a number that's already saved
  - `test-plan.md` C10: "`on` with no `--days` uses 90"
  - `design.md §Removing a worktree` and `research.md` R14: after `off`, the stop message tells the user to run `wfctl conversations on` and retry
  - `spec.md §Assumptions`: a shorter period applies to existing copies on the next run
  - Now: `spec.md` FR-008: turning copying on again without a number "MUST keep the saved one"
- Finding: A user who chose 180 days, turned copying off, and then runs the command from the stop message can end up at 90 days. C10 read literally gives that result, and no source gives the other one.
- Why it matters: The retry would delete every copy older than 90 days. Those copies can't be recreated, and the user only meant to turn copying on.
- Suggested response: Fixed by FR-008 and C10.
- Corroborated by: adversarial implementation, risk and recovery

### PR-063: A lock left by a stopped save or removal is never released

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md` R1: "A helper's lock counts as abandoned 10 seconds after the helper started". No rule covers another kind of run
  - `research.md` R11: a removal, `save`, and the state deletion check wait up to 5 minutes, then count the save as incomplete
  - `contracts/cli.md §wfctl start`: when another run holds the lock, a session start prints nothing, because "That run reports its own result"
  - `data-model.md §Files`: `lock` holds the kind of run and when it started
  - Now: `research.md` R1 uses `fcntl.flock`, which "the system releases" when the process ends, and `test-plan.md §Cases` C16 kills a save that holds it
- Finding: If a `save` or a removal is interrupted or killed, or the machine restarts during one, its lock stays. The plan doesn't say how wfctl tells that lock from one held by a long run that's still working.
- Why it matters: Every later session start would skip saving and expiry with no message. `save` would fail after 5 minutes each time, and a removal with a conversation inside the worktree would stop with no way to fix it except accepting the loss. Private copies would also stay past their expiry.
- Suggested response: Fixed by R1, R11, C16, and C77.
- Corroborated by: risk and recovery, adversarial implementation
- Repeats: PR-040 (what a held lock does)

### PR-064: Expiring another clone's copies can race with that clone and miss its forks

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md` R12: "Every run deletes overdue copies for each clone in the private folder", so it includes clones that are still in use
  - `research.md` R13: a run reads every new conversation file before it deletes an expired copy, and for another clone it "uses the forks already in that clone's `seen.json`"
  - `data-model.md §Files`: each clone's folder has its own `lock`, `holds.json`, and `copies/`, and no source says a run takes another clone's lock
  - Now: `research.md` R12: a run expires only its own clone's copies and those of a clone that's gone, "after it takes that clone's lock"
- Finding: R12 was written for a clone that moved or is gone, but it runs against active clones too. The run doesn't take the other clone's lock, so it can delete a copy while a hold is being added or a save is replacing it. It also skips the check for new forks that R13 requires in the clone's own run.
- Why it matters: A held copy could be deleted. A fork made before the expiry in an active clone would lose the shared messages, which the maintainer decided it keeps, only because another clone's run came first.
- Suggested response: Fixed by R12 and C78.
- Corroborated by: risk and recovery, architecture and boundaries

### PR-065: One stuck file can block saving and expiry at every session start

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md` R4 writes `trying` before a conversation is opened, and R17 deletes overdue copies before any save
- Finding: A new file whose read never returns is different from one that fails. The helper is ended while reading that file's first ID, before it deletes or saves anything, and the next start begins with the same file. Nothing records that this file was the problem.
- Why it matters: Each start stays within 2 seconds, but no start saves or expires anything while that file is there. R13 says one damaged file shouldn't keep private copies past their date, and this file does.
- Suggested response: Fixed by R4, R13, and C56.
- Corroborated by: risk and recovery, adversarial implementation
- Repeats: PR-008 (a read that never returns)

### PR-066: A session that started before copying was turned on has no clear protection

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md` FR-025: a removal no longer asks when a session started. C82 has a conversation from before copying was turned on
- Finding: This session's start line is older than the permission, and its configuration folder was never saved. Read literally, it isn't recorded while copying was on. After `off`, the removal check would skip it. With copying on, a folder set by `CLAUDE_CONFIG_DIR` inside the worktree would be unknown to wfctl, and the location wouldn't count as Unknown.
- Why it matters: The session has messages wfctl was allowed to save. A removal could delete the last copy of them with no stop and no warning, which FR-027 and SC-003 rule out.
- Suggested response: Fixed by FR-047, R6, and C85.
- Corroborated by: adversarial implementation, requirements and traceability

### PR-067: The state deletion check has no way to accept a loss once the worktree is gone

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §Deferred`: the state deletion check moved to a later delivery
- Finding: The state deletion check usually runs after the worktree is gone. A conversation outside the worktree that was never saved, or that has a line wfctl can't read, doesn't need a loss at the removal, so none is recorded. Later, the deletion check refuses, and the contract makes `accept-loss` refuse too.
- Why it matters: If the CLI has deleted the original by then, or the line stays unreadable, `save` can't make a complete copy either. The user has no supported way to delete that branch's saved state until the session expires.
- Suggested response: Fixed by that item, FR-028, and C39.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-068: An event log wfctl can't read looks like a branch with no sessions

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `data-model.md §A file wfctl can't read` has a row for the event log, and tells a missing one from one wfctl can't read
- Finding: The plan makes the event log the only source for sessions wfctl can't find by file, and the existing reader hides a failure to read it. The removal would then see no recorded sessions, so a session with an Unknown location gives no stop. The state deletion check has the same gap.
- Why it matters: The removal could delete a conversation inside the worktree with no warning. A Bob Shell session would also lose the one line FR-040 requires.
- Suggested response: Fixed by R6 and that row. PR-081 is about how the test plan reads the row.
- Corroborated by: risk and recovery, architecture and boundaries
- Repeats: PR-007 (a file wfctl can't read)

### PR-069: With copying off, a removal warning can name a command that saves nothing

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `design.md §Removing a worktree`: with copying off, nothing is saved outside the worktree, and no save command is named
- Finding: After `off`, a recorded conversation outside the worktree with an incomplete copy only warns. No source says what that warning tells the user to run.
- Why it matters: The user would run `save`, see exit 0, and believe the rest was saved.
- Suggested response: Fixed by FR-026 and C29.
- Corroborated by: requirements and traceability

### PR-070: The helper saves a session record before it checks the permission

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §A session start`, step 3: the helper takes the lock, "and then reads the permission", and no session has a record
- Finding: In the order `plan.md` gives, a start after `off`, or in a clone with only a copied marker, still writes a session ID and folder path to the private folder.
- Why it matters: No message text is written, but the user turned copying off or never turned it on here. The extra file could also make that session look recorded while copying was on.
- Suggested response: Fixed by the new order.
- Corroborated by: security and trust boundaries

### PR-071: Saving the clone's other conversations widens the gap before the deletion

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `spec.md` FR-012: a removal saves the conversations of its own worktree only, and O29 and C36 are withdrawn
- Finding: This work runs inside the removal hook, before the worktree is deleted. A large backlog can put minutes between the last activity check and the deletion.
- Why it matters: The accepted gap was a short moment. With a backlog, a session inside the worktree has much longer to resume unnoticed, and `wfctl cleanup` can report that the removal didn't finish.
- Suggested response: Fixed by removing the step.
- Corroborated by: risk and recovery

### PR-072: Nothing says when a session record with no conversation ends

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Reassessment`: the record for each session is gone, so none has to end
- Finding: If wfctl never found the conversation, there's no last message time to count from, so the session never expires. The files also don't say whether `sessions/<cli>-<session>.json`, with its folder path, is deleted once a session does expire.
- Why it matters: After `off`, one such session keeps the marker and the removal check in place with no end date.
- Suggested response: Fixed by that section.
- Corroborated by: adversarial implementation

### PR-073: Two proposed design records still describe the earlier rules

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - Both design records were rewritten for the smaller scope: `1400-one-reader-per-cli.md §Verification` and `1400-copy-keeps-raw-lines.md §Decision`, item 1, match `spec.md` FR-011 and FR-031
- Finding: The first record's check contradicts FR-031 for a session recorded while copying was on. The second record's rule would include messages written while copying was off.
- Why it matters: An implementer who builds or tests from these records would get the earlier behavior. Both have to be accepted before the PR opens.
- Suggested response: Fixed in both records.
- Corroborated by: architecture and boundaries

### PR-074: `off` has no result for a failure

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/cli.md §Commands`: the Exit 1 cell for `off` is empty
  - `data-model.md §Files`: `off` writes `permission.json`, which can be unreadable or on a full disk
  - Now: `contracts/cli.md §Commands`: `off` exits 1 when "The change couldn't be saved"
- Finding: The contract doesn't say what `off` prints or returns when it can't close the period.
- Why it matters: A user who asked wfctl to stop copying could see success while copying continues.
- Suggested response: Fixed by that row and C27.
- Corroborated by: security and trust boundaries

### PR-075: An accepted loss has no limit on later messages

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `spec.md` FR-028: an accepted loss covers each named session "as it was at that moment". C37 has one that changes after the yes
- Finding: If the removal doesn't finish and the named session is resumed, its new messages are covered by the earlier yes. The same yes also covers its own branch's removal and the state deletion check later.
- Why it matters: The user agreed to lose the conversation as it was. Messages written days later would be lost with a warning and no question.
- Suggested response: Fixed by FR-028 and C37.
- Corroborated by: security and trust boundaries

### PR-076: A copy can be deleted before wfctl reads the message that restarts its clock

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `data-model.md §Expiry` keeps an overdue copy while its original has a recent change that isn't saved, and `research.md` R17 looks again after saving. C93 checks it. What counts as a new message is still unclear, which PR-090 and PR-101 cover
- Finding: As first reported: Carried from TR-046. The record's last message time is as old as the last run. A session resumed on day 85 whose next run is on day 91 is deleted first and read afterward.
- Why it matters: The deletion sets `copy_after` to the old last message, so the earlier messages can't be saved again. The evidence is lost early for good. The Reassessment's "no copy was deleted early" doesn't hold for this order.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review, adversarial implementation

### PR-077: A resumed or held session past its expiry has no clear protection

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §Reassessment`: the definition of a protected session is gone. Saving reads only message times (`data-model.md §Save`), and C25 saves a resumed session's new messages
- Finding: As first reported: Carried from TR-047. No source says when `Expired on` stops applying, or whether a held session past its date counts as expired.
- Why it matters: Code that reads `Expired on`, or the date alone, as "not covered" never saves the resumed session's new messages, and a removal deletes them without a stop.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review, adversarial implementation
- Repeats: PR-066 (which sessions are protected)

### PR-078: After a restore, sessions that already have copies stop meeting the definition

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `data-model.md §Expiry` works from the copy itself, so a restore can't make wfctl stop expiring it. C90 checks that copies still read as saved and expire on their dates
- Finding: As first reported: Carried from TR-048. No message in such a copy is allowed, so the one definition says the session isn't covered, and the table says it is.
- Why it matters: The list could show these sessions as left out, and an expiry that goes through covered sessions would never delete their private copies.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review, adversarial implementation
- Repeats: PR-066 (which sessions are protected)

### PR-079: Two rules disagree about a session started after `off` that wfctl can't find

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `spec.md` FR-025 and FR-041: a removal stops for any conversation inside the worktree, and folders are recorded with copying on or off. C92 has a session started after `off`
- Finding: As first reported: Carried from TR-049. After `off`, a session uses a `CLAUDE_CONFIG_DIR` inside a new worktree, and the removal runs from a shell without the variable. Both rules apply.
- Why it matters: The removal would stop for a session nobody permitted wfctl to copy, and ask the user to turn copying on or accept a loss.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review, adversarial implementation
- Repeats: PR-066 (which sessions are protected)

### PR-080: A removal needs `settings.json` and `places.json`, and the table says it goes on as usual

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `data-model.md §Removal check` "reads neither the permission nor the number of days", and `places.json` is gone. An unreadable folder list stops the removal
- Finding: As first reported: Carried from TR-050. The Reassessment's claim holds for the permission, a session's record, and the event log, and not for these two files.
- Why it matters: With 180 days set and `settings.json` damaged, a fallback to 90 reads a 100-day-old conversation inside the worktree as expired, and the removal deletes the last copy. With `places.json` damaged, another branch's conversation inside the worktree isn't found, and it's deleted with no warning.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review, adversarial implementation
- Repeats: PR-068 (a file wfctl can't read)

### PR-081: C76 makes a missing event log refuse, and the data model doesn't

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C76 limits its missing rows to `permission.json` and `settings.json`, and says nothing stops for a missing event log or one damaged line
- Finding: As first reported: Carried from TR-051. The case and the data model give different results for a missing log, and no case covers one damaged line.
- Why it matters: A test written from C76 would stop the removal of every worktree where `wfctl start` never ran, with no session to name in `accept-loss`. The documented restore would stop working too.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: the testing review, adversarial implementation
- Repeats: PR-068 (a file wfctl can't read)

### PR-082: A hold, an accepted loss, or `off` can be lost to a run that's already going

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md` R11: `on`, `off`, and `accept-loss` take the lock, and each command reads the permission after it has it. C77 runs `off` during a save
- Finding: As first reported: A run reads a session's record, saves the conversation, and writes the record back. If `hold` writes in between, the run's older record replaces it. In the same way, `off` can report success while a long `save` goes on with the open period it read earlier.
- Why it matters: The user sees that the hold was saved, and the next expiry deletes the copy. Messages written after `off` could also be copied, which FR-022 rules out. A `save` has no time limit, so the gap can last minutes.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: architecture and boundaries, risk and recovery
- Repeats: PR-063 (what a held lock does)

### PR-083: A session Git can't place has two answers, and the first one is permanent

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md` R5: "Only an answer from Git is remembered", and `spec.md` FR-025 leaves ownership out of the removal check. C71 and C82 check both
- Finding: As first reported: The Decision's last sentence covers every condition, so it contradicts the exception for ownership. Also, if Git fails or times out at the first look at a session no start recorded, the Unknown is saved and never checked again.
- Why it matters: Following the Decision, a removal stops for another repository's session, which C82 expects only to warn. Following "decided once", one failed Git call leaves this clone's session unsaved for good.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: requirements and traceability, architecture and boundaries
- Repeats: PR-060 (which clone a session belongs to)

### PR-084: `accept-loss` can't work from inside the session it names

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `design.md §Removing a worktree`: the stop says to "end those sessions and run this from another terminal"
- Finding: As first reported: If the session that runs `accept-loss` is the one kept inside the worktree, the command's own result is a newer message. The next removal stops again, however many times the user agrees.
- Why it matters: The user follows the printed instruction and gets the same stop. Ending the session and retrying does work, but the message doesn't say so.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: adversarial implementation

### PR-085: A clone that moved warns at every session start, and only turning copying on stops it

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/cli.md §Commands`, item 8: `off` writes a permission with no open period, "so the warning at each session start ends". C78 checks it
- Finding: As first reported: A user who moved a clone to another disk, or deleted the private folder to remove the copies, and doesn't want copying again has no command that ends the line. The Reassessment's list of costs leaves this out.
- Why it matters: The only fix wfctl offers is to turn on the copying the user doesn't want, and then turn it off.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: scope and simplicity

### PR-086: A fork can match more than one expired session, and the rule names only one

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `research.md` R16: nothing recognizes a fork, and each old message is skipped by its own time. C25 has a fork of a fork
- Finding: As first reported: If a session and its fork have both expired, with different cutoffs, a new fork of the fork matches both. No source says which cutoff applies.
- Why it matters: Code that takes the first match can bring back messages that expired with the first fork.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: adversarial implementation

### PR-087: Ending the helper can leave a half-written record or a mixed copy

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `data-model.md §Files` and `§Copy`: each file is renamed into place, and `copy.json` names the version that counts. C15 checks it. PR-089 covers what an interrupted save leaves behind
- Finding: As first reported: No source says how a session's record is written, or in what order the parts of a copy are replaced. With a backlog, every session start ends a helper partway.
- Why it matters: A half-written record blocks that session's expiry and state deletion until the user runs `hold` or `accept-loss`. A new conversation file beside an old `copy.json` fails its hash, so a good copy reads as damaged.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: risk and recovery

### PR-088: `plan.md` says the state deletion check saves, and the contract says it only checks

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §Deferred`: the state deletion check moved to a later delivery
- Finding: As first reported: If the check saved first, a grown original would pass, and O32 would fail.
- Why it matters: #932 would build its cleanup on one of two behaviors.
- Suggested response: Fixed by the text named under Evidence.
- Corroborated by: requirements and traceability

### PR-089: An interrupted save can leave message text that nothing deletes

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Obligations` O77 and §Cases C15: a leftover version folder "is removed by the next save"
  - `data-model.md §Copy`: "the next save deletes it". `§Expiry` deletes only a copy whose last message is overdue
  - `spec.md` FR-019: "Expiry MUST delete the copy and its tool results"
- Finding: Carried from TR-052. No source or case removes the folder when that session is never saved again. Caused by the last round: yes. Version folders came with the fix for PR-087.
- Why it matters: Ending the helper partway is normal with a backlog. If the user then runs `off`, or the CLI deletes the original, the raw messages stay on the disk for good while the list says expired or shows nothing.
- Suggested response: Have every run delete, under the lock, any version folder that `copy.json` doesn't name, whether or not copying is on. Add the rows TR-052 lists to C24 or C72.
- Corroborated by: the testing review, risk and recovery
- Repeats: PR-087 (what an interrupted save leaves)

### PR-090: After `off`, one source keeps a copy with unsaved changes and another deletes it

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md` FR-018: if the change isn't saved, "the copy MUST stay until it has", with no exception. `conversation-copies-need-permission.md`, Consequence 4, says the same
  - `data-model.md §Expiry` gives the exception only "If copying is on"
  - `test-plan.md §Cases` C93 lists "a changed original with copying off" with no result
- Finding: Carried from TR-053. The sources disagree about a session resumed before `off` and never saved again. Caused by the last round: yes, by the fix for PR-076.
- Why it matters: One reading deletes evidence early, and the other keeps private text longer than the user was told. A test written from either one passes.
- Suggested response: Make FR-018 and the record say what `data-model.md` says, since nothing can save the change after `off`, and give C93's row its result. Decides: maintainer. PR-101 needs the same sentence.
- Corroborated by: the testing review, requirements and traceability
- Repeats: PR-076 (what restarts a copy's clock)

### PR-091: A relative or cut-off line in the folder list lets a removal go ahead

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `data-model.md §Files`: the list holds "one path per line"
  - `research.md` R6: "A line that names a missing folder is ignored"
  - `test-plan.md §Cases` C53, C75, C76, and C92 have no relative value and no cut-off line
- Finding: Carried from TR-054. No source says that wfctl writes the full path, or that a line that isn't one counts as a list it can't read. Caused by the last round: yes. The list is new.
- Why it matters: With `CLAUDE_CONFIG_DIR=.claude-home`, a removal run from another folder ignores the line and deletes the conversation with no stop.
- Suggested response: Write the full path, resolved from the folder the session started in. Treat a line that isn't a full path as a list wfctl can't read. Add both rows to C76 and C92.
- Corroborated by: the testing review, adversarial implementation
- Repeats: PR-002 (which configuration folder a removal uses)

### PR-092: `save` and `list` have no settled result when wfctl can't read its files

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases` C76 runs neither command
  - `spec.md` FR-048: listing "MUST go on"
  - `contracts/cli.md §Commands`: `list` exits 0 "Always", and exits 1 when "The saved data can't be read". `save` exits 0 when "Nothing is left unsaved"
- Finding: Carried from TR-055. The contract gives `list` two answers and gives `save` none for a run that may not save. Caused by the last round: partly.
- Why it matters: With a damaged `settings.json`, `save` can copy nothing and exit 0, which reads as saved.
- Suggested response: Say that `save` exits 1 and names the file, and which data makes `list` exit 1. Add both commands to each row of C76.
- Corroborated by: the testing review
- Repeats: PR-081 (a file wfctl can't read)

### PR-093: No case removes a worktree in a clone that moved

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases` C78 runs a session start, `off`, and expiry for a moved clone, and no removal
  - `data-model.md §Removal check`: "The check runs only if the marker exists". It doesn't say what a marker with another clone's ID means
  - `spec.md` FR-025: a stop doesn't depend on "whether copying is on now"
- Finding: Carried from TR-056. The session start reads that marker as "copying is off here", and the removal could read it as never turned on. Caused by the last round: partly. The gap was there, and the location-only rule makes it a contradiction.
- Why it matters: In a clone the user moved, a removal could delete a conversation inside the worktree with no stop.
- Suggested response: Say that any marker counts for the removal check, whatever ID it holds, and add the removal to C78. PR-100 covers the folder list in the same clone.
- Corroborated by: the testing review
- Repeats: PR-085 (a clone that moved)

### PR-094: The reused removal tests don't show that a clone with copying never on is unchanged

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Obligations` O33 reuses `tests/test_worktree_remove.py`, which has no conversation and no recorded CLI
  - `spec.md` FR-031: the removal "MUST behave as it does today"
  - `spec.md` FR-040: a Bob Shell or unsupported session "MUST print one warning line", with no exception
- Finding: Carried from TR-057. FR-040 has no limit to clones where copying was turned on, and no case checks one where it wasn't. Caused by the last round: yes. Session starts now record the CLI and the folder with copying never on.
- Why it matters: A hook that reads those records without the marker would warn or stop in every repository that never turned copying on.
- Suggested response: Limit FR-040 to a clone where copying was turned on, and add the case TR-057 describes.
- Corroborated by: the testing review

### PR-095: Restoring the number of days after `off` turns copying on again

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `data-model.md §A file wfctl can't read`: the only restore is `on --days N`, and `on` "opens a period"
  - `test-plan.md §Cases` C90 doesn't say whether copying was on before
  - `spec.md` FR-022 and FR-048
- Finding: Carried from TR-058. A user who turned copying off has to turn it on so the old copies can expire, and nothing tells them to run `off` again. Caused by the last round: partly.
- Why it matters: Copying is left on for someone who had turned it off.
- Suggested response: Have the message say to run `off` afterward, and add the row to C90.
- Corroborated by: the testing review
- Repeats: PR-081 (a file wfctl can't read)

### PR-096: A stop has no text for the copy's date when the number of days can't be read

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md` FR-027: the stop says "whether wfctl has a complete copy and until when"
  - `design.md §When wfctl can't read its own files`: a removal "reads neither file"
  - `test-plan.md §Cases` C76 doesn't say that the conversation has a copy
- Finding: Carried from TR-059. The date needs the number of days. Caused by the last round: yes.
- Why it matters: Code that fails while working out the date could reach the hook's error path.
- Suggested response: Say what the stop prints instead, and give C76's conversation a complete copy.
- Corroborated by: the testing review
- Repeats: PR-081 (a file wfctl can't read)

### PR-097: C71 gives no result for this clone's session at a path another repository now uses

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases` C71 lists "a recorded session of this clone at the same path"
  - `spec.md` FR-015 lets a recorded session count only "If the folder is gone"
  - `research.md` R5: an answer from Git is remembered
- Finding: Carried from TR-060. The folder exists and Git names another repository. Caused by the last round: partly.
- Why it matters: The test's author has to guess whether the session is saved or Unknown.
- Suggested response: State the result for a session an earlier run matched, and for one only recorded at a session start.
- Corroborated by: the testing review
- Repeats: PR-083 (which clone a session belongs to)

### PR-098: C93 describes a whole run and O18 is at the unit level

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Obligations` O18 and §Cases C93
  - `research.md` R17 gives the order the case depends on
- Finding: Carried from TR-061. Caused by the last round: yes.
- Why it matters: A unit test of the expiry rule passes while the run calls the parts in an order that deletes the copy first.
- Suggested response: Give O18 the level integration for C93, and keep C23 at unit.
- Corroborated by: the testing review

### PR-099: The spec folder's exceptions still name four commands

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Obligations` O5 names two
  - `exceptions/install-and-drift/boundary.md` and `exceptions/worktree-guard/boundary.md` say four, as TR-062 quotes them
- Finding: Carried from TR-062. Caused by the last round: yes.
- Why it matters: The PR body carries those reasons, so a reviewer would look for two commands that don't exist.
- Suggested response: Record both reasons again with two commands.
- Corroborated by: the testing review

### PR-100: A recorded folder goes stale when its clone or worktree moves, and the removal ignores it

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `data-model.md §Files`: the folder list holds paths, and `§Removal check` looks only in the default folder, the one `CLAUDE_CONFIG_DIR` names now, and the listed ones
  - `research.md` R6: "A line that names a missing folder is ignored"
  - `research.md` R12: a clone can be renamed or moved to another disk
  - `spec.md` SC-003 allows two exceptions: a message written after the last check, and "a folder no session start recorded"
- Finding: A session start recorded a folder inside a worktree. The user then renames the clone's folder with its worktrees in it, or runs `git worktree move`. The list still holds the old path, so a removal from a shell without the variable ignores the line and deletes the conversation. Caused by the last round: yes. The path list replaced the start record.
- Why it matters: The conversation is lost with no question, and it isn't one of the two accepted limits, since this folder was recorded. It takes an uncommon setup and a move with no session start afterward.
- Suggested response: For a folder inside a worktree, also record its path relative to that worktree, and check that path in the worktree being removed. Ignoring a missing line has to stay, since a folder the user moved out leaves one. Add a rename and a worktree move to C92. Or name this as a third accepted limit in the record.
- Corroborated by: adversarial implementation, risk and recovery
- Repeats: PR-002 (which configuration folder a removal uses)

### PR-101: A message wfctl doesn't copy never restarts the clock, and FR-018 says it does

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md` FR-018: a copy expires the set number of days "after the session's last message. A new message restarts the count"
  - `spec.md` FR-048: a restore "MUST NOT delete a copy early"
  - `data-model.md §Expiry`: "when its last message is older than `days`", which is the copy's last message
  - `data-model.md §A file wfctl can't read`: a restore sets `not_before` to now, and copies "keep their dates"
  - `test-plan.md §Cases` C90 and C93 don't have a newer message that may not be copied
- Finding: With copying on, a save can read a changed original and add nothing, because the new message was written while copying was off, is before `not_before`, or can't be read. The change then counts as saved, and the copy expires by its older last message. For example, a copy ends on day 0, the session is resumed on day 80 while `settings.json` is damaged, and the user restores it on day 85. The copy is deleted on day 91, 11 days after the session's last message. Caused by the last round: yes, by the restore rule and the fix for PR-076.
- Why it matters: By FR-018 the evidence is deleted early, and by `data-model.md` it's on time. The list shows a date the requirement doesn't give. The model checks early deletion only against messages wfctl may copy, so it can't show this.
- Suggested response: Choose one clock and state it in FR-018, the record, and `data-model.md`. "The last message in the copy" is the simplest, since the copy alone answers it. Add the row to C93. This is the same sentence PR-090 needs.
- Corroborated by: requirements and traceability, adversarial implementation
- Repeats: PR-076 (what restarts a copy's clock)

### PR-102: Moving the folder out, as the stop says, takes its conversations out of wfctl's view

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `design.md §Removing a worktree`: "To keep them, move this folder out of the worktree and retry"
  - `research.md` R5: wfctl looks in the default folder, the one the variable names now, and the listed ones. R6 adds a folder only at a session start or `on`
  - `spec.md` SC-006: a conversation left unsaved by a removal "is saved later without starting a session"
  - `test-plan.md §Cases` C32 and C92 check only that the removal continues
- Finding: After the move, the list still names the old path, and nothing records the new one. The retry finds no conversation, so it saves nothing and prints no warning, and `wfctl conversations save` doesn't find it either. Caused by the last round: yes. Moving the folder is now one of the two ways past every stop.
- Why it matters: The user chose to keep the conversation. Any part that wasn't copied is never saved unless a later session starts with the variable set to the new path. The list says the original is gone, which is false. The file itself isn't deleted by wfctl.
- Suggested response: Have the stop say to set `CLAUDE_CONFIG_DIR` to the new folder for the retry, and have `save` and the removal's save record that folder as `on` does. Add a conversation with no complete copy to C32, and check that `save` finishes it.
- Corroborated by: requirements and traceability, risk and recovery

### PR-103: The reassessment for the PR-004 family is under another heading

- Priority: MAJOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - PR-004, PR-060, and PR-083 are one `Repeats` family, and all three are now fixed
  - `plan.md §Reassessment` has the five answers and a choice under `### PR-083`, and no subsection headed `### PR-004`
- Finding: The review method asks for a subsection headed with the first ID in the family, and grades a missing one as MAJOR. The answers are there, so only the heading is wrong. Caused by the last round: yes.
- Why it matters: A reader who looks up the family by its first ID finds no reassessment. The design isn't affected.
- Suggested response: Rename the heading to `### PR-004`, and keep "Round: 003, after PR-083" under it.
- Corroborated by: architecture and boundaries

### PR-104: The rule for which files a save opens leaves out a failed save and a damaged copy

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `research.md` R2: the helper compares each file with `seen.json` and "opens only the ones that changed"
  - `data-model.md §The cache`: `seen.json` holds what the last look found, whether or not the save worked
  - `data-model.md §Copy`: if a copy is damaged, "the next save builds a new version"
- Finding: Read literally, a conversation that was read and then failed to save, for example with a full disk, is unchanged at the next start and is never opened again. The same goes for a damaged copy with an unchanged original. Caused by the last round: yes, since the cache came back as its own file.
- Why it matters: The conversation would wait until the CLI deletes it. C56 and C94 should catch this, so it's the rule that's incomplete.
- Suggested response: Say that a save also opens a file whose last save didn't finish or whose copy is damaged.
- Corroborated by: adversarial implementation

### PR-105: R5 says wfctl opens no other project's folder, and the removal check has to look there

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `research.md` R5: it reads the log folders named after this clone's worktrees and "opens no other project's folder". `design.md §Boundaries and Ownership` says the same
  - `spec.md` FR-025 and `test-plan.md §Cases` C82: a conversation from another repository stops the removal too
  - `contracts/readers-and-policy.md §Reader`: one question lists the main conversations in a folder, with no limit by project
- Finding: Saving needs the narrow search, and the removal check needs every project's folder inside the worktree. No source says that the two differ. Caused by the last round: partly.
- Why it matters: Code that shares R5's search deletes another repository's conversation with no stop. C82 should catch it.
- Suggested response: Say in R5 that the limit is for saving and listing, and that the removal check lists file names in every project's folder without opening a file.
- Corroborated by: architecture and boundaries

### PR-106: A listed folder on a disk that doesn't answer holds up every run and removal

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `research.md` R4: `trying` is written "Before wfctl opens a conversation", so listing a folder isn't covered
  - `research.md` R11: `save` and a removal have no time limit, so a read that never returns makes them wait
  - `research.md` R6: a folder stays in the list after its first use, and `data-model.md` gives a restore only for a list wfctl can't read
- Finding: If a listed folder is on a network disk that stopped responding, each session start runs out of time before it saves anything, and each removal waits with no message. Caused by the last round: partly. Earlier versions also remembered folders.
- Why it matters: The user isn't told which folder it is, or that removing its line gets past it. The start still returns within 2 seconds, and nothing is deleted.
- Suggested response: Write the folder's name to `trying` as well, and have a removal and `save` name a folder that hasn't answered after a few seconds, with the list file to edit.
- Corroborated by: risk and recovery
- Repeats: PR-065 (a read that never returns)

### PR-107: A renamed clone gets the message for a damaged file

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `contracts/cli.md §wfctl start`: "this clone was moved, renamed, or copied" is printed when the marker holds another clone's ID
  - `wfctl/core/_private.py`, `checkout_id`: the ID is a stored value and the Git folder's inode, so a rename on the same disk keeps it. `private_dir` uses the project name, which changes
  - `data-model.md §A file wfctl can't read`: a permission that's missing "when the marker holds this clone's ID" is treated as one wfctl can't read
- Finding: After a rename, the marker still matches and the new private folder has no permission, so the session start says wfctl can't read it. Caused by the last round: partly.
- Why it matters: The user looks for a damaged file that doesn't exist, and isn't told that the earlier copies stay under the old name and still expire. Nothing is copied or deleted wrongly.
- Suggested response: When the private folder has no files for this clone, print the "moved, renamed, or copied" line. Add a renamed clone's session start to C78.
- Corroborated by: adversarial implementation
- Repeats: PR-085 (a clone that moved)

### PR-108: Nothing says when the files #1404 keeps are deleted

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: open
- Evidence:
  - `plan.md §Conversation files in the worktree`: #1404 owns that step, and `on` waits for it
  - #1404, §Goal and §Scope: a conversation file from a removed worktree goes to "a place on the machine that keeps these files and is never pushed", with no expiry
  - `design.md §Turning it on`: "each copy is deleted 90 days after the session's last message"
  - `contracts/readers-and-policy.md §Removal check`: after an accepted loss, the removal "Warns that the conversation is lost"
- Finding: If the conversation is untracked in the worktree and the user accepts its loss, #1404 still keeps the file, and no source gives it an end date. Caused by the last round: no. It comes from how the two issues fit together.
- Why it matters: Private text could stay past the date `on` gave, after a message that said it was lost.
- Suggested response: Agree with #1404 on an end date for those files, or have `on` and the warning say they're kept separately. Settle it before `on` ships.
- Corroborated by: security and trust boundaries

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §Permission | covered |
| FR-002 | data-model.md §Permission | covered |
| FR-003 | research.md R7 | covered |
| FR-004 | data-model.md §Permission | covered |
| FR-005 | research.md R9, plan.md §Permission | covered |
| FR-006 | research.md R7 | covered |
| FR-007 | design.md §Turning it on | PR-108 |
| FR-008 | data-model.md §Number of days | covered |
| FR-009 | research.md R5 | PR-102, PR-104 |
| FR-010 | research.md R3 | covered |
| FR-011 | data-model.md §Save | covered |
| FR-012 | contracts/readers-and-policy.md §What the package offers | PR-102 |
| FR-013 | data-model.md §Copy | PR-089 |
| FR-014 | contracts/cli.md §wfctl start | covered |
| FR-015 | research.md R5 | PR-097 |
| FR-016 | data-model.md §Files, plan.md §Conversation files in the worktree | covered, with #1404 |
| FR-017 | data-model.md §Session states | covered |
| FR-018 | data-model.md §Expiry | PR-090, PR-098, PR-101 |
| FR-019 | data-model.md §Expiry | PR-089 |
| FR-020 | research.md R16 | covered |
| FR-021 | no technical action: deferred | settled by the maintainer |
| FR-022 | data-model.md §Permission | PR-089, PR-095 |
| FR-023 | no technical action: copies are apart from findings and measurements | covered |
| FR-024 | contracts/cli.md §wfctl hook worktree-remove | PR-102 |
| FR-025 | data-model.md §Removal check | PR-091, PR-093, PR-100, PR-105 |
| FR-026 | contracts/cli.md §wfctl hook worktree-remove | PR-102 |
| FR-027 | contracts/readers-and-policy.md §Removal check | PR-091, PR-096 |
| FR-028 | data-model.md §Files | covered |
| FR-029 | design.md §Removing a worktree | covered |
| FR-030 | no technical action: deferred | settled by the maintainer |
| FR-031 | data-model.md §Removal check | PR-094 |
| FR-032 | data-model.md §Session states | PR-102 |
| FR-033 | data-model.md §Files | covered |
| FR-034 | contracts/cli.md §Commands | covered |
| FR-035 | plan.md §Source Code | covered |
| FR-036 | contracts/readers-and-policy.md §Reader | covered |
| FR-037 to FR-039 | no technical action: deferred | settled by the maintainer |
| FR-040 | contracts/readers-and-policy.md §Removal check | PR-094 |
| FR-041 | research.md R6 | PR-091, PR-100 |
| FR-042 | research.md R1 and R2 | covered |
| FR-043 | contracts/cli.md §wfctl start | covered |
| FR-044 | research.md R4 | PR-104, PR-106 |
| FR-045 | contracts/readers-and-policy.md §What the package offers | PR-106 |
| FR-046 | research.md R5, contracts/cli.md §Commands | covered |
| FR-047 | no technical action: deferred | settled by the maintainer |
| FR-048 | data-model.md §A file wfctl can't read | PR-092, PR-095, PR-096, PR-101 |
| SC-001 | data-model.md §Permission | covered |
| SC-002 | research.md R3 | covered |
| SC-003 | data-model.md §Removal check | PR-091, PR-093, PR-100 |
| SC-004 | contracts/readers-and-policy.md §Removal check | covered |
| SC-005 | data-model.md §Copy | covered |
| SC-006 | contracts/cli.md §Commands | PR-102 |
| SC-007 | data-model.md §Files, plan.md §Conversation files in the worktree | covered, with #1404 |
| SC-008 | plan.md §Structure Decision | covered |
| SC-009 | research.md R1, test-plan.md C61 | covered |
| SC-010 | contracts/cli.md §wfctl start | PR-104 |

## Assumptions challenged

- A recorded folder path stays right until the removal. Unstated, and PR-091 and PR-100 each give a case where it doesn't.
- "Copies already made keep their dates" is the same as not deleting a copy early. It isn't when the session went on after its last copied message (PR-101).
- "It deleted no copy early", from `model/model4.py`. The model compares only messages wfctl may copy, and it has no version folders, folder paths, or moved clones. It can't show PR-089, PR-091, PR-093, PR-100, or PR-101. `research.md` R17 does say that it assumes wfctl finds every folder.
- `on` writes the permission, the number of days, the marker, and the folder list, and no source gives the order. If it stops after the permission and before the marker, copying is on and a removal doesn't check. Writing the marker first avoids that, since a missing permission is already handled. This review didn't file it, since `on` hasn't reported success at that point.
- A clone that was deleted while its permission was damaged keeps its copies for good, since `research.md` R12 leaves such a clone alone. This review didn't file it, since it takes both at once.
- A fork keeps message IDs and times, and a line names its tool result file. Explicit in `plan.md §Before implementation`, and not verified. C46 comes before the code that relies on them.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- Saving, expiry, and the removal check each have one short rule, and none of them reads another's result.
- Skipping a message by its own time replaced the record of expired sessions, the fork rules, and the cutoffs, and it still keeps expired messages out.
- The removal check reads no message and neither settings file, so damage to those files can't change its answer.
- Every command that writes takes one lock and reads the permission after it has it.
- `copy.json` is replaced last, so an interrupted save never harms the last good copy.
- `plan.md §Complexity Tracking` gives a reason and a declined alternative for each addition. The scope lens found no component without a justification.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.
