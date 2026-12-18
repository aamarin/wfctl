# Only the maintainer signs off on unreviewed commits

Contexts: evidence-and-derivation, worktree-guard, consumer-repo

Auto-approve is on for this feature. Every gate below was answered into this
file and the records rather than to a person, and the maintainer reviews it at
the PR.

## Problem statement

When a required review group hasn't reviewed every commit, only the maintainer
accepts the rest without review. This holds with auto-approve on or off, and
wfctl enforces it. Auto-approve keeps every other decision the agent makes
today.

Who it's for: the maintainer, who decides whether unreviewed commits merge.
Success: an unattended run at the round cap stops and asks the maintainer, and
nothing the agent writes gets a PR past the worktree guard or the `review`
check.

## Decisions already made

1. 2026-12-15, maintainer: the agent needs explicit authorization before it
   signs off on its own unreviewed changes, regardless of auto-approve, and
   wfctl enforces it rather than skill text (#1232).
2. 2026-12-18, maintainer: remove `wfctl review agent-sign-off` rather than
   gate it behind a recorded authorization, since it would duplicate `wfctl
   review sign-off`.
3. An extra round or a new delivery never accepts commits. This is already
   true on `main` (`review-round-window`, PR #1243), and this change keeps it.

## Dependency on #1207

PR #1243 merged on 2026-12-16 with per-delivery round counting, `wfctl review
authorize rounds|delivery`, and the agent sign-off's complete-count refusal.
#1207 stays open only for what the agent tells the maintainer at the cap,
which needs #1181 too. Nothing #1207 still owns blocks this branch. This change
removes the command #1243 last edited, so the two don't conflict.

## Level 1: behavior

Under auto-approve, by state:

| State | Today | After |
| --- | --- | --- |
| Every required group reviewed every commit | run goes on, PR opens | same |
| A group owes commits and has rounds left | agent runs the next round | same |
| Every owing group at the cap, last reports clean | agent signs off, PR opens | run stops, `attention` set, maintainer chooses |
| Every owing group at the cap, last report has a blocker | run stops | same |
| Maintainer adds rounds or opens a delivery | agent runs the next round | same, and no commit is accepted |
| Maintainer signs off | run goes on to the PR | same |

What each surface says at the cap, after the change:

1. `wfctl review start <group>` refuses with the attended cap message: the
   delivery, the rounds used, and the three choices (add rounds, open a
   delivery, sign off). It no longer prints the auto-approve line naming
   `wfctl review agent-sign-off`.
2. `wfctl status` shows review `in_progress` with "a person has to decide what
   happens next", and `wfctl status --json` carries `attention`. The line
   "auto-approve ends the review with wfctl review agent-sign-off" is gone.
3. The worktree guard refuses `gh pr create` and `gh pr merge` while any group
   owes a commit that only an agent note or `reviews/agent-sign-off.json`
   covers, listing those commits.
4. `wfctl check reviews` (the `review` check on GitHub) lists the same commits
   as unreviewed, and no longer prints "covered by auto-approve's sign-off".
5. `wfctl review agent-sign-off` is an unknown command.
6. `wfctl check-body` no longer asks the PR body to name an agent sign-off.

Level-3 consequences of level 1: every reader that today counts the agent's
sign-off has to stop in the same commit, or the guard and the `review` check
disagree. That means `coverage_from_notes` in `wfctl/_review_notes.py`, the
`HeadCoverage` fields `agent_may_sign`, `agent_sign_off_open` and
`agent_sign_off_unreadable` in `wfctl/_review.py`, the auto-approve branch
in `_evidence.py`'s review assessment, `_cap_line_under_auto_approve` in
`wfctl/cli.py`, and `_agent_sign_off_findings` in `check-body`.

## Level 2: architecture

Records:

- `docs/architecture/maintainer-signs-unreviewed-commits.md`, proposed. It
  supersedes `agent-signs-off-at-round-cap` and carries the threat model. It
  governs evidence-and-derivation, worktree-guard, and consumer-repo (the
  `review` check that runs in a repository's CI).
- `docs/architecture/delivery-rounds-limit-agent-sign-off.md`, amended. Its
  paragraph and two consequences about when the agent can sign off now point
  to the new record.

The agent can't accept either record (`agent-accepts-own-records`): the new
one has a threat model and supersedes another, and the amended one was on the
trunk. The maintainer accepts both with `wfctl arch accept`, in their own
terminal while Claude Code is in auto mode.

Old notes: the `review` check reads only a branch's own commits, so
`signed off by auto-approve` notes on merged history change nothing. No PR
was open on 2026-12-18. A branch carrying one when this merges needs the
maintainer's sign-off.

## Level 3: design

Checked:

1. The agent sign-off is read in one place per surface: the notes reader
   (`coverage_from_notes(..., agent=True)` and `counted_agent_sign_offs`),
   the local file reader (`agent_signed_off`, `agent_sign_off_open`), and the
   coverage fields above. Removing them removes the agent's path everywhere.
2. CI runs `wfctl check reviews` from the base branch's wfctl
   (`.github/workflows/review.yml`), so the check changes only once this
   merges to `main`.
3. `wfctl measure` reads `review-agent-sign-off` events from the event log,
   not the notes, so past sign-offs stay visible there.

Assumed, to check in plan:

1. `wfctl status --json` sets `attention` from the capped `in_progress`
   assessment with an approval, as it does attended. Plan checks it against
   `wfctl/attention`.
2. The auto-continue Stop hook lets a stop through when `attention` is set,
   with no special case for the cap.

The structure is a removal. No module gains a responsibility and no new
abstraction is introduced, so there was no credible structural alternative to
weigh.

## Software design decisions

This change makes no level-3 structural choice. It removes the agent's
sign-off path from the readers above. A `brainstorm.software-design` claim
records that for each context.

## Not doing

1. How many rounds a delivery gets, or how the maintainer adds more (#1207).
2. Plan reviews and `wfctl step sign-off` (#1224, #100).
3. The `review` check staying green after more review is asked for (#1250).
   Learned here for it: the check is a workflow run on the PR head, and an
   authorization writes a note without a new commit, so nothing re-runs it.
4. #1059's checks, which have nothing to check once the command is gone. The
   maintainer decides whether to close it.
