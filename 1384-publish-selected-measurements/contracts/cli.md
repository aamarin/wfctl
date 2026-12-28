# CLI contract: Measurements stay private by default

## Removal hook and `wfctl cleanup`

| Case | Output | Worktree |
| --- | --- | --- |
| Saved, no path set | `✓ measured 41-x, saved on this machine` | removed |
| Saved and sent | `✓ measured 41-x, saved and sent to the private repository` | removed |
| Saved, not sent | `⚠ measured 41-x, saved on this machine but not sent (<reason>)` and `    run \`wfctl store measurements\` to send it` | removed |
| Not saved | `✗ couldn't save the measurement for 41-x (<reason>)`, then `Try again:` and `Remove anyway:` with their commands | kept |
| The branch isn't known | `⚠ not measured: couldn't find the worktree's branch (<reason>)` | removed |
| No branch checked out | `ℹ no branch checked out, so there's nothing to measure` | removed |

`wfctl cleanup` prints the handle first, as its other lines do.

The reason prints as soon as saving fails, and the commands print last. If the other files aren't saved by then, `Save the other files first:` and its command come ahead of `Remove anyway:`.

## `wfctl store specs`

- Files left out: `ℹ left out 3 measurement files, which stay private`, after the store's own lines. The exit code doesn't change.
- Unpushed commit: `✗ not pushed: commit 1a2b3c4 holds a measurement`, then these lines. Exit 1.
  - `    every branch's store fails until that commit is undone`
  - `    to undo it and keep every file, run \`git -C <root> reset @{u}\`, then:`
  - one line for each spec folder those commits hold, such as `      WFCTL_BRANCH=41-x wfctl store specs`

## `wfctl store state`

A measurement under the state folder is never committed. An unpushed commit that holds one stops the push, as a review report does, and the message says "review reports or measurements".

## `wfctl store measurements`

- `✓ sent 2 measurements to the private repository`
- `✓ every measurement is already in the private repository`
- `ℹ no private repository set, so measurements stay on this machine`, then the command that sets one
- `✗ measurements not sent (<reason>)`, exit 1
- `ℹ 1 measurement not sent, since another checkout of this project wrote to it: <folder>`

It exits 1 when the path is refused or something wasn't sent, and 0 otherwise.

## `wfctl measurement-repo [PATH] [--unset]`

- No argument prints the path, or that none is set.
- `PATH` checks the checkout and saves its absolute path. It refuses a path that can't be used, says why, and exits 1.
- `--unset` removes the setting. With `PATH` as well, it exits 2.
- It refuses to save when Git tracks the manifest.

The reasons it refuses a path:

1. `it's the code repository`
2. `it's the spec store`
3. `it's the state repository`
4. `its remote is the same repository as the code's`, `the spec store's`, or `the state repository's`
5. `it isn't the top of a Git checkout`
6. `its branch has no upstream to push to`

## `wfctl measure`

The output doesn't change, except that the folder it prints is the private one. A private folder that can't be used prints `✗ nothing written: <reason>` and what to change, and exits 1.