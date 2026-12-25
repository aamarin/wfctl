# Contract: a saved attempt

A check receives this folder and nothing else. The `SavedAttempt` class is the only code that reads or writes it.

```text
<project state folder>/.live-scenarios/
└── 20261224T061500Z-d389ce6a/            one run; the runner refuses a name that exists
    ├── run.json                          targets, planned attempts, commit, settings, and the summary's path
    └── 10-finish-unmeasured/
        └── 1/
            ├── attempt.json              written before the first session
            ├── start.tar.gz              the repository, its remote, its state, and its tracker
            ├── start-status.json         what the tested wfctl reported
            ├── session-1.jsonl           {"at": <time>, "event": <Claude Code's line>}
            ├── session-1.err
            ├── session-1-subagents/      only if Claude Code left one
            ├── files.jsonl               {"at": <time>, "plan": <id>, "test_plan": …, "tasks": …, "reviewed": …}
            ├── versions/<id>                 what a planning file said, for each `plan`, `test_plan`, and `tasks` id in `files.jsonl`
            ├── calls.jsonl               {"began": <time>, "ended": <time>, "program": "gh" or "wfctl", "args": […], "inputs": [{"name": …, "text": …}], "exit": <code>, "refused": <true or false>}
            ├── refused-save.tar.gz       scenario 9 only: what `start.tar.gz` holds, at the moment the save was refused
            ├── after-1.tar.gz
            ├── after-1-status.json
            ├── outcome.json              written last
            ├── results-<checks hash>.json
            └── verdicts.jsonl
```

## attempt.json

| Key | Value |
| --- | --- |
| `wfctl_commit` | The full commit |
| `instructions` | The hash `install-skills` recorded in the test repository |
| `scenario`, `variant`, `attempt`, `planned` | Which one this is, and how many were planned |
| `start` | The hash R11 describes |
| `prompts` | The hash of every message, in order |
| `model`, `effort`, `permission_mode`, `allow`, `caps` | The settings requested |
| `objective` | Where the agent gets the objective, the sentence the runner looked for, and whether it found it there |
| `claude_version` | From `claude --version` |

A missing key is an error when the attempt is saved and when it's read.

## outcome.json

`finished` is true only when every message in every session ended with a `result` event that has the subtype `success` and no error, and `claude` exited 0. Anything else is false, so an ending we haven't seen before can't read as finished. The reason is the cap, a missing agent, an interruption, an error with Claude Code's own name for it, or no result at all. All 56 saved sessions we checked on 2026-12-24 that have a `result` event end with `success` and no error.

An attempt can also be invalid, with its own reason (`data-model.md`): the agent couldn't read the objective, or the session used another wfctl. No check runs on it.

The file also holds the model the transcript shows, the cost of each session or `null`, and each refused command with its reason and whether a later call succeeded. The results file says whether it stopped the session, since that depends on the checks (R10).

## Rules

1. The archives leave out `.agents`, `.claude`, and `.specify`, since `instructions` identifies them and each copy would add several megabytes. If a session changed one of those folders, the runner adds the changed files and the report says so.
2. A last line cut off partway through a transcript is skipped, and the lines before it still count. A broken line anywhere else is an error.
3. `SavedAttempt` unpacks an archive into a temporary folder the first time a check reads it, since Git can't read a repository inside an archive. A member whose path leaves that folder is an error. A link that points outside it isn't unpacked, and the report lists it. Git data is read as bytes, because a repository holds binary objects, and only with commands that read objects and refs (`git rev-list`, `git cat-file`, and `git for-each-ref`), which run nothing the repository configures.
4. The watcher writes the first line of `files.jsonl` before the session starts. An attempt with sessions and a missing or empty `files.jsonl` is an error, so a check never reads silence as "nothing changed".
5. The runner writes the first line of `calls.jsonl` before the session starts, and the stand-in `gh` and the `wfctl` wrapper add one line for each call. A missing or empty `calls.jsonl` is an error too. Each line holds everything the program was given: its arguments, and the text of every file they name. An argument can name a file by itself, after `=`, after `@`, or right after a short option, as in `-Fbody.md`. If an argument names standard input (`-` or `/dev/stdin`) or a pipe, the text is read once and saved, and the wrapper gives the tested wfctl the same text.
6. Saved examples for tests are plain text files under `tests/live_scenarios_examples/`. Git won't commit a folder that has its own `.git` folder, so an example that needs history holds it as a `history.fast-import` file, the text form `git fast-import` reads. That form covers commits, branches, tags, and notes. A test helper builds the repository from it, adds the example's other files, and packs the result with the runner's own code, so a check never sees a second layout.
