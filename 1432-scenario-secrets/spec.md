# Feature Specification: Live scenario evidence stays private, and only fixed results sync

**Feature Branch**: `1432-scenario-secrets`
**Created**: 2026-12-29
**Status**: Draft, revised 2026-12-31
**Input**: `design.md`, approved by the maintainer on 2026-12-31, and issue #1432

A maintainer can run a live scenario without wfctl disclosing a password, token, or key by accident when it collects, stores, or syncs what the session did. The full evidence stays in a private folder on the machine that ran the scenario. Only a record with fixed fields syncs, and it goes only to the private repository that measurements already use.

## Clarifications

### Session 2026-12-29

- Q: Which login does a session get? → A: Only the short-lived Claude token. The refresh token and the GitHub login never reach it.
- Q: How often does the runner check the token? → A: Before each attempt, and before each later session of it.

### Session 2026-12-31

- Q: Where does full evidence go? → A: In persistent private storage on this machine, unmodified, outside every worktree and synced folder.
- Q: What can sync? → A: Only predefined, validated, structured results, with what a comparison, the costs, and the recorded or checked again label need.
- Q: What protects the synced costs and results? → A: The private repository protection from #1384. If privacy isn't established, the record stays on this machine. There's no second privacy check.
- Q: Can the public summary have costs? → A: No.
- Q: Does the runner search for credentials, encrypt evidence, or delete it after a time? → A: No. The README explains retention, removal, a lost machine, and the risk that a credential stays readable.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - wfctl sends nothing a session wrote off the machine (Priority: P1)

The maintainer starts a run. The agent under test prints a token. The token is in the evidence on this machine, and nowhere else.

**Why this priority**: A pushed secret can only be fixed by replacing it, and no live scenario can run until this works.

**Independent Test**: Run a stand-in session that puts a made-up secret in every place an attempt saves and in every field Claude Code reports. Search the state folder, the spec folder, and the private repository for it.

**Acceptance Scenarios**:

1. **Given** a variable that isn't on the runner's list, **When** a session starts, **Then** the session's environment doesn't have it.
2. **Given** a session that prints a made-up token everywhere it can, **When** the run ends and its record is sent, **Then** the token is only in the private folder.
3. **Given** a private folder that a repository could commit, **When** the maintainer starts a run, **Then** no session starts.
4. **Given** a field that breaks its rule, **When** the record is written, **Then** it keeps a predefined reason and the validated cost, and the runner says so.

### User Story 2 - Costs and results go only where measurements go (Priority: P1)

The maintainer named a private repository for measurements. The record of each run goes there too, and a run without one works the same and keeps its record here.

**Why this priority**: The records hold costs, which the maintainer keeps private.

**Independent Test**: Run with no repository named, with one that leads to the spec store, with one that can't be reached, and with a good one.

**Acceptance Scenarios**:

1. **Given** a private repository that passes wfctl's checks, **When** a run ends, **Then** its record is there, and nothing else from the run is.
2. **Given** no repository, a refused one, or a failed push, **When** a run ends, **Then** the record stays on this machine, the runner says why, and the result is the same.
3. **Given** a record that wasn't sent, **When** the next run or recheck ends, **Then** it's sent once.
4. **Given** any run, **When** the public summary is written, **Then** it has no cost.

### User Story 3 - A reader can tell what was checked again (Priority: P1)

The maintainer reads a report and knows whether each result comes from the evidence on this machine or from what was recorded.

**Why this priority**: Evidence is on one machine only, so a result can outlive the files that support it.

**Independent Test**: Report and compare the same runs with the evidence present, missing, and changed.

**Acceptance Scenarios**:

1. **Given** the evidence on this machine, **When** the maintainer runs a report, **Then** each result reads as checked again.
2. **Given** only a record, **When** the maintainer runs a report, **Then** each result reads as recorded, with its date and the version of the checks.
3. **Given** evidence that changed after the run, **When** the maintainer runs a recheck, **Then** that attempt is refused, and its recorded result still shows.
4. **Given** two runs, and one attempt whose evidence is missing, changed, or incomplete, or whose result today's checks didn't decide, **When** the maintainer compares them, **Then** nothing is compared, and the runner names the attempt and the reason and exits 2.

### User Story 4 - A failure leaves no session and no login behind (Priority: P2)

The runner is killed, or a login is about to end. No session keeps running, no login file is left, and the report says what the attempt cost.

**Why this priority**: It's rarer than an ordinary run, but a session that keeps running costs money, and a login file is a live credential.

**Independent Test**: Kill the runner at each step, and start it with logins that are missing or about to end.

**Acceptance Scenarios**:

1. **Given** a runner killed with `kill -9`, **When** the cleanup finishes, **Then** no session is running, the temporary folder with the login is gone, and the evidence saved so far is still there.
2. **Given** that killed run, **When** the maintainer asks for its report, **Then** it says the attempt started and its cost is unknown.
3. **Given** a Claude token with less than an hour left, **When** the maintainer starts a run, **Then** no session starts.

### Edge Cases

- A program in the session that writes to Claude Code's output, so a reported model, reason, or cost holds text.
- A cost that's missing, negative, over $1,000, or not a number.
- A folder called `measurement` inside the evidence.
- A repository setting that was right when it was saved and leads to the spec store now.
- A record in the private repository that has results this machine doesn't.
- A record from the private repository with a field that breaks its rule.
- Two checkouts of projects with the same folder name.
- A run whose evidence the maintainer deleted.
- A full disk while evidence or the record is being written.

