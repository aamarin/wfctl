# Auto-approve in a bare-repository layout

Tested on 2026-12-16 with git 2.43.0 and workmux 0.1.286, on the branch's own
wfctl, in throwaway bare clones with a `.git` file that points to `.bare`.

A worktree made with `workmux add` gets auto-approve with no extra step. One made
with plain `git worktree add -b` from the project folder doesn't, because git
keeps no history for that branch. That is a remaining limitation, not a fix.

| How the worktree was made | `core.logAllRefUpdates` | Result |
| --- | --- | --- |
| `WFCTL_AUTO_APPROVE=1 workmux add`, from the project folder | not set | auto-approve on |
| `WFCTL_AUTO_APPROVE=1 workmux add`, from another worktree | not set | auto-approve on |
| `WFCTL_AUTO_APPROVE=1 workmux add`, from the project folder | true | auto-approve on |
| `git worktree add -b`, from the project folder | not set | `wfctl auto-approve on` refuses |
| The same worktree, after one commit | not set | auto-approve on |
| The same kind of worktree, with the setting added afterwards and no commit | true | refuses |
| `git worktree add -b`, with the setting made first | true | auto-approve on |

With `workmux add`, git keeps a history for the new branch. We saw it set `GIT_DIR`
and `GIT_COMMON_DIR`, but a reviewer found that `GIT_DIR` alone isn't enough, so we
haven't confirmed which setting makes the difference. In the worktree with the setting
made first, a forced rename of another branch over it still turned auto-approve
off.

The test is `test_a_worktree_added_from_a_bare_folder_needs_the_setting_or_a_commit`
in `tests/test_branch_id.py`. It covers the plain git cases. The `workmux` cases
were run by hand.
