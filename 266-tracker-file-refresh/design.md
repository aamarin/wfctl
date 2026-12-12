# The GitHub tracker backend is built into wfctl

Contexts: install-and-drift, trackers

## Problem Statement

Every repository that uses wfctl's GitHub backend runs the version that ships with the wfctl it invokes, so a fix to the backend reaches the repository with the upgrade and needs no install step.

Currently, `install-skills --tracker github` copies `github.json` and five scripts into `.agents/trackers/`. A bare install, which `/start-session` runs, never refreshes a copy that is already there. As a result, a fixed verb sits unreachable until someone reruns `--tracker github`, and `wfctl doctor` reports the install as current.

## Recommended Direction

wfctl keeps the GitHub backend inside the `tracker` package and reads it from there on every call. A repository never holds a copy, so there is no copy to go stale and no edit to protect.

We first looked at #266's own proposal, a hash per installed file so install could refresh an unchanged copy and leave an edited one alone. We didn't choose it because the hash adds manifest state, a migration, and a `doctor` check, and an edited copy still misses every later fix. Walking through it showed one file with two owners: wfctl owns the commands, and the repository owned only the board column names. Those names stay fixed as "Todo" and "In Progress", since no repository has asked for others and Jira uses "In Progress" too.

A custom backend works as it does today: the repository writes `.agents/trackers/<name>.json`, and wfctl reads it from there.

## What the user sees

The first install after the upgrade removes the copies an older install recorded:

```
ℹ Removed 6 github tracker files wfctl installed — it now uses the copy built into wfctl
ℹ Backed up 1 pre-existing file(s) to .wf-skills-backup/ — restored by wfctl uninstall-skills
```

The second line appears only when a removed copy matched no version wfctl ever shipped, which means the repository edited it. A copy holding a past release's bytes is deleted with no backup.

A `github.json` that the manifest doesn't record, such as one a repository committed, stays on disk. `wfctl doctor` reports it without changing its exit code:

```
ℹ .agents/trackers/github.json isn't used — wfctl's built-in github backend is.
  Delete it, or rename it to use it as a custom backend.
```

When the board has no column with the requested name, `wfctl issue start` warns. Currently it prints the same ℹ line as for an issue on no board, so a mismatch reads like a normal skip:

```
⚠ github board: no column "In Progress" on project 'wfctl' — 266 left in Backlog.
```

Every other state prints what it prints today. A repository with the github backend and no `.agents/trackers/` runs every verb, and install no longer offers to fill the missing files.

Each line has a level-3 consequence:

1. The removal line needs install to know which recorded paths are the GitHub backend's, which `266-github-copies-retired` decides.
2. The backup line needs a comparison against every version wfctl shipped, since the manifest keeps no hash of what wfctl wrote and three of the files change in this release.
3. The unused-copy notice needs `doctor` to tell a recorded copy from an unrecorded one, and it reports only the unrecorded one, since install removes the other.
4. Running with no `.agents/trackers/` needs the scripts to be found in the package, which `266-backend-dir-placeholder` decides.

## Boundaries and Ownership

- wfctl decides which commands run for each GitHub verb. The repository can't, because a copy it holds goes stale with every release, and wfctl can't tell a stale copy from an edited one without a hash per file.
- The repository decides whether it uses the GitHub backend or a custom one, and it writes every file of a custom one. wfctl can't, because only the repository knows the commands for a tracker wfctl doesn't ship.
- wfctl fills `{backend_dir}` with the folder it read the config from. The config can't name that folder, because the package's path differs on every machine and in every virtual environment.

The level-2 record carries the first two decisions in full.

## Structure

What the design rests on, split by whether it was checked against the code:

| Checked | Assumed |
|---|---|
| Verbs run with `cwd=repo_root` (`_tracker.py:394`, `:507`), and the GitHub CLI finds the repository from it. | No custom backend relies on a script path wfctl would change. A template with no `{backend_dir}` is unchanged, so one that exists keeps working. |
| A placeholder is filled only in the template, never inside an inserted value. | No repository installed a copy from an uncommitted build; one that did gets an extra backup. |
| A caller's value overrides `{me}` (`_tracker.py:384`), so `{backend_dir}` is added after the caller's values instead. | |
| The manifest records a path and an optional `backup` per file, and no hash. | |
| Without `--prune`, install keeps a file it stopped writing on record as `orphaned`. With `--prune` it deletes the file and takes no backup (`cli.py:7075`, `:7104`). | |
| The wheel ships data through `graft` lines in `MANIFEST.in`, so the new folder needs one. | |
| `content_hash` hashes the bundle's `agents/` and `specify/` trees as one, which is why the files leave `agents/`. | |

The code that changes:

1. `wfctl/agents/trackers/` moves to `wfctl/tracker/backends/github/`, with a `graft` line. Every verb names its script as `{backend_dir}/<script>`.
2. `_load_tracker_config` returns the config and its folder. The name `github` always resolves to the package, and other names resolve to `.agents/trackers/`. `load_key_pattern` and `tracker-check` follow.
3. `install-skills` loses the GitHub copy loop (`cli.py:6806`), the #260 fill branch (`cli.py:6654`), and the GitHub carry-forward (`cli.py:7030`). It gains the retirement step, which runs before the orphan diff.
4. `doctor` drops the GitHub half of its dropped-tracker scan (`cli.py:11170`) and gains the unused-copy notice.
5. `github-board.sh` warns when the board has no column with the requested name.
6. Text that names the copy changes with it: the `scaffold-tracker` skill ("GitHub ships as `github.json`"), the comment at `.workmux.yaml:89`, the script headers, and `docs/reference.md`.

## Software design decisions

The boundary itself is the level-2 record `github-backend-is-built-in`, which `wfctl arch context` prints.

- docs/architecture/design/266-backend-dir-placeholder.md — a verb names its scripts through a reserved `{backend_dir}` placeholder and keeps running from the repository root
- docs/architecture/design/266-github-copies-retired.md — install removes the recorded GitHub copies in a step of its own, backing up a copy that matches no version wfctl shipped

## Key Assumptions to Validate

- [ ] A wheel built from the branch carries `wfctl/tracker/backends/github/` with the scripts' executable bit. Build it and list its contents.
- [ ] `uv run wfctl issue start` on this repository moves the card through the package's script. Run it in a worktree with `.agents/trackers/` deleted.
- [ ] A repository whose last install recorded an edited `github-board.sh` gets the backup line and the file under `.wf-skills-backup/`. Cover it with a test on a scratch repository.

## MVP Scope

Everything under "The code that changes" ships in one PR. The pieces depend on each other, since the move without the retirement step leaves stale copies, and the retirement step without the move removes files that are still needed.

## Not Doing (and Why)

- A board column setting in `wfctl.json`. No repository has asked for one, and adding it later is a small change that moves no boundary. The column warning makes a mismatch visible.
- A hash per installed file. The built-in backend meets the same need without new manifest state.
- Built-in copies of other trackers. Only GitHub ships today, and a custom backend's files remain the repository's.
- A richer install report. Install keeps its plain ℹ and ✓ lines, and #1070 tracks the redesign.

## Open Questions

None. The level-2 record is accepted, and both level-3 records are proposed.
