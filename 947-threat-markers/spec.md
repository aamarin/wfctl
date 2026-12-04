# Feature Specification: Threat markers

**Feature Branch**: `947-threat-markers`  
**Created**: 2026-12-03  
**Status**: Draft  
**Input**: Issue #947, "Mark threats on architecture drawings", and the brainstorm in `design.md`

## Clarifications

### Session 2026-12-03

- Q: Should `wfctl arch accept` also refuse a record whose markers and list items don't match, or does `wfctl doctor` only warn? → A: Both. `doctor` warns while the record is proposed, and `arch accept` refuses it and names the mismatched codes, the same way a failing step is handled. An accepted record's text is frozen and the check stops reading it, so a mismatch that gets past accept would never be reported again.
- Q: Besides matching codes, should the check compare a marker's color and shape with its item's list, or check which letter each list uses? → A: It checks that `L` codes appear only in `Must let through` and STRIDE codes only in the other two lists. It doesn't compare a marker's color or shape. In the SVG, the shape and the code are separate elements, so pairing them means guessing from their positions, and a wrong guess warns on a correct drawing. The color is a reading aid, and the code leads the reader to the list item either way.
- Q: Should two list items with the same code be reported? → A: Yes, the same way as a mismatch: `doctor` warns and `arch accept` refuses. A marker with a repeated code could point to either item, so the reader can't tell which threat the flow faces.
- Q: If a record has several SVG drawings, one per diagram kind, where are markers read from? → A: From all of them together. A code has a marker if any of the record's drawings carries it. The existing drawing-label check reads labels the same way, and a threat often shows on only one of the views.
- Q: An accepted record goes through `wfctl arch accept` again when its drawing changes and needs a redraw sign-off, or when its text is amended and needs a re-accept. Should those runs refuse a mismatch too? → A: Yes. The user is agreeing to the record again, and a redraw that drops a marker can be fixed in the drawing. Records accepted before this ships have no codes, so none of them starts failing. `wfctl doctor` still says nothing about an accepted record.
- Q: If some items in a record carry codes and one doesn't, should that be reported? → A: Yes, the same way as a mismatch: `doctor` warns and `arch accept` refuses. Once a record uses codes, an item without one has no marker and nothing reports it, so its flow reads as unchecked.
- Q (plan walkthrough): A proposed record whose items carry no codes is quiet, so deleting every code gets a mismatched record past accept. Is that intended? → A: No. No mismatch gets through accept by any route. A proposed record with a threat model and an SVG drawing must carry codes, so `doctor` warns and accept refuses when none of its items has one. A record accepted before this convention has no codes and stays as it is, since adding codes to it needs a superseding record.
- Q (plan walkthrough): The check can't tell which flow a marker sits on. What makes a person check placement? → A: Nothing did, so the plan adds two things. Accept and `check-accept` print a note for a record with markers, naming each SVG drawing and saying wfctl doesn't check which flow a marker sits on. `threat-model.md` tells the author to show the user the rendered drawing when asking them to accept the record.

## User Scenarios & Testing _(mandatory)_

A record with a `## Threat model` section lists the threats its control handles in three lists: `Must keep catching`, `Accepts`, and `Must let through`. Today its drawing doesn't show which threat targets which flow, so a reader has to read every item to find what a flow is exposed to. This feature puts a short code on each list item and the same code on a marker on the drawing. `wfctl doctor` warns when the two don't match, and `wfctl arch accept` refuses the record until they do.

### User Story 1 - The record author marks threats on the drawing (Priority: P1)

The record author writes a threat model for a security control and draws its SVG. Each list item starts with a code, such as `(I1)`, and a marker with the same code sits on the flow that item targets. The marker's color and shape show how the control responds, so a reader can see at a glance which flows were checked and how each threat is handled.

**Why this priority**: The convention is what pfms #1376 is waiting on. Without the rules in the two shipped pages, pfms can't add its first markers, and the check has nothing to compare.

**Independent Test**: Follow `drawing-style.md` and `threat-model.md` on an installed tree to draw a sample record with one marker of each response, render it in light and dark mode, and confirm each marker is readable and distinct.

**Acceptance Scenarios**:

