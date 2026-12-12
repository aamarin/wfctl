# Research: Store the state dir when a worktree is removed

Each entry names a decision, why we chose it, and what else we looked at. The
spec left no `NEEDS CLARIFICATION`, so these entries settle how the plan meets
it, not what it must do.

## R1. Which folder the store starts from

Decision: the store asks git about one folder, the start folder, chosen in this
order:

1. If `WFCTL_STATE_DIR` is set, the pinned folder.
2. If the command runs in a checkout and that branch's state dir exists, the
   branch's state dir (`resolve_agent_dir(repo_root, branch, create=False)`).
3. Otherwise `$XDG_STATE_HOME/wfctl`, or `~/.local/state/wfctl` when
   `XDG_STATE_HOME` is unset.

The allowed top folders (FR-002) are the start folder and, when nothing is
pinned, `$XDG_STATE_HOME/wfctl`. Both are compared with `os.path.realpath`
applied, and compared for equality, never as a prefix.

Rationale: every branch's state dir sits under `$XDG_STATE_HOME/wfctl/<project>/`,
so the user's repository is usually rooted at `$XDG_STATE_HOME/wfctl`, as it is
on the maintainer's machines. Because the store commits the whole repository,
the start folder matters only for finding the repository and for the "top
folder is the state dir itself" case. Step 3 lets the command run outside any
checkout, which FR-013 covers. A missing pinned folder falls through to the
not-a-repository line, so a typo in the variable can't crash the command (P10).

Alternatives considered:

- `state_root(repo_root)`, the project folder. We didn't choose it because the
  project folder is neither allowed top folder, and the command then can't run
  outside a checkout.
- Creating the branch's state dir if it's missing. We didn't choose it because
  a store should read the state, and creating folders is `resolve_agent_dir`'s
  job for the commands that write state.

## R2. What the state store reuses from `_spec_store.py`

Decision: four names become public in `wfctl/_spec_store.py`, with the old
private names removed:

| Today | Public name |
| --- | --- |
| `_quiet_env` | `quiet_env` |
| `_NETWORK_TIMEOUT` | `NETWORK_TIMEOUT` |
| `_Git` | `Git` |
| `_check_remote` | `check_remote` |

`wfctl/session/_state_store.py` imports the module and calls
`_spec_store.check_remote(url)` through it, so the autouse patch in
`tests/conftest.py` covers both stores once its target string reads
`wfctl._spec_store.check_remote`. The rename also reaches, in the same commit:

1. The spec store's own call sites and docstrings in `wfctl/_spec_store.py`.
2. Five references in `tests/test_spec_store.py`, at lines 129, 137, 138, 147,
   and 879 today.
3. The conftest fixture's docstring and the `real_remote` marker's description
   in `pyproject.toml`, which name `_check_remote`.
4. The guard message's hint, which names only `WFCTL_SPEC_DIR`. It also names
   `WFCTL_STATE_DIR` now.

`wfctl/evidence/_pre_open.py` has its own unrelated `_Git` and stays as it is.

The failure classification (`_UNREACHABLE`, `_REFUSED_ACCESS`,
`_network_failure`) stays private and unused by the state store, because FR-007
prints one push-failed line carrying git's reason instead of sorting failures by
their text. `_merging` stays private too, since the state store checks for a
rebase as well as a merge (R5).

Rationale: `982-state-store-shares-git-basics.md` (accepted) decided the reuse,
and its Consequences call the shared change "the point". Clarify then dropped
the classification, so the record's list is one item longer than what the plan
reuses. The record's Decision still holds for the four names above. We record
the difference here rather than amend the record, since the record's argument,
that a fix to how wfctl runs git unattended should touch one module, is
unchanged.

Alternatives considered:

- Keep the private names and import them across modules. We didn't choose it
  because an underscore name imported by another module tells the next reader
  it's safe to change, and it isn't.
- Move the four names into `wfctl.core`. The record already weighed this and
  left it for the spec store's own move into its context.

## R3. The order of git calls

Decision: one run does this, stopping at the first outcome it reaches:

1. If the start folder doesn't exist, the outcome is `not_repo`. Otherwise
   `git -C <start> rev-parse --show-toplevel`. If git says `not a git
   repository`, the outcome is `not_repo`. Any other failure, such as git's
   "dubious ownership" refusal, is `commit_failed` with git's message, so a
   repository git won't open never reads as no repository.
2. Compare the top folder with the allowed ones (R1). If neither matches, the
   outcome is `foreign_repo`.
3. If `rebase-merge`, `rebase-apply`, `MERGE_HEAD`, `CHERRY_PICK_HEAD`,
   `REVERT_HEAD`, or `sequencer` exists in the git directory, or `git diff
   --name-only --diff-filter=U` lists a conflicted file, the outcome is
   `unfinished`. A conflicting `git stash apply` leaves conflicted files and
   none of those marker files. The paths come from `git rev-parse
   --git-path <name>`, run with `-C <top>` and joined onto `<top>`, since git
   prints them relative to the folder it ran in. That way a repository whose
   `.git` is a file still works.
