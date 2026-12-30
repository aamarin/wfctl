# Feature Specification: Live scenario results never save a secret

**Feature Branch**: `1432-scenario-secrets`
**Created**: 2026-12-29
**Status**: Draft
**Input**: `design.md`, approved by the maintainer on 2026-12-29, and issue #1432

A maintainer can run a live scenario without a password, token, or key from their machine ending up in the saved results. The runner removes secrets from an attempt before anything reaches the state folder, which a hook pushes at the end of every Claude Code session. When a removal changes what a check finds, the maintainer decides instead of the runner.

## Clarifications

### Session 2026-12-29

- Q: Which variable names suggest a secret? → A: A name that contains `TOKEN`, `KEY`, `SECRET`, `PASSW`, `PASSPHRASE`, `CREDENTIAL`, `AUTH`, or `COOKIE`, in any letter case.
- Q: What happens when a place that holds a known secret exists but can't be read? → A: Before a session, the run stops. After a session, the attempt isn't stored. A place that doesn't exist holds no secret.
- Q: How often does the runner repeat the gitleaks and token checks? → A: Both run before each attempt, and the token check also runs before each later session. A failure stops the run.
- Q: What happens to an attempt whose first session finished, when a check stops its next session? → A: The runner cleans, verifies, and stores it as an attempt that stopped early.
- Q: How does the runner name a push address that has a login in it? → A: By its host and repository path only.

### Session 2026-12-30

- Q: Can a piece of a login be stored when the rest was cut off? → A: No. The runner also removes each piece of 16 or more characters. The maintainer decided this.
- Q: What does the run's record keep for an attempt that isn't stored? → A: Only a predefined reason and a validated cost, with no text from the session. The maintainer approved this, and AC3 in the issue now says it.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - No secret reaches the synced folder (Priority: P1)

The maintainer starts a run. The agent under test prints a token, and the stored results show a marker with the token's name where the value was.

**Why this priority**: A pushed secret can only be fixed by replacing it, and no live scenario can run until this works.

**Independent Test**: Run a stand-in session that puts made-up secrets in every place an attempt saves, then open every stored file, archive, and Git object and search for them.

**Acceptance Scenarios**:

1. **Given** a variable that isn't on the runner's list, **When** a session starts, **Then** the session's environment doesn't have it.
2. **Given** a session that prints a known token, **When** the attempt is stored, **Then** the token is in no stored file, and its marker is.
3. **Given** a session that's still running, **When** another program commits the state folder, **Then** the commit has nothing the session produced.
4. **Given** a session that commits a token to Git, **When** the attempt ends, **Then** nothing the session produced is stored, and the runner says why.

### User Story 2 - A result stays honest after a removal (Priority: P1)

The maintainer reads a report and can trust every pass in it, even when a secret was removed from the evidence.

**Why this priority**: In the trials, a removal turned 4 checks that needed a person into a pass.

**Independent Test**: Judge each of the four trial cases before and after the removal, and find "review pending" both on the first look and on a recheck.

**Acceptance Scenarios**:

1. **Given** a check that asks for a person on the raw files and passes on the clean copy, **When** the attempt is stored, **Then** the check reads "review pending".
2. **Given** that stored attempt, **When** the maintainer runs a recheck or a comparison, **Then** the check still reads "review pending".
3. **Given** an attempt with nothing removed, **When** it's stored, **Then** its files and results are the same as before this change.

### User Story 3 - A failure loses evidence, not credentials (Priority: P2)

A search breaks or the runner is killed. The maintainer sees that the attempt started, why it wasn't stored, and what it cost. No raw file is left.

**Why this priority**: It's rarer than an ordinary run, but raw files left on the disk would hold live credentials.

**Independent Test**: Break the search partway, and kill the runner at each step, while another process watches the state folder.

**Acceptance Scenarios**:

1. **Given** a search that fails partway, **When** the attempt ends, **Then** the state folder has only the run's record, with a predefined reason and the cost.
2. **Given** a runner killed with `kill -9`, **When** the cleanup finishes, **Then** no session is running and no raw file is left.
3. **Given** that killed run, **When** the maintainer asks for its report, **Then** it says the attempt started and its cost is unknown, and never that it didn't start.

### User Story 4 - A run that can't be safe doesn't start (Priority: P2)

The maintainer finds out about a missing scanner, a public repository, or an expired login before paying for a session.

**Why this priority**: Each of these would otherwise waste a paid session or publish its results.

**Independent Test**: Set up each problem with stand-ins for `gh`, `gitleaks`, and `claude`, and find that no session starts.

**Acceptance Scenarios**:

1. **Given** a state repository with one public push address, **When** the maintainer starts a run, **Then** no session starts, and the runner names the address.
2. **Given** a gitleaks that misses a made-up secret, **When** the maintainer starts a run, **Then** no session starts.
3. **Given** a private state repository, **When** the maintainer asks for the plan, **Then** the plan names the repository and says that GitHub reports it as private.

### Edge Cases

- A secret split across two lines of the program record, or written in another encoding.
- A secret beside `gitleaks:allow`, or an attempt with its own `.gitleaks.toml`.
- A file the runner can't open, such as an unknown compressed format or a damaged Git object.
- A login that Claude Code renews during a session.
- A login file that exists but can't be read, before or after a session.
- A gitleaks that stops working, or a token that runs low, partway through a run.
- A push address with a login in it, such as `https://user:<token>@host/repo`.
- A check that's added or changed after the attempt was stored.
- A cost that's missing, negative, or not a number.
- A full disk while the attempt is being stored.
- A state folder that isn't a Git repository, or has no remote.