1. **Given** the installed `threat-model.md`, **When** the author reads how to write a list item, **Then** the page says each item in the three lists starts with its code, gives the code's form, and shows an example.
2. **Given** the installed `drawing-style.md`, **When** the author copies the skeleton, **Then** its `<style>` block has a class for each of the three markers, each with a light rule and a dark rule.
3. **Given** a drawing with one caught, one accepted, and one let-through marker, **When** it renders in light mode and in dark mode, **Then** the caught marker is a green circle, the accepted marker is an amber circle with a dashed outline, the let-through marker is a blue square, and each code is readable.
4. **Given** a record that cites an app-wide threat model, **When** the author refers to one of that model's threats, **Then** `threat-model.md` tells them to name its file, as in "threat T1 in `THREAT_MODEL.md`", and a bare code always means the record's own threat.

---

### User Story 2 - The author finds a mismatch before the record is accepted (Priority: P2)

While a record is proposed, `wfctl doctor` warns about a marker on the drawing whose code has no item in the threat model, and about an item whose code has no marker on the drawing. The author fixes either side before asking the user to accept the record. If the author asks anyway, `wfctl arch accept` refuses the record and names each code that doesn't match.

**Why this priority**: A drawing that disagrees with its lists misleads the reader, and the user signs off on both when they accept the record. The check finds the mismatch while it is still cheap to fix. Once a record is accepted, its text is frozen and the check stops reading it, so a mismatch that gets past `wfctl arch accept` is never reported again. That's why accept refuses instead of warning.

**Independent Test**: Write four sample records (a marker with no item, an item with no marker, a matching pair, and no threat model). Run `wfctl doctor` on each, then `wfctl arch check-accept` on each.

**Acceptance Scenarios**:

1. **Given** a proposed record whose SVG has a marker `I2` and whose threat model has no item coded `I2`, **When** the author runs `wfctl doctor`, **Then** it prints a warning for that record naming marker `I2` as having no item.
2. **Given** a proposed record whose threat model has an item coded `I1` and whose SVG has no `I1` marker, **When** the author runs `wfctl doctor`, **Then** it prints a warning for that record naming item `I1` as having no marker.
3. **Given** a proposed record where every code appears both as a marker and as an item, **When** the author runs `wfctl doctor`, **Then** it prints no marker warning for that record.
4. **Given** any of the above, **When** `wfctl doctor` finishes, **Then** its exit code is the same as it would be without the marker warning.
5. **Given** a proposed record from scenario 1 or 2, **When** the user runs `wfctl arch accept` on it, **Then** it refuses, leaves the record proposed, and names each marker with no item and each item with no marker.
6. **Given** the proposed record from scenario 3, **When** the user runs `wfctl arch accept` on it, **Then** the marker check doesn't refuse it.
7. **Given** an accepted record whose drawing was redrawn without one of its markers, or whose lists were amended so a code has no marker, **When** the user runs `wfctl arch accept` on it for the redraw sign-off or the re-accept, **Then** it refuses, leaves the record unchanged, and names each mismatched code.
8. **Given** a proposed record with a threat model and an SVG drawing whose items carry no codes, **When** the author runs `wfctl doctor` or the user runs `wfctl arch accept`, **Then** `doctor` warns and accept refuses, each saying the items have no codes.
9. **Given** a proposed record whose markers and items match, **When** the agent runs `wfctl arch check-accept` or the user runs `wfctl arch accept`, **Then** the output names each SVG drawing and says wfctl doesn't check which flow each marker sits on.

---

### User Story 3 - Existing records stay quiet (Priority: P3)

Records accepted before this convention have no codes, and their text can't be edited. `wfctl doctor` says nothing about an accepted record, so none starts warning when this ships. `wfctl arch accept` still checks an accepted record during a redraw sign-off or a re-accept (US2 scenario 7). An accepted record with no codes and no markers passes that check, so none starts failing there either. A proposed record is different: if it has a threat model and an SVG drawing, it needs codes (US2 scenario 8), and its author can add them, since its text isn't frozen.

**Why this priority**: An accepted record's text is frozen, so a warning on it could only be cleared by a superseding record. A warning nobody can act on teaches readers to ignore `doctor`.

**Independent Test**: Run `wfctl doctor` on this repository's own records after the change and confirm no marker warning appears.

**Acceptance Scenarios**:

1. **Given** a record with no `## Threat model` section, **When** `wfctl doctor` runs, **Then** it prints no marker warning for it, even if its drawing has a label that looks like a code.
2. **Given** an accepted record, **When** `wfctl doctor` runs, **Then** it prints no marker warning for it, whether or not its lists have codes and whether or not they match its drawing.
3. **Given** an accepted record whose list items carry no codes and whose drawing has no markers, **When** the user runs `wfctl arch accept` for its redraw sign-off or re-accept, **Then** the marker check doesn't refuse it.
4. **Given** a proposed record whose drawing is a fenced block and not an SVG, **When** `wfctl doctor` runs, **Then** it prints no marker warning for it.

