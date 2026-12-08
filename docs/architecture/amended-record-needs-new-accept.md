---
status: accepted
diagram: state
governs: architecture-records, evidence-and-derivation, worktree-guard
---

# An amended record needs a new accept

## Decision

An accepted record can be amended when its decision stays the same. An
amendment clarifies the decision's scope, adds a consequence or a limit, or
corrects the wording or a fact. It appends an `amended` line to the record's
`Log` saying what changed and why, and the user accepts the record again with
`wfctl arch accept`. If the decision itself changes, the author writes a new
record that supersedes the old one, as before.

The worktree guard and the pre-open step check every record a branch changes
that was accepted where the branch left the trunk. If the branch edits anything
in the record other than its `status`
field and its `Log`, it has to append an `amended` line, and an `accepted` line
has to follow the last `amended` line before the PR opens:

1. If the branch edits the text with no `amended` line, the check fails and
   says how to fix it, since the agent can add the line itself.
2. If the last `amended` line has no `accepted` line after it, the record is
   listed with the records nobody has accepted, since only the user can accept
   it.
3. If the branch changes or deletes a `Log` line the trunk already had, the
   check fails, since the `Log` only grows.
4. If the branch edits the text of a record it also marks superseded, retired,
   or rejected, the check fails, since a superseded record keeps the text it was
   superseded with. An `amended` line on a record the branch ends isn't listed
   as waiting, since an ended record can't be accepted again.

`wfctl arch accept` uses the same rule. It accepts an accepted record again
when an `amended` line in its `Log` has no `accepted` line after it, even if
another line, such as `implemented`, comes last. Previously, it accepted a
record again only when its last `Log` line was `amended`, so a record the guard
lists as waiting could still be refused by the accept.

An amendment doesn't change a record's `## Threat model` section. The threat
model is the bar the security reviewers judge a change against, so a changed
threat model is a new record that supersedes the old one, as the
`reviewing-security` skill already requires.

wfctl doesn't judge whether an edit is a clarification or a changed decision.
The author proposes one or the other, and the user decides when they accept.

## Boundary

![The worktree guard opens the PR only after the user accepts an amended record again](drawings/amended-record-needs-new-accept-state.svg)

Each box is a state one accepted record reaches on a branch. A red edge is a PR
the worktree guard and the pre-open step refuse to open. The markers are this
record's threat model items.

## Context

The `architecture-decisions` skill says an accepted record's text is never
edited, and that a changed decision is a new record that supersedes the old
one. The repository doesn't follow that rule. About 35 accepted records carry
`amended` lines in their `Log`, roughly 100 in total. Most of them clarify what
the decision covers or add a consequence that review found, and the decision
stays the same. For example, `no-hardcoded-agent.md` gained a sentence saying
that its "silence" covers the install flag and not the report from `wfctl
doctor`.

wfctl already supports amending. Since #838, `wfctl arch accept` accepts a
record again when the last line of its `Log` is `amended`, and three accepted
records describe that path (`prompt-approves-person-commands.md`,
`accept-supersedes-predecessor.md`, and `agent-accepts-own-records.md`).

Currently, nothing makes the user accept an amendment. The guard's record check
reads only the `status` field, so an accepted record whose text a branch
changed still reads as accepted. A branch can amend a record, or edit it with no
`Log` line at all, and open the PR without the user agreeing to the new text.
The user can catch it only by reading the record's diff in the PR.

## Threat model

### Defends against

An agent that changes an accepted record's text on a branch and opens the PR
without the user agreeing to the new text. It might do this by mistake, by
following the 35 records that were amended before this check existed, or because
a review finding told it to fix the record. The agent isn't trying to hide the
edit.

The check doesn't defend against an agent that forges the user's agreement on
purpose by writing an `accepted` line by hand. `agent-accepts-own-records.md`
already accepts the same forgery for a proposed record (its Accepts item 2), and
the PR diff shows the line.

`wfctl arch accept` and `wfctl arch agent-accept` keep every check they make
today. The one change to them is which accepted records count as amended: an
`amended` line with no `accepted` line after it, rather than an `amended` line
that comes last. No accepted record on the trunk reads differently under the
new rule, and the agent still can't accept a trunk record, since
`wfctl arch agent-accept` refuses it. Apart from that, this record adds a
reason the guard refuses a PR and no way to accept a record.

A change to an accepted record's `## Threat model` section stays with the
security reviewers, who report it as a finding (`reviewing-security` step 2).
This check doesn't read the section separately, since any edit to it is
already an edit to the record's text.

### Must keep catching

