# Each branch keeps its own state in a shared folder

Contexts: evidence-and-derivation, session-continuity, worktree-guard, install-and-drift

## Problem Statement

Branches that share a folder through `WFCTL_STATE_DIR` each keep their own
approvals, reviews, and handoff. An approval the user gives one branch never
applies to another, and one branch's reviews never use up another issue's
rounds.

## Recommended Direction

`WFCTL_STATE_DIR` says where wfctl stores state, not which branches share it.
When it's set, wfctl stores each branch's state in `<folder>/<project>/<branch>`
and each issue's review rounds in `<folder>/<project>/.issues/<key>`. The default
setup already uses this layout, and it doesn't change.

For example, if `11-aaa` and `22-bbb` share a folder and the user turns on
auto-approve for `11-aaa`, it stays off for `22-bbb`. The first code review on
`22-bbb` is round 1 of 4, and its reviewers see only that branch's history.

Each branch also gets its own ID, kept in git's settings for the branch.
Auto-approve and a sign-off's extra rounds count only if they were saved with that
ID. Git deletes the settings with the branch, so a new branch that reuses the name
gets neither. This applies to the default setup too.

State that an older wfctl saved at the top of the folder stays there. It grants
nothing, but its review rounds still count, so upgrading never gives a branch
more rounds.

## Behavior

| Situation | What happens |
|---|---|
| Auto-approve, a sign-off, or a verify result on another branch | Has no effect on this branch |
| First review on a branch, with no old rounds | Round 1 of 4, with only that branch's history |
| New branch that reuses a deleted branch's name | Auto-approve is off, and the old sign-off opens no extra rounds |
| Restart, rebase, or worktree added again | The branch keeps its approvals |
| Auto-approve turned on before the upgrade | Off until the user turns it on again, in the default setup too |
| Second or renamed branch on the same issue | Keeps the issue's count |
| Worktree branch renamed to name no issue | Refused, as it is by default |
| Session stop on another branch | Never clears this branch's pane |
| Old approval, sign-off, or verify result at the top of the folder | Counts for no branch |
| Old rounds at the top of the folder | Set the lowest count for every issue, and the message gives their path |
| Only old rounds reached the cap | Auto-approve can't sign off, so the user has to |
| `wfctl start` or `wfctl doctor` with old state present | Prints a line naming it, and `doctor` still passes |
| `wfctl measure` with events or runs it can't tie to the branch | Marks the measurement as uncertain |
| `wfctl state-dir --branch` for another branch | Prints that branch's folder |
| `wfctl review authorize` (#1207) | Still refuses while the variable is set |

## Boundaries and Ownership

The accepted record `docs/architecture/state-folder-per-branch.md` holds these
decisions, along with the threat model:

1. wfctl decides which branch a piece of state belongs to, from the folder it's
   stored in.
2. The user decides where state is stored and what to do with old state.

The accepted record `docs/architecture/approvals-carry-branch-id.md` says git
decides whether two branches with one name are the same branch, and wfctl
compares the IDs. `docs/architecture/approval-mode-is-stored-intent.md` is
amended to match.

#1207 counts review rounds for each delivery, and it depends on the same
functions. Both issues agreed to this split on 2026-12-15:

1. #1212 removes the `WFCTL_STATE_DIR` special case from `resolve_round_dir`, in
   the same merge as the branch folders. #1207 doesn't change that function.
2. #1212 adds the old rounds to `_rounds_used`. #1207 keeps reading each group's
   count from there.
3. #1207 checks `WFCTL_STATE_DIR` itself before it reads or writes a delivery
   record.
4. Whichever PR merges second rebases and reruns both sets of round tests,
   including a rename at the cap with the variable set.

## Software design decisions

- docs/architecture/design/1212-override-in-project-lookup.md — `project_state_dir` is the only lookup that reads the variable
- docs/architecture/design/1212-approval-readers-take-branch-id.md — each function that reads an approval takes the branch's ID as a required argument

## Key Assumptions to Validate

- [ ] Most of the 388 tests that still failed in a rough version fail because a
      fixture treats the folder it sets as the branch's own. Sort each one into a
      fixture change or a regression, and list both counts in the PR.
- [ ] Few people share a folder today, so turning auto-approve on again and
      signing off again after upgrading affects few users. The release note says
      what to redo.
- [ ] Both scans in #1132 read only their own branch's events once each branch has
      its own log. Write a test for each scan before the PR closes #1132.

## MVP Scope

Everything the two records decide, in one PR, since the branch folders and
the round lookup can't merge apart without resetting a renamed branch's count.
The PR also includes a live check in two real worktrees sharing one isolated
folder. It covers auto-approve, sign-off, review history, verify, session
restart, and `wfctl measure`.

The uncertain marking in `wfctl measure` comes last, rebased on #1199 and #1182,
since it overlaps with their changes.

## Not Doing (and Why)

- Moving old state into a branch's folder: most of it doesn't name a branch, and a
  wrong guess would give one branch another's approval.
- Refusing a second branch in the same folder: that branch couldn't start a
  review, which #1212 asks for.
- Changing how rounds are counted for a delivery, or stopping a rename to another
  issue's number from restoring rounds: #1207 covers both.
- Allowing `wfctl review authorize` while the variable is set: it needs its own
  record.
- Separating two repositories whose folders have the same name: the default setup
  has the same limit, and the record accepts it.

## Open Questions

None.
