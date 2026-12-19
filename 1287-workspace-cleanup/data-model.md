# Data model: Workspace cleanup

Nothing here is stored. Each value is computed when the command runs and printed.

## WorktreeVerdict

- `handle`: workmux's handle.
- `branch`: the branch checked out there, or none.
- `path`: the worktree's folder.
- `action`: `remove` or `keep`.
- `reason`: one line. For `remove`, "merged into <trunk> at <short sha>". For `keep`, the first that applies, in this order:
  1. "no branch checked out"
  2. "not merged into <trunk>" (with "(no commits of its own yet)" when the tip is on the first-parent line)
  3. "N commits after the merge"
  4. "uncommitted changes"
  5. "an agent is working in it"
- Rule: computed by git (R1) and workmux (R2). The main checkout gets no verdict.

## RemovalOutcome

- `handle`, `branch`.
- `steps`: `measured`, `specs stored`, `removed`, each passed or failed, in order. The first failure stops that worktree's steps.
- `failed_command`: `wfctl measure`, `wfctl store specs`, or `workmux remove`, with its message.
- `kept_reason`: set when the recheck (FR-015) no longer marks the worktree `remove`.

## CleanupReport

- `verdicts` for the dry run, or `outcomes` for `--remove`.
- `state_push`: the state store's result line, for `--remove` only.
- Exit code: 0 when every confirmed worktree was removed and the state push didn't fail; 1 otherwise.

## Currency

- `current`: true or false.
- `line`: what the command prints when it isn't current or couldn't tell.
- `remedy`: the reinstall or upgrade command, printed and never run.

## Who computes each value

| Value | Computed by | Why not the other side |
| --- | --- | --- |
| merged, commits after the merge | git, through `_cleanup.py` | the tracker can't see commits after the merge |
| uncommitted changes, agent working | workmux | wfctl doesn't own the panes |
| what a removal saves | the removal hook | a plain `workmux remove` never runs the skill |
| what a failed save means in a cleanup | `wfctl cleanup` | the hook lets that removal go ahead on purpose |
| installed wfctl is current | `wfctl/install/_currency.py` | the skill would need logic, which the maintainer ruled out |
