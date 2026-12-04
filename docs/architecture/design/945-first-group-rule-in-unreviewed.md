---
status: proposed
governs: evidence-and-derivation, worktree-guard
---

# The unreviewed-commit check skips a first group that has reviewed

## Context

`first-review-group-sign-off.md` lets a repository mark one review group as
first. Once the first group has reviewed a commit on the branch, or a person
has signed off on the first group alone, later commits don't need its review.
Every other group still reviews every commit.

Four places ask which commits are unreviewed: the worktree guard before `gh pr
create` and `gh pr merge`, `wfctl status`, `wfctl review sign-off`, and the
`review` job on GitHub. All four call the `unreviewed` function today, so they
agree. The first-group rule has to keep them agreeing. If one of them skips the
first group and another doesn't, the guard lets a PR through that CI then fails,
or the other way around.

The rule also has to come from the trunk's `wfctl.json` only. Otherwise a branch
could mark a group such as `money-rules` first and skip it on every later
commit.

## Verified

- `wfctl/_review.py:1483` `unreviewed(repo_root, groups, head, last_reviewed,
  signed_off, ...)` walks each group's range with `commit_range` and returns the
  commits no run and no sign-off covers.
- `unreviewed` has three callers: `pending_at_head` (`_review.py:1605`), which
  the guard (`_review_gate.py:2296`) and `wfctl status` (`_evidence.py:1579`)
  both use, `review_sign_off_cmd` (`cli.py:8288`), and `check_reviews_cmd`
  (`cli.py:8871`), which the `review` job runs.
- `last_reviewed` comes from `coverage_from_state` (`_review.py:1467`) or
  `coverage_from_notes` (`_review_notes.py:37`). The notes reader reads only the
  branch's own commits. The state reader can return a commit that a rebase has
  since dropped from the branch.
- `_review_config.Group` (`_review_config.py:73`) holds `name`, `skill`, and
  `reviewers`. `required(trunk, head)` (`_review_config.py:393`) keeps the trunk's
  copy of a group both files list and appends the groups only the branch adds.
- `commit_range` (`_review.py:683`) starts at the last reviewed commit only when
  it is an ancestor of the head, and at the merge base otherwise.

## Assumed

- No caller of `unreviewed` builds its group list without `required` or `load`.
  A caller that builds `Group` objects another way would carry no `first` flag,
  and the first group would owe every commit there. A grep for `Group(` outside
  `_review_config.py` would show it.

## Direct baseline

Each of the three call sites removes the first group from the result of
`unreviewed` when that group has reviewed a commit on the branch. Each one reads
the trunk's `wfctl.json` to find the first group, checks that its last reviewed
commit is an ancestor of the head, and deletes its entry from the returned
dictionary. `unreviewed` and `Group` don't change.

## Decision

`Group` gets a `first` field, `False` by default, set from `"when": "first"`.
`required` clears it on every group that only the branch adds, so the flag can
come only from the trunk.

`unreviewed` leaves out a group whose `first` is set when its last reviewed
commit, an ordinary signed-off commit, or a commit signed off for the first
group alone, is a branch commit that is the head or an ancestor of it.

A sign-off for the first group alone exists because the first group may be
unable to run, such as when the CodeRabbit CLI has used up its hourly limit or
isn't installed. Without it, the user would have to remove the `when` key from
the trunk, or sign off ordinarily, which also waives security and code.
`wfctl review sign-off --group <name>` writes it, and accepts only the trunk's
first group. It's recorded in two places, the same way an ordinary sign-off is:

1. The state directory, as `reviews/first-sign-off.json`, holding the commit
   and the group's name.
2. A review note on that commit, with the line `signed off for <group> by a
   person`.

Each coverage reader returns it as a third value beside the last reviewed
commits and the ordinary sign-offs, and every caller passes it to `unreviewed`
unchanged. Only the first group's rule reads it. It doesn't open a new round
window, since it decides nothing about the other groups.

A rebase rewrites the branch's commits, so the commit the first group reviewed
is no longer on the branch, and the first group reviews the branch again. The
same is true of every group today, since a rebase leaves no record of where a
review left off.

`wfctl review start` refuses every other group until the first group has a
complete run on the branch, or the user has signed off on a branch commit,
ordinarily or for the first group alone.

The first group also moves to the front of the run order, ahead of `security`
and `code`. The review skill runs the groups in that order, so it reaches the
first group before the refusal can fire. `security` and `code` then repeat as
they do today until a round comes back clean.

![The first group runs once at the front, and security and code review every fix after it](../drawings/945-first-group-run-order.svg) It reads the trunk's first group the same way it
reads `review.rounds`.

## Diagram

![Baseline: three callers each filter the first group. Decision: one check skips it.](../drawings/945-first-group-rule-in-unreviewed.svg)

The change this is built to absorb is a fourth caller of the check, or a change
to the rule itself, such as what counts as "reviewed on the branch". In the
baseline, each caller holds its own copy of the rule, so either change touches
three arrows, or four with a new caller. In the decision, the rule lives in
`unreviewed` and the flag in `Group`, so either change touches one place. The
decision adds no boundary. The `Group` flag is the one new element.

## Considered

- The direct baseline, a filter in each caller. We didn't choose this because
  the three copies can drift apart, and a drift between the guard and CI is the
  failure the record above defends against.
- Have both coverage readers report the head as the first group's last reviewed
  commit once it has reviewed. We didn't choose this because it records a review
  that didn't happen, and both readers would have to make the same substitution
  for the guard and CI to agree.
- Change the coverage tuple into a dataclass that carries the rule. We didn't
  choose this because the rule needs only the coverage values, and a third
  value in the tuple carries the first-group sign-off with the same four
  unpacking sites to change. A dataclass would add a type and a rule inside it
  for no gain.
- Record the first-group sign-off as the first group's last reviewed commit.
  This needs no third value, but it records a review that didn't happen, for
  the same reason as the option above that rewrites the head.
- Let the sign-off note name any group. We didn't choose this because CI would
  then need to refuse every name but the first, and the command already
  refuses them before a note is written. The note reader ignores a
  first-group sign-off line for any group that isn't the trunk's first.

## Consequences

- Every caller of `unreviewed` applies the rule with no logic of its own. Each
  one passes the coverage reader's third value through, and a new caller gets
  the rule by doing the same.
- `Group` carries one more field, and every test that builds a `Group` by hand
  still works, since the field defaults to `False`.
- The `review` job runs the trunk's wfctl, so the rule applies on GitHub only
  after this change merges.
- If a future caller builds groups without `required`, a branch-added first
  group would keep its flag there. The `Assumed` section names the check for
  that.

## Verification

- A test where the first group reviewed commit A and a fix commit B follows:
  `unreviewed` returns B for `security` and nothing for the first group.
- A test where the branch adds a group with `"when": "first"`: `required` clears
  the flag, and the group owes every commit.
- A test where the first group's reviewed commit is no longer an ancestor of the
  head: the first group owes the branch's commits again.
- A test where `wfctl review start security` runs before the first group has a
  complete run: it refuses and names the first group.
- A test where the user signed off on commit A and the first group never ran:
  `review start security` starts, and the first group owes nothing after A.
- A test where the user signed off on the first group alone at commit B: the
  first group owes nothing, and `security` and `code` still owe A and B, read
  from the state directory and from the notes.
- A test where the user signs off on `security` alone: the command refuses,
  names the first group, and writes no state and no note.
- A test where a branch commit carries a first-group sign-off line naming a
  group that isn't the trunk's first: the note reader ignores it.

## Log

- 2026-12-03  proposed  — #945 level 3, from a session chat with the user
