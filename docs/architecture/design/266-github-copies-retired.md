---
status: proposed
governs: install-and-drift
---

# Install removes old GitHub backend copies in its own step

## Context

Older installs copied `github.json` and its five scripts into `.agents/trackers/` and recorded each one in `.wf-skills-manifest.json`. Once wfctl reads the GitHub backend from its own package (`github-backend-is-built-in.md`), those copies are never used, and leaving them in place suggests that editing them still changes something.

The level-2 record decides that the first install after the upgrade removes the recorded copies, backs up any copy that was changed, and leaves an unrecorded copy alone (`deletion-follows-recorded-files.md`). This record decides where in `install-skills` that removal happens.

## Verified

- `wfctl/cli.py:7075` deletes a file the last install recorded and this one didn't write only under `--prune`. Before deleting it, it restores the file wfctl backed up when it first overwrote that path, and it takes no backup of the copy it deletes.
- `wfctl/cli.py:7104` keeps such a file on record, marked `orphaned`, when `--prune` isn't passed, and `doctor` then reports it on every run.
- Manifest items record a path and an optional `backup`, and no hash of what wfctl wrote, so install can't tell an edited copy from an older release's copy.
- `wfctl/cli.py:7030` carries the recorded GitHub files forward from one install to the next, and `wfctl/cli.py:11170` has `doctor` report them when the active backend no longer installs them.

## Assumed

- Backing up every copy that differs from the built-in backend is acceptable, even though an unedited copy from an older release also differs and is backed up. If users find the backups noisy, the step could compare against a list of hashes from past releases instead.

## Direct baseline

`_tracker_files("github")` returns no files, so the recorded copies become ordinary orphans. A run with `--prune` deletes them, and a run without it marks them `orphaned` for `doctor` to report.

## Decision

`install-skills` runs a retirement step before it computes orphans. The step takes every recorded item whose path is one of the six GitHub backend files and does three things:

1. If the file differs from the copy built into wfctl, it moves the file to `.wf-skills-backup/` and records the backup.
2. Otherwise, it deletes the file, or restores the backup wfctl took when it first wrote the path.
3. It removes the item from the manifest and prints one ℹ line with the count.

The step runs on every install, with or without `--prune`, since these paths have one known fate. The orphan diff never sees them. A copy at one of those paths that the manifest doesn't record is left alone, and `doctor` reports it as unused.

## Diagram

```
          baseline                                 decision

          ┌──────────────┐                         ┌──────────────┐
          │   manifest   │                         │   manifest   │
          └──────┬───────┘                         └──┬────────┬──┘
                 │ reads                    reads     │        │ reads
═══ wfctl / the repository's .agents/trackers ═════════╪════════╪════════════════
                 ▼                                    ▼        ▼
          ┌──────────────┐                 ┌────────────────┐ ┌──────────────┐
          │ orphan diff  │                 │ retire github  │ │ orphan diff  │
          └──┬────────┬──┘                 │ copies (new)   │ └──────────────┘
   --prune   │        │ no --prune         └───────┬────────┘
             ▼        ▼                            │ backs up if edited, removes
       deleted,    marked orphaned,                ▼
       no backup   reported forever         removed, backup kept
```

Both graphs read the same manifest across the same boundary. The decision adds one component and one arrow, and removes the `--prune` branch for these six paths. A future backend that wfctl stops installing would add its paths to the same step and touch no other arrow.

## Considered

- The baseline, reusing the orphan diff. We didn't choose this because `--prune` deletes an edited copy without a backup, so a repository's changed column names are lost with no way back. A run without `--prune` leaves the copies marked `orphaned`, and `doctor` reports them on every run until someone prunes.
- Adding `.agents/trackers/github*` to `_RETIRED_DIRS`. We didn't choose this because that list names whole directories, and `.agents/trackers/` still holds custom backends.
- Taking a backup in the generic prune path for every orphan. We didn't choose this because it changes what `--prune` does for every retired skill, a wider change than #266 needs.

## Consequences

One install after the upgrade leaves no GitHub backend copy that wfctl wrote, whatever flags it ran with, and an edited copy survives under `.wf-skills-backup/`.

The step is one more place that knows the six GitHub file names. They are kept in one constant next to the step, and the install branch that copied them goes away.

## Verification

- A test installs with a recorded, unchanged `github.json` and asserts the file is gone, the item is off the manifest, and no backup was written.
- A test records an edited `github-board.sh` and asserts it moves to `.wf-skills-backup/` on an install without `--prune`.
- A test records a `github.json` with a prior `backup` and asserts the original file is restored.
- A test leaves an unrecorded `github.json` in place and asserts install keeps it and `doctor` reports it with ℹ and exit 0.

## Log

- 2026-12-08  proposed  — #266: the GitHub backend moves into the `tracker` package, so the copies older installs recorded need removing