## Requirements _(mandatory)_

### Functional Requirements

What a session gets:

- **FR-001**: A session MUST get only the variables on the runner's list, as `design.md` gives it.
- **FR-002**: A session MUST get an empty home folder inside the attempt's temporary folder, and the only login in it or in its environment MUST be the short-lived Claude token.
- **FR-003**: Build commands MUST NOT get the Claude token.

What is removed:

- **FR-004**: The runner MUST remove every known secret of 8 characters or more, in each form `design.md` lists, and every token format that gitleaks or the runner's own Claude pattern finds. It MUST also remove each piece of 16 or more characters in a row from a Claude or GitHub login, since other programs can cut a login short before the runner sees it. This covers every file an attempt saves.
- **FR-005**: The known secrets MUST be read before and after each session. They're the Claude login and its refresh token, the GitHub login, and each variable in the maintainer's environment whose name contains `TOKEN`, `KEY`, `SECRET`, `PASSW`, `PASSPHRASE`, `CREDENTIAL`, `AUTH`, or `COOKIE`, in any letter case. If a place that holds one of them exists but can't be read, the run MUST stop when that happens before a session, and the attempt MUST NOT be stored when it happens after one.
- **FR-006**: The search MUST ignore anything an agent writes to turn it off.
- **FR-007**: If a secret is in a Git object, a branch name, or a file name, the attempt MUST NOT be stored.
- **FR-008**: If a file's text changes, its old Git ID and SHA-256 MUST be replaced everywhere the attempt records them.

What reaches the synced folder:

- **FR-009**: The runner MUST NOT write anything a session produced under the state folder before it opens the clean copy from the start and searches it again.
- **FR-010**: If the clean copy can't be verified or stored, the runner MUST leave nothing the session produced in the state folder. The run's record MUST keep one predefined reason, and the cost if it's a finite number that isn't negative.
- **FR-011**: A file the runner can't open MUST count as not verified.
- **FR-012**: A recommendation MUST be searched before it's saved, and refused if it holds a secret or the search can't run.
- **FR-013**: A message from the runner MUST name a secret's variable or kind and never its value. If an attempt isn't stored, the message MUST have no text from its files. A push address MUST be shown as its host and repository path only, since it can have a login in it.

Results:

- **FR-014**: If a removal changes a check's kind of finding, its chance, its possible answers, or the calls it judged, or if the raw files couldn't be judged, the check MUST read "review pending".
- **FR-015**: In an attempt with a removal, a recheck or a comparison MUST read "review pending" for a check whose finding differs from the first one saved, for a check whose first finding was pending because of a removal, and for a check added later. A failure that was already saved still counts beside it.
- **FR-016**: An attempt with nothing removed MUST be stored byte for byte.

Before and after a session:

- **FR-017**: A run MUST NOT start a session unless GitHub reports every push address of the state repository as private. A state folder with no push address is allowed, and the plan says so.
- **FR-018**: A run MUST NOT start a session if gitleaks is missing or misses a made-up secret, or if there's no Claude token with at least an hour left. The runner MUST check both before each attempt, and check the token again before each later session of that attempt. If a check fails, the run MUST stop, so no later attempt is paid for and lost. If a session of the attempt already finished, the runner MUST clean, verify, and store the attempt as one that stopped early.
- **FR-019**: When an attempt ends, stored or not, the runner MUST delete its temporary files. If the runner is killed, its session MUST end and its temporary files MUST be deleted without another command.
- **FR-020**: The run's record MUST show each attempt that started, and a report MUST NOT say that one of them never started.
- **FR-021**: The runner's README MUST say what is removed, what can still get through, and what to do if a secret is saved.

## Key Entities _(include if feature involves data)_

- **Known secret**: a value the runner reads from the maintainer's machine, with the name that appears in its marker.
- **Raw files**: what an attempt saves while its sessions run. They exist only in the temporary folder.
- **Clean copy**: the attempt after removal. It's stored only once it's searched again.
- **Run record**: `run.json`. It lists each planned attempt, whether it started, and the reason and cost of one that wasn't stored.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: With a made-up secret in every place an attempt saves, a search of everything in the state folder finds none of them.
- **SC-002**: Every saved example, 247 on 2026-12-29, is stored byte for byte when nothing is removed.
- **SC-003**: Each of the 4 false passes from the trials reads "review pending", on the first look and on a recheck.
- **SC-004**: In 30 kills at random moments, no session keeps running and no raw file is left.

## Validation Strategy _(mandatory)_

- `uv run wfctl verify` runs the full tests, ruff, mypy, the release note check, and the import check.
- `uv run pytest -q -n 4 tests/test_live_scenarios_*.py` covers the runner. The tests use made-up secrets and a stand-in `claude`, so they start no agent session.
- The first paid run has to confirm that a real session works with only these variables and the short-lived token. That run needs its own approval.

## Assumptions

- Pre-specify design context loaded from `design.md`.
- The short-lived Claude token lasts through a session, and an hour is enough.
- Cleaning an attempt takes seconds.

## Out of Scope

- Checking the state repository's privacy at every push (#1358).
- Secrets that agents print outside live scenarios (#866), and saved conversations (#1404).
- Recording the maintainer's decision on a pending review.
- Taking cost out of the public summary.
- Full sandboxing of a session.
