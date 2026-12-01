---
status: accepted
diagram: data-flow
governs: design-method, architecture-records
---

# A repository's testing policy is an accepted record

## Decision

A repository's testing policy is a set of accepted records under the arch root.
The repo-wide policy has no `governs` field, so it applies to every change. A
policy for one area of the code names that context in its `governs` field and
holds only what it adds to the repo-wide policy or relaxes from it. Every policy
record's name starts with `testing-policy`, such as `testing-policy` for the
repo-wide policy and `testing-policy-evidence-and-derivation` for one area.
Planning and review skills find the policies that apply to a branch by that
prefix in `wfctl arch context`, the same list they read for every other
decision.

An area policy carries no field naming the repo-wide policy. It builds on
whichever repo-wide policy is accepted, so a revision of the repo-wide policy
doesn't leave an area policy pointing at a record that's no longer in force.
When the skill drafts that revision, it lists each accepted area policy whose
relaxations name a rule the revision changes, so the maintainer reviews those
area policies before accepting it.

The `testing-policy` prefix is reserved for policy records, since readers find
a policy by its name alone. If a proposed record that isn't a policy starts
with the prefix, it's renamed, which is the one exception to the rule that a
record is never renamed. If an accepted one does, a correctly named record
supersedes it.

The `testing-strategy` skill drafts these records as `proposed`, and the
maintainer accepts each one with `wfctl arch accept`. An area policy that
relaxes an inherited rule puts the relaxation in its own section with a reason,
so accepting the record is what authorizes it. A question that changes the
policy and can't be answered from the repository goes in an `Open decisions`
section, with the conservative default that holds until the maintainer decides.
The discovery notes the skill gathers go on a page under `domain/`, which
informs the policy and binds nothing. If no policy record applies to a branch,
the repository's existing rules hold and no exemption is assumed.

## Boundary

![Only the maintainer's accept puts a testing policy in force, and wfctl picks the policies that apply](drawings/records-hold-testing-policy-data-flow.svg)

The agent can draft a policy but never accept it, and the discovery notes never
reach planning as policy. Both red edges are refusals.

## Context

The testing methodology accepted on #623 says every repository establishes a
testing policy its maintainer approves. A policy for one area inherits the
repo-wide policy, can make it stricter, and needs explicit authorization to
relax it. #876 asks for the policy to reuse an approval mechanism wfctl already
has, instead of creating a second authority.

Currently, wfctl has no place for a testing policy. Testing rules are spread
across the `design-passes` skill, which asks for a failing test where one
applies, the `clean-code` skill's notes on tests, and each repository's own
`AGENTS.md`. None of them records who approved a rule or which part of the code
it covers. That means a planning skill has nothing to read that tells it which
rules bind this change, and the next issues in the epic (#877, #878, and #879)
need that.

## Direct baseline

Each repository writes its testing policy as prose in `AGENTS.md`. This needs
no new structure, and agents already read the file. However, a change to
`AGENTS.md` merges like any other edit, so nothing records that the maintainer
approved a rule. The file also can't scope a rule to one area of the code.
`knowledge-placement.md` sends a constraint on the system to the arch root and
keeps `AGENTS.md` for guidance to the worker, and a testing rule that binds every
change is a constraint.

## Owns truth

The maintainer decides what the testing policy requires, which exemptions it
permits, and which inherited rules an area policy relaxes. The agent shouldn't
decide any of these, since it would be approving the rules its own work is then
checked against.

wfctl decides which accepted policies apply to a branch, using the same
`governs` match it applies to every record (`branch-contexts-select-records.md`).
The skill shouldn't select them itself, because a second selection rule could
disagree with the one `wfctl arch context` already uses.

## Considered

- Prose in `AGENTS.md`, the direct baseline. We didn't choose it because it
  records no approval and can't scope a rule to one area.
- The Spec Kit constitution, `.specify/memory/constitution.md`. The plan
  template's Constitution Check already reads it. We didn't choose it because
  only the spec route reaches the plan step, so a change that skips Spec Kit
  never reads it. It also has no approval step and no way to scope a rule to
  one area.
- A `testing` key in `wfctl.json`, beside `steps` and `review`. It would be
  machine-readable. We didn't choose it because its only approval is the PR
  review of the edit, and policy written as prose fits badly in JSON. The other
  keys in that file hold settings wfctl acts on, while a testing policy is read
  by agents.
- One record holding both the rules and the discovery notes. We didn't choose
  it because every revision of the notes would supersede the rules too, and the
  rules would be harder to find among the evidence.
- A frontmatter field marking a record as testing policy, with names left
  free. We didn't choose it because `wfctl arch context` prints each record's
  name and not its frontmatter, so planning would have to open every accepted
  record to find the policies.
- The domain page alone. We didn't choose it because wfctl treats `domain/` as
  documents that decide nothing, so a policy there would bind nothing.

## Consequences

wfctl's code doesn't change. `wfctl arch accept` records the approval, `wfctl
arch context` selects the policies, and the worktree guard already blocks a PR
from a branch whose policy record is still `proposed`.

A policy change is a new record that supersedes the old one, since an accepted
record isn't edited. The new record needs its own name, and that name still
starts with `testing-policy`, such as `testing-policy-adds-mutation-runs`.

When the maintainer accepts the revision, `wfctl arch accept` marks the old
policy superseded, since the revision's `supersedes` field names it
(`accept-supersedes-predecessor.md`). If a reader still finds two accepted
policies with the same scope, meaning both have no `governs` field or both have
the same one, it follows the one whose `supersedes` names the other.

`wfctl arch accept` refuses a record with no drawing, so every policy record
draws something. The skill tells the author to draw who classifies a change,
who validates the classification, and who authorizes an exception, since that
flow is what the policy decides.

If a repository's domain page lists no contexts, an area policy's `governs`
name isn't on any page, so `wfctl arch context` prints that policy on every
branch. Planning then reads more policy than it needs, which is the safer
mistake.

The skill sets no cost budget for testing. #871 measures a baseline first, as
the #623 methodology asks.

## Log

- 2026-11-28  proposed    — #876 decides where a repository's testing policy is recorded and who approves it
- 2026-11-28  accepted    — approved at the permission prompt · drawing drawings/records-hold-testing-policy-data-flow.svg sha256:9b7af0069f70
- 2026-12-01  amended     — #891: `wfctl arch accept` marks the old policy superseded, so the skill no longer does
- 2026-12-01  accepted    — approved at the permission prompt · drawing drawings/records-hold-testing-policy-data-flow.svg sha256:9b7af0069f70
