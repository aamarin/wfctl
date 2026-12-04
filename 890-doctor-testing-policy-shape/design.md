# Design: doctor and accept report a testing policy that isn't shaped like one

Contexts: architecture-records

Auto-approve is on for this branch, so each gate below is answered here, with its
basis, and the reviewer approves the answers at the PR.

## Problem statement

Every `testing-policy*` record that wfctl reads as a policy has a policy's shape,
whoever wrote it. Currently, only the `testing-strategy` skill checks the shape,
and only when someone runs it. A record written by hand, or by another agent, is
never checked, so `wfctl arch context` can print a malformed record as a binding
policy and planning reads it as one.

## Level 1 — Behavior

### What changes for the user

1. `wfctl doctor` reports each proposed or accepted `testing-policy*` record that
   isn't shaped like a policy. It prints one line per problem, under the record
   checks that already print there.
2. `wfctl arch accept` and `wfctl arch check-accept` refuse such a record, and
   name every problem in the refusal. The promotable listing leaves it out, since
   the command would refuse it.
3. `wfctl arch check` doesn't change. It checks one record's commit state and
   never reads the arch root, as the issue says.

### The shape

The rules come from section 10 of the `testing-strategy` skill, so the skill and
wfctl give the same verdict on every record. The issue's four rules say the same
thing. A record has a policy's shape when its frontmatter holds only `status`,
`diagram`, `governs`, and `supersedes`, and either:

1. it has no `governs` field, and has `## Rules` and `## Exemptions`; or
2. it has a `governs` field, and has `## Adds` and `## Relaxes`, and neither
   `## Rules` nor `## Exemptions`.

For example, a record named `testing-policy-ci` with `owner: andre` in its
frontmatter and no `## Exemptions` section gets two lines: one for the extra key,
and one for the missing section.

### Gate answers, and their basis

The issue leaves three questions open. Each is answered from the skill or from
how doctor already treats a record.

1. **Which statuses are checked.** Only `proposed` and `accepted`, because section
   10 of the skill checks only those. A superseded record is left alone since
   nobody can rename it and `arch context` never prints it. A rejected or retired
   record isn't a policy anyone can follow.
2. **How serious a doctor finding is.** A proposed record gets a warning, and an
   accepted one gets an error. A proposed record is a draft, so an error would
   make doctor exit 1 on every session while the author is still writing it, the
   reason `validate` already gives for its other proposed-only checks. The accept
   refusal catches a draft that never gets fixed. An accepted record is in force,
   so a malformed one is a standing problem, and doctor exits 1 until a record
   supersedes it.
3. **What counts as having a `governs` field.** A `governs` line in the
   frontmatter, whatever its value. That's how
   `tests/test_testing_strategy_skill.py` already reads the skill's rule for
   wfctl's own policies and the template, so doctor reaches the same verdict as
   the test that encodes the skill. An empty `governs` line is a separate gap:
   `wfctl arch context` then prints the record on every branch. Neither the
   skill nor the issue names it, so this change leaves it alone.

Sections are found the way `_section_bounds` already finds `## Log` and
`## Boundary`: a `## ` heading outside a fenced block, matched without regard to
case. A heading inside an HTML comment still counts on `main`. #959 changes that,
and this check picks up the change through the same walk.

Each problem names its fix. For a proposed record, the fix is to give it a
policy's shape or rename it so its name doesn't start with `testing-policy`. For
an accepted record, the fix is a record that supersedes it, since an accepted
record isn't edited or renamed.

## Level 2 — Architecture

No boundary moves. `records-hold-testing-policy` already reserves the
`testing-policy` prefix for policy records, and the skill already defines the
shape. `a-rule-is-expressed-as-a-check` says a rule whose violation shows in an
artifact the work produces is shipped as a check. A malformed policy is visible
in the record file, so this change ships the existing rule as a check in the
place that already validates records. No one gains or loses a decision: the
maintainer still decides what a policy says, and wfctl still decides which
records apply to a branch. Recorded with `wfctl arch none --context
architecture-records`.

## Level 3 — Design

No structural choice. One function in `wfctl/arch/_records.py` returns the shape
problems for a record. `validate` turns them into findings and `accept_blockers`
turns them into blockers, the same way the drawing and threat-code rules already
share one source between doctor and accept. Recorded with `wfctl step none
brainstorm.software-design --context architecture-records`.

## Software design decisions

No level-3 record, since the change follows the pattern the record checks already
use and weighed no alternative structure.

## Out of scope

1. Changing the shape. #872 works on testing methodology and keeps the format.
2. The agent's accept. `wfctl arch agent-accept` already refuses every
   `testing-policy*` record by name, before any of these checks runs.
3. Editing the `testing-strategy` skill. Its section 10 still names misshapen
   records on each run, with its own closing lines.

## Not doing, and why

1. A second, wfctl-only definition of the shape. Two definitions would drift, and
   the first record they disagree on is one the skill accepts and doctor refuses.
   A test holds the skill's section 10 against the keys and headings the code
   checks, so a change to one fails the test until the other matches.
