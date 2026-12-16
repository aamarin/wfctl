# Research: Review rounds per delivery

## R-001: Where the delivery rule lives

- Decision: A new module, `wfctl/evidence/_deliveries.py`.
- Rationale: The record has its own file, lock, and errors. `_review.py` is in the
  same context, so it can import the package.
- Alternatives considered: `_review.py`, which already holds the run records, the
  commit ranges, and three kinds of sign-off.

## R-002: How a lost record differs from an old issue

- Decision: Each new tally folder holds `round.json` with its delivery and branch.
  `review start` writes `deliveries.json` before the first one.
- Rationale: A folder with no `round.json` predates this change and belongs to
  delivery 1. A folder that names a delivery while `deliveries.json` is gone means
  the record was lost. An older wfctl counts folders by name and ignores the file.
- Alternatives considered: Put the delivery in the folder's name. An older wfctl
  counts only names made of digits, so it would miss those rounds.

## R-003: Locking

- Decision: `review start` takes the group's lock and then the issue's lock. Both
  authorize commands take only the issue's lock, after the person confirms.
- Rationale: The order is always the same, so two commands can't wait on each other.
  A person can take minutes to confirm, and holding the lock then would block every
  review on the issue. The delivery can change in that time, so the command runs its
  refusals again once it holds the lock, and takes the authorization's number there.
- Sign-offs: A person's sign-off reads the latest authorization number with the round
  counts, before the prompt. Rounds added during the prompt have a higher number, so
  they still apply. The agent's sign-off takes the issue's lock after the branch's
  mode lock and reads the used rounds and limit again before it writes. No command
  that holds the issue's lock takes the mode lock.
- Alternatives considered: The group's lock alone. It's in the branch's folder, so two
  branches take different ones.

## R-004: Which rounds ran on this branch

- Decision: Count the window's `round.json` files that name this branch or one of its
  earlier names, plus the earlier rounds that count from another issue. For older
  rounds with no file, use the run records under this branch's current and earlier names, up
  to the number of those rounds.
- Rationale: The run records don't change, so #1182 has nothing to agree to.
- Alternatives considered: Add the round and delivery to `run.json`. #1182 reads that
  file.

## R-005: What the guard needs

- Decision: Add `review authorize` to `PROMPTED`, to the guard's person-only commands,
  to the Codex rules, and `authorize` to the words the hook looks for before it loads
  the check. The hook matches it with quotes and backslashes removed, as it does for
  `accept` and `arch`, so `auth""orize` still loads the check.
- Rationale: `PROMPTED` already generates the `ask` rules. The hook's current words are
  `gh`, `merge`, `sign`, `approve`, `accept`, and `arch`, and `wfctl review authorize`
  has none of them, so the guard would let every form through.
- Alternatives considered: One entry for each of the two forms. The `ask` rule matches
  the start of the command, so one entry covers both.

## R-006: A branch stacked on another issue's branch

- Decision: Each new line names its issue, and the agent's sign-off names the issue
  GitHub recounts (`1207-note-lines-name-issue.md`).
- Rationale: GitHub reads both issues' notes there. Without the issue, the lower
  branch's `sign-off follows authorization 3` hides rounds added to the upper issue as
  authorization 1, and GitHub accepts the agent's sign-off at 4 of 6.
- Alternatives considered: Work out the issue from the branch name. The `review` job
  checks out a commit and passes no branch, and a repository's issue key pattern isn't
  committed.

## R-007: Publishing an authorization's reason

- Decision: `wfctl measure` keeps `reason` only on a `review-authorize` event.
- Rationale: The accepted `review-round-window.md` asks for it. Every other typed
  reason stays out.
- Alternatives considered: Add `reason` to the fields kept for every event. That would
  publish reasons nobody agreed to publish.

## R-008: The first review group

- Decision: A group marked to run first counts rounds the same way, and its cap
  message still offers only its own sign-off.
- Rationale: It reviews once for each branch, so more rounds rarely help it, and
  `first-review-group-sign-off.md` keeps its message separate.
- Alternatives considered: Offer added rounds there too. Every group would get them,
  which the first group's problem doesn't call for.

## R-009: How a completed run finds its delivery

- Decision: `review start` writes `delivery.json` in the run's folder, with the issue
  and the delivery, before it writes `run.json`. `review check` reads it to write the
  note. With no such file, it writes no delivery line.
- Rationale: `review check` can run after the next delivery opens, or again on an older
  run, so using the open delivery would name the wrong one. `run.json` doesn't change,
  since #1182 reads it. A run with no file started before this change, or where no
  delivery applies, and GitHub reads its note as delivery 1.
- Alternatives considered: Match the run to `round.json` by order. A start that failed
  partway uses a round with no run, so the order doesn't match.

## R-010: Which runs the agent's blocker check reads

- Decision: `last_run_blocker` counts its window from the person's latest sign-off and
  ignores when the delivery started.
- Rationale: It skips runs before a sign-off because the person accepted them. Opening
  a delivery accepts nothing (`review-round-window.md`). A first group that reported a
  blocker never runs again, so a window that starts at the delivery would hide it.
- Alternatives considered: Use the same window as the round count.

## R-011: A note that fails to write

- Decision: The message says that the next completed round or the agent's sign-off
  writes the authorization. It names `wfctl store reviews` only for a failed send.
- Rationale: Both already write every authorization that still applies, before GitHub
  needs it. `wfctl store reviews` only sends notes that exist, and running the
  authorize command again would add the rounds twice.
- Alternatives considered: Have `wfctl store reviews` write missing authorizations.
  Nothing would need it.

## R-012: What a renamed branch already ran

- Decision: Read the branch's earlier names from its reflog, and count the runs in each
  one's state folder (`1207-earlier-names-from-reflog.md`).
- Rationale: Git logs a rename and a copy, and the runs stay under the old name. Nothing
  new is stored at the rename, so it works for branches reviewed before this change.
- Alternatives considered: The branch ID #1212 is adding, which isn't written yet and
  which earlier branches don't have.

## R-013: The agent's sign-off after a rename

- Decision: It refuses while an earlier name has runs the person's latest sign-off
  didn't record.
- Rationale: The blocker check and the check for an earlier agent sign-off both read
  the branch's own folder, and a rename leaves that folder behind. The earlier rounds
  now count, so a renamed branch can be at the cap with no run of its own to read.
- Alternatives considered: Read the blockers and sign-offs under each earlier name.
  That repeats three checks for a rare case, and a person can settle it once.