## Requirements _(mandatory)_

### Functional Requirements

What a session gets:

- **FR-001**: A session MUST get only the variables on the runner's list.
- **FR-002**: A session MUST get an empty home folder inside the run's temporary folder. The only login in it or in its environment MUST be the short-lived Claude token.
- **FR-003**: Build commands MUST NOT get the Claude token.

Evidence:

- **FR-004**: The runner MUST write each attempt's evidence in the private folder, exactly as the session left it. It MUST leave out only what `docs/architecture/scenario-results-from-evidence.md` names.
- **FR-005**: The runner MUST open that folder with wfctl's own function before the first session. If the folder is refused, no session starts.
- **FR-006**: The evidence MUST be where no wfctl sync looks for files.
- **FR-007**: The runner MUST NOT delete, encrypt, or search evidence.

The record:

- **FR-008**: The record MUST hold only the fields in `data-model.md`, and the runner MUST check each value against its rule before writing it.
- **FR-009**: If a value breaks its rule, the record MUST keep only a predefined reason and the validated cost for that attempt, and the runner MUST say so without quoting the value. If a recheck finds the value, the record MUST stay as it was.
- **FR-010**: The runner MUST write nothing in the state folder.
- **FR-011**: The runner MUST check a record it reads from the private repository by the same rules, and refuse one that breaks them.

The private repository:

- **FR-012**: A record MUST be sent only through the measurement sync, to the repository `wfctl measurement-repo` names, after every check that sync makes. The runner MUST NOT have a privacy check of its own.
- **FR-013**: If no repository is named, or it's refused, or the send fails, the record MUST stay on this machine. The runner MUST say why, and the run's result and exit code MUST NOT change.
- **FR-014**: A later run or recheck MUST send what's missing, and sending twice MUST add nothing.
- **FR-015**: The public summary MUST NOT have a cost.

Results:

- **FR-016**: A report MUST label each result as checked again here, recorded, or recorded with changed evidence.
- **FR-017**: A recheck MUST be refused for an attempt whose evidence doesn't match its digest.
- **FR-018**: The runner MUST compare two runs only when their setups match and today's checks gave a decided result of every attempt from its complete evidence on this machine. Otherwise, it MUST say why, exit 2, and print no counts. A recorded result MUST NOT stand in for evidence.
- **FR-019**: A recheck MUST add to the record and never replace an earlier result.

Before and after a session:

- **FR-020**: A run MUST NOT start a session without a Claude token that has at least an hour left. The runner MUST check again before each attempt and each later session. If a later session can't start, the attempt reads as stopped early.
- **FR-021**: If the runner is killed, its session MUST end and its temporary folder MUST be deleted without another command. The evidence saved so far MUST stay.
- **FR-022**: The record MUST show each attempt that started, and a report MUST NOT say that one of them never started.
- **FR-023**: The plan MUST say where evidence goes, whether a record will be sent, and warn if `CLAUDE_CODE_OAUTH_TOKEN` is set.
- **FR-025**: The record MUST hold everything a result depends on, so a deleted or cut-off file of quotes changes no result.
- **FR-026**: A name the reader doesn't know MUST NOT make a record unreadable, MUST NOT be printed, and MUST NOT let its attempt read as a pass.
- **FR-027**: Only one program at a time MUST write a run's record. A run that's still going MUST NOT be sent or checked again.
- **FR-028**: An attempt whose evidence is incomplete, or that never ended, MUST NOT count, in a report or after a recheck.
- **FR-029**: The runner MUST refuse a model or an effort the record can't hold, before the first session.
- **FR-024**: The README MUST say where evidence is kept, that nothing is removed from it, that nothing deletes it and how the maintainer can, what a lost machine loses, that a credential in it stays readable by any program under the same account, and what to do about one. It MUST also say what a run doesn't protect: what the agent being tested can open, send out, and change, and which changes to saved evidence and results go unnoticed.

## Key Entities _(include if feature involves data)_

- **Evidence**: everything an attempt saves. It exists only on the machine that ran it.
- **Record**: `record.json`, one for each run. It has only fixed fields.
- **Digest**: one SHA-256 for the files a session left in an attempt.
- **Private repository**: the clone that `wfctl measurement-repo` names.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: With a made-up secret in every place an attempt saves and every field Claude Code reports, a search of the state folder, the spec folder, and the private repository finds none of them.
- **SC-002**: For every saved example, 258 on 2026-12-31, the record gives the same result as the full evidence.
- **SC-003**: In 30 kills at random moments, no session keeps running and no login file is left.
## Validation Strategy _(mandatory)_

- `uv run wfctl verify` runs the full tests, ruff, mypy, the release note check, and the import check.
- `uv run pytest -q -n 4 tests/test_live_scenarios_*.py` covers the runner. The tests use made-up secrets and a stand-in `claude`, so they start no agent session.
- The first live run has to confirm that a real session works with only these variables and the short-lived token. That run needs its own approval.

## Assumptions

- Pre-specify design context loaded from `design.md`.
- The short-lived Claude token lasts through a session, and an hour is enough.
- The repository the maintainer names is private. wfctl can't confirm that on every Git host.

## Out of Scope

- Secrets that other programs write to the state folder (#1490).
- Secrets that agents print outside live scenarios (#866), and saved conversations (#1404).
- Moving evidence between machines, backing it up, or encrypting it.
- Recording the maintainer's decision on a pending review.
- Full sandboxing of a session.
