# A PR merges only on a review judged by `main`'s current rules

Contexts: evidence-and-derivation, consumer-repo

## Problem Statement

When `main` changes how the `review` check judges a PR, every open PR keeps the
pass it got under the old rules, and a person could merge one the new rules
refuse. The goal state is that a PR merges only on a `review` pass that `main`'s
current rules produced, with no close-and-reopen procedure for the maintainer.

## Recommended Direction

The `main` ruleset requires branches to be up to date before merging
(`strict_required_status_checks_policy: true`). GitHub then refuses to merge a PR
whose branch doesn't contain `main`'s newest commit, and only check results on the
PR's newest commit count. After a rule change merges, every open PR is out of
date. A person updates a PR by merging `main` into its branch, and that push runs
the `review` job from `main`'s current copy.

`wfctl check reviews` gains a fail-safe. The workflow passes it the commit whose
rules are running and the default branch's name. The check fails when the newest
`main` commit in the PR's head is newer than the rules commit, including when the
rules commit is an ancestor of the head. It prints the rules commit on every
result, so a run's log names the `main` commit that judged it.

The user chose this on 2026-12-19, over an automatic re-check workflow, because
it rests only on documented GitHub guarantees, and because a re-check that runs
after a merge can't invalidate a stale pass before another PR merges. The
records below carry the full argument. The user accepted the extra CI time and the
update-by-merge step.

### What the maintainer sees

The states, each read as the string shown in that state:

1. A PR whose branch is behind `main`. GitHub's merge box shows "This branch is
   out-of-date with the base branch" with an "Update branch" button, and the
   merge button is disabled. True: the PR can't merge until it contains `main`'s
   newest commit.
2. The same PR after "Update branch", with every commit reviewed. The `review` log
   shows:

   ```
   ✓ Every commit on this PR has been reviewed.
     Judged by the review rules at main 769d2af.
   ```

   True: the run used `main` at 769d2af, which the branch now contains.
3. The same PR when its commits need review under the new rules:

   ```
   ✗ 1 commit hasn't been reviewed:
       2aaaec7 fix(cleanup): ...   (security, code)
     Judged by the review rules at main 769d2af.
     Run the review panel. If you already did, run `wfctl store reviews`.
   ```

   True: the new rules ask for what the old pass didn't have.
4. A run whose rules are older than the `main` the head contains, which the
   up-to-date rule and GitHub's event order make rare:

   ```
   ✗ can't check reviews: this PR contains main 3fd920e, but the review rules
     come from main 769d2af, which is older. Update the branch or push a commit
     to run the check again, since a re-run uses the same rules.
   ```

   True: a re-run keeps its first attempt's commit of `main`, so only a new event
   helps.
5. A rules commit the PR's checkout doesn't have:

   ```
   ✗ can't check reviews: the review rules commit 769d2af isn't in this checkout
   ```

   True, and fails closed.
6. A consumer's CI that passes neither new option: output unchanged. True: the
   options are opt-in.

Level-3 consequence: the rules commit and the newest `main` commit in the head
both have to reach `check reviews`, so the workflow passes the trusted
checkout's `HEAD` and the default branch, and the check finds the newest `main`
commit with `git merge-base` against `origin/<default branch>`, never against
`--base`, which is a stacked PR's parent.

## Boundaries and Ownership

GitHub decides whether the PR contains `main`'s newest commit at the moment of the
merge. The review job can't, since it runs before the merge, and the next merge
can outdate any result it posts.

The review job, running `main`'s wfctl, decides whether the rules that judged the
head are at least as new as the `main` the head contains. GitHub can't, since a
check result doesn't record which commit's rules produced it.

The maintainer applies the ruleset to GitHub by hand, as with every ruleset
change, and approves the `review.yml` change with `wfctl arch approve-imports`.

## Software design decisions

- docs/architecture/review-judged-by-current-rules.md — `main` requires up-to-date branches, and the review job fails when its rules are older than the `main` the PR contains
- docs/architecture/design/1318-rules-check-in-wfctl.md — the freshness check runs in `wfctl check reviews` with two options the workflow passes, not in a shell step

## Key Assumptions to Validate

- [ ] GitHub refuses a merge while the branch lacks `main`'s newest commit, under
  a ruleset on this personal-account repository. Validate in the sandbox
  repository by merging a second PR and trying the first.
- [ ] "Update branch" by a person starts a `pull_request_target` run on the new
  head. Validate in the sandbox and from the run's event.
- [ ] A re-run of a run from before `main` moved can't make an out-of-date PR
  mergeable. Validate in the sandbox.
- [ ] `origin/<default branch>` is present in the `pr/` checkout. Verified from
  run 50534481920's log, and the check fails closed if it isn't.
- [ ] A clean "Update branch" merge needs no new review round, and existing
  sign-offs still cover the commits below it. Validate with a suite test that
  merges the trunk into a reviewed branch the way GitHub does.

## MVP Scope

In:

1. `strict_required_status_checks_policy: true` in `.github/rulesets/main.json`,
   with a test.
2. Two options on `wfctl check reviews`, the freshness check, and the rules
   commit line on every result, with tests for each state above.
3. `review.yml` passing the trusted `HEAD` and the default branch through `env`,
   with a workflow test.
4. `docs/reference.md`: replace #1309's close-and-reopen procedure with the
   update-by-merge workflow, why open PRs aren't rebased, how a conflict
   resolution is reviewed, and how an agent syncs its worktree after a
   GitHub-side update. AGENTS.md's ruleset section names the new setting.
5. A release note, `changes/1318.change.md`.
6. AC4 in #1318 reworded to allow updating a branch before merging.

Out: anything that runs on `push` to `main`, and anything that needs a token.

### Rollout

1. Before #1309 merges, the maintainer applies the up-to-date setting to the live
   ruleset, then reads it back. From then on, no PR merges on a pass recorded
   before `main` last moved. This needs only the setting, not this branch's code.
2. #1309 merges as the first rule change. Every open PR is now out of date.
3. This branch merges `main` in (not a rebase), passes its reviews, and merges
   once it is up to date. Its own `review.yml` change is a rule change, so every
   other open PR is out of date again and gets the fail-safe on its next update.
4. The maintainer verifies the live gate. A PR behind `main` can't merge, its
   update runs the `review` job, and the log names the rules commit. The record
   for AC5 is #1317 if it is still open with an agent-only sign-off, or the
   sandbox run.
5. #1318 closes after the user confirms the live configuration and enforcement.

The gate stays protected throughout. Before step 1 no rule change is pending, so
no pass is stale. From step 1 GitHub enforces freshness, and the fail-safe adds
its check from step 3.

## Not Doing (and Why)

- An automatic re-check workflow on `main` — it runs after the merge that changed
  the rules, relies on undocumented resolution of same-name check runs, and has no
  start-time guarantee.
- Automatic branch updates — they need a token with write access, the gate
  doesn't depend on them, and they multiply CI runs and collide with agents'
  pushes.
- GitHub's merge queue — it isn't offered for personal-account repositories.
- #1250 — the rules stay the same there, and this change doesn't help it.
- Consumer repositories' CI — the new options are opt-in, and those repositories
  upgrade their own CI.

## Open Questions

None. The live ruleset change and the `approve-imports` approval wait for the
user, as the rollout says.
