# Data model: An amended record needs a new accept

No stored data changes. These are the values the check computes from two
versions of one record file.

## Inputs

- **base**: the record's text at the merge base, or nothing when the record
  isn't there (added on the branch).
- **head**: the record's text at the commit the PR opens from.

## Derived values

- **status**: `parse_status(text)`, read separately at the base and the head.
- **agreed text**: the text with the frontmatter `status` line and the
  `## Log` entries removed, each line stripped of trailing whitespace and
  `\r`, and trailing blank lines dropped. An entry is a dated line plus the
  indented lines directly under it. It isn't `arch.decision_text`.
- **raw Log lines**: the non-blank stripped lines of the `## Log` section, in
  order, comments included.
- **added lines**: the head's raw `Log` lines after the base's, when the base's
  are a prefix of the head's.
- **added words**: the word after the date on each added line, read the way
  `_log_entries` reads lines, skipping HTML comments and fenced blocks.

## Outcomes

`amendment_problems(base, head)` returns a tuple of zero or more of these, in
this order. It returns an empty tuple when the base's status isn't `accepted`.

| Outcome | When | Kind | Reported by |
| --- | --- | --- | --- |
| `log-rewritten` | the base's raw `Log` lines aren't a prefix of the head's | fix | `unlogged_edits` |
| `edited-superseded` | the agreed text differs and the head's status is `superseded` or `retired` | fix | `unlogged_edits` |
| `unlogged` | the agreed text differs, the head's status isn't `superseded` or `retired`, and no added word is `amended` | fix | `unlogged_edits` |
| `awaiting` | `_amended_since_accept(added words)` is true | person | `unaccepted` |

When the `Log` is rewritten, the added lines can't be found, so only
`log-rewritten` and `edited-superseded` are checked. The other two are
reported once the `Log` is restored.

`unaccepted` lists a record once. A record whose status at the head isn't
ruled on, such as `proposed`, gets its status line, as today. Otherwise an
`awaiting` record gets `(amended, not accepted since)`.

`_amended_since_accept(words)` is true when `words` has an `amended` word and
no `accepted` word after the last one. `needs_reaccept` calls it on every `Log`
word of the record, and `amendment_problems` on the added words.

## State transitions of one record on a branch

```
accepted on trunk ──edits the agreed text───────► unlogged (fix)
accepted on trunk ──appends amended line────────► awaiting (person)
awaiting ──a Log line other than accepted───────► awaiting (person)
awaiting ──user accepts─────────────────────────► passes
accepted on trunk ──successor accepted──────────► passes (status and one Log line)
accepted on trunk ──edits text, marks superseded► edited-superseded (fix)
accepted on trunk ──changes an old Log line─────► log-rewritten (fix)
accepted on trunk ──deleted─────────────────────► passes (accepted limit T12)
```
