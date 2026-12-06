# Test plan: Store the state dir when a worktree is removed

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | ab78db1c6fc52079e4e856126b3402a8e79ba5cd |
| spec.md | bb8f0aac43bb1b743bf43f7177f3f81d8e64a0fc |
| plan.md | b46a0ccceb23151aa656bc63ca2d4a870f242afb |
| research.md | ca17d742b276bd81857b37dd89fffe1713f13ed7 |
| data-model.md | 7bb82353ceb43a3ca5564863da1cf9bab09d1df4 |
| quickstart.md | 75aa8ec3d2a7a4bd45762b45659504b80c0b14e1 |
| contracts/cli.md | ba9b60c2187e381d783bd7e0ad7facb8da64397f |
| issue #982 | ca332c4e43401fe739e98cf8bc70fe08651a8e23 |
| docs/architecture/state-commit-needs-own-repo.md | aa49659b8bd5ca1488c9864092a98a4c3bf75c65 |
| docs/architecture/design/982-state-store-shares-git-basics.md | b8cf446f2566501442f8565906db5d7d07f4894c |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters behavior, so
it claims no exemption: each `Fails before` case is committed failing before
the code that makes it pass, and every check in `wfctl verify` and the six
checks `main` requires still run.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-004; state-commit-needs-own-repo Consequence 2 | A state dir that isn't a Git repository prints `ℹ state dir isn't a Git repository, so there's nothing to store` and the path, and exits 0 | integration | planned | C1 |
| O2 | FR-002, FR-004; US3 scenario 1; state-commit-needs-own-repo Decision | A state dir inside a repository whose top folder is neither the state dir nor `$XDG_STATE_HOME/wfctl` prints the `⚠ … a repository wfctl doesn't own, so nothing was committed` line naming the top folder, exits 0, and the outer repository's `HEAD` and index are unchanged | integration | planned | C2, C3, C4 |
| O3 | FR-002 | wfctl commits when the top folder is the state dir, and when it is `$XDG_STATE_HOME/wfctl` with the state dir below it | integration | planned | C5, C6 |
| O4 | FR-002; US3 scenario 2 | With `WFCTL_STATE_DIR` set, only that folder counts as wfctl's top folder, so a repository rooted at `$XDG_STATE_HOME/wfctl` above it is refused as in O2 | integration | planned | C7 |
| O5 | FR-004; US2 scenario 2 | With nothing changed and nothing unpushed, the command prints `✓ state is stored; origin/main has everything`, exits 0, and makes no commit | integration | planned | C8 |
| O6 | FR-003, FR-004; US2 scenario 1 | With changes, the command commits them with the message `store state from <hostname> (<branch>)`, pushes, prints `✓ committed N files in the state dir and pushed them to origin/main (<short sha>)`, and exits 0, and the bare remote holds the commit | integration | planned | C9 |
| O7 | FR-003; issue #982 Decision 1; state-commit-needs-own-repo Considered | The commit holds every changed file in the state repository, including other branches' folders and untracked files, not only the current branch's folder | integration | planned | C9 |
| O8 | FR-006; issue #982 Decision 2 | An earlier state commit that was never pushed reaches the remote on the next run | integration | planned | C10 |
| O9 | FR-004 | A branch with no upstream gets a commit, prints `⚠ committed N files (<sha>), but the state dir's branch has no upstream, so they aren't backed up`, and exits 0 | integration | planned | C11 |
| O10 | FR-004; US1 scenario 2; 982-state-store-shares-git-basics Context item 3 | An unreachable remote prints `⚠ committed N files (<sha>) but the push failed (<git's reason>). They're still in the state dir` and exits 1, and the commit stays in the state dir | integration | planned | C12 |
| O11 | FR-007; 982-state-store-shares-git-basics Context item 3 | Refused credentials print the same push-failed line as O10, carrying git's own reason, exit 1, and the commit stays (clarify answer, replacing the separate access-problem line) | integration | planned | C13 |
| O12 | FR-003; state-commit-needs-own-repo Consequence 1; design.md Recommended Direction | When the remote has a commit the state dir lacks and the two don't conflict, wfctl fetches, rebases its commit onto the upstream, and pushes, so the remote holds both commits with no merge commit | integration | planned | C14 |
| O13 | FR-004, FR-005; US2 scenario 3; state-commit-needs-own-repo Consequence 1 | A rebase conflict is aborted, the local commit is kept, nothing is pushed, the line names the conflicting file and says the rebase was undone, the exit is 1, and the repository has no rebase in progress afterwards | integration | planned | C15 |
| O14 | FR-004; Edge Cases | A state dir with a rebase, merge, cherry-pick, or revert already in progress, or with conflicted files, prints `⚠ the state dir has an unfinished rebase, merge, or conflict, so wfctl didn't touch it`, exits 1, and changes no ref, index, or file | integration | planned | C16 |
| O15 | FR-004; Edge Cases | A commit that git refuses prints `⚠ couldn't commit in the state dir: <git's message>` and exits 1 | integration | planned | C17 |
| O16 | Edge Cases; design.md Key Assumptions; 982-state-store-shares-git-basics Assumed and Verification | Two clones that each append a line to the same `*.jsonl` file under `merge=union` both store, and the remote holds both lines | integration | planned | C18 |
| O17 | FR-009; US1 scenario 1; 982-state-store-shares-git-basics Verified (`_record_span`) | The removal hook stores the state as its last step, so the stored commit holds the worktree-span event and the files `_save_unsaved` wrote | integration | planned | C19 |
| O18 | FR-009; SC-003; state-commit-needs-own-repo Decision | The removal hook prints the store's line and exits as it did before for every store outcome, including each exit-1 outcome, so a store failure never stops a removal | integration | planned | C20 |
| O19 | FR-010 | The seeded `.workmux.yaml` hook and `wfctl/install/_workmux.py` are unchanged | unit | reused | C21 |
| O20 | FR-011; 982-state-store-shares-git-basics Decision and Verification; state-commit-needs-own-repo Consequence 3 | A test whose state repository's remote is outside `tmp_path` fails through the existing `_check_remote` patch before any fetch or push | unit | planned | C22 |
| O21 | FR-011; 982-state-store-shares-git-basics Consequences; state-commit-needs-own-repo Consequence 3 | A test whose state repository is outside `tmp_path` fails before wfctl commits there | unit | planned | C23 |
| O22 | FR-008; SC-004; 982-state-store-shares-git-basics Context items 1 and 2 | The state store's git calls run without a prompt and under the shared network timeout, so a remote that asks for credentials fails rather than waits | integration | planned | C13 |
| O23 | 982-state-store-shares-git-basics Verification; design.md Key Assumptions | `.github/scripts/check_imports.py` passes with no new baseline line | integration | planned | C24 |
| O24 | testing-policy Rules; AGENTS.md Releasing | The branch commits `changes/982.addition.md`, and `wfctl verify` passes | integration | planned | C24 |
| O25 | SC-001; Validation Strategy | After `workmux add` of a throwaway worktree whose state dir is a temporary repository with a bare remote, a changed state file and `workmux remove` leave the commit on the bare remote | end-to-end | planned | C25 |
| O26 | FR-001 | `wfctl store state` is a command beside `store specs` and `store reviews`, listed in `wfctl store --help` | unit | planned | C26 |
| O27 | FR-004, FR-006; clarify Q2 | A run with nothing new to commit that pushes unpushed commits prints `✓ pushed N commits to <upstream> (<short sha>)` and exits 0 | integration | planned | C10 |
| O28 | FR-004, FR-012; clarify Q1 | When another Git process holds the state repository's lock, wfctl prints `⚠ another Git process is using the state dir, so nothing was stored. Run `wfctl store state` again in a moment`, exits 1, and takes no lock of its own | integration | planned | C27 |
| O29 | FR-004; clarify Q4 | A state repository on a detached `HEAD` prints `⚠ the state dir isn't on a branch, so wfctl didn't touch it`, exits 1, and changes no ref, index, or file | integration | planned | C28 |
| O31 | contracts/cli.md (removal hook); research R5 | An exception raised inside the store at removal prints `⚠ couldn't store the state dir (<error>)`, and the hook's exit code and the rest of its output are unchanged | integration | planned | C30 |
| O32 | research R5 | When the removal hook's catch-all runs, the state is still stored after its `_record_span` call | integration | planned | C31 |
| O33 | research R3; plan Implementation notes 2 | A fetch or push that times out is `push_failed` with the reason `timed out after 60s`, exit 1, the commit kept | unit | planned | C32 |
| O34 | research R2 | The spec store behaves as before after its four helpers are renamed public, and the conftest patch reaches both stores through `wfctl._spec_store.check_remote` | integration | reused | C33 |
| O35 | FR-004 (unpushed form); plan review PR-001 | When the run committed nothing but earlier commits are unpushed, the no-upstream, push-failed, conflict, and rebase-stopped lines start `N unpushed commits (<short sha>)` | integration | planned | C34 |
| O36 | FR-004, FR-005; plan review PR-002 | A rebase that stops for a reason other than a conflict is aborted, prints the rebase-stopped line with git's reason, exits 1, and leaves no rebase in progress; a failed abort tells the user to run it | integration | planned | C35 |
| O37 | FR-006; plan review PR-001 | With nothing to commit and nothing unpushed, the run prints the nothing-new line without any network call | integration | planned | C36 |
| O38 | research R3 steps 1 and 7; plan review PR-004 | A repository git refuses to open isn't read as no repository, and a clone of an empty remote pushes its first commit | integration | planned | C37, C38 |
| O39 | FR-012; plan review PR-012 | The busy line is followed by the lock file's path and the advice to delete it if no Git process is running | integration | planned | C39 |
| O40 | FR-004 (no-upstream form); research R3 step 8; plan review PR-014 | With no upstream and nothing to push, including a repository with no commit yet, the run prints `✓ state is stored; nothing is waiting to be pushed` and exits 0 | integration | planned | C40 |
| O41 | research R3 (`LC_ALL=C`); plan review PR-016 | Every git call the state store makes carries `LC_ALL=C`, so git's text matches hold under a translated git | unit | planned | C41 |
| O42 | research R3 failure order; plan review PR-017 | A failure after a commit exists, other than the rebase, prints the push-failed line | unit | planned | C42 |
| O30 | FR-013 | The commit message reads `no branch` outside any checkout or on a detached `HEAD` there, and `unknown host` when the hostname can't be read | unit | planned | C29 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: store state in a plain folder prints the not-a-repository line and the path, exit 0 | O1 | yes |
| C2 | new: state dir inside a repository rooted at a fake `$HOME` is refused, exit 0, outer `HEAD` and index unchanged | O2 | yes |
| C3 | new: state dir holding an empty `.git` folder inside an outer repository is refused (git doesn't treat the empty folder as a repository) | O2 | yes |
| C4 | new: repository rooted at a sibling such as `<xdg>/wfctl-old` is refused, where a prefix comparison would let it through | O2 | yes |
| C5 | new: repository rooted at the state dir commits; the same with the state dir reached through a symlink | O3 | yes |
| C6 | new: decision table over `XDG_STATE_HOME` set and unset, with the repository rooted at `<xdg>/wfctl` and the state dir below it, commits in both rows | O3 | yes |
| C7 | new: `WFCTL_STATE_DIR` pinned to a folder below a repository rooted at `<xdg>/wfctl` is refused | O4 | yes |
| C8 | new: a stored, unchanged state dir prints the up-to-date line and adds no commit | O5 | yes |
| C9 | new: files changed in two branches' folders plus one untracked file are committed in one commit with the `store state from <host> (<branch>)` message and reach the bare remote; the line counts all three | O6, O7 | yes |
| C10 | new: a local commit made before the run, with nothing new to commit, reaches the bare remote, and the run prints the pushed-commits line | O8, O27 | yes |
| C11 | new: a branch with no upstream commits, prints the no-upstream line, exit 0 | O9 | yes |
| C12 | new: a remote path that doesn't exist prints the push-failed line with git's reason, exit 1, the commit stays | O10 | yes |
| C13 | new: with `subprocess.run` recorded, every git call the store makes carries `GIT_TERMINAL_PROMPT=0` and an ssh command ending `-o BatchMode=yes`, and the fetch and push carry `timeout=NETWORK_TIMEOUT`; a push whose remote path refuses access (a bare repository under `tmp_path` made unreadable) prints the push-failed line with git's reason, exit 1, the commit stays | O11, O22 | yes |
| C14 | new: another clone pushes a change to a different file first; the run rebases, pushes, and the remote's history is linear with both commits | O12 | yes |
| C15 | new: another clone pushes a conflicting edit to `session-summary.md`; the run aborts the rebase, names the file, pushes nothing, exit 1, no rebase in progress afterwards, local commit kept | O13 | yes |
| C16 | new: parametrized over a rebase stopped on a conflict and a merge stopped on a conflict (`MERGE_HEAD`) before the run, each left exactly as found, exit 1 | O14 | yes |
| C17 | new: a `pre-commit` hook in the state repository that exits 1 makes the run print git's message, exit 1 | O15 | yes |
| C18 | new: two clones append to one `*.jsonl` under `merge=union` and both store; the remote file holds both lines | O16 | yes |
| C19 | new: `wfctl worktree-remove` with a state repository and a bare remote leaves a remote commit holding the span event and the saved untracked files | O17 | yes |
| C20 | new: parametrized over every store outcome, the seven exit-1 ones and `not_repo` included, `wfctl worktree-remove` prints the store's line and exits as before | O18 | yes |
| C21 | tests/test_workmux.py (the existing tests pinning the seeded hook), and a diff check that `wfctl/install/_workmux.py` is untouched in the PR | O19 | |
| C22 | new: a state repository whose remote is a bare repository outside `tmp_path` makes the test fail with the `_check_remote` message, and the remote receives nothing | O20 | yes |
| C23 | new: a state repository created outside `tmp_path` makes the test fail with the new guard's message before any commit | O21 | yes |
| C24 | `wfctl verify` on the branch: the test suite, `ruff`, `mypy`, the release note check, and `check_imports.py` with an unchanged baseline | O23, O24 | |
| C25 | walkthrough: `workmux add` a throwaway worktree, point its state dir at a temporary repository with a bare remote, change a state file, `workmux remove`, and read the bare remote's log | O25 | |
| C26 | new: `wfctl store --help` lists `state`, and `wfctl store state --help` exits 0 | O26 | yes |
| C27 | new: with `.git/index.lock` present in the state repository, the run prints the another-Git-process line, exits 1, and adds no commit; no `wfctl-store.lock` file appears | O28 | yes |
| C28 | new: a state repository with an old commit checked out is left exactly as found, exit 1 | O29 | yes |
| C30 | new: with `store_state` patched to raise, `wfctl worktree-remove` prints the couldn't-store line and exits as before | O31 | yes |
| C31 | new: with `_save_unsaved` patched to raise, the catch-all runs and the bare remote still receives a commit holding the span event | O32 | yes |
| C32 | new: with `subprocess.run` raising `TimeoutExpired` on the push, the result is `push_failed` with the timeout reason and the commit stays | O33 | yes |
| C33 | tests/test_spec_store.py (the whole module, with its five references renamed) and the existing conftest remote-guard tests | O34, O20 | |
| C29 | new: `wfctl store state` run from a checkout on a detached `HEAD`, with `socket.gethostname` patched to raise, commits with the message `store state from unknown host (no branch)` | O30 | yes |
| C34 | new: parametrized over no upstream, a failed push, a conflict, and a stopped rebase, each with an earlier unpushed commit and nothing new; each line starts `N unpushed commits (<sha>)` | O35 | yes |
| C35 | new: a rebase stopped by "cannot rebase: You have unstaged changes" (a tracked file changed after the commit, before the rebase) prints the rebase-stopped line with git's reason, exit 1, no rebase in progress (git refuses before starting, so no abort runs); a conflict with `git rebase --abort` patched to fail after the rebase stopped ends the conflict line with `Run git rebase --abort in <top>` | O36 | yes |
| C40 | new: a fresh repository with no commit and no upstream, and nothing to commit, prints `✓ state is stored; nothing is waiting to be pushed`; with one local commit and no upstream, it prints the no-upstream line in the unpushed form | O40 | yes |
| C41 | new: with `LANG` and `LC_ALL` set to a non-English locale in the test's environment, a plain folder still prints the not-a-repository line, and every recorded git call carries `LC_ALL=C` | O41 | yes |
| C42 | new: with `git remote get-url` patched to fail after a successful commit, the run prints the push-failed line, not the commit-failed line | O42 | yes |
| C36 | new: with nothing to commit and nothing unpushed, and the remote path removed, the run prints the nothing-new line, exit 0, and makes no fetch call | O37 | yes |
| C37 | new: a state repository git refuses for "dubious ownership" (`safe.directory` unset, ownership faked by patching git's output) prints the commit-failed line, not the not-a-repository line | O38 | yes |
| C38 | new: a clone of an empty bare remote, with one file changed, commits and pushes its first commit, and the remote holds it | O38 | yes |
| C39 | new: with `.git/index.lock` present, the busy line is followed by `If no Git process is running, delete <path>` naming that file | O39 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C4 (a sibling folder whose path starts with `wfctl`), C5 (the state dir reached through a symlink), C27 (git's lock message recognized, where the raw error would otherwise reach the user); C12 and C13 assert the push-failed line carries git's reason without sorting it |
| P2 silence reads as success | C11, C12, and C15 assert no `✓` line when nothing reached the remote; C10 asserts an unpushed commit isn't read as stored |
| P3 presence stands in for the condition | C3 (an empty `.git` folder isn't a repository of wfctl's own) |
| P4 two components compute the same fact | C6 and C7: the store resolves the state dir and `$XDG_STATE_HOME/wfctl` the same way `wfctl state-dir` does, with `XDG_STATE_HOME` set and unset; C19 and C26: the hook and the command print the same `report_line` for the same result |
| P5 gate trusts an input the gated actor can change | no: the ownership check guards against a state dir accidentally nested in a larger repository; a person or agent that sets `WFCTL_STATE_DIR` already chooses where the state goes, and the record leaves that choice to the user |
| P6 fallback inherits state that belongs to something else | C7: a pinned `WFCTL_STATE_DIR` doesn't fall back to `$XDG_STATE_HOME/wfctl` as an allowed top folder |
| P7 shipped step can't be invoked | C26 for the command, and C19 for the hook running it |
| P8 second host behaves like the first | no: the change adds no shell line to a hook, and the git calls run through the same runner the spec store uses on every supported host |
| P9 install leaves state behind | no: the change touches no install path, and C21 shows the seeded hook is unchanged |
| P10 hand-edited value crashes code | C1 also runs with `WFCTL_STATE_DIR` pointing at a folder that doesn't exist, and asserts a clear line rather than a traceback |
| P11 skill instructions contradict the environment | no: no skill names the command in this change; if implement adds `store state` to a skill or to `AGENTS.md`, `/test-planning` refines this row |

## Escalations

All five were answered in `/speckit.clarify` on 2026-12-05 and are recorded in
spec.md § Clarifications and `scans/clarify.md`. Each entry below names the
answer and the obligation it became.

- E1  With nothing new to commit but an earlier commit unpushed, issue #982
      Decision 2 says the push sends it, and design.md's Behavior table gives
      no line for that case. Answered: `✓ pushed N commits to <upstream>
      (<short sha>)`, exit 0, by the maintainer. Became O27.
- E2  The 982-state-store-shares-git-basics record says refused credentials
      are reported as an access problem, and design.md gives no line or exit
      code for it. Answered: no separate line; every failed fetch or push
      prints one line with git's reason, by the maintainer. Became O10 and O11.
- E3  Two stores running at once, such as two removals or a removal while
      `sync.sh` runs, aren't covered. The spec store takes a lock, and design.md
      says nothing about one for the state store. Answered: no lock of wfctl's
      own, and git's lock message gets its own line, by the maintainer, with a
      lock deferred to #993. Became O28.
- E4  The `<branch>` in the commit message when the command runs outside any
      checkout or on a detached `HEAD`, and the host part when the hostname
      can't be read, aren't stated. Answered: `no branch` and `unknown host`,
      by the agent under auto-approve, which the maintainer turned on. Became
      O30.
- E5  A state repository on a detached `HEAD` isn't covered by design.md's
      outcomes. Answered: wfctl leaves it untouched and exits 1, by the
      maintainer. Became O29.

## Assumptions

- `/tmp` isn't inside a Git repository on the machines that run the suite, so a
  fixture state dir in `tmp_path` that isn't a repository reads as O1, not O2.
- Asserting the environment and timeout on every recorded git call is enough
  to show that no call can prompt or hang. A real credential helper and a real
  ssh host-key prompt aren't exercised, since the conftest remote guard refuses
  any URL outside `tmp_path`.
- C30 and C31 live in `tests/test_worktree_remove.py` beside C19 and C20, and
  C32 and C34 - C39 in `tests/test_state_store.py`.
- The removal hook's existing tests keep passing with the store step added,
  since their state dir isn't a Git repository and O1 exits 0.
- design.md replaces the issue's Proposal 2, which put `wfctl store state` in
  the seeded `.workmux.yaml` hook. The PR body says why.

## Completion criteria

- Every `planned` case passes, and each case marked `Fails before` was seen
  failing once before its code was written.
- C21's reused tests pass and the PR leaves `wfctl/install/_workmux.py`
  untouched.
- C25's walkthrough is run once before the PR, and its result goes in the PR
  body's Test Details.
- Every escalation is answered, or a person accepts the risk and is named here.

## Assessment

Verdict: gaps

- PR-014: C34's no-upstream row asserts `N unpushed commits`, and research
  R3 doesn't say what N counts when the branch has no upstream.
- PR-015: C35 patches `git rebase --abort` to fail after a rebase git refused
  up front, where the store never runs the abort, so no case reaches the
  failed-abort line.
- PR-019: C33 still says four references where research R2 counts five, and
  C12 names a couldn't-reach line that FR-004 no longer has.

Reviewed: plan.md b46a0ccceb23151aa656bc63ca2d4a870f242afb on 2026-12-06T01:27Z

## Open clarifications

None beyond the escalations above, which were raised in this plan and haven't
been asked anywhere else yet.
