# Data model: Testing strategy discovery

Everything here is a Markdown file under the arch root. wfctl's code reads none
of it in a new way: the policy records go through the record parser, `wfctl arch
accept`, and `wfctl arch context` as they are, and the notes page sits under
`domain/`, which the record loader never reads.

## Repo-wide policy record

- **File**: `<arch-root>/testing-policy.md` on the first run. A revision gets a
  new name that still starts with `testing-policy`, such as
  `testing-policy-adds-mutation-runs.md`. A revision's suffix never starts with
  a name on the domain page's `Contexts` line, so a reader can't mistake a
  revision for an area policy.
- **Frontmatter**, with no other keys:
  - `status`: `proposed` when the skill writes it. Only the maintainer moves it
    to `accepted`, with `wfctl arch accept`.
  - `diagram`: `data-flow`. `wfctl arch accept` refuses a record with no
    declared kind.
  - `supersedes`: the slug of the accepted policy it replaces, on a revision
    only.
  - No `governs` field. Leaving it out is what makes the record apply to every
    change (`branch-contexts-select-records`).
- **Sections**, in order: `## Decision`, `## Boundary` (with the drawing),
  `## Rules`, `## Exemptions`, `## Open decisions`, `## Context`,
  `## Direct baseline`, `## Owns truth`, `## Considered`, `## Consequences`,
  `## Log`.
  - `## Rules` lists what every change must carry, one rule per item.
  - `## Exemptions` lists each exemption, who classifies a change as exempt, and
    who validates that classification. It reads `None.` when there are none.
  - `## Open decisions` holds the items described below, or `None.`

## Area

An area is a name the maintainer puts in a policy's `governs` field, so wfctl
prints that policy only on branches that change the area.

- **If the domain page names contexts**, an area is one name on its `Contexts`
  line, and the skill offers interviews only for those names. If the maintainer
  gives a name that isn't on the line, the skill asks which context they mean.
- **If there's no domain page, or it has no `Contexts` line**, the skill offers
  no area interview on its own and says why. If the maintainer names an area
  anyway, the skill uses that name in `governs` and warns that wfctl can't
  check the name, so it prints the policy on every branch. pfms is this case.

## Area policy record

- **File**: `<arch-root>/testing-policy-<area>.md` on the first answered
  interview. A revision gets a new name, `testing-policy-<area>-<change>.md`,
  with the same `governs` and a `supersedes` naming the record it replaces,
  such as `testing-policy-worktree-guard-adds-fuzzing.md`.
- **Frontmatter**, with no other keys: `status` and `diagram` as above, and
  `governs: <area>`. It carries no field naming the repo-wide policy, and it
  builds on whichever repo-wide policy is accepted.
- **Sections**: the same as the repo-wide record, except `## Adds` and
  `## Relaxes` replace `## Rules` and `## Exemptions`.
  - `## Adds` lists only rules the repo-wide policy doesn't already have.
  - `## Relaxes` lists each inherited rule the area loosens, with the reason. It
    reads `None.` when nothing is loosened.
- **Precondition**: an accepted repo-wide policy. If the repo-wide policy is
  only proposed, the skill doesn't draft an area policy. It tells the
  maintainer to accept the repo-wide policy first, since an area policy's
  additions and relaxations are measured against it, and prints the accept
  command.

## Open decision

One list item under `## Open decisions`, in this shape:

```
- <the question, stated as the rule it would set>. Decides: <role>. Default: <the stricter reading>.
```

1. The question, stated as the rule it would set.
2. `Decides:` names who decides, by role, such as "the maintainer" or "the
   ledger's owner".
3. `Default:` names the rule that holds until they decide, which is always the
   stricter reading.

The structural test reads the `Decides:` and `Default:` labels.

## Notes page

- **File**: `<arch-root>/domain/testing-strategy.md`. It carries no `Contexts`
  line, no `Outside parties` line, and no `State: accepted` line, so the
  domain-page parser never reads it as the domain page.
- **Sections**:
  - `## Evidence`: each fact the skill found, with the file it came from. When
    an area offer rests on a fact, the line names the fact and the area the
    skill tied it to. If the skill can't tell which area a fact belongs to,
    such as a review group whose name isn't a context, it asks the maintainer.
  - `## Answers`: each question the maintainer answered, the answer, and the
    date. A later run reads this section, so it doesn't ask the same question
    twice.
  - `## Areas`: one line for each area, in the formats
    `contracts/skill-output.md` gives. Those formats ship in
    `policy-record-template.md`, which is the one format, and the example in
    the spec's User Story 3 is a shortened form of it.

