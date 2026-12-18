# Data model: acceptance trace

Nothing new is stored. Each entity is read from an existing file when a check runs.

## Agreed criterion

- `number`: `AC1`, `AC2`, and so on, by position in `agreed-scope.md`.
- `text`: the item's text, with the checkbox removed. The lines show its first 80 characters, ending in `…` when cut.

## Obligation

A row of the test plan's `Obligations` table.

- `id`: the `ID` cell, such as `O4`.
- `criteria`: every `AC<n>` token in the `Source` cell, matched as a whole word.
- `disposition`: the `Disposition` cell. `withdrawn (…)` covers nothing, `escalated` waits on the maintainer, and every other value covers.

## Coverage result

- `state`: `checked`, `no-plan`, `no-criteria`, `earlier-scope`, or `no-scope`.
- `covered`, `waiting`, `uncovered`: the criteria in each state, each with the obligations that named it.
- `unknown`: pairs of an obligation and a criterion number the agreed scope doesn't have.

Transitions: the state is computed fresh on each run. A plan refinement or a scope amendment changes it on the next run, and nothing records an earlier result except pre-open's `pre-open.json`.

## Walkthrough row

A row of `Case evidence` whose `Evidence` cell contains `ran at <commit>`.

- `case`: the `Case` cell, such as `C4`.
- `commit`: the hex id after `ran at`, 7 - 40 characters.
- `stale`: the commit can't be resolved, isn't an ancestor of HEAD, or code outside `tests/`, `docs/`, and `changes/` differs between it and HEAD.
