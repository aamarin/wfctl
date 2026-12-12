# Feature Specification: The GitHub tracker backend is built into wfctl

**Feature Branch**: `266-tracker-file-refresh`  
**Created**: 2026-12-08  
**Status**: Draft  
**Input**: `design.md` in this spec folder, written by brainstorm for #266. No description was typed.

## Clarifications

### Session 2026-12-08

- Q: When cleanup backs up an edited GitHub copy and drops the file from the manifest, what does `uninstall-skills` do with the backup? → A: Cleanup keeps a record of the backup alone, so `uninstall-skills` moves it back to `.agents/trackers/`, where `doctor` then reports it as unused (FR-009).

## User Scenarios & Testing _(mandatory)_

### User Story 1 - A GitHub backend fix arrives with the upgrade (Priority: P1)

A repository that tracks its issues on GitHub runs the GitHub backend that ships with the wfctl it invokes. When wfctl ships a fix to a GitHub verb, such as moving a card on the project board, the repository gets the fix as soon as it upgrades wfctl. Nobody has to rerun `install-skills --tracker github`.

Previously, `install-skills` copied the backend's config and five scripts into `.agents/trackers/`, and a bare install never refreshed a copy that was already there. A fixed verb stayed unreachable, and `wfctl doctor` still reported the install as current.

**Why this priority**: This is the defect #266 reports, and every other story exists to support it.

**Independent Test**: Delete `.agents/trackers/` from a repository whose manifest names `github`, run `wfctl issue start <n>`, and check that the card moves through the script shipped inside wfctl.

**Acceptance Scenarios**:

1. **Given** a repository on the GitHub backend with no `.agents/trackers/` folder, **When** an agent runs any GitHub verb, **Then** the verb runs the command from wfctl's own copy of the backend.
2. **Given** a repository on the GitHub backend that holds a `.agents/trackers/github.json`, **When** an agent runs a GitHub verb, **Then** wfctl ignores the repository's file and runs its own copy.
3. **Given** a repository on a custom backend named `jira`, **When** an agent runs a verb, **Then** wfctl reads `.agents/trackers/jira.json` as it does today.
4. **Given** a fresh repository, **When** the user runs `install-skills --tracker github`, **Then** the manifest records `github` and install writes nothing under `.agents/trackers/`.

---

### User Story 2 - The first install after the upgrade removes the old copies (Priority: P2)

A repository that an older wfctl installed still holds the copied GitHub files, and the manifest records them as wfctl's. The first install after the upgrade removes them, so nobody edits a file that no longer does anything. If a copy differs from wfctl's own, install backs it up first and says so.

**Why this priority**: Without it, every upgraded repository keeps six files that look live and aren't, and `doctor` reports them on every run.

**Independent Test**: Install with an older wfctl, edit `github-board.sh`, upgrade, and run a bare install. Check the removal line, the backup line, and the backed-up file.

**Acceptance Scenarios**:

1. **Given** a manifest that records the six GitHub files, each holding the bytes of some wfctl release, **When** the user runs `install-skills` with or without `--prune`, **Then** install deletes them, drops them from the manifest, and prints `ℹ Removed 6 github tracker files wfctl installed — it now uses the copy built into wfctl`.
2. **Given** a recorded GitHub file the repository edited, so it matches no version wfctl ever shipped, **When** install runs, **Then** install moves it to `.wf-skills-backup/`, records the backup, and prints the backup line. **When** the user later runs `uninstall-skills`, **Then** the file returns to its original path.
3. **Given** a recorded GitHub file whose manifest item carries a backup of an original that wfctl overwrote, **When** install runs, **Then** install puts the original back at its path.
4. **Given** an install that has already removed the copies, **When** install runs again, **Then** it prints neither line and changes nothing.

---

### User Story 3 - A copy wfctl didn't write is reported, not deleted (Priority: P3)

