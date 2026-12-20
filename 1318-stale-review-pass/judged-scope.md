A passing review check outlives a change to its rules

## Goal

When the base branch changes how the `review` check judges a PR, no open PR can merge on a passing result from the old rules without a new evaluation.

## Context

The `review` job runs on `pull_request_target`, so it runs the base branch's copy of wfctl, not the PR's. #1309 changes that copy so an agent's sign-off no longer covers a commit. A PR whose check passed before #1309 merged keeps that pass, because GitHub runs the job again only when something happens on the PR.

Re-running the old job doesn't fix it. GitHub re-runs a `pull_request_target` job against the base commit of its first attempt, so the re-run uses the old wfctl and can post the old pass again. A new event on the same PR, such as reopening it or pushing to it, runs the job against the current base.

This means a PR that relied on an agent's sign-off can stay green after #1309 merges, and a person could merge it without the review the new rules ask for. On 2026-12-19, #1317 was one: its newest commit, 2aaaec71, was covered only by an agent's sign-off.

This differs from #1250. In #1250, the rules stay the same and the user authorizes more review of a commit that already passed. Here the rules themselves change on the base branch, and every open PR's earlier result may be out of date.

## Visualization

No drawing: one check keeps its earlier result, and the steps are above.

## Scope

In scope: an earlier passing `review` result on an open PR after the base branch's review rules change, and how wfctl or its CI forces a new evaluation.

Out of scope: rerunning the check after `wfctl review authorize`, which #1250 covers. A consumer repository whose CI doesn't take wfctl from the base branch, which has to upgrade its own CI.

Dependencies: #1309 merges first, since it adds the temporary procedure this issue replaces.

## Decisions and constraints

Verified: re-running a `review` run reused the base commit of its first attempt after `main` had moved. Run 48065235989 used d4fa45ae on both attempts, and run 47715839626 used 19232714 on both while `main` was at 87a86668.

Verified: a new event on the same head used the current base. Run 48471247007 used bc5e01bb, and run 48480153074 used e954aba3.

Verified: until this issue is fixed, `docs/reference.md` (under "PRs that were already open") tells the maintainer to close and reopen each open PR after the upgrade merges, check the base commit in the new run's log, and not re-run an old run. Requiring branches to be up to date before merging enforces it until every open PR has a new run.

Assumed: closing and reopening a PR starts a run against the current base. #1309 isn't merged yet, so this hasn't been tried after a real policy change.

Not decided: the mechanism. Options to weigh include a workflow on the base branch that starts a new evaluation of every open PR when the review rules change, a check that records which wfctl judged it and fails when that isn't the base branch's current one, and requiring up-to-date branches while a change is rolling out.

## Acceptance criteria

- [ ] After the base branch's review rules change, a `review` result that passed under the old rules can't satisfy the required check on an open PR until the PR gets a new evaluation under the new rules.
- [ ] The new evaluation runs the base branch's current wfctl, and its log shows which base commit it used.
- [ ] Re-running a run from before the change can't restore a pass under the old rules.
- [ ] Nobody has to close and reopen each open PR by hand. Updating a PR's branch by merging `main` into it before the PR merges is allowed, and it's the expected step after `main` changes. `docs/reference.md` replaces the temporary procedure with what wfctl now does.
- [ ] A test or a recorded run shows a PR that passed before the change failing or re-evaluated after it.
