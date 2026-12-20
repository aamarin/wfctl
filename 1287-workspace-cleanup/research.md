# Research: Workspace cleanup

## R1: How a worktree is judged merged

- Decision: After `git fetch origin <trunk>`, a branch is merged when `git merge-base --is-ancestor <tip> origin/<trunk>` succeeds and the tip isn't in `git rev-list --first-parent origin/<trunk>`. Commits after the merge are `git rev-list --count origin/<trunk>..<branch>`, where a non-zero count keeps the worktree.
- Rationale: `merged-worktree-read-from-git.md`. The first-parent test keeps a branch with no commits of its own, which is reachable from the trunk but merged nothing.
- Alternatives considered: the tracker's PR state, and `workmux remove --gone`, both rejected in the record.
- Note: the reachability test passes for a tip with later commits only if those commits are also on the trunk, so the count is checked first. A worktree with later commits reads "N commits after the merge" only when the branch merged before; otherwise "not merged".

## R2: Where "in use" comes from

- Decision: `workmux list --json`. Keep when `has_uncommitted_changes` is true, or when any entry in `agent_statuses` is `working`. Skip the entry with `is_main: true`.
- Rationale: run on 2026-12-18, the output carries those fields for every worktree. Workmux owns the panes.
- Alternatives considered: `git status --porcelain` in each worktree, which would read the same uncommitted changes but can't see the agent.
- Failure: workmux missing, a non-zero exit, or output that isn't a list of objects with `handle`, `branch`, and `path` stops the command with a message, removing nothing (O17).

## R3: Storing another branch's spec folder from the `main` checkout

- Decision: `cli.py` resolves the branch's spec folder with `resolve_spec_dir(branch, repo_root)` and calls `_spec_store.store(spec_dir, branch, repo_root)`, the call the hook makes. Success is an outcome of `stored` or `already_stored`, with `stops_removal` false and the measurement tracked. Every other outcome keeps the worktree, including a layout with nowhere to push (FR-016).
- Rationale: verified in `worktree_remove_cmd`; no `--branch` option is added to `wfctl store specs`.
- Alternatives considered: `--branch` on `wfctl store specs`, rejected in the design record.
- Open for implement: the store's result type names a failed push; implement reads the exact field name from `_spec_store` and adds a test for each outcome.

## R4: The measurement in the removal hook

- Decision: The hook runs `evidence.collect(repo_root, branch)` right before `_spec_store.store`, on the path where the spec folder is outside the worktree. Any exception prints `⚠ couldn't measure <branch> (…)` and the hook goes on.
- Rationale: `removal-hook-measures-branch.md`. Placing it on the outside-the-worktree path is required, because a spec folder inside the worktree is compared with the main checkout's copy, and a new `measurement.json` that differs from an earlier copy stops the removal with "holds different spec files" (`copy_out` in `wfctl/session/_spec_copy.py`). So an in-tree spec folder isn't measured by the hook, and the hook prints `ℹ not measured: the spec dir is inside the worktree — run wfctl measure <branch> and wfctl store specs --overwrite first to keep a final measurement`. R4b says what the cleanup does in that layout.
- Time: 5.1 seconds for `wfctl measure 1212-isolate-shared-state` on 2026-12-18.

## R4b: The cleanup and an in-tree spec folder

- Decision: For an in-tree spec folder, the cleanup's store step is the `copy_out` call with `overwrite=True` restricted to the files the measurement wrote, which are the three files `collect` rewrites. Implement checks `copy_out` can take a file list; if it can't, the cleanup keeps such a worktree with the reason "spec folder inside the worktree — store it with wfctl store specs --overwrite first", which is the safe failure.
- Rationale: the maintainer's repositories use a spec store, so this path matters only to consumer repositories, and keeping the worktree loses nothing.

## R5: Whether the installed wfctl is current

- Decision: `wfctl/install/_currency.py` answers from `_provenance.read()`:
  1. `DIRECTORY` pointing at the current repository's main checkout: compare `git hash-object` of each `.py` file under the installed package with `git ls-tree -r origin/<trunk> -- wfctl/`. Any difference, or a file on one side only, is "doesn't match main".
  2. `VCS`: the recorded commit against `origin/<trunk>`'s tip, the comparison `doctor` already makes.
  3. `INDEX` or `ARCHIVE`: the installed version against the latest release tag, as `doctor` reads it.
  4. `UNREADABLE`, or a check that couldn't run, such as no network: "couldn't check", which stops `--remove` with the reason and the command to check by hand.
- Rationale: the 2026-12-17 failure was a directory install of an older `main` with the same version number (0.33.0), which a version comparison can't see.
- The remedy printed is `uv tool install --force <url>` for 1 and 2, and `doctor`'s upgrade line for 3.

## R6: `workmux remove` with no terminal

- Decision: run `workmux remove <handle>` with stdin closed and a timeout of 120 seconds, since the hook it runs measures and pushes. A non-zero exit keeps the worktree, and the report carries the last 20 lines of its output.
- Verified 2026-12-18 (T001): a plain `workmux remove` prompts and aborts with exit 0, because it compares with the local `main`. `workmux remove -k` removes with no prompt and keeps the branch. The maintainer chose `-k`, with the cleanup deleting the branch itself once it has checked the worktree is gone and the branch hasn't moved.

## R7: The state push retry

- Decision: after the last removal, call `session.store_state(repo_root, None)` once and print `session.report_line(result)`, which already reads busy, pushed, and every other outcome. No retry loop (#993).
- Rationale: the hook's own push ran during each removal. The retry covers one that found the repository busy.
