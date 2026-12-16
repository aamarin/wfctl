# Review rounds per delivery

Contexts: evidence-and-derivation, worktree-guard

## Problem Statement

Each delivery the maintainer authorizes gets its own review rounds. Restarting,
rebasing, or renaming a branch never adds any. The maintainer can ask for more
review without letting unreviewed commits merge.

## Recommended Direction

wfctl counts rounds for each delivery of an issue. The first delivery opens by
itself, and the maintainer opens each later one. The maintainer has three
separate decisions, and only a person can make them:

| Decision | Command | Effect |
|---|---|---|
| Open a delivery | `wfctl review authorize delivery 2 --reason "..."` | Every group is at 0 of 4 |
| Add rounds | `wfctl review authorize rounds 2 --delivery 2 --reason "..."` | 4 of 4 becomes 4 of 6 |
| Sign off | `wfctl review sign-off` | Covers the listed commits, and works as it does today |

The first two never mark a commit as reviewed.

## Behavior

| State | What happens |
|---|---|
| First review of an issue | Delivery 1 opens, round 1 of 4 |
| Issue reviewed before this change | Its count becomes delivery 1 |
| Renamed, rebased, or second branch | Same delivery, same count |
| Renamed or copied to another issue's number | The rounds it already ran count in the new issue's delivery, on that branch |
| New branch under another issue's number, on the same commits | Uses that issue's count. This is an open gap the record accepts |
| At the cap | Refuses, names the delivery, and says how many of its rounds ran on this branch |
| Delivery opened out of order, or already open | Refuses |
| Rounds added to a delivery that isn't open | Refuses |
| Cap is 0 | Both authorize commands refuse |
| No issue in the branch name, or `WFCTL_STATE_DIR` set | Both authorize commands refuse, and counting works as it does today |
| Delivery record missing, unreadable, or above the tally | `review start` refuses and names the file |

## Boundaries and Ownership

The accepted records hold these decisions:

- `delivery-rounds-follow-branch.md`: who opens a delivery, who counts,
  what a rename keeps, and the threat model. It replaced
  `review-rounds-per-delivery.md`.
- `review-round-window.md`: the three decisions, and what each one allows.
- `agent-signs-off-at-round-cap.md`: when auto-approve may sign off.

## Software design decisions

- `docs/architecture/design/1207-delivery-records-start-counts.md` — how the state folder stores a delivery
- `docs/architecture/design/1207-note-lines-name-issue.md` — what the review notes carry
- `docs/architecture/design/1207-earlier-names-from-reflog.md` — how wfctl finds the rounds a renamed branch already ran

The worktree guard has no structural choice to make. `review authorize` becomes
one more row in its list of person-only commands and one in `PROMPTED`.

`wfctl/evidence/_measure/_sources.py` currently keeps every typed reason out of
the records it publishes. The accepted `review-round-window.md` makes an
exception for an authorization's reason, so that rule's comment changes with the
code.

## Checked and Assumed

| Checked in the code | Assumed |
|---|---|
| An older wfctl ignores note lines it doesn't know | Nobody runs an older wfctl on an issue after its first authorization |
| A file inside a tally folder doesn't change the count | The guard lets a quoted `--reason` through, which threat case L1 tests |
| The start lock covers one branch, so an issue needs its own | |
| #1182's branch doesn't change the round counts or review notes | |
| Git's reflog keeps a branch's earlier names after a rename, a copy, and an amend | #1212 keeps each branch's folder reachable by its old name |

## Key Assumptions to Validate

- [ ] The plain authorize command with a quoted reason passes the guard and
      matches the `ask` rule.
- [ ] A merge with #1182 in the measure files has no change in meaning.

## MVP Scope

Everything the three accepted records decide, on the local check, the GitHub
check, `wfctl status`, and `wfctl measure`. It also updates `THREAT_MODEL.md`
T21 and the docs that describe the round cap.

## Not Doing (and Why)

- Isolating a shared state folder, or telling apart two branches that used one name:
  #1212 covers both.
- Changing the cap, the reviewer counts, or the review depth: #873 covers them.
- Failing a PR for having extra rounds: the cap limits cost, not merge risk.
- Closing #983: the maintainer decides.

## Open Questions

None.
