# Feature Specification: Files listed through a variable pass the worktree guard

**Feature Branch**: `1499-variable-file-paths`
**Created**: 2026-12-30
**Status**: Draft
**Input**: Issue #1499 and `design.md`

An agent can list, read, or run files through a variable, and the worktree guard doesn't mistake the paths for a person-only command. The person-only commands are `wfctl arch accept`, `wfctl review sign-off`, `wfctl review authorize`, and `wfctl arch approve-imports`.

## Clarifications

### Session 2026-12-30

- No critical ambiguities detected. The issue, the accepted record, and the user's scope answer settle every question the scan raised.

### Session 2026-12-31

- Q: The first plan review found two kinds of command that the earlier rule lets through and its record never listed. Should #1499 go ahead with a stricter rule that clears 21 of the 68 harmless refusals instead of 26? → A: Yes, the stricter rule. `docs/architecture/guard-skips-fixed-file-paths.md` holds it and replaces `guard-reads-fixed-file-names.md` once the user accepts it.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - An agent reads several files through a variable (Priority: P1)

An agent sets a variable to a folder and lists three files in it. The folder's path mentions `wfctl`, as any path into wfctl's own state folder does. Today, the guard refuses the command and names commands the agent never ran. After this change, the command runs.

**Why this priority**: This is the whole problem the issue describes. An agent has to split or rewrite an ordinary read, and a reviewer subagent can't ask a person for help.

**Independent Test**: Send each command in the issue's Context table through the guard's hook, and check that none is refused.

**Acceptance Scenarios**:

1. **Given** `K=~/.local/state/wfctl/notes`, **When** the agent runs `cat $K/a.txt $K/b.txt $K/c.txt`, **Then** the guard allows it.
2. **Given** the same variable, **When** the agent runs `python3 $K/score.py $K/in.json $K/out.json`, **Then** the guard allows it.
3. **Given** the same variable, **When** the paths are in double quotes, or the variable is written `${K}`, or the files are in a subfolder, **Then** the guard allows the command.
4. **Given** the two commands in the table that pass today, **When** the agent runs them, **Then** they still pass.

---

### User Story 2 - The guard still stops a person-only command (Priority: P1)

An agent runs a person-only command through variables, by mistake or by retrying a refused command in another form. The guard still refuses it, so the user sees a prompt or runs the command in their own terminal.

**Why this priority**: The guard is a security control. Clearing harmless commands isn't worth losing a protection the user didn't agree to give up.

**Independent Test**: Send each form under "Must keep catching" in both accepted records through the guard's hook, and check that every one is refused.

**Acceptance Scenarios**:

1. **Given** `W=wfctl`, **When** the agent runs `$W $A $C`, **Then** the guard refuses it.
2. **Given** `K=/opt/wfctl/bin`, **When** the agent runs `$K/wfctl $A $C`, `$K/WFCTL $A $C`, `$K/$W $A $C`, or `$K/wf* $A $C`, **Then** the guard refuses each one.
3. **Given** a path inside a command substitution, such as `$(dirname $K/x $A/z $C/z)` or `$(true; dirname $K/x $A/z $C/z)`, **When** the agent runs it, **Then** the guard refuses it.
4. **Given** a redirect to a path under a variable, such as `wfctl > $K/log $A $C`, **When** the agent runs it, **Then** the guard refuses it.

---

### User Story 3 - The maintainer sees what the change achieved (Priority: P2)

The maintainer reads the PR and learns how many of the 68 harmless commands are still refused, and how far #1128 still is from its target.

**Why this priority**: #1128 decides its next step from this figure, but the guard works without it.

**Independent Test**: Read the PR body and check that it holds the counts before and after, and the gap.

**Acceptance Scenarios**:

1. **Given** the 68 harmless commands in #1128's baseline, **When** they go through the guard before and after the change, **Then** the PR reports both counts and the gap to 34.
2. **Given** results for another worktree, **When** the PR reports them, **Then** it says whether each figure is measured or estimated. If none are available, the PR says so.

### Edge Cases

