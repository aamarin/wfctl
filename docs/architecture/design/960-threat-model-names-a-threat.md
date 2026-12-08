---
status: proposed
governs: architecture-records
---

# A threat model has to name at least one threat

## Context

A proposed record can carry a `## Threat model` section with all three lists
empty, and `wfctl arch accept` accepts it with no warning. The threat-code check
from #947 is the only code that reads the lists, and it compares item codes
with drawing markers. With no items, it has nothing to compare and reports
nothing.

#960 proposed refusing a proposed record with nothing under `Must keep
catching`. That conflicts with the threat model guide, which says that a change
that removes a control leaves `Must keep catching` empty. A record that removes
a control would then be refused every time.

The `security-change-needs-threat-model` record says a threat model names the
forms the control must keep catching and what it accepts. Accepted records
can't be edited, so the check reads proposed records only, the same as the
threat-code check.

## Verified

- `wfctl/arch/_threat_codes.py`: `problems` returns `[]` when the record links
  no SVG drawing, so a rule placed inside it would skip every record drawn as a
  fenced block or not drawn at all.
- `wfctl/arch/_threat_codes.py`: `readings` returns every item under the
  three list headings, with the heading it sits under, whether or not the item
  has a code. It returns them once for each of the two ways #975 reads a
  record, and a check reports what either reading finds.
- `wfctl/agents/skills/architecture-decisions/references/threat-model.md`: "A
  change that removes a control leaves this list empty and says so."
- Every record in `docs/architecture/` with a threat model lists at least 5
  items under `Must keep catching`, so no record in this repository starts
  failing.

## Assumed

- A control that is removed gave up at least one form it used to catch. If a
  removal can give up nothing, it needs no threat model, and this rule doesn't
  reach it.

## Direct baseline

Refuse a proposed threat model with no items under `Must keep catching`, as
#960 proposed, and add the check inside `problems` beside the code checks.

## Decision

The check refuses a proposed threat model only when `Must keep catching` and
`Accepts` are both empty, since that record names no threat at all. A record
that removes a control lists the forms it no longer catches under `Accepts`,
and the threat model guide says so. `Must let through` doesn't count, since its
items are ordinary work, not threats. An item whose only text is a marker or an
HTML comment, such as a lone `1.`, doesn't count either, since it names no
form. A nested list under the marker counts as the item's text.

The check is its own function in `_threat_codes.py`, beside `readings`, and
runs whether or not the record has a drawing. `validate` reports it as a
`wfctl doctor` warning, and `accept_blockers` refuses for it, both on proposed
records only.

## Diagram

```
          baseline                              decision

  validate      accept_blockers         validate      accept_blockers
      │               │                   │   │          │   │
      └──────┬────────┘                   │   └────┬─────┘   │
             ▼                            │        ▼         │
        problems ── no SVG? stop          │   problems       │
             │                            │        │         │
             ▼                            └───┐    ▼    ┌────┘
        readings                              ▼  readings  ▼
                                       names_no_threat (new)
```

The decision adds one function and two calls. In the baseline, the empty-list
rule sits behind the SVG check, so a record with a fenced drawing or no
drawing is never checked. In the decision, the rule reads the lists directly,
and the SVG check gates only the code and marker comparisons.

## Considered

- Refuse an empty `Must keep catching`, as #960 proposed. We didn't choose this
  because it refuses every record that removes a control, which the threat
  model guide allows.
- Refuse an empty `Must keep catching` unless the record says it removes a
  control. We didn't choose this because wfctl would need a new marker to read
  in the record, which is a new convention for one case that `Accepts` already
  covers.

## Consequences

A record that names no threat can't be accepted, whether or not it has a
drawing. A record that removes a control has to list what it gave up under
`Accepts`, which the guide now asks for. A threat model with only `Accepts`
items passes, so the check doesn't catch a record that should have listed
forms under `Must keep catching` and put them all under `Accepts`. The user
reading the record before accepting it remains the check for that.

## Verification

Tests in `tests/test_arch_threat_codes.py` cover a proposed record with both
lists empty (warned and refused), one whose only items are markers with no text
(warned and refused), one with only `Accepts` items (passes), one with no
drawing (still refused), and an accepted record with both lists empty (not
reported). A test there also runs `wfctl arch check-accept` on a record that
names no threat and checks that it exits 1.

## Log

- 2026-12-05  proposed  — #960's proposed rule conflicted with the threat model guide's removal case, and the user chose to require at least one item in `Must keep catching` or `Accepts`.
