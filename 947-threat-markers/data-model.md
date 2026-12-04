# Data model: Threat markers

Nothing is stored. These are the values the check computes from one record on each read.

## Threat code

A string matching `^[STRIDEL][1-9]\d*$`, such as `I1`, `T2`, or `L10`.

- The letter is the STRIDE letter for an item in `Must keep catching` or `Accepts`, and `L` for an item in `Must let through`.
- A string with any other letter, a leading zero, or no number isn't a code, in a list or on a drawing.

## Item code

One code read from a list item, with the list it sits in.

| Field | Value |
| --- | --- |
| `code` | the threat code |
| `heading` | `Must keep catching`, `Accepts`, or `Must let through` |

An item is a top-level list item outside any fence, inside one of the three `###` subsections of `## Threat model`. It's either numbered (`1.` or `1)`) or bulleted (`-`, `*`, or `+`), indented 0 - 3 spaces as Markdown allows, matching `^( {0,3})(?:\d+[.)]|[-*+])(?:\s+|$)`. Bullets count too, since a threat model written with bullets would otherwise have no items, and FR-022 would never fire. An empty item, such as `2.` alone on its line, counts. A horizontal rule such as `- - -` doesn't. An item's code is read with `^ {0,3}(?:\d+[.)]|[-*+])\s+\((CODE)\)(?:\s|$)`, so an item holding only `(I1)` is coded. An item whose parenthesis holds something other than a code has no item code.

A list line is a new item when it's indented less than the column where the text of the item above it starts. A line indented that far or further is nested inside the item and isn't read. A paragraph after a blank line, indented less than the item's text, ends the list, so the next item starts a new one.

A heading matches when it starts with the expected text, ignoring case, at the expected level: `## Threat model` for the section, and `### Must keep catching`, `### Accepts`, or `### Must let through` for a list. So `## Threat Model` and `## Threat model for the token` both open the section, and `### Must Keep Catching` opens its list. Setext and HTML headings, and headings at other levels, aren't read (research R-003). The section ends at the next `##` heading, and a list ends at the next `###` or `##` heading.

## Uncoded item

An item, as defined above, with no item code. The item's number is its position in its list, counting from 1, so a bulleted item has a number too. A nested list inside an item isn't read.

## Marker

A drawing label whose `<text>` carries the `threat-code` class. The SVG reader keeps these in `Drawing.markers`, beside `labels`. Markers come from every SVG drawing `_svg_drawings` returns, and the check takes their union, so a code drawn twice or on two drawings is one marker. A marker whose text isn't a code stays in the union and is reported as matching no item.

## Problems

The module returns a list of `Problem(problem, fix)` in this order. Each code appears once per kind of problem.

| Problem | When | Fix |
| --- | --- | --- |
| `threat model items have no codes` | the record is proposed, at least one item sits in the three lists, and no item carries a code | `start each item with its code, such as (I1), and draw its marker on the flow it targets` |
| `threat model item <n> under '<heading>' has no code` | at least one item carries a code, and item `<n>` under `<heading>` carries none | `start the item with its code, such as (I1)` |
| `threat model code '<c>' is on <n> items` | two or more items carry `<c>` | `give each item its own code` |
| `threat model item '<c>' is under '<heading>', but L codes go under 'Must let through'` | an `L` code under `Must keep catching` or `Accepts` | `use the threat's STRIDE letter, or move the item to 'Must let through'` |
| `threat model item '<c>' is under 'Must let through', which takes L codes only` | a STRIDE code under `Must let through` | `use an L code, or move the item to 'Must keep catching' or 'Accepts'` |
| `drawing marker '<c>' has no item in the threat model` | a marker with no item code | `add the item, or remove the marker` |
| `threat model item '<c>' has no marker on the drawing` | an item code with no marker | `draw the marker on the flow the item targets` |

Codes within one problem kind are sorted, so the output is stable. Uncoded items are listed in the order the lists appear in the record.

## When the check returns nothing

1. The record has no `## Threat model` section outside fences.
2. The record links no SVG drawing, broken or not. A record whose only drawings are fenced blocks has no markers to compare, so FR-012 keeps it quiet.
3. The record isn't proposed, no item carries a code, and its drawings carry no marker. This is a record accepted before the convention, which can't be edited (spec FR-022).

A record that links an SVG gets the list checks, the first five rows of the table, even when every SVG it links is broken. An accepted record with no codes and with markers on its drawing gets a "has no item" problem for each marker.

## The record's status

The check takes the record's status as a `proposed` flag, since the first row applies only to a proposed record. `validate` runs the check only on proposed records, so `wfctl doctor` stays quiet on an accepted record.

## When the check skips the marker comparison

If any of the record's SVG drawings has a problem, such as a broken link or a file that doesn't parse, the last two rows of the table aren't reported. The broken drawing's markers can't be read, so an item drawn only there would be reported as having no marker. The existing drawing warning reports the broken file. The first five rows read only the lists, so they're still reported.

The new module can't import `_records`, since `_records` imports it. So `_records` passes in the drawings from `_svg_drawings` and a flag that is true when `_all_drawings` returns an SVG drawing with a problem.

`accept_blockers` runs the check whatever the status, as it does its other rules, and passes the record's status in. `wfctl arch accept` refuses a non-proposed record before it reads the blockers, unless the record needs a redraw sign-off or a re-accept (`needs_redraw`, `needs_reaccept`). In those two cases an accepted record reaches the blockers, and a mismatch refuses it (spec FR-017). Tests pin both sides: an accepted record stays quiet in `validate`, and a mismatch blocks the redraw and re-accept paths.

## Placement note

The check can't tell which flow a marker sits on, so accept says so (spec FR-023). `_records` offers a `placement_note(record)` function. It returns a note when the record's drawings carry at least one marker, and `None` otherwise. The CLI prints it only after every refusal accept makes has passed: `accept_blockers`, `kind_refusals`, and the predecessor check in `_accept_record`. So a refused accept shows its refusal and no note. The note names each SVG drawing's path:

```text
ℹ my-record: wfctl doesn't check which flow each marker sits on. Look at docs/architecture/drawings/my-record-data-flow.svg before accepting.
```

`wfctl arch accept`, its `--dry-run`, and `wfctl arch check-accept` print the note once the blockers pass. It isn't a blocker and doesn't change the exit code. `wfctl doctor` doesn't print it, since doctor runs on every session start and the note would repeat on every run.
