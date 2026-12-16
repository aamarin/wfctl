# Finish the domain-modeling skill comparison

Contexts: design-method

## Status

This covers the first work package of #1096 and nothing after it. Auto-approve is on, so the brainstorm answered its own questions from the code and the tracker, and each answer below names its basis. The maintainer reviews the design at the PR and accepts the routing record.

## Problem Statement

An agent using `model-the-domain` can model a domain event, pick a sketch or skip one, and keep a model page current without inventing a rule. A maintainer can see what the skill carries from its two source books, what it leaves out, and why.

Today, the skill already covers most of what #464 found missing. Entity, Value Object, Specification, the four Aggregate rules, and the nine Context Map relationships are all in its references. Four gaps and one out-of-date record remain:

| #1096 asks about | What exists | Gap |
| --- | --- | --- |
| Domain events | One table row, "a business fact that has happened", and an `<events>` slot in the template | Nothing says when a fact earns an event, what it carries, or what happens when one arrives late or twice |
| Applicable visualizations | Five sketches, each described | Nothing says which sketch fits which question, or when to draw none |
| Human-readable and machine-consumable evidence | Evidence labels for people, and header lines that wfctl reads | Nothing lists which lines tools read, so an editor can break one without knowing |
| Model maintenance | A list of what reopens a model | Nothing says who updates an accepted page, when, or how the change is recorded. `domain/wfctl.md` made up its own `Amended` line |
| Intentional departures | `source-map.md` by chapter, and the routing record's Consequences | Complete, except that the record is still `proposed` and one of its claims is no longer true |

The original draft's files were never recovered. The comparison uses #464's text and gap table, PR #469, and the skill as it is now.

## Recommended Direction

Extend the files that already own each topic. No new file, pipeline step, gate, or check is added.

1. **Domain events go in `references/process.md` §4.** The text covers when to name an event, what it carries, and how a consumer handles a late, repeated, or out-of-order one. An event that crosses a context is a contract, so it belongs on the Context Map. Naming an event doesn't require a message broker or Event Sourcing.
2. **A short table in `references/visual-language.md` maps each question to a sketch.** It includes the case where prose or a table is enough, and no sketch is drawn.
3. **`references/evidence.md` lists the lines wfctl reads:** `State`, `Contexts`, and `Outside parties`. Everything else on the page is for people. A repository's own check can read more, and the page says so when one does.
4. **`references/evidence.md` says how to keep an accepted page current.** The change that alters a modeled term updates the page in the same PR. A context that is added, renamed, or removed needs the person's acceptance. The template gains an optional `Amended` line, matching what `domain/wfctl.md` already does.
5. **`references/source-map.md` is corrected to match,** so it stays the one place that lists coverage.
6. **The routing record keeps its decision.** It gets a `governs` field, an SVG drawing, and the out-of-date claim removed.

```
question about the model            file that answers it
─────────────────────────           ───────────────────────────────
is this an event?              ──►  process.md §4
which sketch, if any?          ──►  visual-language.md
which lines do tools read?     ──►  evidence.md
who updates the page, when?    ──►  evidence.md
what was left out, and why?    ──►  source-map.md + routing record
```

## Boundaries and Ownership

No boundary moves. `design-levels` still picks the level-2 method, and `model-the-domain` still decides whether a capability earns modeling. The record `level-2-routes-by-what-is-contested` covers this and governs `design-method`.

The record was on `main` before this branch, so the agent can't accept it. The maintainer accepts it with `wfctl arch accept level-2-routes-by-what-is-contested`, and the PR can't open until then.

## Software design decisions

No level-3 record. Each addition goes in the file that already owns its topic, so there was no structural choice to weigh.

## Key Assumptions to Validate

Checked:

- [x] `views/` is in `non_record_subtrees`, so the record's old claim was wrong (`wfctl/core/_paths.py`).
- [x] wfctl reads only the header lines above the first `##` heading, and only on a page whose `State` is exactly `accepted` (`wfctl/arch/_contexts.py`).
- [x] wfctl's own import check also reads the Context Map and tables on `domain/wfctl.md` (`.github/scripts/check_imports.py`).
- [x] An extra `Amended` header line doesn't affect the reader, since `domain/wfctl.md` already has one.

Still assumed:

- [ ] An agent follows the new text without drawing or writing more than before. The walkthrough on the installed skill tests this with one case that needs an event and one that needs nothing.

## MVP Scope

In: the six items above, tests that pin what a future edit could silently break, a release note, and a walkthrough on the installed skill.

Out: every later #1096 work package.

## Not Doing (and Why)

- **A comparison report under `scans/`.** `source-map.md` and the record already hold the two halves, and a third copy would drift.
- **A separate domain-events reference.** The guidance is about a dozen lines, and another file is another load for every tactical round.
- **Stable IDs and paired human and agent views.** #86 owns that idea, and #464 already gave it up.
- **A check that a model page is current.** #743, #470, and #1158 cover checks on this page.
- **Reconciling a page edited in two worktrees.** This is the domain knowledge lifecycle package.
- **Highlighted Core, Cohesive Mechanisms, and risk-based depth.** This is the distillation package.
- **Any claim about saved effort.** #873, #1038, and #1062 measure that.

## Variations set aside

The direction came from asking for the smallest version that closes the gaps. Four others were set aside: one merged reference file (it moves text that works), a machine-readable model file (#86), a worked example per construct (longer to load, with no shown need), and leaving the skill alone and fixing only the record (the four gaps stay open).

## Open Questions

None that block the spec. The maintainer's acceptance of the routing record is needed before the PR opens.
