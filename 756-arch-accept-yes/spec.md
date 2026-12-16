# Feature Specification: Accept several records with one approval

**Feature Branch**: `756-arch-accept-yes`
**Created**: 2026-12-15
**Status**: Draft
**Input**: `design.md` in this folder, and issue #756

The user accepts several architecture records with one approval, and the command names every record it covers. In their own terminal, they confirm with `--yes` instead of typing where they agreed.

Two terms appear throughout:

1. **The user's own terminal** is an interactive terminal where a person typed the command.
2. **Claude Code's prompt** is the approval Claude Code asks for before an agent's command runs. wfctl treats a run with no terminal under Claude Code as one the user approved there.

## Clarifications

### Session 2026-12-15

- Q: What happens when an accepted record that was amended, or whose drawing changed, is named after the record that supersedes it? → A: The check refuses it and nothing is accepted, since the older record would already be superseded when its turn came.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Accept several records at once (Priority: P1)

The user has reviewed two or more records and wants them all in force. They name each one in a single command and approve once. If every record passes the checks, all of them are accepted. If any record fails, none are.

**Why this priority**: This is the reason for the change. Currently, each record needs its own command and its own approval.

**Independent Test**: Create two proposed records, accept both in one command, and read both files.

**Acceptance Scenarios**:

1. **Given** two proposed records that pass every check, **When** the user names both with `--yes`, **Then** both are accepted in the order named, each `Log` has one new `accepted` line, and the output ends with `2 of 2 accepted`.
2. **Given** one record that passes and one that fails, **When** the user names both, in either order, **Then** neither file changes, the output names the failing record and its problem and says nothing was accepted, and the exit code is 1.
3. **Given** two records that each fail a different check, **When** the user names both, **Then** the output shows both records' problems.
4. **Given** a proposed record, an amended record, and a record whose drawing changed, **When** the user names all three, **Then** each gets the `Log` line for its own case, and the output ends with `3 of 3 accepted`.

---

### User Story 2 - Confirm without typing a citation (Priority: P1)

The user accepts a record in their own terminal by adding `--yes`. They no longer write a sentence saying where they agreed. If Claude Code already asked them, `--yes` is optional.

**Why this priority**: Most citations said only that the user agreed in a chat, so typing one cost time and added nothing to the record.

**Independent Test**: Accept one record at a terminal with `--yes` and another under Claude Code without it, then compare the two `Log` lines.

**Acceptance Scenarios**:

1. **Given** a proposed record in the user's own terminal, **When** they name it with `--yes`, **Then** it's accepted and its `Log` line reads `confirmed with --yes at a terminal`.
2. **Given** the same record, **When** they leave out `--yes`, **Then** wfctl refuses, prints the same command with `--yes` added, and changes nothing.
3. **Given** a run after Claude Code's prompt, **When** the command names a record, with or without `--yes`, **Then** it's accepted and its `Log` line reads `approved at the permission prompt`.
4. **Given** a run with no terminal and no Claude Code, **When** the command carries `--yes`, **Then** wfctl refuses and changes nothing.
5. **Given** any host, **When** the command carries `--agreed`, **Then** it fails as an unknown option and changes nothing.

---

### User Story 3 - Resume after a failed write (Priority: P2)

Every record passed its checks, but saving one of them failed. The user can see which records are accepted and which are outstanding, and can finish with one command.

**Why this priority**: A failed write should be rare, but it can leave only some of the records accepted. Without a list, the user would have to open each file to find out which ones.

**Independent Test**: Make the second of three writes fail, then run the command wfctl prints.

**Acceptance Scenarios**:

1. **Given** three records that pass every check, **When** saving the second one fails, **Then** the run stops, the second and third files are unchanged, the output says `1 of 3 accepted` and lists the accepted and outstanding records, and the exit code is 1.
2. **Given** that failed run, **When** the user runs the command it printed, **Then** the two outstanding records are accepted, and each of the three `Log` sections has exactly one new `accepted` line.
3. **Given** that failed run, **When** the user runs the original command again, **Then** wfctl refuses because the first record is already accepted, and no file changes.

---

### User Story 4 - Check several records without accepting them (Priority: P3)

An agent or the user checks several records before asking for approval, so a problem shows up before the user approves anything.

**Why this priority**: The check already works for one record. This extends it to match the accept.

**Independent Test**: Run the check on one good record and one bad one, and compare it with the accept's dry run.

**Acceptance Scenarios**:

1. **Given** one record that passes and one that fails, **When** `wfctl arch check-accept` names both, **Then** it reports on both, exits 1, and changes nothing.
2. **Given** the same records, **When** the accept runs with `--dry-run`, **Then** it prints the same output as `check-accept`.

### Edge Cases

