# Research: Threat markers

## R-001 Where the check runs

- Decision: call the new module from `validate` in `wfctl/arch/_records.py`, in its own loop after the VR-007 label loop, and from `accept_blockers`.
- Rationale: `wfctl doctor` reads record findings from `validate` (`cli.py`, the `_arch.validate(...)` call), and every accept path reads `accept_blockers`, directly or through `accept_problems`. The failure-row rule (#495) already uses this pair: a warning in `validate` on proposed records and a blocker in `accept_blockers`.
- Alternatives considered: a separate doctor section, which would print the warning away from the record's other drawing warnings; and checking only in `wfctl arch accept`'s CLI function, which `check-accept`, `agent-accept`, and the design gate would then miss.

## R-002 Which drawings the markers come from

- Decision: `_svg_drawings(record)`, which returns every SVG drawing with no problem, across all kinds. The markers are the union of their labels (clarify Q4).
- Rationale: it's the list the sign-off code already reads. A fence drawing has no `<text>`, so leaving fences out gives FR-012's "no SVG" quiet case directly. A broken SVG has a problem and is left out, so the existing drawing warning reports it and the marker check adds nothing (FR-016). If a record has several SVG drawings and only one is broken, the others still supply markers, so the check skips the marker comparison whenever `_all_drawings` returns an SVG drawing with a problem (`data-model.md`).
- Alternatives considered: the VR-007 loop's own list, which includes fence drawings and would read fence labels as markers.

## R-003 How the lists are read

- Decision: find the `## Threat model` section and its `### Must keep catching`, `### Accepts`, and `### Must let through` subsections with `core.walk_markdown_lines`, skipping fenced lines. A heading matches when it starts with the expected text, ignoring case, at the expected level: `##` for the section and `###` for each list. So `## Threat model for the token` opens the section, and `### Must Keep Catching` opens its list. This is `_THREAT_MODEL_HEADING`'s prefix match, the same one the security reviewers' `git grep` uses, with case ignored. A case-sensitive match would read `## Threat Model` as no section, and a record with no section is quiet, so the check would turn off with nothing printed.
- A setext heading, an HTML heading, or a threat model at another level isn't read, so the check stays quiet on it. We accepted this because the security reviewers' `git grep` doesn't find those forms either, so the check and the reviewers agree on which records have a threat model. `has_threat_model(any_case=True)` reads every one of those forms, but only agent-accept uses it, to send any record that might have a threat model to a person. An item is a top-level line outside a fence, numbered or bulleted, and its code is read with `^(?:\d+[.)]|[-*+])\s+\(([A-Z]\d+)\)\s` (`data-model.md`). The code counts only when the letter is one of `STRIDEL` and the number has no leading zero.
- Rationale: `threat-model.md` quotes items inside fences, and `_section_bounds` already skips fences the same way. The module imports the walker from `wfctl.core` instead of `_section_bounds` from `_records`, since `_records` imports the new module and a call back would make an import cycle.
- Alternatives considered: reusing `_section_bounds`, which needs the cycle; and a markdown library, which adds a dependency the repo doesn't have.

## R-004 What a marker is

- Decision: a `<text>` element carrying the `threat-code` class. Its text is the marker's code, and the check compares it with the items whatever it holds, so a marker reading `I01` or `I1 token` is reported as matching no item.
- Rationale: FR-009. The first version read any label whose whole text matched `^[STRIDEL][1-9]\d*$`. CodeRabbit's review of #958 showed that a drawing naming its steps `S1` and `S2` had them read as markers, so the step `S1` stood in for the spoofing item `(S1)` whose marker was never drawn, and nothing warned. With the class, both mistakes are reported: a step label is only a label, and a marker missing its class leaves its item unmarked. `threat-code` is the class on the code's text, not one of the three color classes, so the check still doesn't compare color (FR-019). Renaming the class stops every drawn marker from counting, so `test_drawing_style_links.py` and the guide test in `test_arch_threat_codes.py` pin it.
- Alternatives considered: the code-shaped text, the first version, which let a step named like a code satisfy an item silently.

## R-005 Marker labels and the label warning

- Decision: the VR-007 label loop skips a label that's a marker only when it comes from an SVG drawing on a record with a threat model. Since R-004 changed, a marker is a label with the `threat-code` class, so a plain `S12` on the same drawing is warned about like any other label.
- Rationale: a matched marker's code is in its item's text, so it passes the label check anyway. An unmatched marker already gets "drawing marker ... has no item", and the label warning would report the same mistake twice. Markers are read only from SVG drawings, so a code-shaped label in a fence, or on a record with no threat model, is a step's or a store's name and keeps its warning. The code review of 7a32cd8 found the first version skipped every code-shaped label, on every record.
- Alternatives considered: skipping every code-shaped label, which silenced the warning for `S12` naming a step the prose never mentions.

## R-006 Message wording and the fix

- Decision: the module returns `Problem(problem, fix)` from `wfctl/arch/_drawing.py`. `validate` prints `problem` as a warning, and `accept_blockers` prints `problem: fix`, the same split a one-kind drawing problem uses.
- Rationale: an author reading `doctor` gets the short form, and a refused accept says what to do.
- Alternatives considered: a new result type, which would duplicate `Problem` field for field.

## R-007 A proposed record with a threat model must carry codes

- Decision: refuse a proposed record that has a threat model and an SVG drawing when none of its items carries a code (spec FR-022). Leave an accepted record with no codes and no markers alone.
- Rationale: the plan walkthrough found that deleting every code got a mismatched record past accept, since a record with no codes was quiet. The user's intent is that no mismatch gets through accept by any route. A proposed record's text isn't frozen, so its author can add the codes. An accepted record's text is frozen, so requiring codes on its redraw would force a superseding record for a drawing fix.
- Alternatives considered: keeping codes optional and documenting the bypass, which the user rejected; and requiring codes on every record that passes through accept, accepted ones included, which turns every redraw of an older record into a superseding record.
- Remaining case: an amendment to an accepted record that removes both its codes and its markers passes. The user re-accepts it in person, since a record with a threat model can't be agent-accepted, and the amendment shows in the PR diff.

## R-008 Who checks marker placement

- Decision: accept, its `--dry-run`, and `check-accept` print a note naming each SVG drawing and saying wfctl doesn't check placement (spec FR-023), and `threat-model.md` tells the author to show the rendered drawing when asking the user to accept (FR-024).
- Rationale: the plan walkthrough found that nothing put the drawing in front of the user, so a clean check read as "the drawing is right". The agent runs `check-accept` before asking for an accept, so the note reaches the conversation where the user decides. A record with a threat model can't be agent-accepted, so the user's own accept is the point a person sees it.
- Alternatives considered: a flag on accept, such as `--placement-checked`, which adds a typed confirmation that `prompt-approves-person-commands` removed from the person-only commands; and a step in the security review comparing each marker's flow with its item, which reviews code changes and doesn't run when a record is accepted on its own.
