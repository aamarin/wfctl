# Accepting a revision marks the old record superseded

Contexts: architecture-records, design-method

Mode: auto-approve. The gates were answered into the record below, and the
maintainer approves at the PR.

## Problem Statement

When the maintainer accepts a record that supersedes an older one, wfctl marks
the older record superseded in the same run, so only one of the two is ever in
force.

Who it's for and what success looks like, taken from #891 and the record:

1. The maintainer, who agrees to a revision once and doesn't have to remember a
   second step.
2. Any reader of `wfctl arch context` or the records on GitHub, who sees one
   decision in force instead of two.

Success means that after the accept, the older record says `superseded`, its
`## Log` ends with `- <date>  superseded  — by <slug>`, and nothing else in it
changed.

## Recommended Direction

The accept command reads the accepted record's `supersedes` field and, when the
named record is `accepted`, changes its status and appends the `Log` line using
the existing `supersede` function. It checks the older record before writing
anything, so a missing record, a self-reference, or an older record with no
`## Log` refuses the accept with nothing written. An older record that isn't
`accepted` is left alone, and wfctl prints one line naming its status.

The `testing-strategy` skill's section 7, which marked the old policy on its
next run, is removed, along with the lines in that skill that point to it. The
`architecture-decisions` checklist line asking the author to mark the older
record goes too.

Variations set aside, one line each:

1. A separate `wfctl arch supersede` command. It asks the maintainer to approve
   the same thing twice.
2. Hiding superseded records only in `wfctl arch context`. The file on GitHub
   would still say `accepted`.
3. Marking the older record before the accept. If the revision is rejected,
   nothing is in force.
4. Keeping the skill step. Both records stay in force until an agent runs again.
5. Folding the check into the `accept` function. It would need the whole record
   list and a new signature, and it conflicts with the open PR #907 in the same
   function.

## Boundaries and Ownership

- The maintainer decides that the revision replaces the older record, by
  accepting the revision. Its `supersedes` field is part of the text they agree
  to.
- wfctl records that decision on the older record during the accept. The agent
  shouldn't, since it would be editing an accepted record's status with nobody
  approving the edit.
- The records module returns which record is superseded and whether it can be
  marked. The CLI prints the result and does the write, the same split
  `accept_blockers` and `kind_refusals` use.

## Key Assumptions to Validate

- [ ] The existing `supersede` function writes exactly one status change and one
  `Log` line. Test it against a temp arch root.
- [ ] Every case that would make the second write fail can be detected before
  the first write. Test a predecessor with no `## Log` and one with no status
  line.
- [ ] A dry run and `wfctl arch check-accept` name the record that would be
  marked, and write nothing. Test both.

## MVP Scope

In scope:

1. A function in `wfctl/arch/_records.py`, beside `supersede`, that returns the
   predecessor and its outcome.
2. The accept command calling it before the write, printing the result, and
   calling `supersede` after the accept succeeds.
3. The dry-run line.
4. Tests for a record with `supersedes`, without it, naming a missing record,
   naming itself, naming one that isn't `accepted`, naming one already
   superseded, and naming one with no `## Log`.
5. Removing `testing-strategy` section 7 and the lines that point to it, and the
   `architecture-decisions` checklist line.
6. A release note.

## Not Doing (and Why)

- Changing who may run the accept or how it asks. PR #907 owns that, and this
  change keeps the accept path narrow.
- The refusal for a malformed policy from #890. It's a separate issue.
- The other four `testing-strategy` rules. #893 edits them.
- Editing anything in the older record beyond its status and one `Log` line.
  The issue settles that.
- Marking records superseded by an accept that ran before this change ships.
  Those are rare, and the fallback in `records-hold-testing-policy.md` covers
  them.

## Open Questions

None. Each case the accept meets has an answer in the record.

## Software design decisions

No level-3 record. The change follows the existing split between the records
module and the CLI, and `wfctl step none brainstorm.software-design` records
that reason for both contexts.

Level 2: docs/architecture/accept-supersedes-predecessor.md, and the amended
docs/architecture/records-hold-testing-policy.md.
