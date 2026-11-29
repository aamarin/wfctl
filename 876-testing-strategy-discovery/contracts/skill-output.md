# Contract: what the testing-strategy skill writes and prints

The skill exposes no command or API. Its interface is the files it writes and
the lines it prints at the end of a run, since #877, #878, and #879 read the
files and the maintainer acts on the lines.

## Files

| File | Written when | Status the skill sets |
| --- | --- | --- |
| `<arch-root>/testing-policy.md` | First run, no policy record exists | `proposed` |
| `<arch-root>/testing-policy-<name>.md`, no `governs` | Revision of an accepted repo-wide policy | `proposed`, with `supersedes` |
| `<arch-root>/testing-policy-<area>.md`, `governs: <area>` | Area interview answered, with the repo-wide policy accepted | `proposed` |
| `<arch-root>/testing-policy-<area>-<change>.md`, `governs: <area>` | Revision of an accepted area policy | `proposed`, with `supersedes` |
| The record a revision names in `supersedes` | First run after the maintainer accepts that revision | `superseded`, with one `Log` line |
| `<arch-root>/domain/testing-strategy.md` | Every run | no status, since it isn't a record |

The skill never writes `status: accepted` and never runs `wfctl arch accept`.
The only change it makes to an accepted record is the supersession in the
fifth row, which edits the `status` line and appends one `Log` line.

## Closing lines

Each proposed record gets these lines, in the order the records were written:

```
Proposed, not in force yet. To approve it, run:
  wfctl arch accept <slug>
```

A re-run that updated a proposed record in place adds what it changed:

```
Updated <slug>:
  - <section>: <what changed> (<the evidence or answer behind it>)
```

A revision of the repo-wide policy adds the accepted area policies to check:

```
These area policies relax a rule this revision changes. Review them before accepting:
  - testing-policy-<area>: relaxes "<rule>"
```

Every revision, repo-wide or area, adds the step after the accept:

```
After you accept <slug>, run /testing-strategy again to mark <old slug> superseded.
```

A proposed or accepted record that uses the prefix without a policy's shape
gets one of these, by its status:

```
<slug> starts with testing-policy but isn't a policy record, so planning and review would read it as one. Rename it.
<slug> starts with testing-policy but isn't a policy record, so planning and review would read it as one. It's accepted, so supersede it with a record whose name doesn't start with testing-policy.
```

A superseded record gets no line, since nobody can rename it.

A run that marked a record superseded says so:

```
Marked <old slug> superseded by <slug>.
```

An area offer names its reason:

```
<area>: offering an interview because <reason 1, 2, or 3, in plain words>
```

A request for an area policy while the repo-wide policy is only proposed gets:

```
testing-policy isn't accepted yet, and an area policy builds on it. Accept it first:
  wfctl arch accept testing-policy
```

A run in a repository whose domain page names no contexts says:

```
No contexts on the domain page, so no area interviews are offered. Name an area to ask for one.
```

## Notes page lines

One line for each area under `## Areas`. On a repository with no contexts, the
section holds the first line below, then one line for each area the maintainer
named.

```
No contexts on the domain page; areas are the names the maintainer gave
<area>: interview not yet offered
<area>: interview not yet offered; <reason> found, unattended run
<area>: interview offered <date> (<reason>), no answer yet
<area>: interview offered <date> (<reason>), declined; the repo-wide policy applies
<area>: interview offered <date> (<reason>), answered <date>; see <slug>
```

`<reason>` is the plain-words reason from the question bank, or `asked by the
maintainer` when the maintainer named the area. `<slug>` is the area's policy
record, or its latest revision once one exists.

These formats ship in `policy-record-template.md` under `## Notes page lines`,
so `SKILL.md` and the structural test read them from one file. This contract
is the planning copy.

## What a reader may rely on

1. Every policy record's slug starts with `testing-policy`, and no other
   proposed or accepted record's slug does. A superseded record may, since a
   misnamed record that was accepted keeps its slug, but `wfctl arch context`
   never prints a superseded record.
2. A policy record with no `governs` field is a repo-wide policy, and one with a
   `governs` field is an area policy.
3. If two accepted policies have the same scope, meaning both have no `governs`
   field or both have the same one, the one whose `supersedes` names the other
   is in force. This happens after the maintainer accepts a revision and before
   the skill runs again, which may never happen.
4. Every open decision names who decides, after `Decides:`, and the default
   that holds until then, after `Default:`.
5. The notes page binds nothing, so a reader treats it as background.
