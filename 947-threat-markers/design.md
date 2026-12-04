# Threat markers on architecture drawings

Contexts: architecture-records, design-method

## Problem Statement

A record's drawing shows which threat targets which flow, so a reader doesn't have to read every item in the threat model to find what a flow is exposed to. A flow with no marker reads as unchecked. `wfctl doctor` reports a marker with no matching list item, and a list item with no matching marker.

## Recommended Direction

Each threat gets a code made of its STRIDE letter and a counter local to the record, such as `I1` for the first information disclosure threat. STRIDE names the kind of attack: spoofing, tampering, repudiation, information disclosure, denial of service, and elevation of privilege. The counter runs per letter across `Must keep catching` and `Accepts`. A `Must let through` item isn't a threat, so it gets `L` and a counter. The code starts each list item, and a marker with the same code sits on the flow that item targets. The convention was settled with the user in the pfms #1376 session, and this design doesn't reopen it.

The marker shows the response by color and by shape, so it doesn't rely on color alone:

1. Caught (`Must keep catching`): a green circle.
2. Accepted (`Accepts`): an amber circle with a dashed outline.
3. Let through (`Must let through`): a blue square.

A bare code always means the record's own threat. A reference to an app-wide threat model, such as pfms's `THREAT_MODEL.md` with its T1 to T17 ids, always names its file.

The check is one more warning in `wfctl doctor`, next to the existing drawing label warnings. A marker is an SVG label that is exactly a code. The check compares those labels with the codes at the start of the items in the record's three lists. We chose a warning because every other drawing check in `doctor` is a warning, and an error would exit 1 on every run while a record is still being drafted. `wfctl arch accept` refuses the same mismatches, the way it already refuses a failing step. Once a record is accepted the check stops reading it, so a mismatch that gets past accept is never reported again. Clarify settled this. We chose proposed records only because an accepted record's text is frozen, so a finding on one couldn't be fixed without a superseding record.

## Behavior

What a person sees, in each state of one record:

```
proposed record, marker I2 on the drawing, no item coded I2
  warning  my-record  drawing marker 'I2' has no item in the threat model

proposed record, item coded I1, no marker I1 on the drawing
  warning  my-record  threat model item 'I1' has no marker on the drawing

proposed record, every code has a marker and an item
  (nothing printed)

record with no ## Threat model section
  (nothing printed)

proposed record whose drawing isn't an SVG
  (nothing printed)

proposed record with an SVG drawing whose list items have no codes
  warning  my-record  threat model items have no codes
  (changed after the plan walkthrough; spec FR-022)

accepted record, any of the above
  (nothing printed)
```

The check is quiet on a record whose drawing is a fence rather than an SVG, because a fence has no label that is exactly a code. Without that rule, every record with a threat model and an ASCII drawing would warn about every item.

To add codes to an accepted record, the author writes a new record that supersedes it, as `threat-model.md` already says for any change to accepted text. The check covers the new record from the moment it is proposed.

Each state has a level-3 consequence. The check must read the lists and the drawing separately, since "no codes" and "no SVG" both mean quiet. It must ignore anything inside a fenced example, since `threat-model.md` itself quotes list items in fences.

## Boundaries and Ownership

No boundary moves, and the answer is recorded for both contexts with `wfctl arch none`.

1. `threat-model.md` owns the form of a list item, including the code at its start. The check reads that form and doesn't define it.
2. The drawing reader owns the SVG's labels. It already returns every `<text>` as a label, so the check needs no change there.
3. The check owns the comparison and nothing else. It keeps no state and writes no file.
4. A `Must keep catching` item with a marker is a security claim about a flow, and the reviewers still judge it against the record. The check only reports a mismatch between the drawing and the list. It can't tell whether a marker sits on the right flow, so a person still looks at the drawing.

## Software design decisions

This change makes no structural choice that later work has to obey, so it writes no record under the architecture root's `design/` folder. The logic goes in one new module, `wfctl/arch/_threat_codes.py`, and the warnings loop in the records module calls it. We considered writing it inline in the records module, which is already 2089 lines, and teaching the SVG reader the threat code vocabulary. We chose neither, since the first tangles the rule with record parsing and the second gives a shape reader knowledge it doesn't need today.

| Checked in the code | Still assumed |
|---|---|
| The drawing reader returns every SVG `<text>` as a label. | A marker's `<text>` holds exactly the code, such as `I1`. |
| The existing "label appears nowhere else in the record" warning skips labels under three characters, so a marker doesn't trigger it. | A list item starts with its code in parentheses, such as `1. (I1) A token printed…`. The exact written form is for `/speckit.specify` to confirm. |
| The `_section_bounds` helper finds a `###` list heading and skips fenced examples. | The numbering and nesting of items in existing threat model records is regular enough to parse. This gets tested against the records in `docs/architecture/`. |

## Key Assumptions to Validate

- [ ] Existing threat model records parse cleanly. Run the check against every record under the architecture root and confirm it prints nothing for the accepted ones.
- [ ] A marker of each response is readable in light and dark mode. Render the skeleton in headless Chrome in both and look at both PNGs.
- [ ] A marker's label doesn't collide with a node label. Draw a sample record with one marker of each response and run `wfctl doctor` on it.

## MVP Scope

In:

1. The marker's three classes in the drawing skeleton's `<style>` block, with light and dark rules, and the description of where a marker sits on a flow, in `drawing-style.md`.
2. The code form for list items, the bare-code rule, and the rule for naming an app-wide model's file, in `threat-model.md`.
3. The `wfctl doctor` warning, with tests for a marker with no item, an item with no marker, a matching pair, and a record with no threat model.
4. The two rendered PNGs as evidence.

## Not Doing (and Why)

- Attack trees for a single control, since they answer a different question than which flow a threat hits.
- Generating the drawing and the lists from one model, as pytm and Threagile do, because that replaces the records' own prose with a tool the repository doesn't use.
- Renaming pfms's T1 to T17 ids, since five pfms records cite them and three of those are accepted, so editing them needs superseding records.
- Adding codes to accepted records, since that edits accepted text.
- Checking that a marker sits on the right flow, since the check can't tell which box a threat targets.

## Open Questions

- Does the doctor warning get its own accepted record, or is the PR body enough? The warning is a lasting rule about proposed records, and a record would make it show in `wfctl arch context`.
- Should the check warn on an accepted record that already has codes and a mismatch? We chose quiet, because no such record exists yet and the author could only fix it by superseding.
- What does worktree removal do with the spec folder today? This is tracked in #948, and it affects whether this file survives an abandoned branch.