## Interview status, for each area

```
not yet offered ──▶ offered <date> ──▶ answered <date>  → an area policy is drafted
       │                           └─▶ declined <date>  → the repo-wide policy applies
       └─ unattended run: stays not yet offered, and names the reason it found
```

An area moves out of `not yet offered` only when the skill offers an interview
to someone who can answer. It does that for one of the three reasons in
FR-016a, or because the maintainer asked for one. If an offer is still open at
the end of a run, such as one the maintainer left for later, it keeps its
`offered <date>` line, and the next run asks again.

## Unattended run

The skill reads the top-level `auto_approve` key from `wfctl status --json`, as
`threat-baseline` does. If it's `true`, nobody is there to answer:

1. The skill asks nothing. Every question it would have asked goes under
   `## Open decisions`, with who decides and the default.
2. It offers no area interview. Each area that shows a reason gets the
   unattended `## Areas` line, so the next attended run knows what to offer.
3. It writes nothing under `## Answers`.
4. It writes the same records and notes page as an attended run, all proposed,
   and prints the same closing lines.

If the key is missing, or `wfctl status --json` fails, the skill treats
`auto_approve` as `false`, as `speckit-brainstorm` does. That keeps a person in
the loop, and a maintainer who isn't there sees the questions when they come
back.

A question the repository can't answer becomes an open decision whatever
`auto_approve` says, as in clarify. The flag changes only whether the skill
asks the maintainer before writing the open decision.

## Policy record lifecycle

```
proposed ──(maintainer: wfctl arch accept)──▶ accepted ──(the skill, next run)──▶ superseded
   ▲  │                                                  once a revision naming it in
   └──┘ a re-run updates the proposed record in place     `supersedes` is accepted
        (FR-014)
```

This holds for a repo-wide policy and an area policy alike. The skill never
edits an accepted record while its revision is still proposed, so a policy is
in force for that scope the whole time. When the maintainer accepts a revision,
the old record and the revision are both accepted until the skill runs again.
On that run, the skill finds an accepted policy record whose `supersedes` names
another accepted record. It changes the old record's `status` to `superseded`
and appends one `Log` line, `- <date>  superseded  — by <slug>`, and edits
nothing else. That's the change `architecture-decisions` allows on an accepted
record. The revision's closing lines tell the maintainer to run the skill again
after accepting it.

Until that run, which may never come, a reader that finds two accepted policies
for the same scope follows the one whose `supersedes` names the other. The
same scope means both have no `governs` field, or both have the same one. The
renamed decision record states this rule, so #877 to #879 build their readers
from it.

## Reserved prefix

Readers find a policy by its name alone, so the `testing-policy` prefix is
reserved for policy records. No other proposed or accepted record's slug starts
with it. Three places hold the rule:

1. The decision record, `records-hold-testing-policy`, states it.
2. `architecture-decisions`, which every record author reads, says not to start
   a slug with `testing-policy` unless the record is a testing policy. The same
   line says that a proposed record misnamed this way is renamed, which is the
   one exception to its rule that a record is never renamed.
3. On each run, the skill reads every proposed or accepted `testing-policy*`
   record. If one doesn't have a policy's shape, the skill names it. It asks the
   maintainer to rename a proposed one in place, and to supersede an accepted
   one with a correctly named record, since an accepted record isn't renamed.

A superseded misnamed record keeps its slug, so it still starts with the
prefix. The skill's report and the shape checks leave it alone, since nobody
can fix it, and `wfctl arch context` never prints a superseded record, so no
reader meets it.

In the wfctl repository, the shape checks in `tests/test_testing_strategy_skill.py`
also fail on a proposed or accepted misnamed record. A check that runs in every
repository needs wfctl code, so it waits for #890 (plan §Follow-up issues).

## How the skill finds existing policy records

`wfctl arch context --all` lists only accepted records. That's why the skill
also reads every `<arch-root>/testing-policy*.md` file and its `status`, to find
a proposed draft to update in place, an accepted record a revision would
supersede, and a record that uses the prefix without a policy's shape.
