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
- Manifest items record a path and an optional `backup`, and no hash of what wfctl wrote.
- `git log -- wfctl/agents/trackers/` shows 25 commits changing the six files: 13 for `github.json`, 5 for `github-board.sh`, and 1 or 2 for each other script. Three of the files change again in this release, so a comparison against the current copy alone would treat every upgraded repository's copies as edited.
- `wfctl/cli.py:7330` has `uninstall-skills` remove whatever sits at a recorded path before it moves the item's backup back.
- `wfctl/cli.py:7030` carries the recorded GitHub files forward from one install to the next, and `wfctl/cli.py:11170` has `doctor` report them when the active backend no longer installs them.

## Assumed

- No repository installed a GitHub copy from an uncommitted build of wfctl. If one did, its copy matches no committed version, so install backs it up as an edit. That's an extra backup, not a lost one.
- Few repositories still hold a GitHub copy from before 2026-08-17, when wfctl started shipping the tracker files itself (#47). Before that, install copied them from whichever commit of the separate wf-skills repository it fetched, and the fixed set holds none of those versions. Such a copy is backed up as an edit, and a later uninstall puts it back. The restored file is never read, since wfctl no longer uses `.agents/trackers/github*`, so the cost is a stale file the user can delete. We didn't add wf-skills' versions to the set, because no test could rebuild them from this repository's history.

## Direct baseline

`_tracker_files("github")` returns no files, so the recorded copies become ordinary orphans. A run with `--prune` deletes them, and a run without it marks them `orphaned` for `doctor` to report.

## Decision

`install-skills` runs a retirement step before it computes orphans. The step takes every recorded item whose path is one of the six GitHub backend files and does three things:

1. It compares the file's git blob id with a fixed set holding every version of that file wfctl ever committed. If the file matches none of them, the repository edited it, so the step moves it to `.wf-skills-backup/` and keeps a `retired` record of that backup alone.
2. Otherwise, the file is wfctl's own, so the step deletes it.
3. In both cases, if the item carries a backup of an original that wfctl overwrote, the step restores that original to the path. It drops the item and prints one ℹ line with the count.

The set is fixed because wfctl never copies these files again, so no later release adds a version to it.

The step runs on every install, with or without `--prune`, since these paths have one known fate. The orphan diff never sees them. A copy at one of those paths that the manifest doesn't record is left alone, and `doctor` reports it as unused.

Before step 3 moves a backup, the step checks that its recorded path is a path inside `.wf-skills-backup/` with no symlinked folder above it. If it isn't, the step leaves the item alone and prints why. `install-skills --prune` and `uninstall-skills` restore backups from the same manifest, so they make the same check through the same function, `_unsafe_backup`. Without it, a committed manifest could move a file from outside the repository, or any file in it, over an installed path. This gap predates #266, and it is fixed here because review round 1 found it beside this step's check.

`uninstall-skills` moves a `retired` record's backup back only when nothing sits at its path. When something does, such as the original that step 3 restored, uninstall leaves both files and prints a warning naming the backup.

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
- Comparing each copy with the current built-in copy only. We didn't choose this because three of the files change in this release, so every upgraded repository would get backups and `retired` records of wfctl's own stale files, which a later uninstall would put back. `deletion-follows-recorded-files` rejected stale backups like these in its 2026-10-08 amendment.

## Consequences

One install after the upgrade leaves no GitHub backend copy that wfctl wrote, whatever flags it ran with, and an edited copy survives under `.wf-skills-backup/`.

The step is one more place that knows the six GitHub file names, and the set of their past blob ids sits beside them. Both are kept in one constant next to the step, and the install branch that copied them goes away.

## Verification

- A test installs over a recorded copy holding an earlier release's bytes and asserts the file is gone, the item is off the manifest, and no backup was written.
- A test checks the set against `git log` for the six paths, so a missing version fails in CI.
- A test restores an original over a `retired` record's path, runs `uninstall-skills`, and asserts both files survive and the warning prints.
- A test records an edited `github-board.sh` and asserts it moves to `.wf-skills-backup/` on an install without `--prune`.
- A test records a `github.json` with a prior `backup` and asserts the original file is restored.
- Tests give `--prune` and `uninstall-skills` a recorded backup through a symlinked folder, one outside `.wf-skills-backup/`, one of `.`, and one that isn't a string, and assert each is left alone with a warning and nothing outside the backup folder moves.
- A test leaves an unrecorded `github.json` in place and asserts install keeps it and `doctor` reports it with ℹ and exit 0.

## Log

- 2026-12-08  proposed  — #266: the GitHub backend moves into the `tracker` package, so the copies older installs recorded need removing
- 2026-12-08  revised   — plan review PR-001 and PR-002: compare against every committed version rather than the current copy, and keep uninstall from removing a restored original
- 2026-12-08  revised   — review round 1: name the copies from before #47 as an assumption, and check the backup paths for a symlink and for a location outside `.wf-skills-backup/`
- 2026-12-09  revised   — review round 2: `--prune` and `uninstall-skills` make the same backup check, and a malformed backup is refused instead of crashing
