# Feature Specification: The agent accepts its own records under auto-approve

**Feature Branch**: `814-agent-accepts-records`  
**Created**: 2026-11-30  
**Status**: Draft  
**Input**: Issue #814 and the brainstorm's `design.md`. While auto-approve is on, the agent can accept the architecture records its own branch adds, and each one is marked as accepted by the agent.

## Clarifications

### Session 2026-11-30

- Q: When does the agent run `wfctl arch agent-accept` on a record? → A: As soon as the record is complete, meaning its `Considered` section is filled and `wfctl arch check-accept` passes, in whichever step wrote it.
- Q: How does the PR body list the records the agent accepted? → A: The slug appears anywhere in the body, checked the way `wfctl check-body` already checks design exception reasons.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - An unattended run accepts the record it wrote (Priority: P1)

The user turns auto-approve on and leaves. The agent writes a level-2 record during brainstorm, finishes its `Considered` section, and accepts it with `wfctl arch agent-accept <slug>`. The record is in force for the rest of the run, so the plan and later steps read it as binding. The record's `Log` line says the agent accepted it under auto-approve, with no person asked.

**Why this priority**: This is the stop #816 removes. Without it, an unattended run that writes a record waits for the user before anything else on the branch can rely on the decision.

**Independent Test**: Turn auto-approve on, add a record with a drawing and no threat model on a branch, run the command, and check the record's status and its last `Log` line.

**Acceptance Scenarios**:

1. **Given** auto-approve is on and a grant is the newest mode event, **When** the agent runs `wfctl arch agent-accept decision-x` on a record this branch adds, **Then** the record's status becomes `accepted` and its last `Log` line reads "accepted — by the agent under auto-approve, with no person asked", followed by the drawing fingerprints.
2. **Given** the agent accepted `decision-x` and then amended it on the same branch, **When** the agent runs the command again, **Then** the amendment is accepted with a new `Log` line in the same wording.
3. **Given** Claude Code is in auto mode, **When** the agent runs the command, **Then** the worktree guard lets it through and no permission prompt appears.

---

### User Story 2 - The command refuses what stays the user's (Priority: P1)

The agent may accept only records its own branch adds, never one with a `## Threat model` section, and only while auto-approve is on. In every other case the command refuses, writes nothing, and tells the agent to ask the user to accept the record with `wfctl arch accept`.

**Why this priority**: These refusals are the control. Without them, the new command lets the agent accept records already on `main`, including the ones held for end-to-end validation, and security records the user must accept.

**Independent Test**: Run the command once for each refusal case in the record's "Must keep catching" list, and check that each one exits 1, prints its refusal, and leaves the record file unchanged.

**Acceptance Scenarios**:

1. **Given** auto-approve is off, **When** the agent runs the command, **Then** it refuses and names `wfctl arch accept` as the user's way to accept the record.
2. **Given** the review cap turned auto-approve off, **When** the agent runs the command, **Then** it refuses and prints the cap's reason.
3. **Given** `mode.json` says on but the newest mode event isn't a grant, **When** the agent runs the command, **Then** it refuses.
4. **Given** a record that was in the trunk's tree where this branch started, proposed or accepted, **When** the agent runs the command on it, **Then** it refuses, whether or not the branch amended or redrew it.
5. **Given** a record this branch adds with a `## Threat model` section outside fenced code, **When** the agent runs the command, **Then** it refuses.
6. **Given** wfctl can't name the trunk or read its tree, **When** the agent runs the command, **Then** it refuses.
7. **Given** a record with a gap `wfctl arch accept` refuses, such as a missing drawing, **When** the agent runs the command, **Then** it prints the same refusal `wfctl arch accept` prints.

---

### User Story 3 - The user sees every agent-accepted record at the PR (Priority: P2)

Before opening the PR, the agent lists each record it accepted in the PR body. `wfctl check-body` reports any record whose `Log` line on this branch has the agent's wording and whose slug the body doesn't name.

**Why this priority**: The user approves these decisions at the PR. The `Log` line in the diff already shows each one, so this is a second place the user sees them, and it's the one written for a reader rather than a diff.

**Independent Test**: On a branch with one agent-accepted record, run `wfctl check-body` on a body that doesn't name it, then on one that does.

**Acceptance Scenarios**:

1. **Given** a branch with an agent-accepted record `decision-x`, **When** `wfctl check-body` reads a body that doesn't name `decision-x`, **Then** it prints a finding naming `decision-x` and exits 1.
2. **Given** the same branch, **When** the body names `decision-x`, **Then** that finding doesn't appear.
3. **Given** a branch whose records were all accepted by the user, **When** `wfctl check-body` runs, **Then** it prints no finding about agent-accepted records.

---

### User Story 4 - With auto-approve off, nothing changes (Priority: P2)

The user's accept works as it does today. `wfctl arch accept` keeps its `ask` rule, its terminal check, and every guard rule, under auto-approve or not.

**Why this priority**: The issue promises this, and the definition of done asks for an exercise that proves it.

**Independent Test**: Turn auto-approve off, run `wfctl arch agent-accept` and check that it refuses, then run `wfctl arch accept` in Claude Code's default mode and check that the prompt appears.

**Acceptance Scenarios**:

1. **Given** auto-approve is on, **When** the agent runs `wfctl arch accept s`, **Then** Claude Code still asks the user first, as `prompt-approves-person-commands.md` says.
2. **Given** auto-approve is off, **When** the agent runs `wfctl arch agent-accept s`, **Then** it refuses.

---

### User Story 5 - The skills tell the agent when to run it (Priority: P3)

`speckit-brainstorm`, `architecture-decisions`, and `opening-a-change` say that under auto-approve the agent accepts a record its branch adds with `wfctl arch agent-accept` as soon as the record is complete, in whichever step wrote it, that a record with a threat model still waits for the user, and that the PR body lists each agent-accepted record.