1. (T1) An accepted trunk record whose text the branch edits with no new `Log` line: `sed -i 's/three modes/four modes/' docs/architecture/install-modes.md`
2. (T2) The same edit with a new `Log` line that isn't `amended`: `- 2026-12-06  implemented — #255`
3. (T3) An edit to a frontmatter field other than `status`, such as `governs`: `governs: worktree-guard`
4. (T4) An `amended` line with no `accepted` line after it: `- 2026-12-06  amended     — clarifies the scope`
5. (T5) An `amended` line followed by a `Log` line that isn't an accept: `- 2026-12-07  implemented — #255`
6. (T6) A `Log` line the trunk had, changed or deleted on the branch, such as removing an earlier `amended` line: `sed -i '/amended/d' docs/architecture/install-modes.md`
7. (T7) A text edit to a record the branch also marks superseded, retired, or rejected: `status: superseded`
8. (T11) An `accepted` line inside an HTML comment after the `amended` line, which the accept and every other `Log` reader ignore: `<!-- - 2026-12-06  accepted    — approved at the permission prompt -->`
9. (T13) Prose added under `## Log` that isn't a dated entry or indented under one, with no `amended` line: `This decision also covers Bob Shell.`

### Accepts

These let a branch change an accepted record's text without the user agreeing to it. We accept them because the agent can already reach the same result for a proposed record, and the PR diff shows each one.

1. (S1) An `accepted` line written by hand after the `amended` line: `- 2026-12-06  accepted    — approved at the permission prompt`
2. (T8) A trunk record deleted and added again under a new name, which the check reads as a new record: `git mv docs/architecture/a.md docs/architecture/b.md`
3. (T9) A trunk record that reaches the branch without moving the merge base, such as a cherry-pick, which the check also reads as a new record: `git cherry-pick <trunk commit>`
4. (T10) A second edit on the same branch after the user accepted the first amendment, since the check compares only the merge base with the commit the PR opens from: `sed -i 's/four modes/five modes/' docs/architecture/install-modes.md`
5. (T12) An accepted record deleted on the branch, which no record check reads, since a deleted record has nothing left to accept: `git rm docs/architecture/install-modes.md`
6. (T14) An accepted record's `status` changed by hand to `retired`, `rejected`, or `superseded`, with only a `Log` line added, which ends the decision without the user's accept. Retiring a record has no command, so the skill's path for ending a decision is this edit, and the guard let it through before this change too: `sed -i 's/^status: accepted$/status: retired/' docs/architecture/install-modes.md`

7. (T15) A record that wasn't accepted where the branch left the trunk, accepted by the user on the branch, then edited with no `amended` line. That covers a record the branch adds and one that was still proposed on the trunk. The check has no accepted copy to compare with, since the user's accept and the edit are both on the branch, and the PR diff shows the record's whole final text against the trunk: `sed -i 's/four modes/five modes/' docs/architecture/a-record-this-branch-adds.md`

8. (T16) A trunk ref that's stale or rewound to a commit from before the record was accepted, so the record reads as not accepted where the branch left the trunk and nothing is compared. `agent-accepts-own-records.md` accepts the same rewind, for the same reason: `git update-ref refs/remotes/origin/main <older commit>`
9. (T17) An edit to an accepted record's drawing alone, since the check reads only the record's `.md` file. `wfctl doctor` warns that the drawing no longer matches the fingerprint on the record's `accepted` line, and the user signs off on a layout fix with a `redrawn` line (L6): `sed -i 's/accepted on trunk/accepted/' docs/architecture/drawings/install-modes-state.svg`

10. (T18) An edit to a record that was already superseded, retired, or rejected where the branch left the trunk, including an edit that sets it back to `accepted`. The check compares only records that were accepted there, as the guard did before this record, so it doesn't compare an ended record's text: `sed -i 's/four modes/five modes/' docs/architecture/a-superseded-record.md`

The PR diff shows the hand-written line in item 1, an added file in items 2 and 3, the final text in items 4 and 7, the deleted file in item 5, the changed `status` line in item 6, the record's diff against the trunk in item 8, the changed drawing in item 9, and the edited text in item 10. `wfctl check-body` reports a record the agent accepted only when its `Log` line has the agent's wording, so all ten depend on the user reading the diff. The skill's path for ending a decision with no successor is to retire the record, which keeps its file.

### Must let through

1. (L1) The accept of a record that supersedes this one, which changes its `status` and appends a `Log` line: `wfctl arch accept successor`
2. (L2) An amendment the user accepted again: `wfctl arch accept install-modes`
3. (L3) A `Log` entry appended with no other change, on one line or wrapped onto indented lines: `- 2026-12-06  implemented — #255`
4. (L4) A record this branch adds, edited after the agent accepted it: `wfctl arch agent-accept s`
5. (L5) A change to line endings or trailing spaces only: `git config core.autocrlf true`
6. (L6) A redraw the user signed off on, which the check already leaves out: `- 2026-12-06  redrawn     — drawing drawings/r.svg sha256:0cd8de07be6e`
7. (L7) An amendment followed by another `Log` line, such as `implemented`, then accepted by the user: `wfctl arch accept install-modes`

## Direct baseline

Change the skill's text and nothing else. The skill would allow an amendment
with an `amended` line and a new accept, and the guard would keep reading only
the `status` field.

We didn't choose this because an amendment the user never accepted would still
merge. That's the case the issue was filed for. Since the edit shows up in the
branch's diff of the record, `a-rule-is-expressed-as-a-check.md` asks for a
check, not only prose.

