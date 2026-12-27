# Implementation Plan: Preserve agent conversations

**Branch**: `1400-preserve-conversations` | **Date**: 2026-12-26 | **Spec**: [spec.md](spec.md)
**Input**: `spec.md`, `design.md`, and the records listed under Design records

## Summary

The goal is to find what slows our engineering workflows down, repeats work, or needs the maintainer too often, and to improve it without lowering quality. Saved conversations are the evidence for that.

The user turns copying on once for a clone. From then on, wfctl saves each Claude Code conversation to a private folder on the same machine, deletes each copy 90 days after the session's last message, and stops a worktree removal that would delete a conversation kept inside the worktree.

This is the smaller first delivery the maintainer approved on 2026-12-26 (`scope-reassessment.md`). Saving, expiry, and the removal check are three separate parts, and no session has a record they share. Holds, a check before a state deletion, and finding out whether a session is open wait for a later delivery.

The work adds one package, `wfctl/evidence/_conversations/`. It connects to three places that exist today: `wfctl start`, the worktree removal hook, and the table of commands the user approves. Saving at a session start runs in a helper process that wfctl ends in time to keep the added wait under 2 seconds. Bob Shell sessions are recorded, listed as Unknown, and only warn at a removal. Saving them is the next delivery after this one.

This plan covers one machine. #1406 covers copying off it.

## Technical Context

**Language/Version**: Python 3.11 and later
**Primary Dependencies**: No new ones. `typer` and `rich` for the commands, and the standard library for the rest
**Storage**: Files in `$XDG_STATE_HOME/wfctl-private/<project>/.conversations/<clone ID>/` (`data-model.md`)
**Testing**: `uv run pytest -q -n 4`, `uv run ruff check wfctl/ tests/ live_scenarios/`, `uv run mypy`, and the import check
**Target Platform**: Linux and macOS
**Project Type**: CLI
**Performance Goals**: The least added time that does the work. A session start with nothing new opens no conversation file, and if copying was never turned on, it checks for one file
**Constraints**: At most 2 seconds added to a session start, even when a read never returns. No limit on a removal or the save command. No message text outside the private folder. Tests use synthetic conversations only
**Scale/Scope**: Designed for up to 1,000 conversations in each clone, a few gigabytes in total, with single files up to 60 MB. Two CLIs, six commands

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

The repository has no constitution, so these gates come from `AGENTS.md` and the accepted records.

- [x] Validation plan exists: `test-plan.md` names the cases, and the checks are the test suite, `ruff`, `mypy`, the import check, and the release note check.
- [x] Complexity is justified: the helper process and the reader table each have a reason under Complexity Tracking. There are no new dependencies.
- [x] Ownership is stated: see Ownership below.
- [x] Imports follow the Context Map (`contexts-are-packages`): the new code is in `evidence` and imports only `core`. `cli.py` connects it. No new arrow and no new baseline line.
- [x] A failing test comes before the code that changes behavior (`testing-policy`).
- [x] Committed hooks name no agent (`no-hardcoded-agent`): the CLI's name comes from `WFCTL_AGENT`.
- [x] The approved commands follow `prompt-approves-person-commands`.

Checked again after Phase 1, with the same result.

### Ownership

| Fact | Who decides or computes it | Why not the other side |
| --- | --- | --- |
| Whether wfctl may copy | The user | wfctl can't tell how private a conversation is |
| Whether a copy has expired | wfctl | The agent would be deleting evidence about its own work |
| Where a conversation is | The CLI, through its reader | Each CLI chooses its own folder |
| Whether a removal would delete a conversation | wfctl's one check | An agent that wants the worktree gone shouldn't judge what goes with it |
| Whether a conversation is worth losing | The user | wfctl can't tell which ones matter |

## Design records

- `docs/architecture/design/1400-copy-keeps-raw-lines.md` (proposed)
- `docs/architecture/design/1400-one-reader-per-cli.md` (proposed)

The accepted records that shape this plan are `conversation-copies-need-permission`, `removal-keeps-last-evidence`, `prompt-approves-person-commands`, `contexts-are-packages`, `agent-facts-stay-per-context`, `session-identity-from-named-agent`, and `review-reports-stay-local`. The plan changes two of them. `removal-keeps-last-evidence` and `conversation-copies-need-permission` were amended and accepted on 2026-12-26. The smaller scope amends both again, and those amendments wait for the maintainer.

## How each part works

### A session start