- **The last part of the path holds only dots**, such as `.` or `..`. It names a folder, not a file, so the guard treats the path as it does today.
- **The path holds two slashes in a row, or ends in one**, such as `$K//a.txt`. The guard treats the path as it does today.
- **The file name contains `wfctl`**, such as `$K/wfctl.log`. The guard treats the path as it does today.
- **Any part of the path after the variable is built at run time**, by a variable, a glob, a brace, or a substitution. The guard treats the path as it does today.
- **The command holds a substitution anywhere**, such as `$(date)`, even one that closes before the paths. The guard treats every path in it as it does today, since telling where a substitution closes needs more shell reading. A list of files beside `$(date)` is still refused by mistake.
- **The command also runs a shell**, such as `bash $K/run.sh $K/in.json $K/out.json`. The guard treats the paths as it does today, so this harmless command is still refused.
- **The path is the target of a redirect**, such as `> $K/log`. The guard treats the path as it does today.
- **The path holds a character that isn't an ASCII letter or digit, or one of `_ . @ % + , : -`**, such as a space, `=`, or `é`. The guard treats the path as it does today, so an unusual name can still be refused by mistake.
- **A command the guard can't split into words.** It's handled as it is today.
- **A very long command.** The guard still answers in time that grows in step with the command's length.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: The guard MUST NOT count a path as the word that runs wfctl when the path starts with a plain variable (`$K` or `${K}`) and ends in a fixed file name. After the variable come one or more parts, each a slash followed by at least one ASCII letter or digit, or one of `_ . @ % + , : -`. Quotes around the path don't change the answer.
- **FR-002**: The guard MUST treat the path as it does today when the file name contains `wfctl` in any letter case, when any part after the variable is built at run time, or when the last part holds only dots.
- **FR-003**: The guard MUST treat the path as it does today in each of these cases:
  1. The text the guard is reading holds a substitution anywhere, open or closed, including a process substitution such as `<(...)`.
  2. The path is in text that another command holds, such as the inside of a substitution.
  3. A shell is among the commands in the text, such as `sh`, `bash`, or `eval`.
  4. The word before the path is a redirect the guard recognizes, such as `>`, `2>`, or `<`.
- **FR-004**: The guard MUST refuse every form under "Must keep catching" in `guard-skips-fixed-file-paths.md` and in `prompt-approves-person-commands.md`.
- **FR-005**: The guard MUST refuse every command in the saved must-refuse sets that it refuses today.
- **FR-006**: The guard MUST NOT change its answer for any command outside this one condition. That covers its PR, review note, worktree, and settings checks.
- **FR-007**: The change MUST add no reading of shell syntax beyond this condition. FR-003 uses only what the guard already works out: whether the text holds a substitution, whether it's nested, whether a shell is among its commands, and its existing pattern for a redirect.
- **FR-008**: The guard MUST read a long list of variable paths in time that grows in step with its length.
- **FR-009**: The PR MUST report how many of the 68 harmless commands are refused before and after, and the gap to #1128's target of 34 or fewer.
- **FR-010**: The PR SHOULD report results from other worktrees when they're available, and say which figures are measured and which are estimated.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: At most 47 of the 68 harmless commands in the baseline are refused, down from 68. That leaves 13 more than #1128's target of 34.
- **SC-002**: No saved must-refuse command changes from refused to allowed.
- **SC-003**: Every command in the issue's Context table is allowed, along with its quoted and `${K}` forms.
- **SC-004**: Every existing guard test passes with no expectation loosened.
- **SC-005**: A command that names wfctl 20,000 times still gets its answer within the existing limit of 2 seconds of CPU time, and so does one that lists 20,000 paths through a variable.

## Assumptions

- Pre-specify design context loaded from `design.md`.
- The user accepts the forms this change gives up by accepting `guard-skips-fixed-file-paths.md`, which lists them under its "Accepts" heading. The record is proposed, and no code is written before the user accepts it.
- The baseline of 68 comes from the sessions on #1128's branch, and the rule was chosen after reading them. The figure doesn't predict the result on other branches.
- The baseline comes from private sessions, so no command from it is committed or quoted. The tests use made-up commands.
- No other worktree has been measured. The user would have to name each branch before we read its sessions.

## Out of Scope

- The harmless refusals this rule leaves on #1128's branch. The user kept them out of this issue on 2026-12-30.
- Bare variables in a row, which #807 covers.
- Choosing or adding a shell parser, which #1128 evaluates.

## Validation Strategy _(mandatory)_

- `uv run pytest -q -n 4`, `uv run ruff check wfctl/ tests/ live_scenarios/`, `uv run mypy`, the release note check, and the import check, all through `wfctl verify`.
- Tests that read the lists in `guard-skips-fixed-file-paths.md` and send each form through the hook.
- A run of the 68 harmless commands and the seven saved sets through the guard, before and after the change, with the real code.
