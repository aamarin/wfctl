# Letting wfctl store the agent's test list

Evaluated 2026-12-26 for the deferred part of #949. The maintainer supports evaluating this and hasn't approved building it.

**wfctl can store the list with no second source of truth.** The branch's event log already holds one line for each `wfctl verify` run, with the commit, the result, whether the tree was clean, and the commands that ran. The agent's list would be one more kind of line in that log. wfctl would write it, so the log keeps a single writer for this evidence.

What the log doesn't hold today is which tests a run selected and which ones failed. Those lines are new wherever they're stored.

## Who does what

- The agent names the tests it thinks are at risk.
- wfctl saves the names with the code they were given for, and tells whether they still count. It treats each name as plain text.
- `changed_tests.py` picks the required tests, adds the named ones, and never drops a required one.
- The maintainer decides whether the change merges.

This keeps to `light-verify-between-review-rounds.md`, which says the repository decides what a light run checks. wfctl never decides which tests are relevant.

## What the design establishes

| Question | Answer |
| --- | --- |
| Which changes a list covers | Everything between the last passing run's commit and HEAD. The list records both, and wfctl shows the agent the changed files before saving |
| Several commits | One list covers all of them, because it names the start and the end of the range |
| Later edits | The list stops counting when the code at HEAD or the last passing run changes. Amending only a message changes neither |
| Uncommitted edits | wfctl refuses to save a list, since it couldn't say what the list covers |
| Missing list | The run also selects the tests for everything changed since `main`, as today |
| Damaged list | The run is the whole suite |
| Incomplete list | wfctl refuses one with a bad name. It can't tell that a relevant test was left out, and the full run before the PR covers that |
| Inspecting a list | The light run prints the list, and `wfctl log` shows it with its time, commits, session, and agent host. A reviewer on this machine can read both. A reviewer on GitHub can't, since the log stays local |
| Concurrent worktrees | Each branch has its own log, and git allows one worktree for each branch. A list saved on one branch is never read on another |
| Minimum tests | Changed files, earlier failures, and unfinished runs are selected with or without a list. The full run is unchanged |

## What it would cost

- It changes `wfctl/` and ships to every wfctl user, while the evidence comes from one repository. FR-020 rules that out today, so the spec would change.
- It moves a boundary, so it needs an architecture record the maintainer accepts.
- wfctl's log line becomes something a repository's script depends on, so its fields can't change freely.

## Recommendation

If the hybrid goes ahead, wfctl stores the list. The alternative is letting `changed_tests.py` write to wfctl's log. That keeps the change inside this repository, but gives the log a second writer that wfctl doesn't check.

The architecture record waits until #1402 and the trial have reported, since either result could end the hybrid. Whether a reviewer on GitHub needs to see the list is still open.