1. `wfctl start` does what it does today. It then records the CLI in the event log and, if `CLAUDE_CONFIG_DIR` names a folder, adds that folder to the clone's list, before the helper starts and outside its limit and lock (`research.md` R6).
2. It checks for the marker in the clone's Git folder. With no marker, it returns.
3. It starts the helper, which takes the lock and then reads the permission and the number of days. The helper deletes overdue copies, saves the changed conversations, oldest first, and looks for overdue copies once more (`research.md` R17). A conversation an earlier run didn't finish goes last (R4). With copying off, it only deletes overdue copies.
4. The helper reports how many are waiting before it saves anything, and again after each one. The last number is still known if it's ended early.
5. The helper takes no new work after 1.5 seconds. At 1.8 seconds, `wfctl start` ends it, prints one line if there's something to say, and returns without waiting for the helper to exit.

An interrupted save leaves only a version folder nothing names, which the next save removes. The last good copy isn't touched.

`start_cmd` returns from several places, so the saving goes in one wrapper around it instead of at each return.

One risk remains. If the CLI deletes a conversation while it's still waiting, the unsaved part is lost. Saving the oldest first makes that less likely, and the line at each session start keeps it visible.

### Saving and expiry

Each part has one rule, and `data-model.md` states both:

1. **Saving** copies a message that was written while copying was on and is no older than the number of days. It never deletes a copy.
2. **Expiry** deletes a copy whose last message is older than the number of days. It waits if the original changed recently and the change isn't saved yet, since a new message may have restarted the clock.

Both are pure functions over times, so one table of tests covers each. If wfctl can't read the permission or the number of days, neither one runs until the user restores the file.

### A worktree removal

With copying on, the hook first saves the worktree's conversations, and a failure there only warns. It then runs the removal check, which doesn't use the result of the save. The check stops the removal for each main conversation file inside the worktree with no accepted loss. It reads no message, no permission, and no number of days, so it gives the same answer after `off` and when one of those files is damaged.

The check runs after the hook's existing checks and before the hook writes anything. `contracts/cli.md` gives the order. Two parts of today's hook need care, as `research.md` R8 explains:

1. The hook lets a removal continue after an error it didn't expect. That path runs the conversation check too.
2. The "Remove anyway" line would skip `accept-loss`. The hook prints `accept-loss` when a conversation stops the removal. If an existing check stops it first, no conversation was checked, and the line says so.

### Conversation files in the worktree

The removal hook already copies untracked files to the state folder, which can be pushed. If `CLAUDE_CONFIG_DIR` is inside the worktree and Git doesn't ignore it, that includes the raw conversation, with or without this delivery. It can happen here once the user accepts the loss and the removal goes ahead. #1404 owns that step, for exports and for the CLI's own files. #1400 adds no second filter. `on` doesn't ship until #1404 has, and C20 checks both together.

### Permission

`PROMPTED` in `wfctl/evidence/_prompted.py` gets two rows, and `_PERSON_COMMANDS` in `wfctl/_review_gate.py` gets two entries: `on` and `accept-loss`. The ask rules, the Codex rules, and the guard follow them. A repository that already has a settings file gets the new rules when the user approves the change through `install-skills`. Until then, `doctor` reports them as missing, and the two commands refuse to run.

`wfctl start` and the other person-only commands must keep working without the new rules. Today, `_refuse_unprotected` checks every ask rule, so two more rows would stop every session start in a repository with an older settings file. The check changes so that the two new rules count only for the two new commands.

## Project Structure

### Documentation (this feature)

```text
1400-preserve-conversations/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   ├── cli.md
│   └── readers-and-policy.md
└── tasks.md              # written by /speckit.tasks
```

### Source Code (repository root)

```text
wfctl/
├── cli.py                          # changed: the conversations commands, start, the removal hook, which rules each command checks
├── _review_gate.py                 # changed: two entries in _PERSON_COMMANDS
├── core/
│   └── _private.py                 # changed: refusals name what the folder is for
├── evidence/
│   ├── __init__.py                 # changed: the public names
│   ├── _prompted.py                # changed: two rows
│   ├── _measure/_claude.py         # changed: shares its folder rule
│   └── _conversations/
│       ├── __init__.py             # READERS, and names loaded on first use
│       ├── _permission.py          # permission, periods, number of days, machine ID
│       ├── _store.py               # the folder, the lock, copies, and the cache
│       ├── _save.py                # which messages to copy, which conversation goes first
│       ├── _expire.py              # which copies are overdue, and deleting them
│       ├── _removal.py             # the removal check, the folder list, and accepted losses
│       ├── _start.py               # the helper process and its limit
│       ├── _claude.py              # the Claude Code reader
│       └── _render.py              # the list and the readable conversation
└── agents/
    ├── codex/rules/wfctl.rules     # changed: the two commands
    └── skills/start-session/SKILL.md   # changed: one line, copying doesn't permit reading
tests/
├── test_conversations_permission.py
├── test_conversations_save.py
├── test_conversations_start.py
├── test_conversations_expiry.py
├── test_conversations_claude.py
├── test_conversations_removal.py
└── test_conversations_cli.py
docs/reference.md                   # changed: the commands, and what's private
AGENTS.md, README.md                # changed: the list of commands that wait for the user
THREAT_MODEL.md                     # changed: the two commands under T6 and T8
changes/1400.addition.md            # new
```

