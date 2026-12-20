# Research

The mechanism was chosen in brainstorm and recorded in `review-judged-by-current-rules`, which lists the GitHub guarantees it rests on. No unknowns are left in the Technical Context.

## R1. Which merge base counts

- Decision: every base from `git merge-base --all`.
- Rationale: a head carrying a branch `main` has since merged can have two, and plain `merge-base` picks one of them.
- Alternatives considered: one base (could pass obsolete rules), first-parent history (more walking for the same answer).

## R2. How the rules commit reaches the check

- Decision: the workflow reads `HEAD` from the `trusted/` checkout in its own step and passes it through `env`.
- Rationale: it is the commit whose wfctl runs. An install from a wheel has no repository to read it from.
- Alternatives considered: `github.sha` (names the event's commit, not what was checked out), wfctl finding its own checkout (couples the check to the layout).

## R3. Release PRs under the up-to-date rule

- Decision: no code change. The docs say to amend the release commit before updating the branch.
- Rationale: `tag_release.py` finds the release commit by subject with `--no-merges`, so an update merge doesn't disturb it.