4. If `git symbolic-ref -q HEAD` fails, the outcome is `detached`. This is
   the only read of the branch. A rebase another process starts after the
   commit detaches `HEAD`, and a second read would find no branch.
5. Ask the test guard (R7) about the top folder.
6. `git add -A`, then count `git diff --cached --name-only -z`. If the count is
   above zero, `git commit -m "store state from <host> (<branch>)"`.
7. Read the upstream from config, not from `@{u}`: `branch.<name>.remote` and
   `branch.<name>.merge`, where `<name>` is `git symbolic-ref -q HEAD` with
   `refs/heads/` removed. `--short` isn't used, since it prints `heads/<name>`
   when a tag has the same name. `@{u}` doesn't resolve in a clone of an empty remote even though
   both keys are set, and that clone has to push its first commit. A remote of
   `.`, a local upstream, counts as none. The upstream is printed as
   `<remote>/<branch>`, where `<branch>` is the merge ref with `refs/heads/`
   removed, so a branch name holding a slash prints whole.
8. Count the unpushed commits locally, before anything reads the count. With
   an upstream whose remote-tracking ref exists, the count is `git rev-list
   --count <tracking>..refs/heads/<name>`. `<tracking>` comes from `git
   for-each-ref --format=%(upstream)` on the branch, so the remote's fetch
   refspec decides it. Otherwise it's `git rev-list --count refs/heads/<name>
   --not --remotes=<remote>`, or `--remotes` with no upstream. An unborn
   `HEAD`, a repository with no commit yet, counts 0. Then:
   1. No upstream, and step 6 committed or the count is above 0: `no_upstream`.
   2. No upstream and nothing to push: `up_to_date`, printed as `✓ state is
      stored; nothing is waiting to be pushed`, since there's no upstream to
      name.
   3. An upstream, a count of 0, and nothing committed: `up_to_date`, with no
      network call (FR-006). This needs the tracking ref. Without it, nothing
      shows what the upstream branch holds, and a commit another ref on the
      remote holds isn't on that branch. So the store fetches and pushes. If
      the upstream branch still doesn't exist after the fetch, the push
      creates it, and the line counts every commit on the branch.
9. Look up the fetch URL with `git remote get-url <remote>`, check it with
   `_spec_store.check_remote`, then `git fetch <remote>` under
   `NETWORK_TIMEOUT`.
10. If the upstream has commits the branch lacks, `git rebase
    --reapply-cherry-picks <tracking>`. A plain rebase skips a local commit
    whose change matches an upstream commit, even when a later upstream
    commit removed that change again, and the file is lost. If the rebase exits nonzero for any
    reason, read the first conflicted file from `git diff --name-only
    --diff-filter=U`, then run `git rebase --abort` when `rebase-merge` or
    `rebase-apply` exists. The outcome is `conflict` with the file when there is
    one, and `rebase_stopped` with git's reason otherwise. A rebase git refused
    before starting leaves no folder, so there's nothing to abort. If the abort
    fails, the result records it, and the conflict or rebase-stopped line ends
    `Run git rebase --abort in <top folder>` in place of "The rebase was
    undone" or "It was undone" (FR-005).
11. Look up the push URL with `git remote get-url --push <remote>`, check it,
    then `git push <remote> refs/heads/<name>:<merge>` under `NETWORK_TIMEOUT`.
    The push and the counts after the fetch name the branch rather than `HEAD`.
    If another process starts a rebase, git detaches `HEAD` and moves the
    branch only when that rebase finishes, so the store never pushes a
    half-finished rebase.
    The outcome is `stored` when step 6 committed, and `pushed` when it didn't.

`<short sha>` is `git rev-parse --short HEAD`, read after the commit and again
after a rebase. `N unpushed commits` is the count from step 8 (FR-004).

Every git failure is read in this order:

1. Output carrying git's lock message (R4), at any step, is `busy`.
2. A failed fetch or push is `push_failed` with git's reason (FR-007). A
   timeout there is `push_failed` with the reason `timed out after 60s`.
3. Any other failure after a commit exists to push, such as `git remote
   get-url`, is `push_failed` with git's reason too, since the commit is in the
   state dir and only the sending failed.
4. Any other failure up to and including the commit is `commit_failed` with
   git's message.

Every git call the state store makes runs with `LC_ALL=C` added to
`quiet_env()`'s environment, as `_spec_store._checkout_top` already does for
its own match. The "not a git repository" and lock-message matches read git's
English text, and a translated git would otherwise turn every non-repository
state dir into "couldn't commit". The state store sets it on its own `Git`
instance's `env`, so the spec store's calls and messages don't change.

The two URL lookups use the same `git remote get-url` call `_spec_store`'s
private `_remote_url` makes. The state store makes the call itself rather than
import a fifth helper, since it's one line.

Rationale: steps 3 and 4 run before any write, so the two "didn't touch it"
outcomes change no ref, index, or file. The rebase runs only when both sides
moved, because a rebase with nothing to replay rewrites nothing and a rebase
with nothing upstream is a no-op that still costs a process. Fetch comes
before push, as the maintainer confirmed in clarify.

Alternatives considered:

- `git pull --rebase --autostash` before the commit, as `sync.sh` does. We
  didn't choose it because the autostash puts the user's files through a stash
  and back, and a conflict there leaves them in the stash. Committing first
  keeps them in a commit, which FR-005 relies on.
- Push first and rebase only after a rejected push. The maintainer weighed it
  in clarify and kept fetch first (`scans/clarify.md`).

## R4. Recognizing another Git process

Decision: a git call whose output contains `index.lock': File exists` or
`Another git process seems to be running` is `busy`. Either phrase is enough,
since git prints both lines together and a future git may drop one.