**Structure Decision**: One package inside `evidence`, as `1400-one-reader-per-cli` decides. Saving, expiry, and the removal check are separate modules that don't import each other, and none of them imports a reader, so each can be tested alone (SC-008).

## Order of work

Each step works on its own and leaves copying off for everyone who doesn't turn it on:

1. **Permission and the approved commands.** `on`, `off`, the ask rules, and the guard.
2. **Saving, expiry, and reading.** The Claude Code reader, copies, `save`, `list`, and `show`. C46 runs before this code is written, or the maintainer accepts the risk first.
3. **The session start.** The helper, the limit, the folder list, and the measurements in C61.
4. **Removal.** The check, the warnings for other CLIs, and `accept-loss`.
5. **Documentation.**

`on` shouldn't ship before step 4, since a removal could then delete a conversation the user expects wfctl to protect. It shouldn't ship before #1404 either, since a removal could push a raw conversation kept inside the worktree. `/speckit.decompose` decides how these become PRs.

## Before implementation

These are open, and none of them blocks the next planning step:

1. Implementation needs the maintainer's approval.
2. The two design records are `proposed`, and so are the amendments to `removal-keeps-last-evidence` and `conversation-copies-need-permission` that the smaller scope needs. The maintainer accepts each one separately, before the PR opens.
3. #1404 covers exports and the CLI's own conversation files. `on` doesn't ship until it has, and until C20 passes for a conversation inside the worktree.
4. The paid walkthrough, C46, checks two assumptions about Claude Code: forks keep message IDs and times, and a line names its tool result file. If one is wrong, the reader changes and the rules don't. It needs the maintainer's approval, and so does C42 if exercising the changed skill costs money.
5. The Bob Shell live check (E2) and the second machine (E1, #1406) stay outside this plan.
6. The macOS machine ID command hasn't been run on a Mac. Tests use sample output, and the PR lists macOS as unverified until someone runs it.

## Open for the maintainer

1. **PR-035 (E2).** Whether this delivery ships with Bob Shell listed as Unknown, or waits for a paid live check.
   - Answered: the maintainer, session 2026-12-26. Ship Claude Code first, and only warn for a Bob Shell session. Bob Shell support is the immediate follow-up. If this delivery isn't close to merging once the maintainer is logged in to Bob Shell, we revisit adding it here. The paid check needs its own approval.
2. **PR-007.** What a removal does when wfctl can't read a file it needs.
   - Answered: the maintainer, session 2026-12-26. It warns if the conversation is outside the worktree, and stops if it's inside or its location is Unknown. Item 9 changes this: a conversation inside the worktree always stops the removal, and a removal no longer reads the files that raised the question.
3. **PR-003.** Whether the removal check covers every conversation inside the worktree, or only the ones on its branch.
   - Answered: the maintainer, session 2026-12-26. It checks every eligible conversation inside the worktree, whatever branch it was recorded on.
4. **PR-009.** Whether a fork saved before its original expired keeps the shared messages until the fork expires.
   - Answered: the maintainer, session 2026-12-26. It does. Item 9 narrows this to messages within the number of days when wfctl first saved the fork.
5. **PR-018.** Whether the branch and session ID are enough to link a conversation to its workflow, review, and measurement records.
   - Answered: the maintainer, session 2026-12-26. They are for this delivery, where they give a reliable match. Moving between evidence sources automatically is deferred.
6. **PR-019.** Whether holding subagent evidence moves to its own issue.
   - Answered: the maintainer, session 2026-12-26. It moves to #1407, and #1400's criteria now say so.
7. **PR-042.** Whether `off` keeps the removal check for recorded sessions, and whether `release` needs approval.
   - Answered: the maintainer, session 2026-12-26. Yes to both. With item 9, the check still stops after `off`, and `release` waits with holds.

8. **PR-054.** What wfctl does when it can't read its own settings or permission.
   - Answered: the maintainer, session 2026-12-26. It preserves existing evidence and refuses destructive cleanup. It explains what failed, how to restore normal operation, and which cleanup stays blocked, and independent work goes on where it's safe. In this delivery, expiry is the only cleanup those files affect, so it stops until they're restored.
9. **The scope of the first delivery.** Whether to ship the smaller one in `scope-reassessment.md`.
   - Answered: the maintainer, session 2026-12-26. Yes, with its three changes for the user, and with holds, the check before a state deletion, and finding out whether a session is open left for later. #1400 stays open for them.

## After the merge

Neither of these holds up the PR:

1. **Older conversations.** Some from earlier deliveries may still exist on another machine. If the maintainer hasn't checked by the time the PR opens, we propose a follow-up issue for it. Importing any of them needs its own approval.
2. **90 or 180 days.** #1038 revisits the default once it sets its observation window. The question is whether anyone needed a conversation that had already expired.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| Gates taken from `AGENTS.md` and the records | The repository has no constitution | A gate with no source would check nothing |
| A helper process at a session start | The 2-second limit has to hold when a read never returns | Checking the clock between files never gets to run during a stuck read |
| A reader for each CLI | #1400 covers two CLIs with different formats, and Bob Shell's is Unknown | One `if` for each CLI would repeat in saving, listing, and removal |
| A marker file outside the private folder | A session start has to stay fast with copying off, or with the private folder's disk not responding | Reading the permission in `wfctl start` can hang |

## Reassessment

### Delivery

**Rounds 1 and 2.** Round 1 fixed each case where it appeared, and 18 of round 2's 27 findings came from those fixes. We then gave every part of wfctl one shared definition of a protected session and one record for each session.

**Round 3.** It left 13 findings, and at least 11 came partly from the round 2 fixes. That met the maintainer's condition to stop, so we reassessed the scope instead of the rules. `scope-reassessment.md` has the whole comparison, and the maintainer approved it on 2026-12-26.

**What caused the findings.** One record for each session was read and changed by saving, expiry, holds, removals, and the state deletion check. A fix for one of them changed the answer for the others.

**Choice: redesign.** Saving, expiry, and the removal check are now separate, and each reads only its own few facts. Reworking the shared definition again was the alternative. We didn't choose it because it needed five more rules, and three of those turned up only while testing.

**What was removed:** the record for each session, the definition of a protected session, the cutoff for resumed and forked sessions, holds, the check before a state deletion, and finding out whether a session is open. With them went two approved commands, one paid walkthrough, and the stop for a conversation wfctl couldn't find.

**How each round 3 finding is settled:**

| Finding | What settles it |
| --- | --- |
| PR-076 | A copy stays while its original has a recent change that isn't saved (`data-model.md`, "Expiry") |
| PR-077, PR-078, PR-079 | No definition of a protected session is left. Saving reads only message times, and a removal stops for any conversation inside the worktree |
| PR-080, PR-081 | A removal reads neither the number of days nor `places.json`, which is gone. A missing event log is normal, and a damaged one only warns |
| PR-082 | Every command that writes takes the lock, and reads the permission after it has it (`research.md` R11) |
| PR-083 | See its own section below |
| PR-084 | The stop says to end the session and run `accept-loss` from another terminal |
| PR-085 | `off` ends the warning in a clone that moved |
| PR-086 | Nothing matches a fork to its original anymore. Every old message is skipped by its own time |
| PR-087 | Files are renamed into place, and `copy.json` names the version that counts |
| PR-088 | The state deletion check is deferred |

**What we checked.** `model/model4.py` follows this plan's order and broke no rule in 240,000 random orders. An earlier version of this section claimed the same for a model that didn't follow the plan's order, and that claim was wrong. A model tests the rules, not wfctl's code or what Claude Code does.

**What the smaller design costs** is under "What changes for the user" in `scope-reassessment.md`. Three smaller costs aren't there:

1. If the user restores a damaged file, earlier messages with no copy are never copied. `on` prints this first.
2. While the permission or the number of days can't be read, saving stops too, since saving needs both.
3. A folder set by `CLAUDE_CONFIG_DIR` that no session start recorded isn't checked at a removal.

**If round 4 finds another systemic problem,** we stop and recommend relying on Claude Code's own retention setting.

The two sections below record round 2's reassessments. They describe the design at that time, and the lock is the only part of it that stays.

### PR-040

- Round: 002, after PR-055

1. **Outcome.** Two runs never judge or replace the same copy at once, and no run is held up by one that has ended (FR-013, FR-043, FR-045).
2. **Failure mechanism.** wfctl kept its own record of who held the lock. A process that's killed can't clear a record, so every kind of run needed a rule for when to ignore it. Round 1 wrote that rule for the helper only.
3. **Earlier corrections.** PR-040 said who waits and for how long, and PR-055 checks it for all three commands. Both assumed that a held lock means a run is still working. Killing a process that held a system lock released it at once, so the assumption holds for that kind of lock and not for a file wfctl writes.
4. **Choice: redesign.** Every run takes the lock through one function with `fcntl.flock`, as five other parts of wfctl do. Recording the process ID was the alternative. We didn't choose it because the system can give the same number to a new process.
5. **Verification.** C16 kills a save that holds the lock. C77 runs all three commands against a held lock, and a session start against one held for more than a day.

### PR-007

- Round: 002, after PR-054

1. **Outcome.** wfctl never reads "I can't tell" as "there's nothing here", so it never deletes evidence because of a damaged file (FR-047, FR-048, and the maintainer's answer to PR-054).
2. **Failure mechanism.** The contract listed the files it knew about and the result at a removal. A file it left out, such as `settings.json` or the event log, fell back to whatever its reader returns, which is a default or an empty list. The table also covered no other cleanup.
3. **Earlier corrections.** PR-007 added the table, and PR-054 adds the two missing results. Both assumed the list was complete. `read_events` returns an empty list for a log it can't open, and the table had no row for it, so it wasn't.
4. **Choice: redesign.** The rule is now about the kind of file: anything of wfctl's own that it can't read keeps the evidence and refuses destructive cleanup. `data-model.md` lists each file with what stops, what goes on, and how it's restored. Holds, losses, and expiry moved into one record for each session, so three files that could block a whole clone no longer exist. Adding two rows to the old table was the alternative. We didn't choose it because the next new file would need another.
5. **Verification.** C76 has a row for each file, damaged, unopenable, and missing. C90 runs each restore. C92 covers a session with no file.

### PR-083

- Round: 003

1. **Outcome.** wfctl never copies another repository's conversation, and it doesn't lose this clone's own because of one failed answer (FR-015).
2. **Failure mechanism.** "Which clone does this session belong to?" was answered once and kept for good. It also decided whether a removal stopped, where a wrong answer costs the most. As a result, one Git failure left a session both unsaved and, by one of the two rules, unprotected.
3. **Earlier corrections.** PR-004 matched by path and date, and PR-060 replaced that with Git's answer. Both assumed that one answer can serve saving and removal alike. It can't: when wfctl can't tell, saving has to say no, and a removal has to say stop.
4. **Choice: redesign.** Only saving asks which clone a session belongs to, and "can't tell" means it isn't saved. A removal stops for every conversation inside the worktree, so it never asks. A failure from Git isn't remembered, and the next run asks again. Keeping one answer with a third value was the alternative. We didn't choose it because each caller would still need its own rule for that value.
5. **Verification.** C71 has a folder Git can't answer for, followed by a run where it can. C82 has another repository's conversation inside the worktree.

### PR-066

- Round: 003, after PR-077

1. **Outcome.** No conversation is lost at a removal without a yes, and no expired message comes back (FR-020, FR-025).
2. **Failure mechanism.** One definition of a protected session had to answer three different questions: what to save, what to delete, and what stops a removal. Each question has its own safe answer when wfctl can't tell, so any single wording was wrong for one of them.
3. **Earlier corrections.** PR-066 replaced six rules with the one definition, and PR-077 to PR-079 are three places where it disagreed with itself. The assumption was that the parts need the same answer. The model tested that: with separate answers, none of its checks failed.
4. **Choice: redesign.** The definition is gone. Rewording it once more was the alternative, and `scope-reassessment.md` says why we didn't choose that.
5. **Verification.** C91 tests saving and expiry on their own, C47 tests the removal check on its own, and C82 and C85 cover the sessions the definition disagreed about.

### PR-007, round 3

- Round: 003, after PR-080

1. **Outcome.** A file wfctl can't read never leads to a deletion nobody agreed to (FR-048, and the maintainer's answer to PR-054).
2. **Failure mechanism.** A removal needed most of wfctl's own files to know which sessions to protect, so each file needed its own result there, and every new file added a row.
3. **Earlier corrections.** PR-007, PR-054, PR-068, and PR-080 each added or changed results in that table. All of them assumed a removal has to read those files.
4. **Choice: redesign.** A removal now reads only the folder list and the accepted losses. If the first can't be read, it stops, and if the second can't, it counts as no yes. Saving and expiry share one result for their two files, which is to do nothing. Correcting the table's rows was the alternative. We didn't choose it because the next file would need another row.
5. **Verification.** C76 has a row for each file, and C90 runs each restore.