- **No names**: the command lists what could be accepted, changes nothing, and exits 1, with or without `--yes`.
- **The same name twice**: it counts once, and the record gets one `accepted` line.
- **An unknown name beside a valid one**: it counts as a failed check, so nothing is accepted. The output suggests the closest name, as it does today.
- **A record named with the one that supersedes it**: the result is the same as accepting them one at a time in that order.
- **An accepted record named after the one that supersedes it**: the check refuses it, since it would already be superseded when its turn came. The output says to name it first or leave it out, and nothing is accepted.
- **The older record can't be marked superseded after its replacement is accepted**: the run stops, prints the line to add by hand, counts the replacement as accepted, and lists the rest as outstanding.
- **The process is killed partway**: the count line is missing. Each record's status shows whether it was accepted.

## Requirements _(mandatory)_

### Functional Requirements

Naming and checking:

- **FR-001**: `wfctl arch accept` MUST take one or more record names as plain arguments, and count a repeated name once.
- **FR-002**: The command MUST check every named record before it changes any, and MUST report every record that fails.
- **FR-003**: If any named record fails a check, the command MUST change no file, say that nothing was accepted, and exit 1.
- **FR-004**: The command MUST NOT accept a record it doesn't name. With no names, it MUST list what could be accepted, change nothing, and exit 1, with or without `--yes`.

Confirming:

- **FR-005**: In the user's own terminal, the command MUST require `--yes`. Without it, the command MUST refuse, print the same command with every name and `--yes`, and change nothing.
- **FR-006**: After Claude Code's prompt, `--yes` MUST be optional.
- **FR-007**: With no terminal and no host that asks first, the command MUST refuse, with or without `--yes`.
- **FR-008**: `--agreed` MUST be removed, so a command that carries it fails and changes nothing.

Recording:

- **FR-009**: The `Log` line MUST read `confirmed with --yes at a terminal` in the user's own terminal and `approved at the permission prompt` after Claude Code's prompt. A drawing's fingerprint follows it, as it does today.
- **FR-010**: The command MUST only add to a record's `Log`, so every earlier line, including its citation, stays as written.
- **FR-011**: Records MUST be accepted in the order named, with the same resulting files as accepting them one at a time in that order. If an earlier name in the run would make a later one fail, the check MUST refuse the run before it changes any file.

Reporting:

- **FR-012**: A run that accepts every named record MUST end with the count, such as `2 of 2 accepted`. A single record gets a count too.
- **FR-013**: If a write fails, the command MUST stop, exit 1, print the partial count, list the accepted and outstanding records, and print a command that accepts only the outstanding ones.
- **FR-014**: Each record MUST be either saved completely or left unchanged, and resuming MUST NOT add a second `accepted` line to any record.

Related commands and text:

- **FR-015**: `wfctl arch check-accept` and `--dry-run` MUST take one or more names, print the same output as each other, and change nothing. Neither needs `--yes`.
- **FR-016**: `wfctl arch agent-accept` and the worktree guard MUST behave as they do today.
- **FR-017**: Every place that tells a reader to pass `--agreed` MUST give the new form: the command's help and listing, `wfctl doctor`'s line for a changed drawing, `docs/reference.md`, and the `testing-strategy` skill and its template.

## Key Entities

- **Architecture record**: a file holding one decision, with a status and a `Log`. Its status shows whether the decision is in force.
- **`Log` line**: one dated entry showing what happened to the record and how it was approved. Lines are added and never changed.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: The user accepts any number of reviewed records with one command and one approval.
- **SC-002**: The user types no explanation to accept a record.
- **SC-003**: When a check fails, zero records change.
- **SC-004**: After a failed write, one printed command finishes the rest, and every record ends with exactly one new `accepted` line.
- **SC-005**: Every approval shows the name of every record it covers, confirmed in a Claude Code session in default mode.

## Assumptions

- Pre-specify design context loaded from `design.md` in this folder.
- wfctl has one user, so `--agreed` can stop working at once with no warning period.
- Once every check has passed, a write rarely fails.

## Out of Scope

- Accepting every listed record when none is named.
- A `-l` or `--list` option.
- Undoing earlier accepts when a later write fails.
- Detecting a half-written `design.md`, `tasks.md`, or `delivery.md`, which #1244 covers.
- Editing `a-human-accepts-a-decision.md`, which is still proposed.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy` pass, followed by one full `uv run wfctl verify`.
- Tests read the record files as well as the output, including a write that fails on the second of three records.
- `uv run wfctl install-skills --agent claude`, then `uv run wfctl doctor`, reports no drift, and the installed `testing-strategy` skill prints the new form.
- With the tool reinstalled from this branch, a Claude Code session in default mode asks before a command naming two records runs, and shows both names.