A repository may hold a `.agents/trackers/github.json` that wfctl has no record of, such as one the repository committed. wfctl never deletes it. `wfctl doctor` tells the user the file isn't used, and how to keep its contents if they still want them.

**Why this priority**: The file is the repository's, so deleting it would remove work wfctl can't prove is its own (`deletion-follows-recorded-files`). The notice keeps the user from thinking their edits still apply.

**Independent Test**: Commit a `.agents/trackers/github.json`, run install, then `doctor`.

**Acceptance Scenarios**:

1. **Given** an unrecorded `.agents/trackers/github.json`, **When** install runs, **Then** the file stays on disk unchanged.
2. **Given** the same file, **When** the user runs `wfctl doctor`, **Then** it prints `ℹ .agents/trackers/github.json isn't used — wfctl's built-in github backend is.` with the line `Delete it, or rename it to use it as a custom backend.`, and its exit code is unchanged by the notice.

---

### User Story 4 - A board column mismatch is visible (Priority: P3)

Board column names stay fixed as "Todo" and "In Progress". When a repository's board has no column with the name a verb asks for, the board script prints a warning naming the column and the project. Currently it prints the same ℹ line, "on no board carrying a 'In Progress' status", for that case and for an issue on no board at all, so a column mismatch reads like a normal skip.

**Why this priority**: With the column names fixed, a repository whose board uses other names would otherwise see only a card that never moves.

**Independent Test**: Run `github-board.sh` against a board with no "In Progress" column.

**Acceptance Scenarios**:

1. **Given** a project board with no "In Progress" column, **When** `wfctl issue start 266` runs, **Then** the user sees `⚠ github board: no column "In Progress" on project 'wfctl' — 266 left in Backlog.` in the command's output, and it exits 0.

### Edge Cases

- A caller passes a parameter named `backend_dir`. wfctl still fills the placeholder with the backend's own folder, since a caller value there would run a different script.
- An issue title contains the text `{backend_dir}`. It reaches the command unchanged, since wfctl fills placeholders only in the config's template.
- A recorded GitHub path is itself a symlink. Install removes the link and never its target, as `--prune` does today, since the link is what wfctl recorded.
- A recorded GitHub path, its recorded backup, or an edited copy's backup destination sits below a symlink. Install leaves the path and its item alone and prints a warning naming the link, so the next install tries again. A recorded backup outside `.wf-skills-backup/` is left alone the same way.
- A recorded GitHub file is already gone from disk. Install drops its item and counts nothing for it.
- A recorded file was edited and its item also carries a backup of an earlier original. Install backs up the edited copy beside the earlier backup, then restores the original to the path, as `--prune` does today. `doctor` then reports the restored file as unused, so both files survive and the user sees which one wfctl ignores. A later `uninstall-skills` finds the original at the path, leaves both files, and prints a warning naming the backup.
- A repository committed the copies an older install recorded. Install still removes them, since the manifest says wfctl wrote them, and `git status` shows the deletions for the user to commit or restore.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: wfctl MUST read the GitHub backend's config and scripts from its own installed package on every call, whatever exists under `.agents/trackers/`.
- **FR-002**: wfctl MUST NOT read `.agents/trackers/github.json` for the backend named `github`.
- **FR-003**: wfctl MUST read any other backend from `.agents/trackers/<name>.json`, as today.
- **FR-004**: A verb's command MUST be able to name a script by the placeholder `{backend_dir}`, which wfctl fills with the absolute path of the folder it read the backend's config from.
- **FR-005**: No caller parameter MAY replace the value of `{backend_dir}`.
- **FR-006**: `tracker-check` MUST accept `{backend_dir}` in every verb, and `tracker-check github` MUST validate wfctl's own copy.
- **FR-007**: `install-skills` MUST NOT write any file under `.agents/trackers/` for the GitHub backend, with or without `--tracker github`, and MUST keep recording the chosen backend in the manifest.
- **FR-008**: On every run, with or without `--prune`, `install-skills` MUST remove each GitHub backend file the manifest records, drop its item except for the backup record FR-009 keeps, and print one ℹ line with the count when it removed any.
- **FR-009**: A recorded file counts as edited when its bytes match no version of that file wfctl ever committed. Before removing an edited file, install MUST move it to `.wf-skills-backup/`, keep a manifest record of that backup alone, and print the backup line. A file matching a committed version MUST be deleted with no backup. `uninstall-skills` MUST move a kept backup back to its original path when nothing is there, and MUST leave both files and print a warning naming the backup when something is. A later install MUST NOT treat that record as a copy to remove, and `doctor` MUST NOT report it.
- **FR-010**: When a removed file's item carries a backup of an original that wfctl overwrote, install MUST restore that original to the path. If the removed file was also edited, install MUST first back it up beside the earlier backup.
- **FR-011**: Install MUST NOT delete a file under `.agents/trackers/` that the manifest doesn't record.
- **FR-012**: When the manifest's tracker is `github`, `wfctl doctor` MUST report a `.agents/trackers/github.json` that no live item records with an ℹ line that leaves the exit code unchanged. A `retired` backup record doesn't count as recording it. `doctor` MUST NOT report any GitHub backend file as drifted, orphaned, or no longer shipped.
- **FR-013**: A change to wfctl's copy of the GitHub backend MUST NOT make `doctor` report the installed skills as out of date.
- **FR-014**: When the issue is on a board that has no column with the requested name, `wfctl issue start` and `stop` MUST show a ⚠ line naming the column and the project, and MUST still exit 0. An issue on no board keeps today's ℹ line.
- **FR-015**: The built wheel MUST carry every file of the GitHub backend, with each of the five scripts executable.
- **FR-016**: Every text that describes the GitHub backend as a copied file, or tells a user to refresh it with `--tracker github`, MUST describe the built-in backend instead: the `scaffold-tracker`, `opening-a-change`, and `start-session` skills, the install prompt and help text, the comment in `.workmux.yaml`, the scripts' headers, `docs/reference.md`, and `AGENTS.md`.

