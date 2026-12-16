# Research: Isolate shared state

Each entry settles a question the spec or the design records left to the plan.
The git results come from a scratch repository on 2026-12-15.

## R1. Time limit for the branch ID lookup

**Decision**: The Stop hook gives the lookup 2 seconds. If it runs out, the hook
lets the stop through and prints that it couldn't read the branch's settings. The
hook's median time may rise by 20 ms at most.

**Rationale**: Reading the ID took 1.1 ms at the median and 1.2 ms at most over 50
runs, and the whole hook takes about 150 ms. A lookup that takes 2 seconds means
git is stuck. Letting the stop through is the safe direction, since the agent then
waits for the user.

**Alternatives considered**: Reading `mode.json` first and skipping the lookup when
the mode is off. We didn't choose this because it needs a reader that skips the ID
check, to save 1 ms.

## R2. Retrying when git's settings are locked

**Decision**: wfctl tries to save the ID up to 10 times, 50 ms apart, then fails
with git's message.

**Rationale**: `git config` doesn't wait for another writer. With 20 writers at
once, 52 of 200 saves failed on the first try. With retries, every save worked, and
none needed more than 3. Every failure is retried, since git exits 255 for both a
lock and a read-only folder. A read-only folder therefore takes half a second
longer to fail.

**Alternatives considered**: Failing at once. We didn't choose this because
creating several worktrees together would leave auto-approve off in some of them.

## R3. Two approvals saved for one branch at once

**Decision**: The caller creates the ID while it holds the lock on the branch's
state folder (`holding_mode`), then releases it before it saves the approval.

**Rationale**: Without the lock, two commands can each find no ID and create one.
The second ID replaces the first, and the first approval stops counting. The lock
has to be released first because `grant_auto_approve` takes the same lock, and
taking it twice in one process never returns.

## R4. A branch that doesn't exist locally

**Decision**: `ensure_branch_id` fails if `refs/heads/<branch>` doesn't exist.

**Rationale**: Git saves settings for a branch that doesn't exist, and a branch
created later with that name inherits them. The new branch would then get an
approval meant for something else. As a result, `auto-approve on` fails on a
detached `HEAD`, and a sign-off there covers its commits but opens no rounds.

## R5. Old rounds in the count

**Decision**: `_rounds_used` looks up the old state folder itself and includes its
rounds. `round_counts` also lists groups that have only old rounds.

**Rationale**: Every caller gets its count from `_rounds_used`, so none can forget
the old rounds. Old rounds can be in `rounds/<group>` or in
`reviews/<group>/runs`, and the larger count applies. `round_counts` is what a sign-off saves. If it left out a group
with 4 old rounds and none of its own, the sign-off would save no count for that
group, and the group would stay at the cap after the user signed off.

**Limit**: A sign-off saves a count that includes the old rounds. If the user then
moves the old files, the count drops below the saved one, and the branch can run up
to 4 rounds more than the cap gives it. The folder record accepts extra rounds when
old files are moved (T2). The comment on `_in_window` says counts only grow, so it
changes to name this case.

## R6. When only old rounds reached the cap

**Decision**: The agent's sign-off refuses if, for any group that owes commits, the
old rounds since the user's last sign-off are at the cap without any others. That
number is the old count minus the count the sign-off saved, and never below 0.

**Rationale**: When a round starts, the issue's tally is raised to the full count,
old rounds included, so the tally can't show which rounds were old. This wfctl never
changes the old folder, so it can count from there. If an older wfctl is still
installed and adds rounds, the count only goes up. The existing
`_in_window` function doesn't fit here. It returns the full count when the saved
count is larger, so the agent's sign-off would still be refused after the user had
signed off.

For example, with 4 old rounds and a cap of 4, the agent can't sign off. Once the
user signs off and the branch runs 4 more rounds, it can.

## R7. Detecting old state

**Decision**: Old state is present if the top of the shared folder holds any of
these: `events.jsonl`, `mode.json`, `verify.json`, `verify-light.json`,
`pre-open.json`, `session-summary.md`, `reviews/`, `rounds/`, or `unsaved/`.

**Rationale**: The folder can also hold a `.git` folder and the new project folders,
so wfctl looks for names it wrote rather than for any file.

## R8. Uncertain measurements

**Decision**: `wfctl measure` reads the old folder and works out which records it
would give for events that don't name this branch and for old review runs. If the
stored measurement holds one of them, it's marked as uncertain. A review run
matches on its ID, its head, and its start time.

**Rationale**: The ID of a review run is its group and number, such as `code/1`, and
every branch has a `code/1`. The head and the start time tell them apart.

## R9. Where `wfctl status` says an approval doesn't count

**Decision**: The reason goes in the status payload, as a list named
`uncounted_approvals`, and the text output prints it from there. The payload's minor
version goes up by one.

**Rationale**: `pipeline-state-is-one-payload.md` says no view works out something
another view can't show. An agent that reads the JSON can then tell the user why
auto-approve is off. Adding a field is a minor change under the payload's own rules,
so existing readers keep working.

**Alternatives considered**: A line in the text output only, as the revocation line
works today. We didn't choose this because it goes against that record. The
revocation line stays as it is, since moving it isn't part of this change.

## R10. Skills that describe the shared handoff

**Decision**: Three files change: `commands/plan-review.md`,
`skills/end-session/SKILL.md`, and `skills/resolving-engineering-findings/SKILL.md`.

**Rationale**: Each one tells the agent that every branch shares one handoff when
the variable is set. That stops being true, and `test-plan.md` said no skill
changes. An entry still names its branch, since a reused branch name gets the old
handoff.

## R11. The two guards

**Decision**: The PR guard in `_review_gate.py` changes, and the worktree guard's
write check doesn't. The PR guard stops refusing to judge another branch when the
variable is set, since each branch now has its own folder. The write check reads
`state_root`, which now returns the project folder in both setups.

**Rationale**: The write check allows writes under the state root. The project folder
holds every branch's folder, so writes that are allowed today still are, except at
the top of a shared folder, which wfctl no longer writes to. `wfctl store state`
still commits in the folder the variable names. A commit made there by hand from a
worktree is now judged as it is in the default setup.

## R12. Old events in `wfctl timings`

**Decision**: Old events that name a branch are added to that branch's events. Old
events that name no branch stay out of the branch counts, and their verify runs still
count toward the verify figures. The heading that says one folder serves every branch
is removed.

**Rationale**: That's how `wfctl timings` treats unnamed events today, so the verify
figures don't drop after the upgrade.

## R13. Merge order

**Decision**: #1207 merges first, and this branch doesn't wait for #1182.

**Rationale**: The maintainer decided both on 2026-12-15. #1207 goes first because
without it, a rename in a shared folder to another issue's number would reset the
count. #1182 only overlaps in the measurement files, so whichever merges second
adapts.
