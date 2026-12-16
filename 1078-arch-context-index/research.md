# Research: Session start prints an index of the records

The Technical Context has no open unknowns. Each decision below was settled in
`design.md` or the level-2 record, and is restated here with what it rests on.

## Which records print in full

- Decision: a record prints in full when it has no `governs` field, when its
  `governs` field names something off the domain page, or when the domain page
  has no name list.
- Rationale: these are the records `select` keeps on every branch, because
  wfctl can't tell which context they belong to. Printing them in full keeps
  the rule "when wfctl can't tell, it prints" from
  `branch-contexts-select-records.md`.
- Alternatives considered: one entry for every record, rejected in the level-2
  record because those records apply to every edit; a reserved context name for
  global records, rejected in `branch-contexts-select-records.md`.

## Where the predicate lives

- Decision: `binds_every_change(names, record)` in `wfctl/arch/_contexts.py`,
  called by `select` and by the CLI.
- Rationale: `select` already tests the same three conditions inline. One
  function keeps the CLI's split and `select`'s choice from drifting (FR-005,
  failure family P4).
- Alternatives considered: a field on `Selection` listing the full records.
  It works, but `Selection` is also read by the session report's `Records`
  line, which doesn't need it, and #434 owns that report.

## How the title is read

- Decision: the first `# ` heading outside a fence, read from `record.body`
  with `_unfenced`.
- Rationale: `decision_text` reads the body the same way, and every record on
  `main` has its title as its first heading.
- Alternatives considered: a `title` frontmatter key, which no record carries.

## Measurements behind the target

Measured with the prototype script on `main` at 79c1ae0, 72 accepted records:

| Branch state | Default form | `--index` |
| --- | --- | --- |
| no `design.md` | 28,510 chars | 13,744 chars |
| lists `architecture-records, session-continuity` | 15,650 chars | 10,212 chars |
| lists `install-and-drift` | 11,027 chars | 8,970 chars |

Figures cover the record entries only. The header, footer, and `Views` block
add the same amount to both forms.