## Key Entities

- **GitHub backend**: wfctl's config mapping each verb to a command, plus five scripts the verbs run. It ships inside the `tracker` package, and only wfctl changes it.
- **Custom backend**: a config the repository writes at `.agents/trackers/<name>.json`, plus any scripts it keeps beside it. Only the repository changes it.
- **Recorded copy**: a GitHub backend file an older install wrote and recorded in `.wf-skills-manifest.json`. The first install after the upgrade removes it.
- **Unrecorded copy**: a file at a GitHub backend path that the manifest doesn't record. wfctl never deletes it, and `doctor` reports it as unused.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: After upgrading wfctl, a repository on the GitHub backend runs the new backend with zero install commands.
- **SC-002**: One install after the upgrade leaves zero GitHub backend files that wfctl recorded, whatever flags it ran with.
- **SC-003**: Every recorded copy the repository edited survives under `.wf-skills-backup/`, so zero edits are lost, and a copy holding a past release's bytes leaves zero backups.
- **SC-004**: A second install after the cleanup changes zero files and prints zero cleanup lines.
- **SC-005**: A board with no matching column produces one ⚠ line that a user can tell apart from an issue on no board.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`, all green.
- The cases in `test-plan.md`, each committed failing first, per `docs/architecture/testing-policy.md`.
- A wheel built from the branch, listed to confirm the backend files and their mode.
- A walkthrough: `uv run wfctl install-skills`, then `uv run wfctl issue start 266` in a worktree with `.agents/trackers/` deleted, and `uv run wfctl doctor` green.

## Assumptions

- Pre-specify design context loaded from `design.md` in this spec folder.
- Board column names stay fixed. A setting in `wfctl.json` is out of scope, since no repository has asked for one.
- No repository installed a GitHub copy from an uncommitted build of wfctl. If one did, install backs that copy up as an edit, which is an extra backup, not a lost one.
- GitHub is the only backend wfctl ships.
