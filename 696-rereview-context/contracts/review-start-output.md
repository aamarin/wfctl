# Contract: `wfctl review start` output

`review start` prints one new line, `earlier`, after the `reports` line on every run after the group's first (FR-012). A first run's output is unchanged. Exit codes and every other line are unchanged.

## Shape

```
<group> run <NNN> · round <r> of <cap>[ since the sign-off at <sha7>] · <n> commits since <base7> · head <head7>
reports: <run folder>/
earlier: <runs>[ · <completion>][ · <findings>] · brief.md
<id> <model> …
```

The parts follow R-007 in research.md:

| Part | Values |
| --- | --- |
| `<runs>` | `run 001`, `runs 001-005`, `runs 001, 003` |
| `<completion>` | left out when every readable run completed; else `none completed`, or `not completed: 002, 004`; plus `run 003 unreadable` for each unreadable run |
| `<findings>` | `N findings (4 applied, 2 rejected, 1 deferred)` over recorded runs; `findings unrecorded for run 002` or `findings unrecorded for runs 002, 004` when some aren't recorded; `findings unrecorded` when none are; `0 findings` only when every run was recorded with none |

## Examples

```
earlier: runs 001-002 · findings unrecorded · brief.md
earlier: runs 001-005 · none completed · findings unrecorded · brief.md
earlier: runs 001-002 · 7 findings (4 applied, 2 rejected, 1 deferred) · brief.md
earlier: runs 001-003 · run 002 unreadable · 2 findings (1 applied, 1 rejected) · findings unrecorded for run 002 · brief.md
```

A run that's up to date, or covered by a sign-off, writes no run, so it prints no `earlier` line.
