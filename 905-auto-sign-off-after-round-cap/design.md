# Auto-approve signs off once the round cap ends the review

Contexts: evidence-and-derivation, worktree-guard, consumer-repo, trackers

## Problem Statement

An unattended run under auto-approve reaches the PR without stopping locally at the round cap. The user reviews what the agent did at the PR, where the agent's sign-off, the commit it covers, and the issues it filed are named.

## Recommended Direction

Under auto-approve, the round cap ends the review rather than the run. Once every review group that still owes commits has used the trunk's `review.rounds` since the latest sign-off, the agent files an issue for each verified finding it didn't fix and runs `wfctl review agent-sign-off --head <sha>`. wfctl runs six checks before it signs off, listed in `docs/architecture/agent-signs-off-at-round-cap.md`, and writes `signed off by auto-approve` to the review notes. The default `review.rounds` goes from 3 to 4.

If a check fails, wfctl refuses and names the check. Three checks send the agent back to work: a group with rounds left runs its next round, a first group that hasn't reviewed runs, and a wrong `--head` is retried with the tip. Every other failure stops the run until the user signs off. A blocker in the last round, or any security finding, is one of those stops, even when the agent fixed it, since no round is left to review the fix.

The agent's sign-off lives in its own state file, `reviews/agent-sign-off.json`, so it covers commits for the guard and status without opening a new round window. The review notes reader counts the new line only when every owing group has `reviewed by <group>` notes on at least the cap's number of commits since the latest sign-off.

The user approved this direction by accepting the level-2 record on 2026-12-04, after asking that the record spell out each failed check's outcome.

## Boundaries and Ownership

- wfctl decides whether the review has ended. The agent shouldn't, since ending the review is always cheaper for it.
- The `review` job on GitHub decides whether the agent's sign-off counts at merge, by recounting rounds from the review notes, which the agent can't write by hand.
- The user decides whether an unattended run may end its own review, by turning auto-approve on.
- The cap comes from the trunk's `wfctl.json`, as before.

## Key Assumptions to Validate

- [ ] Each completed round notes a distinct commit, since fix commits move the head between rounds. A round run twice on the same head leaves one note, and the recount then reads one round short, which fails safe. The plan checks this against `review check`'s note writing.
- [ ] The two shipped rubrics mark blockers with a `BLOCKER` line (code-review) and `Severity:` lines (reviewing-security). Read from both SKILL.md files on 2026-12-04.
- [ ] `trunk_rounds` works in CI with `--base`, so the recount reads the same cap the local check does.

## MVP Scope

1. `review.rounds` defaults to 4.
2. `wfctl review agent-sign-off --head <sha>` with the six checks and a refusal per check that says what happens next.
3. `reviews/agent-sign-off.json`, read by `coverage_from_state` and not by `latest_sign_off`.
4. The `signed off by auto-approve` note line, counted by `coverage_from_notes` only after the recount.
5. The review skill and `opening-a-change`: under auto-approve, at the cap with no blocker, file each unfixed verified finding with the repository's issue template, link it in the disposition table, then run the agent's sign-off. A blocker or any security finding stops the run.
6. `wfctl check-body` reports a PR body that doesn't name the agent's sign-off, its commit, and the issues filed.
7. The `review` job prints the agent's sign-off as the agent's, never as a person's.

## Not Doing (and Why)

- Filing a security finding as an issue. A public issue could describe an exploit before the fix ships, so the run stops and the user decides.
- Telling a fix commit from any other commit. wfctl can't, and the PR body names the commit the sign-off covers, so the user reviews it there.
- Reading blocker markers from a custom group's rubric. The record accepts this, and the review skill tells the agent to stop on a blocker.

## Open Questions

None that block the spec.

## Software design decisions

The level-2 decision is `docs/architecture/agent-signs-off-at-round-cap.md`, accepted by the user. It supersedes `review-round-cap.md`.

- docs/architecture/design/905-agent-sign-off-own-file.md — the agent's sign-off has its own state file, so it covers commits without opening a round window

The consumer-repo and trackers contexts make no structural choice, recorded with `wfctl step none brainstorm.software-design`.
