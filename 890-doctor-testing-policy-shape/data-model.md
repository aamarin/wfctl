# Data model: doctor and accept report a testing policy that isn't shaped like one

No stored state. The check reads `Record` and returns values.

## Policy record

A `Record` whose `slug` starts with `POLICY_PREFIX` (`"testing-policy"`) and
whose `status` is `proposed` or `accepted`. Any other record gets no shape
problem.

- **Repo-wide**: no `governs` key in the frontmatter.
- **Area**: a `governs` key in the frontmatter, whatever its value.

## Shape problem

A `Refusal(problem, fix)`, the type `kind_refusals` already returns.

| Rule | When | `problem` |
| --- | --- | --- |
| Key | each frontmatter key outside `POLICY_KEYS` (`status`, `diagram`, `governs`, `supersedes`), in file order | `has '<key>' in its frontmatter, which a testing policy doesn't carry` |
| Repo-wide section | no `## Rules`, then no `## Exemptions` | `is a repo-wide testing policy with no '## <Section>' section` |
| Area section | no `## Adds`, then no `## Relaxes` | `is an area testing policy with no '## <Section>' section` |
| Area extra | a `## Rules`, then an `## Exemptions` | `is an area testing policy, so it can't carry '## <Section>'` |

`fix` depends on the status, and is the same for every problem on one record:

- `proposed`: `give it a testing policy's shape, or rename it so its name doesn't start with testing-policy`
- `accepted`: `supersede it with a record that has a testing policy's shape, or with one whose name doesn't start with testing-policy`

## Finding

`validate` turns each problem into `Finding(level, slug, "<problem> — <fix>")`,
with `level` `warning` for a proposed record and `error` for an accepted one.