Rationale: FR-012 asks for this line in place of git's raw error, and git's
own text is the only signal. Git fails the same way on a lock a crashed git
left behind, so wfctl can't tell a busy repository from a stale lock. That's
why the line is followed by the lock file's path and the advice to delete it if
nothing is running, which keeps the hint git's own message gave. The path comes
from git's message, or from `git rev-parse --git-path index.lock` when the
message doesn't carry one.

Alternatives considered:

- A wfctl lock file. The maintainer chose against it for this change and filed
  #993.

## R5. Where the hook runs the store

Decision: `worktree_remove_cmd` in `wfctl/cli.py` calls a new helper,
`_store_state_at_removal(repo_root, branch)`, right after each of its two
`_record_span` calls: the one after `_save_unsaved`, and the one in the
catch-all that keeps a failed hook from blocking the removal. The helper prints
the store's line with `_print_plain` and catches `Exception`, printing
`⚠ couldn't store the state dir (<error>)`. That scope is deliberate:

1. `Exception` covers every failure the store can raise, since the store never
   calls `sys.exit`. The hook's exit code doesn't change (FR-009).
2. It leaves out `SystemExit` and `KeyboardInterrupt`, so Ctrl-C still stops
   the hook.
3. It leaves out pytest's `Failed`, which derives from `BaseException`, so the
   test guard's refusal (R7) still fails the test instead of printing a
   warning.

When `repo_root` or `branch` is `None`, the helper still runs, and research R1
and R6 cover both.

The path that stops the removal (`raise typer.Exit(1)` before
`_save_unsaved`) doesn't store, since the worktree stays and its state with it.

Rationale: `_record_span` is the hook's last write to the state dir
(`982-state-store-shares-git-basics.md`, Verified), so storing after it
includes the span event. Storing in the catch-all as well means a hook that
failed for some other reason still backs up what it wrote.

Alternatives considered:

- A new line in the seeded `.workmux.yaml` hook, as issue #982's Proposal 2
  suggested. design.md rejects it because the seed is written once and never
  updated.

## R6. The commit message parts

Decision: `<host>` is `socket.gethostname()`, or `unknown host` when it raises
or returns an empty string. `<branch>` is `git symbolic-ref -q HEAD` run in
the checkout with `refs/heads/` removed, and `no branch` when that fails or there's no checkout
(FR-013). `resolve_branch` isn't used, since it returns a short sha on a
detached `HEAD`, which would put the sha in the message.

Rationale: `sync.sh` writes `sync from $(hostname)`, so the host part matches
what the history already holds.

## R7. The test guard for commits

Decision: `wfctl/session/_state_store.py` defines `check_repo(top: str) -> None`,
which does nothing and is called once per run, before `git add` (R3 step 5).
A new autouse fixture in `tests/conftest.py`, `_no_real_state_repo`, replaces it
in every test with one that fails the test when `top` isn't under the test's
`tmp_path`. A test that needs the real function carries a new
`real_state_repo` marker, registered in `pyproject.toml` beside `real_remote`.

The existing `refuse_unless_local` message says "a spec store in this test
tried to reach". It becomes "a store in this test", since the state store now
asks it too.

Rationale: the remote patch only covers a fetch or push. A test that runs the
removal hook without pinning `WFCTL_STATE_DIR` would otherwise run `git add -A`
and `git commit` in the developer's real state repository before any remote is
asked (`state-commit-needs-own-repo.md`, Consequence 3). This mirrors
`check_remote` on purpose, so one pattern guards both.

Alternatives considered:

- Refuse inside the production code when `top` is the real state dir. We didn't
  choose it because production can't tell a test from a user.

## R8. `merge=union` under rebase

Decision: no code. Test C18 confirms that `git rebase` applies a `merge=union`
rule from `.gitattributes` to `*.jsonl`, so two machines that appended to one
event log both keep their lines.

Rationale: git's rebase uses the merge machinery, which honors merge drivers,
so union applies. The test is what confirms it on the git versions CI runs.