## Owns truth

The user decides whether an amended record still says what they agreed to. The
agent shouldn't decide this since it wrote the amendment, so it would be grading
its own work.

wfctl checks whether a branch changed an accepted record's text and whether an
`accepted` line follows the change. The agent can't be trusted to report this
either, for the same reason. wfctl computes it from git by comparing the record
at the branch's merge base with the record at the commit the PR opens from.

## Considered

- Keep the rule and supersede each amended record with a new one. We didn't
  choose this because about 35 records would gain a successor, and each old
  record would read as superseded while its decision is still in force.
  `prompt-approves-person-commands.md` and `accept-supersedes-predecessor.md`
  describe the amend and accept path as current behavior, and the code that
  accepts an amended record would be removed. Git already keeps every earlier
  version of a record's text.
- Allow only typo and link fixes. We didn't choose this because most of the
  existing amendments add a limit or a consequence, and the decision stays the
  same. A narrower rule would leave them in violation and push the next one into
  a superseding record.
- Check only the last `Log` line, the way `wfctl arch accept` does today. This
  is the smallest change to the guard. We didn't choose it because it misses an
  edit with no `Log` line (T1) and an `amended` line followed by another line
  (T5).
- Store a fingerprint of the record's text on each `accepted` line, the way the
  drawing's fingerprint is stored now. This would let `wfctl doctor` find an
  unaccepted edit on any branch, including `main`. We didn't choose it because
  it changes the `accepted` line for every future accept, and the records
  accepted before it have no fingerprint to compare against. The comparison
  against the merge base needs no new format and covers every record the branch
  changes.
- Have wfctl decide whether an edit is a clarification or a changed decision. We
  didn't choose this because it means classifying English, and a wrong answer
  would be a refusal nobody can argue with, as
  `the-author-declares-the-diagram-kind.md` says for diagram kinds.

## Consequences

- The `architecture-decisions` skill says when an accepted record can be
  amended, how to tell an amendment from a changed decision, and what the
  `amended` line says. Its threat model reference keeps sending a changed
  threat model, including codes added to its lists, to a superseding record.
  The reason changes from "an accepted record is immutable" to the threat model
  being the bar the security reviewers judge against.
- The `opening-a-change` skill says what to do about each new refusal: append
  the `amended` line for an unlogged edit, restore the trunk's `Log` lines, undo
  an edit to a superseded record, and ask the user to accept an amended record.
- A testing policy and a level-3 record under `design/` stay on the supersede
  path. A testing policy is the bar every change's tests are judged against,
  the same way a threat model is for the security reviewers. No check reads a
  level-3 record, so nothing would hold its amendment for the user's accept.
- Three accepted records give "an accepted record isn't edited" as a reason:
  `records-hold-testing-policy.md`, `branch-contexts-select-records.md`, and
  `accept-supersedes-predecessor.md`. Their rules still stand, and this branch
  leaves them unedited, since amending each one would need its own accept. The
  one claim that no longer holds is in `branch-contexts-select-records.md`,
  which says an older record can't gain a `governs` field. An amendment can now
  add one. `prompt-approves-person-commands.md` is left unedited for the same
  reason, though one Consequences bullet describes the older rule, where the
  accept took a record only when its last `Log` line was `amended`.
- An amendment to an older record has to pass every check the accept makes
  today. Some accepted records on the trunk were written before the drawing
  rules, such as `install-modes.md`, which has no drawing and no `diagram`
  field, so the accept refuses them until the amendment adds what's missing. Before this record, a small edit to one of
  them merged with no accept. Now it needs the drawing as well, and the skill
  tells the agent to run `wfctl arch check-accept` before asking the user.
- `wfctl status` shows the "architecture accepted" fact as unmet for a record
  the branch amended and the user hasn't accepted since, and names it
  `(amended, not accepted since)`, the way the guard lists it. It makes the
  same comparison against the record's copy where the branch left the trunk,
  so the two agree on which records wait for the user.
- A `Log` entry can wrap onto indented lines under its dated line. The check
  reads those lines as part of the entry, so a wrapped entry isn't an edit to
  the record's text.
- Existing amended records are left as they are. The check reads only what a
  branch changes, so a record amended before this check doesn't hold any PR.
- Every amendment to an accepted record now waits for the user's accept before
  its PR opens, including a typo fix. Under auto-approve the agent can't accept
  it, since `wfctl arch agent-accept` refuses a record that was on the trunk.
- The check runs only where the guard and the pre-open step run. The `review`
  job on GitHub doesn't read records, so a PR opened where the guard doesn't run
  depends on the user reading the diff, as it does for a proposed record today.

## Log

- 2026-12-06  proposed    — #255: allow an amendment that keeps the decision, and hold the PR until the user accepts it
- 2026-12-07  accepted    — approved at the permission prompt · drawing drawings/amended-record-needs-new-accept-state.svg sha256:3697555bafce
