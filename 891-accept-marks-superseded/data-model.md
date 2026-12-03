# Data model: Accepting a revision marks the old record superseded

This change adds no persistent state, and the records keep their format. The
only new type exists in memory for one command run.

## Predecessor

A `Predecessor` describes what the accept does with the record a revision
names. It's a frozen dataclass in `wfctl/arch/_records.py`.

| Field | Type | Meaning |
| --- | --- | --- |
| `slug` | `str` | The slug the revision's `supersedes` field names. |
| `record` | `Record \| None` | The record with that slug, or `None` when there is none. |
| `kind` | `str` | `mark`, `leave`, or `refuse`. |
| `message` | `str` | The line the CLI prints. For `refuse`, it goes under the `✗` header. For `leave`, it follows `ℹ`. For `mark`, it's the dry-run line. |

`record` is always set when `kind` is `mark`, so the CLI passes it to
`supersede` without a second lookup.

## Changes to the older record

When `kind` is `mark` and the accept goes ahead, the older record changes in
exactly two places:

1. Its last frontmatter `status` line reads `status: superseded`.
2. Its `## Log` section ends with `- <YYYY-MM-DD>  superseded  — by <new>`,
   with the same date as the revision's `accepted` line.

## Status changes

```mermaid
stateDiagram-v2
    accepted --> superseded: a revision naming it is accepted
    proposed --> proposed: left alone
    rejected --> rejected: left alone
    retired --> retired: left alone
    superseded --> superseded: left alone
```