---

### Edge Cases

- If a threat targets two flows, the same marker appears twice on the drawing. That counts as one marker, and it matches one item.
- If a record has several SVG drawings, the check reads markers from all of them together. A code has a marker when any one of the drawings carries it.
- If a list item or a code appears only inside a fenced example in the threat model section, it isn't counted.
- If the SVG link is broken or the file doesn't parse, the existing drawing warning prints as it does today, and the marker check adds nothing, since there are no markers to read. This holds when only one of a record's several SVG drawings is broken. The check doesn't compare markers with items, since the broken drawing's markers can't be read, and reporting its items as unmarked would send the author to draw markers that are already there. The checks that read only the lists (FR-018, FR-020, FR-021) still run.
- If the `## Threat model` heading or a list heading differs in case, or has words after it, such as `## Threat Model` or `## Threat model for the token`, the check still reads it. A threat model written as a setext or HTML heading, or at another heading level, isn't read, the same as for the security reviewers' search.
- If a drawing label holds a code plus other words, such as `I1 token`, it isn't a marker.
- If a code uses a letter outside STRIDE and `L`, such as `X1`, it isn't a code, on the drawing or in the list.
- If two items in one record carry the same code, the check reports the repeated code (FR-020).
- If a list is written with bullets instead of numbers, its items count the same way, so a bulleted threat model can't skip FR-022.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: `threat-model.md` MUST say that each item in `Must keep catching`, `Accepts`, and `Must let through` starts with its code in parentheses, followed by the item's existing text, as in `1. (I1) A token printed to the first-boot log: \`...\``.
- **FR-002**: `threat-model.md` MUST define the code as one letter and a counter. The letter is the threat's STRIDE letter (`S`, `T`, `R`, `I`, `D`, or `E`) for an item in `Must keep catching` or `Accepts`, and `L` for an item in `Must let through`. The counter starts at 1 for each letter and runs across `Must keep catching` and `Accepts` together.
- **FR-003**: `threat-model.md` MUST say that a bare code always means the record's own threat, and that a reference to a threat in an app-wide threat model names that model's file.
- **FR-004**: `threat-model.md` MUST say that a record with an SVG drawing puts a marker with each item's code on the flow the item targets.
- **FR-005**: `threat-model.md` MUST say that adding codes to an accepted record's lists edits accepted text and needs a superseding record, so existing records aren't backfilled.
- **FR-006**: `drawing-style.md` MUST describe the threat marker: its code, its shape and color for each response, and where it sits on a flow.
- **FR-007**: The skeleton in `drawing-style.md` MUST carry one class per response (caught, accepted, let through) in its `<style>` block, with a light rule and a dark rule for each, following the same pattern as the skeleton's other classes.
- **FR-008**: The caught marker MUST render as a green circle, the accepted marker as an amber circle with a dashed outline, and the let-through marker as a blue square, so the response doesn't depend on color alone.
- **FR-009**: A marker MUST be an SVG `<text>` element carrying the `threat-code` class, and its whole text is its code. A label without the class isn't a marker, whatever it says, and a marker whose text isn't one code matches no item.
- **FR-010**: `wfctl doctor` MUST print a warning for a proposed record whose SVG drawing has a marker with no list item carrying the same code. The warning names the record and the marker's code.
- **FR-011**: `wfctl doctor` MUST print a warning for a proposed record whose list has an item with a code that no marker on its SVG drawing carries. The warning names the record and the item's code.
- **FR-012**: `wfctl doctor`'s marker check MUST print nothing for a record that isn't proposed, a record with no `## Threat model` section, or a record that links no SVG drawing. A record whose SVG links are all broken still links one, so it isn't quiet. `wfctl arch accept` checks every record it's asked to accept, whatever its status (FR-017). It's quiet for a record with no `## Threat model` section, a record that links no SVG drawing, and an accepted record whose items carry no codes and whose drawing has no markers.
- **FR-013**: The marker check MUST ignore list items and codes inside fenced code blocks in the threat model section.
- **FR-014**: The marker warnings MUST NOT change `wfctl doctor`'s exit code.
- **FR-015**: A marker label MUST NOT trigger the existing warning that a drawing label appears nowhere else in the record.
- **FR-016**: The marker check MUST NOT stop `wfctl doctor` when a drawing or a threat model section can't be read. The existing warnings for that record still print.
- **FR-017**: `wfctl arch accept`, and `wfctl arch check-accept` with it, MUST refuse a record that has either mismatch in FR-010 or FR-011, and name each mismatched code. That includes an accepted record taking a redraw sign-off or a re-accept. The cases FR-012 leaves quiet for accept aren't refused.
- **FR-018**: `wfctl doctor` MUST warn about, and `wfctl arch accept` MUST refuse, a record with an `L` code in `Must keep catching` or `Accepts`, or a STRIDE code in `Must let through`. The message names the code and the list it's in. Each command leaves quiet the cases FR-012 gives it.
- **FR-019**: The marker check MUST NOT compare a marker's color or shape with the list its item is in.
- **FR-020**: `wfctl doctor` MUST warn about, and `wfctl arch accept` MUST refuse, a record where two or more list items carry the same code. The message names the code. Each command leaves quiet the cases FR-012 gives it.
- **FR-021**: `wfctl doctor` MUST warn about, and `wfctl arch accept` MUST refuse, a record where at least one list item carries a code and another item in the three lists carries none. The message names the list and the item's number in it. Each command leaves quiet the cases FR-012 gives it.
- **FR-022**: `wfctl doctor` MUST warn about, and `wfctl arch accept` MUST refuse, a proposed record that has a `## Threat model` section with at least one item in the three lists and links an SVG drawing, when none of its items carries a code. The message says the items have no codes. An accepted record whose items carry no codes isn't reported, since it predates the convention and can't be edited. If its drawing has markers, each one is reported as having no item (FR-010).
- **FR-023**: When `wfctl arch accept`, its `--dry-run`, or `wfctl arch check-accept` reads a record whose drawings carry at least one marker and finds no blocker of any kind, it MUST print a note naming each SVG drawing's path and saying that wfctl doesn't check which flow each marker sits on. The note doesn't change the exit code.
- **FR-024**: `threat-model.md` MUST tell the author that when they ask the user to accept a record with markers, they render its drawing, show it to the user, and say that wfctl doesn't check marker placement.

