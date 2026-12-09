# CLI contract: The GitHub tracker backend is built into wfctl

Every line a user sees change. Everything else prints what it prints today.

## `wfctl install-skills` (any flags)

When the retirement step deleted or backed up at least one recorded copy:

```
ℹ Removed 6 github tracker files wfctl installed — it now uses the copy built into wfctl
```

The count is the number of paths deleted, backed up, or unlinked, and the noun is `file` when it's 1. Symlinked parents left alone and items for missing paths aren't counted. When the step backed up at least one edited copy, install's existing backup line covers it, with the step's count added to the run's:

```
ℹ Backed up 1 pre-existing file(s) to .wf-skills-backup/ — restored by wfctl uninstall-skills
```

The step leaves an item alone and keeps it on record when the copy's path runs through a symlinked folder. It does the same when the item's recorded backup does, and when an edited copy's backup destination does. The warning names the link:

```
⚠ .wf-skills-backup is a symlink, so .agents/trackers/github-board.sh was left alone
```

A recorded backup outside `.wf-skills-backup/` is never restored, since every backup wfctl makes is inside it:

```
⚠ its recorded backup src/app.py is outside .wf-skills-backup, so .agents/trackers/github.json was left alone
```

The first-install prompt changes from `No issue tracker configured. wf-skills ships a GitHub backend (.agents/trackers/github.json, via the \`gh\` CLI).` to `No issue tracker configured. wfctl has a GitHub backend built in (via the \`gh\` CLI).` The skip message's `GitHub   … install-skills --tracker github` line stays, and its last sentence drops "and your edits to its config", since the GitHub backend has no config in the repository.

The `--tracker` option's help keeps its custom-backend wording and says `github` is built in. Every skill that told a user to refresh the GitHub backend with `install-skills --tracker <name>` now says the GitHub backend updates with wfctl, and keeps `--tracker <name>` for a custom backend.

## `wfctl uninstall-skills`

New, for a `retired` record whose path is occupied:

```
⚠ .agents/trackers/github-board.sh exists, so its backup .wf-skills-backup/.agents/trackers/github-board.sh was left in place
```

## `wfctl doctor`

New, when the manifest's tracker is `github` and `.agents/trackers/github.json` exists with no live item recording it:

```
ℹ .agents/trackers/github.json isn't used — wfctl's built-in github backend is.
  Delete it, or rename it to use it as a custom backend.
```

The notice leaves the exit code unchanged. `doctor` no longer lists any `.agents/trackers/github*` path as dropped, orphaned, or no longer shipped.

## `wfctl tracker-check github`

Validates the built-in copy through the same loader dispatch uses, and names `<package>/tracker/backends/github/github.json` where it named `.agents/trackers/github.json`. A `{backend_dir}` token in any verb is valid.

`tracker-check <name>` prints `Checking <path>` first for every backend, custom ones included, so the user sees which file was read.

## `wfctl issue <verb>` with a broken built-in config

The built-in GitHub config ships inside wfctl, so the notice for a missing or invalid one says `Reinstall or upgrade wfctl` where a custom backend's says `Fix it with the /scaffold-tracker skill`.

## `wfctl issue start|stop <n>` on a board with no such column

```
⚠ github board: no column "In Progress" on project 'wfctl' — 266 left in Backlog.
```

On stdout, so `wfctl issue` passes it through, and exit 0. An issue on no board keeps `ℹ #266 is on no board carrying a 'In Progress' status — nothing set`.

## Argv shown for a GitHub verb

Script tokens print as absolute paths into the installed package, such as `/…/site-packages/wfctl/tracker/backends/github/github-board.sh`.
