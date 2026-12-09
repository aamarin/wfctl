---
status: proposed
governs: trackers
---

# A tracker verb names its scripts through a `{backend_dir}` placeholder

## Context

The GitHub backend's `start`, `stop`, `create`, `state`, `parent`, and `branch` verbs run shell scripts kept beside `github.json`. Previously, every verb named its script by a fixed path relative to the repository, such as `.agents/trackers/github-board.sh`, because `install-skills` copied the scripts there.

Once wfctl reads the GitHub backend from its own package (`github-backend-is-built-in.md`), the scripts sit in the installed wheel, and their path changes with every machine and every virtual environment. A path written into `github.json` can't name them.

## Verified

- `wfctl/tracker/_tracker.py:394` and `:507` run every verb with `cwd=repo_root`. The scripts call `gh`, which finds the repository from the working directory.
- `wfctl/tracker/_tracker.py:26` matches a placeholder as `\{(\w+)\}`, and `_substitute` (`:259`) fills it from a `params` dictionary. `re.sub` doesn't rescan a value it inserted, so an issue title containing `{backend_dir}` stays literal text.
- `wfctl/tracker/_tracker.py:384` and `:496` add `{me}` as `{"me": identity, **params}`, so a value the caller passes under `me` wins over the config's `identity`.
- `wfctl/tracker/_tracker.py:204` reads a config only from `repo_root/.agents/trackers/<name>.json`.

## Assumed

- No custom backend in use today names its scripts with a path it expects wfctl to leave alone. If one does, it keeps working, since a template with no `{backend_dir}` is unchanged.

## Direct baseline

The verbs keep their relative paths, and wfctl runs each verb with its working directory set to the backend's folder. The GitHub backend's scripts then resolve as `./github-board.sh`, and a custom backend's as `./<script>` under `.agents/trackers/`.

## Decision

The loader returns a backend's config together with the folder it was read from. For `github` that folder is inside the `tracker` package, and for a custom backend it's `.agents/trackers/`. wfctl fills `{backend_dir}` with that folder's absolute path, the same way it fills `{id}`, and verbs keep running from the repository root.

`{backend_dir}` is reserved. `validate_config` allows it in every verb, as it does `{me}`, and wfctl adds it after the caller's parameters, so no caller value replaces it. That is the opposite order from `{me}`, since a wrong `{me}` changes whose issues a list shows, while a wrong `{backend_dir}` runs a different script.

## Diagram

```
          baseline                                 decision

          ┌─────────────┐                          ┌─────────────┐
          │ github.json │                          │ github.json │
          └──────┬──────┘                          └──────┬──────┘
                 │ names ./script                         │ names {backend_dir}/script
═══ tracker package / the repository ══════════════════════════════════════════════
                 ▼                                        ▼
          ┌─────────────┐  cwd = backend dir       ┌─────────────┐  cwd = repo root
          │  dispatch   │──────────► gh            │  dispatch   │──────────► gh
          └─────────────┘  finds no repo           └─────────────┘  finds the repo
                                                    fills {backend_dir} (new)
```

Both graphs have the same components and the same boundary. They differ by one arrow: in the baseline the working directory moves to the backend's folder, so `gh` loses the repository. The decision keeps the working directory and adds one filled placeholder instead.

## Considered

- Running each verb from the backend's folder. We didn't choose this because `gh` finds the repository from the working directory, so every script would need the repository passed in and a `cd` back, and so would every custom backend's.
- An environment variable, such as `WFCTL_BACKEND_DIR`, set for each verb. We didn't choose this because `tracker-check` prints each verb's argv, and a path held in the environment doesn't appear there, so a reader can't see which script runs.
- A hidden `wfctl` subcommand that runs a named script. We didn't choose this because it adds a command and its tests to do what one placeholder does.

## Consequences

A fix to a GitHub backend script reaches a repository with the wfctl upgrade, and a custom backend can keep scripts beside its config without spelling out the repository-relative path.

`tracker-check` and `wfctl issue` print the filled argv, so the absolute path into the wheel appears in their output. That path is long, but it names the script that ran.

## Verification

- A test dispatches the built-in `start` verb from a repository with no `.agents/trackers/` and asserts the argv names the package's `github-board.sh`.
- A test passes `backend_dir` as a caller parameter and asserts the backend's folder still fills the placeholder.
- A test passes a title containing `{backend_dir}` to `create` and asserts it arrives unchanged.

## Log

- 2026-12-08  proposed  — #266: the GitHub backend moves into the `tracker` package, so its scripts no longer sit at a fixed path in the repository
