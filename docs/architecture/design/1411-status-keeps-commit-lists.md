---
status: proposed
governs: evidence-and-derivation
---

# wfctl status works out each commit list once

## Context

`wfctl status --json` can list the same review group's unreviewed commits up to
four times. The checks list asks twice, once with sign-offs and once without.
The review step asks once, and so does the list of what a sign-off would accept.

Each time, wfctl runs the strict checks again: three Git processes that can't be
reused (`command-reuses-git-answers.md`). In the test with the most review
history, that's 33 of the 75 processes left after every other repeat is gone,
and the issue's limit is 60.

## Verified

- `wfctl/_review.py:1063` `commit_range` calls `_refuse_unreliable_history`
  first, then lists the commits from Git. It reads no sign-off and no state file.
- `wfctl/_review.py:2647` `unreviewed` calls `commit_range` once per group, then
  leaves out the commits a sign-off covers. The sign-offs come from state files.
- One traced `status --json` ran the strict checks 11 times: 4 for the checks
  list, 2 for the review step, 2 for the sign-off list, 2 in `unlisted`
  (`wfctl/_review_notes.py:185`), and 1 in `has_own_commits`.
- In the simulation, keeping each `commit_range` result cut the strict processes
  from 33 to 9 and the total from 75 to 51, with an identical payload.

## Assumed

- No branch needs enough different commit lists to pass 60 processes. Each
  extra list costs at least three. A repository with several custom review
  groups at the round cap would show it, so the PR measures one.

## Direct baseline

`_review_checks` works out the list once and applies the sign-offs to it twice.
The review step passes its list to the sign-off list. That removes 4 of the 11
runs. The checks list and the review step are built in different places, so each
still works out its own.

## Decision

`commit_range` keeps its result with `core.kept_result`, under the head, the last
reviewed commit, the branch, the trunk, and the environment. Only `wfctl status`
allows kept results. Everywhere else, `wfctl review start` included, the list is
worked out each time.

`unreviewed` isn't kept. It reads sign-offs from state files, so each call still
applies the current ones to the kept list.

The strict checks run every time a list is worked out. A kept list is dropped by
the same changes that drop Git's answers, so a list never outlives the facts it
came from. If the strict checks refuse, the error is raised and nothing is kept.

## Diagram

```
      baseline: lists passed on              decision: kept in commit_range

stable     ┌───────────────┐                    ┌───────────────┐
           │ strict checks │                    │ strict checks │
           └───────────────┘                    └───────────────┘
              ▲         ▲                               ▲ runs
              │ runs    │ runs                  ┌───────┴───────┐
              │         │                       │ commit_range  │
              │         │                       │ + kept (new)  │
              │         │                       └───────────────┘
              │         │                         ▲     ▲     ▲
volatile ┌────┴────┐ ┌──┴──────────┐        ┌─────┴──┐ ┌┴────┐ ┌┴────────┐
         │ checks  │ │ review step │        │ checks │ │step │ │sign-off │
         │ list    │ └──┬──────────┘        │ list   │ └─────┘ │list     │
         └─────────┘    │ passes list       └────────┘         └─────────┘
                     ┌──▼──────────┐
                     │ sign-off    │
                     │ list        │
                     └─────────────┘
```

The baseline has two paths to the strict checks and one list passed between
readers. The decision has one path, and no reader depends on another. A new
reader adds one arrow to `commit_range` in either case, but only the baseline
runs the strict checks again for it.

## Considered

- **Keep `unreviewed` instead.** It would save slightly more work. We didn't
  choose it because its result depends on sign-offs in state files, and a
  sign-off is what a user looks for in `status`.
- **Join two strict checks into one Git process.** `git rev-parse` can answer
  the shallow and grafts questions together. That would leave 64 processes or
  more in the worst case, which is still over the limit.
- **Reuse the strict checks' answers.** It would meet the limit with less code.
  We didn't choose it because the maintainer decided on 2026-12-30 that these
  checks always ask Git.

## Consequences

Every reader in one `status` sees the same list, so the checks list and the
review step can't disagree about what's unreviewed.

If another session adds a grafts file while `status` runs, a list worked out
before that is still shown. The next command refuses it. The worktree guard and
CI never use a kept list, so this can't open or merge a PR.

## Verification

- The process count for `status --json` on a branch at the round cap, and on one
  with a custom review group as well, both 60 or fewer.
- A test that adds a grafts file after a list is kept, in the same `status`, and
  gets the strict check's refusal.
- A test that `review start` runs the strict checks for every list.
- A test that `status` and the worktree guard name the same unreviewed commits
  for the same branch, as `review-step-reads-guard-state` requires.
- The existing tests for the review checks pass with their assertions unchanged.

## Log

- 2026-12-30  proposed  — #1411: `status` repeats the strict checks for each reader of one list
