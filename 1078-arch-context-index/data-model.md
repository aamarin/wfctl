# Data model: Session start prints an index of the records

No new state is stored. The command reads three things that already exist.

## Record (existing, `wfctl.arch.Record`)

- `slug`: the file name without `.md`.
- `governs`: the contexts from the frontmatter, as a tuple, empty when the
  field is missing.
- `body`: the file's text, read once by `parse_record`.

Derived, new:

- `title(record) -> str`: the first `# ` heading outside a fence, without the
  `# `. Empty when the body has none.

## Name list (existing, `wfctl.arch.names(root)`)

The contexts and outside parties on the domain page, or `None` when the page
has no list.

Derived, new:

- `binds_every_change(names, record) -> bool`: true when `names` is `None`,
  when `record.governs` is empty, or when `record.governs` names something not
  in `names`.

## Selection (existing, `wfctl.arch.Selection`)

Unchanged. `select` keeps a record when `binds_every_change` is true or when its
`governs` field shares a name with the branch's list.

## The two groups (output only)

Within `selection.records`, in order:

1. Full entries: records where `binds_every_change` is true.
2. Index entries: every other record.

The union of the two groups is `selection.records`, so no record is lost
between them.
