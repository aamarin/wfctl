# Contract: doctor and accept output

## `wfctl doctor`

Each problem prints as one warning on the record, beside the record's other drawing warnings. The exit code doesn't change (FR-014).

Lines follow `data-model.md`'s order, in doctor's warning form, `⚠ <slug>: <message>`.

```text
⚠ my-record: threat model items have no codes
⚠ my-record: threat model item 3 under 'Accepts' has no code
⚠ my-record: threat model code 'T1' is on 2 items
⚠ my-record: threat model item 'L1' is under 'Must keep catching', but L codes go under 'Must let through'
⚠ my-record: drawing marker 'I2' has no item in the threat model
⚠ my-record: threat model item 'I1' has no marker on the drawing
```

## `wfctl arch accept`, `--dry-run`, and `wfctl arch check-accept`

Each problem is one blocker line, as `problem: fix`, after the drawing and kind blockers. The command exits 1, as it does for any blocker, and the record stays unchanged. A proposed record stays proposed. An accepted record taking a redraw sign-off or a re-accept stays accepted, with no new `Log` line.

```text
✗ my-record cannot be accepted yet.
    drawing marker 'I2' has no item in the threat model: add the item, or remove the marker
    threat model item 'I1' has no marker on the drawing: draw the marker on the flow the item targets
```

When every refusal accept makes has passed (the blockers, the kind refusals, and the predecessor check) and the record's drawings carry at least one marker, the command prints the placement note from `data-model.md` before its usual result. The note doesn't change the exit code.

```text
ℹ my-record: wfctl doesn't check which flow each marker sits on. Look at docs/architecture/drawings/my-record-data-flow.svg before accepting.
```

`wfctl arch agent-accept` refuses any record with a threat model already, so it gains no new behavior that a person sees. The design gate reads `accept_problems`, so a branch with a mismatched proposed record reports it there too.

## The item form, as `threat-model.md` shows it

```markdown
### Must keep catching

1. (I1) A token printed to the first-boot log: `print(token)`
```

## The marker, as `drawing-style.md` shows it

```svg
<circle cx="168" cy="95" r="11" class="threat-caught"/>
<text x="168" y="99" text-anchor="middle" class="threat-code">I1</text>
```

The marker sits on the skeleton's edge from `record author` (x 150 to 298, y 95), near its source end and clear of the edge's own label, "writes the SVG", centered at x 224. `drawing-style.md` says a marker goes on its flow's line, away from the flow's label, so neither covers the other.

The three shape classes are `threat-caught` (green circle), `threat-accepted` (amber circle, dashed outline), and `threat-let-through` (blue square, drawn as a `<rect>`). `threat-code` sets the code's text color for each mode.
