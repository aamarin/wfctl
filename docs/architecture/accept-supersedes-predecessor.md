---
status: accepted
diagram: data-flow
governs: architecture-records, design-method
---

# Accepting a revision marks the old record superseded

## Decision

When `wfctl arch accept` accepts a record whose `supersedes` field names an
older record, it also marks that older record superseded. It does three things
to the older record:

1. Changes its `status` from `accepted` to `superseded`.
2. Appends `- <YYYY-MM-DD>  superseded  — by <slug>` to its `## Log`, where
   `<slug>` is the record just accepted.
3. Edits nothing else in it.

The older record is marked only when it's `accepted`. wfctl checks it before
writing anything, so a refusal leaves both records unchanged. A write that
fails after the revision is accepted is covered under Consequences.

- If no record has the name in `supersedes`, or the record names itself, the
  accept refuses and writes nothing. `wfctl arch check` reports the same two
  errors.
- If wfctl can't read the older record's status, or the older record is
  `accepted` but has no `## Log` section, the accept refuses and writes
  nothing. The fix is to correct the status or add the missing section.
- If the revision's own name carries a line break, such as U+2028 in its file
  name, the accept refuses and writes nothing, since the older record's `Log`
  line names the revision and a `Log` line is one line. The fix is to rename
  the revision's file.
- If the older record is `proposed`, `rejected`, or `retired`, the accept goes
  ahead and leaves it alone. wfctl prints one line naming its status.
- If the older record is already `superseded`, the accept goes ahead and leaves
  it alone. wfctl prints one line saying so, and names the record that
  superseded it when the older record's `Log` names one.

A dry run, and `wfctl arch check-accept`, print which record the accept would
mark superseded. Re-accepting an amended record marks the older record the same
way a first accept does. Redrawing an accepted record changes no other record.

## Boundary

![Accepting the revision marks the old record superseded, and the agent never edits an accepted record's status](drawings/accept-supersedes-predecessor-data-flow.svg)

The red edge is the agent changing the older record's `status` itself, which
this decision removes.

## Context

A revision of an accepted decision is a new record whose `supersedes` field
names the old one, since an accepted record isn't edited. Currently, `wfctl
arch accept` changes only the record it accepts. After the maintainer accepts
the revision, both records are `accepted`, and `wfctl arch context` prints both
as in force.

Two places work around this today:

1. The `testing-strategy` skill has a step that marks the old testing policy
   superseded on its next run after the maintainer accepts the revision
   (`records-hold-testing-policy.md`). Until that run, both policies apply, and
   a reader has to work out which one wins.
2. The `architecture-decisions` skill's checklist asks the author to mark the
   older record superseded by hand.

Both rely on an agent editing the `status` of an accepted record after the
maintainer has stopped looking. #891 asks wfctl to make the change as part of
the accept instead.

## Direct baseline

Keep the skill step and the checklist line. The agent changes the older
record's `status` and appends the `Log` line on its next run. This needs no
code, and the edit is small.

However, the next run may come days later or never, and both records stay in
force until it does. The edit is also an agent changing an accepted record with
nobody approving that change. The maintainer approved the revision, and its
`supersedes` field, when they accepted it, so the agent's later edit records a
decision the agent didn't make, at a time nobody checks.

## Owns truth

The maintainer decides that the revision replaces the older record. They decide
it by accepting the revision, since its `supersedes` field is part of the text
they agree to. wfctl shouldn't ask a second time, because the answer is already
on the record they accepted.

wfctl records that decision on the older record, at the moment of the accept.
The agent shouldn't, because it would be editing an accepted record's status
with nobody approving the edit, and it would do so late.

## Considered

- Keep the skill step and the checklist line, the direct baseline. We didn't
  choose it because both records stay in force until an agent runs again, and
  an agent edits an accepted record's status on its own.
- A separate `wfctl arch supersede <slug>` command that the maintainer runs
  after the accept. We didn't choose it because it asks the maintainer to
  approve a decision they already approved, and forgetting it leaves the same
  gap as today.
- Have `wfctl arch context` hide any record that an accepted record supersedes,
  without changing the older file. We didn't choose it because the older file
  would still say `accepted`, so every other reader of the file, such as a
  person on GitHub, would see two decisions in force. #891 settled on writing
  the status.
- Require the author to mark the older record superseded before the revision is
  accepted. We didn't choose it because it puts the steps in the wrong order. If
  the maintainer rejects the revision, the older decision is no longer in force
  and nothing replaces it.

## Consequences

`wfctl arch accept` can now write two records in one run. The second write is
the same status change and `Log` line the `supersede` function already makes,
and the maintainer sees it in the PR diff beside the record they accepted.

The `testing-strategy` skill no longer marks a superseded policy, so its
section 7 is removed. The `architecture-decisions` checklist no longer asks the
author to mark the older record. `records-hold-testing-policy.md` said nothing
in wfctl marks the old policy, so it's amended to say the accept does.

No approval moves. The accept still waits for the maintainer's yes at the
permission prompt, and the agent still can't run it unprompted. That's why
this change needs no threat model.

If the accept of the revision succeeds and the write to the older record then
fails, for example because the file can't be written, wfctl prints the error
and the `Log` line to add by hand, and exits 1. The checks before the write make
this rare, since they refuse every case wfctl can detect in advance.

## Log

- 2026-12-01  proposed    — #891 has `wfctl arch accept` mark the record a revision supersedes
- 2026-12-01  accepted    — approved at the permission prompt · drawing drawings/accept-supersedes-predecessor-data-flow.svg sha256:0cd8de07be6e
- 2026-12-01  amended     — #891: a refusal leaves both records unchanged, a failed second write is covered under Consequences, and a revision whose name carries a line break is refused
- 2026-12-01  accepted    — approved at the permission prompt · drawing drawings/accept-supersedes-predecessor-data-flow.svg sha256:0cd8de07be6e
