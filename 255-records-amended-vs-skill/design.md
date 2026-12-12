# An amended record needs a new accept
Contexts: architecture-records, evidence-and-derivation, worktree-guard

This design was written under auto-approve. Each gate's answer is written
below with its basis, and the user reviews it at the PR. The level-2 record has
a threat model, so the user accepts it with `wfctl arch accept`, and the agent
can't.

## Problem Statement

An accepted record can be amended when its decision stays the same, and the
user accepts every amendment before its PR opens. A changed decision is still a
new record that supersedes the old one.

Currently, the `architecture-decisions` skill says an accepted record is never
edited, while about 35 accepted records carry roughly 100 `amended` lines. The
code already accepts an amended record again (#838), but the worktree guard
reads only the `status` field. As a result, a branch can amend an accepted
record, or edit it with no `Log` line at all, and open the PR without the user
agreeing to the new text.

## Recommended Direction

The user chose this direction on 2026-12-06, over superseding each amended
record. Their reason: git already keeps every earlier version of a record, so a
new record for each clarification only adds files.

The skill gains a section saying when an accepted record can be amended, how to
tell an amendment from a changed decision, and what the `amended` line says.
The record gate, which the worktree guard and the pre-open step both run, gains
a check that makes the user's accept required rather than optional. wfctl
doesn't judge whether an edit is a clarification or a changed decision, since
that means classifying English. The author proposes one or the other, and the
user decides when they accept.

Other directions were set aside:

1. Supersede each amended record. The user rejected it, and it would mark about
   35 records superseded while their decisions are still in force.
2. Allow only typo and link fixes. Most existing amendments add a limit or a
   consequence, so they would still violate the rule.
3. Change the skill only. An amendment nobody accepted would still merge, and
   `a-rule-is-expressed-as-a-check.md` asks for a check, since the edit shows up
   in the branch's diff.

## Level 1: what the user sees

The skill tells an author what an amendment is. When the author changes an
accepted record, they either append an `amended` line and ask the user to accept
the record again, or write a new record that supersedes it.

The guard and the pre-open step print one of these for each accepted record the
branch changes. The branch is `255-x` and the record is `install-modes` in each
example.

The text changed with no `amended` line. The agent can fix it, so it prints as
a fix:

```
✗ 255-x edits docs/architecture/install-modes.md, an accepted record, with no amended line.
  Append a line saying what changed and why, then ask the user to accept it again:
  - 2026-12-06  amended     — <what changed and why>
  If the decision itself changed, write a new record that supersedes it instead.
```

A `Log` line from the trunk changed or deleted. True, since the `Log` only
grows:

```
✗ 255-x changes or deletes a Log line install-modes had on the trunk.
  Restore the Log lines from the trunk, and append new lines after them.
```

The text changed on a record the branch also marks superseded or retired.
True, since the accept that supersedes a record changes only its `status` and
appends a line:

```
✗ 255-x edits install-modes and also marks it superseded.
  A superseded record keeps the text it had. Undo the edits outside its status field and Log.
```

An `amended` line with no `accepted` line after it. Only the user can fix it,
so it joins the existing list of records nobody has accepted:

```
✗ 255-x touches records nobody has accepted:
  install-modes (amended, not accepted since)
  Under auto-approve, first run wfctl arch agent-accept <slug> on each record this branch adds.
  Ask a person to accept each amended record, and to accept or reject each proposed one, before the PR opens.
```

The old last line said "each one still proposed", which is false for an
amended record, so it changes too.

A branch that changes no accepted record's text sees no new output. That
includes a branch that accepts a successor, retires a record, appends a `Log`
line, or redraws a drawing.

Each of these has a level-3 consequence. The check needs the record at the
branch's merge base as well as at the commit the PR opens from. It compares the
two with the `status` field and the `Log` section left out, and it compares the
two `Log` sections line by line.

## Level 2: boundaries and ownership

- docs/architecture/amended-record-needs-new-accept.md — wfctl holds the PR until the user accepts an amended record again; the record carries the threat model

The user decides whether an amended record still says what they agreed to. The
agent shouldn't decide this since it wrote the amendment.

wfctl checks whether a branch changed an accepted record's text and whether an
`accepted` line follows the change. It computes this from git, comparing the
record at the merge base with the record at the commit the PR opens from. The
agent can't be trusted to report it.

The method was `architecture-design`, with safety against an agent that changes
accepted text without the user's agreement as the driver, since the change
tightens a security control (the record gate). The baseline, which changes the
skill only, lost because an unaccepted amendment would still merge.

## Level 3: structure

No level-3 record. The branch records that each context makes no structural
choice (using `wfctl step none brainstorm.software-design`), with this reason:
the comparison of a record's text at the merge base and at HEAD sits in the
`arch` package beside `redraw_only`, which already reads record text for the
guard, and the record gate calls it the way it calls `redraw_only` today.

| Checked | Assumed |
|---|---|
| The record gate reads only `status` (`unaccepted` in `wfctl/_record_gate.py`). | The merge base is reachable as `trunk...head` in every place the gate runs, as it is for `touched` today. |
| `touched` already lists every record the branch adds or modifies, and leaves out redraw-only changes and deleted files. | A frontmatter field other than `status` is part of the decision text, and no existing workflow edits one on an accepted record without meaning to. |
| `needs_reaccept` reads only the last `Log` line, so it misses an `amended` line followed by another line. | Normalizing line endings and trailing spaces is enough to let through editor noise. |
| The pre-open step runs the same functions as the guard (`wfctl/evidence/_pre_open.py`). | |
| `wfctl arch agent-accept` refuses a record that was on the trunk, so under auto-approve the agent can't accept an amendment itself. | |
| The `review` job on GitHub doesn't run the record gate. | |

## Key Assumptions to Validate

- [ ] No accepted record on `main` would fail the check if a branch touched it
  in an ordinary way. Test: run the check against a branch that appends a
  `Log` line to each of the 35 amended records.
- [ ] An accept that supersedes a record changes nothing outside `status` and
  the `Log`. Test: the existing supersede tests, plus one for the gate.

## MVP Scope

In:

1. The skill's section on what changes in an accepted record, and the threat
   model reference's reason for sending a changed threat model to a new
   record.
2. A function in the `arch` package that compares a record's text at two
   commits and reports which of the four problems applies.
3. The record gate's two checks using it: a fix for the first three cases, and
   the person list for an amendment nobody accepted.
4. The new last line of the person list.
5. Tests for every item in the record's three threat model lists.

Out: everything under Not Doing.

## Not Doing (and Why)

- Converting or annotating the 35 amended records. The check reads only what a
  branch changes, and the skill's rule against backfilling still holds.
- A fingerprint of the record's text on each `accepted` line. It changes the
  line's format, and older records have no fingerprint to compare.
- A `wfctl doctor` finding for an amended record. `doctor` reports drift between
  what wfctl installed and what it ships, and an amendment is neither. The
  issue asked for one, and the branch check covers the case the issue was filed
  for.
- Running the record gate in the `review` job on GitHub. That changes a file CI
  takes from `main`, and the record lists it as a limit.
- Edits to a record that was superseded or retired on the trunk. Nobody amends
  those, and the decision above covers accepted records only.

## Open Questions

None. The direction was the user's decision, and the record answers the
boundary question.

## Software design decisions

No level-3 record; the claim above answers each context.

## Records

- docs/architecture/amended-record-needs-new-accept.md — proposed; the user accepts it, since it has a threat model
