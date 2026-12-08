---
status: accepted
diagram: data-flow
governs: install-and-drift, trackers
---

# wfctl reads its GitHub backend from its own package

## Decision

wfctl ships its GitHub tracker backend inside the `tracker` package and reads it from there on every call. `install-skills` no longer copies `github.json` or its five scripts into `.agents/trackers/`, and a file named `github.json` in a repository is never used.

A custom backend works as it does today. The repository writes `.agents/trackers/<name>.json`, and wfctl reads it from there.

## Boundary

![wfctl reads its GitHub backend from its own package, and a repository's copy is never used](drawings/github-backend-is-built-in-data-flow.svg)

A solid arrow is a read or a write during the command. A dotted arrow is the one-time cleanup of copies an older install left behind.

## Context

The GitHub backend maps each verb wfctl uses, such as `view`, `comment`, and `start`, to the `gh` command that runs it. Four of those verbs run shell scripts shipped beside the config.

Previously, `install-skills` copied the config and the scripts into `.agents/trackers/`, and the copy became the repository's to edit. That made sense when the copy was written once and never touched again. #260 started filling in a missing file on a bare install, and #266 asked for a changed file to reach repositories too. Both treat the copy as wfctl's to keep current, while the repository can still edit it, so one file has two owners.

Currently, a fix to the GitHub backend reaches a repository only when someone runs `install-skills --tracker github`. A bare install, which `/start-session` runs, leaves a stale copy in place. `wfctl doctor` then reports the install as current, since it measures the bundle, not the copy.

The `layer-model` record already names this problem: an output that is also an editable copy is a fork nobody declared, and the copy that loses is the one a release ships. `.agents/trackers/` was the one place in `.agents/` where that rule didn't hold.

## Direct baseline

`install-skills` keeps copying the GitHub backend, and a bare install overwrites every file that differs from the bundle. Before it overwrites a file, it backs the file up under `.wf-skills-backup/`. This adds no manifest state and no migration.

This fixes stale copies, but it undoes any edit a repository makes to the backend at every session start. The one edit a repository has a reason to make is a board column name in the `start` and `stop` verbs, and that edit would be lost each time.

## Owns truth

wfctl decides which commands run for each verb when a repository uses the GitHub backend. The repository can't, because a copy it holds goes stale with every wfctl release, and wfctl has no way to tell a stale copy from an edited one without recording a hash of every file it writes.

The repository decides whether to use the GitHub backend or a custom one, and writes every file of a custom one. wfctl can't, because the commands for a tracker it doesn't ship are known only to the repository.

## Considered

- Copy plus a per-file hash. `install-skills` records a hash of each file it writes, refreshes a file that still matches, and leaves an edited one alone. This was #266's proposal. It meets every requirement, but it adds state to the manifest, a migration for every manifest written before it, and a `doctor` check. One file still has two owners, so the edited copy still misses every later fix. We didn't choose this because the built-in backend meets the same requirements without new state.
- The direct baseline, refreshing with a backup. We didn't choose this because it undoes a repository's column names at every session start.
- Column names as a setting in `wfctl.json`, beside the built-in backend. We didn't add the setting, since GitHub's default board columns are "Todo" and "In Progress", Jira also calls its column "In Progress", and no repository has asked for other names. A repository whose board names its columns differently gets a warning that the card didn't move. Adding the setting later is a small change that moves no boundary.

## Consequences

The `tracker` package holds the GitHub backend as package data, since it's the layer that translates wfctl's verbs into each tracker's commands. The files leave the install bundle, because install copies that bundle into repositories and hashes it as one tree to decide drift. A file kept there that install never copies would mark every layer stale each time the GitHub backend changes.

A verb's argv can name a script by a placeholder that wfctl fills with the backend's own folder, the same way it fills `{id}`. The GitHub backend uses it for its four scripts, and a custom backend can use it for scripts it keeps beside its config.

A fix to the GitHub backend reaches a repository when wfctl is upgraded, with no install step. A repository using `uv run wfctl` gets the backend from the branch it runs, so a change to the backend is tested the same way as any other code change.

The first install after the upgrade removes the copies an older install recorded in the manifest. If a copy differs from the version it replaces, the install backs it up first and says so. A copy wfctl has no record of, such as one a repository committed, is never deleted, following `deletion-follows-recorded-files`. Instead, `wfctl doctor` reports it as unused, without changing the exit code.

The board script warns when the issue is on a board that has no column with the name it was asked for. Currently it prints one ℹ line, "on no board carrying a 'In Progress' status", for both an issue on no board and a board whose columns are named differently. Since only the second case means the fixed column names don't fit, it gets its own ⚠ line naming the column and the project.

## Log

- 2026-12-08  proposed    — #266: a GitHub backend fix didn't reach repositories that already had a copy
- 2026-12-08  accepted    — approved at the permission prompt · drawing drawings/github-backend-is-built-in-data-flow.svg sha256:2e82ed71bd40
- 2026-12-08  amended     — #266 plan: the board script already prints an ℹ line when no column matches, so the consequence now says it separates a board missing the column from an issue on no board, rather than replacing silence
- 2026-12-08  accepted    — approved at the permission prompt · drawing drawings/github-backend-is-built-in-data-flow.svg sha256:2e82ed71bd40