## Key Entities _(include if feature involves data)_

- **Threat code**: One letter and a counter, such as `I1` or `L2`, unique within one record. It links a list item to a marker.
- **List item**: One top-level item, numbered or bulleted, in a threat model's `Must keep catching`, `Accepts`, or `Must let through` list. It starts with a code in parentheses.
- **Marker**: A label on the record's SVG drawing with the `threat-code` class, holding one code, drawn on the flow the matching item targets. Its color and shape show which list the item is in.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: For a sample record with one marker of each response, a reader can name each marker's response from the light PNG and from the dark PNG without a legend.
- **SC-002**: Each of the four sample records in User Story 2's test gets the outcome its scenario states. `wfctl doctor` prints one warning, one warning, no warning, and no warning, and `wfctl arch check-accept` refuses the first two and doesn't refuse the other two on markers.
- **SC-003**: Running `wfctl doctor` on this repository after the change prints no marker warning for any of its existing records.
- **SC-004**: The example item and example marker the two pages show pass the check with no warning.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy` are green.
- New unit tests cover FR-009 to FR-023, including each case in the test plan.
- New tests read `drawing-style.md` and `threat-model.md` and assert FR-001 to FR-007 and FR-024.
- `uv run wfctl install-skills`, then a walkthrough: draw the sample record and SVG, run `uv run wfctl doctor` and `uv run wfctl arch check-accept` against the four sample records, and render the SVG in headless Chrome in light and dark mode with the command in `drawing-style.md`. The two PNGs are the PR evidence.
- `uv run wfctl doctor` on this repository prints no marker warning.

## Assumptions

- Pre-specify design context loaded from `design.md` in this branch's spec folder.
- The item's code goes in parentheses at its start, as in the issue's example. The parentheses keep the code apart from the description that follows it.
- An accepted record with codes and a mismatch stays quiet in `wfctl doctor`. No such record exists yet, `wfctl arch accept` refuses to create one or to sign off a redraw or amendment that makes one, and its author could only fix it with a superseding record.
- The marker's geometry, such as the circle's radius and where the label sits inside it, is a plan detail. The spec fixes only the shape and the color per response.
