# Quickstart: check the change in two worktrees

These steps show that two branches sharing a folder stay apart, and that a reused
branch name gets no approvals. Use a scratch repository and a scratch folder, never
this repository's own state. Run the branch's copy of wfctl, installed in its own
environment, and leave the shared `wfctl` alone.

The user runs `wfctl auto-approve on` and `wfctl review sign-off`, since both wait
for a person.

## Set up

1. Create a scratch repository with an `origin`. Add a worktree for `11-aaa`, commit
   to it, then add one for `22-bbb` from the same commit. The shared commit is what
   shows that a sign-off or a verify on one branch doesn't count on the other.
2. In both, set `WFCTL_STATE_DIR` to the same empty folder.
3. Run `wfctl start` in each.

## Two branches stay apart

| On `11-aaa` | Then on `22-bbb` | Expect |
| --- | --- | --- |
| `wfctl auto-approve on` | `wfctl auto-approve` | Off |
| `wfctl review start code` | `wfctl review start code` | Round 1 of 4, with no earlier runs |
| `wfctl review sign-off` | `wfctl status` | Every commit still needs a review |
| `wfctl verify` | `wfctl status` | Verify still needed |
| `wfctl end` | `wfctl status --session` | The handoff from `11-aaa` isn't shown |
| Wait for a session restart | `wfctl end` | The pane for `11-aaa` isn't cleared |
| `wfctl measure` | `wfctl measure` | Each holds only its own events and runs |

## Rounds stay used

1. Use 4 of 4 rounds on `11-aaa`, then rename it to `11-ccc`.
2. Run `wfctl review start code`. wfctl refuses round 5.

## A reused name gets no approvals

Run this once with `WFCTL_STATE_DIR` set and once without it.

1. Turn auto-approve on for `33-ddd`, then delete the branch and create it again.
2. Run `wfctl auto-approve`. It's off, and the line says the approval was for an
   earlier branch.

## Upgrading

1. With the released wfctl, turn auto-approve on and start 4 code rounds in a new
   shared folder. Save a checksum of every file in it.
2. With this branch's wfctl, run `wfctl start` and `wfctl doctor`. Both name the old
   state, and `doctor` doesn't fail because of it.
3. Run `wfctl review start code`. wfctl refuses it and gives the path of the old
   rounds.
4. Compare the checksums. Every old file is the same.

## Time the Stop hook

Run `wfctl hook auto-continue` 20 times before the change and 20 times after it,
with the same input. The median may rise by 20 ms at most.

Put the output of each section in the PR.
