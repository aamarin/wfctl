# CLI contract: doctor and accept report a testing policy that isn't shaped like one

## `wfctl doctor`

A proposed `testing-policy-ci` with an `owner` key and no `## Exemptions`:

```
⚠ testing-policy-ci: has 'owner' in its frontmatter, which a testing policy doesn't carry — give it a testing policy's shape, or rename it so its name doesn't start with testing-policy
⚠ testing-policy-ci: is a repo-wide testing policy with no '## Exemptions' section — give it a testing policy's shape, or rename it so its name doesn't start with testing-policy
    records: docs/architecture/
```

Exit 0 when nothing else is wrong. The same record at `accepted` prints `✗` in
place of `⚠`, with the accepted fix, and doctor exits 1.

## `wfctl arch accept <slug>` and `wfctl arch check-accept <slug>`

The same record at `proposed`, with a drawing under `## Boundary` and a `## Log`
section, so no other blocker prints:

```
✗ testing-policy-ci cannot be accepted yet.
    has 'owner' in its frontmatter, which a testing policy doesn't carry: give it a testing policy's shape, or rename it so its name doesn't start with testing-policy
    is a repo-wide testing policy with no '## Exemptions' section: give it a testing policy's shape, or rename it so its name doesn't start with testing-policy

  docs/architecture/testing-policy-ci.md
```

Exit 1, and the file is unchanged. The shape lines come after the existing
blockers, in the order the data model lists the rules.

## `wfctl arch accept` with no slug

The `Proposed, and promotable` listing leaves out a policy record with a shape
problem, since `acceptable` reads `accept_problems`.

## Unchanged

- `wfctl arch check` doesn't read the arch root, and doesn't change.
- `wfctl arch agent-accept` still refuses every `testing-policy*` record by name
  before any shape check runs.
