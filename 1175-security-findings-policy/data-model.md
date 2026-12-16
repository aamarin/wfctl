# Data model: Review reports stay local unless the project allows sync

## Private folder

`$XDG_STATE_HOME/wfctl-private/<project>/<branch>/`, where `XDG_STATE_HOME` defaults to `~/.local/state`. It holds one branch's reports and held findings, in the layout the state dir uses.

```text
wfctl-private/                      mode 0700, set each time wfctl uses it
├── .gitignore                      one line: *
├── .edits/                         edits saved around a rebase
└── <project>/<branch>/
    ├── .written-by/                one file for each checkout that wrote here, named by its ID
    ├── reviews/<group>/runs/<NNN>/
    │   ├── <id>.md                 a reviewer's report
    │   ├── <id>.before-format.md   the copy kept before a format fix
    │   ├── findings.json
    │   └── brief.md
    └── held-findings/<NNN>-<6 hex digits>.md      mode 0600
```

Rules:

1. wfctl computes the path from the repository and the branch. `WFCTL_STATE_DIR` doesn't change it.
2. wfctl resolves links, then refuses to write if the folder is inside the state dir or `$XDG_STATE_HOME/wfctl` (FR-004).
3. Only a command that writes creates the folder. A command that reads, including the worktree guard, doesn't.
4. Each mark in `.written-by/` is named by the checkout's ID. The file holds the checkout's path for the person who reads it, and its content decides nothing. A mark called `unknown` stands for a checkout with no ID, or for reports that were there with no mark.
5. The path alone can name more than one branch folder, since a branch's name and a reviewer's copy can both hold a `reviews` folder. A command that writes leaves its mark in each one. The store sends a file only if each one holds this checkout's mark and no other.

## Sensitive path

One function decides whether a path names a report. Everything under `reviews/` and `held-findings/` is sensitive except a short list of files that hold commits and counts, such as `run.json`. The list is in `plan.md` § Which files are sensitive. A new kind of file stays local until someone adds it to the list. The function reads only the path, never the disk, and it ignores letter case in the two folder names (FR-022).

## ReviewFolders

A frozen dataclass in `wfctl/evidence/_folders.py`.

| Member | Meaning |
| --- | --- |
| `state` | The branch's state dir |
| `private` | The branch's private folder |
| `run_file(group, number)` | `run.json` in the state dir |
| `new_file(group, number, name)` | Where a new report, or a file built from one, is written: always private |
| `find(group, number, name)` | The existing file, private first and then the state dir, or `None` |

`Run.path` stays the run's folder in the state dir, and `Run` gains the folders it was read with. The module also holds every path built under `reviews/` and the function that decides whether a path is sensitive, so the reader and the store can't disagree.

## Sync setting

`sync_security_findings` in the trunk's `wfctl.json`.

| Value on the trunk | Reports | Printed reason | Exit code |
| --- | --- | --- | --- |
| `true` | Go on to the GitHub check | — | — |
| `false` or missing | Stay local | None | 0 |
| Any other value, or a trunk wfctl can't read | Stay local | Why wfctl couldn't use the setting | 0 |

## Release

The answer `wfctl/session/_release.py` returns.

| Field | Meaning |
| --- | --- |
| `allowed` | Whether this project's reports can leave: the setting is on, there's one push address, and GitHub confirms it's private |
| `reason` | Why not, with no address in it. `None` when the setting is off |
| `sync_on` | Whether the trunk allows sync, which decides between exit 0 and exit 1 |

## One store run

`plan.md` § One store run lists the steps. The outcomes it adds are:

| Outcome | When | Exit code |
| --- | --- | --- |
| Reports sent | The release check allowed it and the push worked | 0 |
| Reports stayed, the rest pushed | The setting is on, and a check or the report push failed | 1 |
| `reports_held` | A push would send reports already in the history, or the store can't tell | 1 |
| Arrival unknown | The report push failed, and the store can't read the address to see whether the reports arrived | 1 |
| Release withdrawn | The setting or GitHub's answer changed after the report commit was built | 1 |
| Addresses changed | The push addresses differ from the ones the store checked | 1 |

The last two push nothing, and so does `reports_held`. They change no commit's content. If the store stops after its rebase, the user's unpushed commits have new ids, as they do after any rebase.