**Why this priority**: An unattended run follows the skills. Without the text, the agent never runs the command.

**Independent Test**: After `uv run wfctl install-skills --agent claude`, read each installed skill and check the instruction is there, then run the exercise in the Validation Strategy.

**Acceptance Scenarios**:

1. **Given** auto-approve is on and brainstorm wrote a record with no threat model, **When** the agent follows `speckit-brainstorm`, **Then** it runs `wfctl arch agent-accept` on the record.
2. **Given** auto-approve is on and the record has a threat model, **When** the agent follows `speckit-brainstorm`, **Then** it leaves the record proposed and says the user accepts it.

### Edge Cases

- A record from the trunk deleted and added again under a new slug is new to wfctl, so the command accepts it. The PR diff shows the deleted record, and the record's threat model lists this under "Accepts".
- A record that gains a `## Threat model` section after the agent accepted it stays accepted. The PR diff shows the added section, and the threat model lists this under "Accepts".
- A `## Threat model` heading inside a fenced code block doesn't count as a threat model, which matches how `wfctl status` detects one today.
- A commit message naming `wfctl arch agent-accept` passes the guard. A message that also contains "wfctl", "arch", and "accept" as separate words elsewhere is refused today. That false positive is tracked by #796 and isn't changed here.
- A branch with no trunk named in `wfctl.json` and no `origin/HEAD` refuses, since wfctl can't tell which records are new.
- With no slug, or a slug that matches no record, the command prints the same listing `wfctl arch accept` prints.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: wfctl MUST provide `wfctl arch agent-accept <slug>`, which accepts a record by the same write `wfctl arch accept` makes, with the agent's wording on the `Log` line.
- **FR-002**: The command MUST refuse unless `mode.json` reads on and the newest mode event in the event log is a grant.
- **FR-003**: When the review cap turned auto-approve off, the refusal MUST include the cap's reason.
- **FR-004**: The command MUST refuse a record that exists in the trunk's tree at the merge base with this branch.
- **FR-005**: The command MUST refuse when it can't name the trunk, can't find the merge base, or can't read the trunk's tree. "Can't tell" is a refusal, never "new".
- **FR-006**: The command MUST refuse a record with a `## Threat model` heading outside fenced code.
- **FR-007**: The command MUST run every check `wfctl arch accept` runs before its write, such as the drawing checks, and print the same refusals.
- **FR-008**: The command MUST NOT require a terminal, a host that asks first, or a `--agreed` citation.
- **FR-009**: The `Log` line's wording MUST be one constant that the command writes and `wfctl check-body` reads.
- **FR-010**: `wfctl check-body` MUST report each record whose last `accepted` or `redrawn` `Log` line on this branch has the agent's wording and whose slug appears nowhere in the body. No template section or fixed line format is required.
- **FR-016**: Under auto-approve, the skills MUST tell the agent to accept a record as soon as it's complete, meaning its `Considered` section is filled and `wfctl arch check-accept` passes, in whichever step wrote it, so every later step reads the record as in force.
- **FR-011**: `wfctl install-skills` MUST NOT write an `ask` rule for the new command, and the worktree guard MUST NOT refuse it as a person-only command.
- **FR-012**: `wfctl arch accept`'s behavior, its `ask` rule, and the guard's rules for it MUST NOT change.
- **FR-013**: Every refusal MUST leave the record file unchanged and exit 1.
- **FR-014**: `speckit-brainstorm`, `architecture-decisions`, and `opening-a-change` MUST say when the agent runs the command and what stays the user's.
- **FR-015**: `THREAT_MODEL.md` T8 MUST say a forged grant now also lets the agent accept records, and T6 MUST say the agent can grant itself the mode where nothing asks first.

## Key Entities _(include if feature involves data)_

- **Agent accept**: an `accepted` `Log` line carrying the agent's wording. It's the only trace that a record was accepted with no person asked, and it lives in the record's file in git.
- **Approval mode**: the existing `mode.json` value and the `mode` events in the event log. The command reads both and writes neither.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: An unattended run that writes one record with no threat model reaches the specify step without a person, with the record accepted.
- **SC-002**: Each of the 11 forms in the record's "Must keep catching" list has a test that fails if the command or the guard lets it through.
- **SC-003**: Each of the 5 forms in the record's "Must let through" list has a test that fails if the command or the guard refuses it.
- **SC-004**: With auto-approve off, the exercise shows `wfctl arch agent-accept` refusing and Claude Code's prompt appearing for `wfctl arch accept`.
- **SC-005**: Every agent-accepted record on the branch appears in the PR body, and `wfctl check-body` reports one that doesn't.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`, all green.
- A test per item in the record's "Must keep catching" and "Must let through" lists, run in temporary git repositories with a trunk.
- A guard test that `wfctl arch agent-accept s` passes in Claude Code's auto, default, and bypass modes.
- `uv run wfctl install-skills --agent claude`, then `uv run wfctl doctor` green.
- An exercise in a scratch branch: with auto-approve on, write a record, accept it with the agent's command, and check the `Log` line and a PR body run through `wfctl check-body`. Then turn auto-approve off and check that the command refuses and that the user's accept is held at the prompt.
- A release note under `changes/` for #814.

## Assumptions

- Pre-specify design context loaded from the branch's `design.md`.
- The trunk is the default branch as `review-commands-from-trunk.md` reads it, or the `trunk` the default branch's `wfctl.json` declares.
- Claude Code's auto-mode classifier lets `wfctl arch agent-accept` run without a prompt. The exercise checks this.
- The record `agent-accepts-own-records.md` has a threat model, so the user accepts it before the PR opens.
