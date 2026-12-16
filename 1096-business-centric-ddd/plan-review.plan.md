# Implementation Plan: Finish the domain-modeling skill comparison

**Branch**: `1096-business-centric-ddd` | **Date**: 2026-12-15 | **Spec**: [spec.md](spec.md)

## Summary

Five files under `wfctl/agents/skills/model-the-domain/` get the missing guidance, and the routing record is brought up to date. Tests are committed failing first, then the text. No wfctl code changes.

## Technical Context

**Language/Version**: Markdown skill text, and Python 3.11+ for the tests
**Primary Dependencies**: none added
**Storage**: N/A
**Testing**: `pytest` in a new `tests/test_model_the_domain_skill.py`, then a walkthrough on the installed skill
**Target Platform**: any repository that installs wfctl's skills
**Project Type**: CLI with packaged skills
**Performance Goals**: the skill's installed text grows by 100 lines or fewer (SC-003)
**Constraints**: no new reference file, step, gate, or required output (FR-011)
**Scale/Scope**: one skill, one record, one test module, one release note

No `research.md`, `data-model.md`, or `contracts/`: the spec leaves nothing to research, and the change adds no data or interface. The walkthrough cases below replace `quickstart.md`.

## Constitution Check

This repository has no constitution, so the gates come from `AGENTS.md` and the accepted records.

- [x] Validation plan exists: the tests, the walkthrough, and `wfctl verify` are named under Verification.
- [x] Complexity is justified: nothing is added beyond text in existing files.
- [x] Ownership is stated: no state or derived value is introduced. Each topic has one home, listed below.
- [x] A behavior change commits a failing test first (`testing-policy`).
- [x] wfctl's own skill is edited, not a derived one (`vendor-upstream-skills`).

## Project Structure

```text
wfctl/agents/skills/model-the-domain/
├── SKILL.md                        # one table cell
├── domain-model-template.md        # optional Amended line
└── references/
    ├── process.md                  # domain events, in §4
    ├── visual-language.md          # which sketch, if any
    ├── evidence.md                 # lines wfctl reads, keeping a page current
    └── source-map.md               # coverage rows
docs/architecture/
├── level-2-routes-by-what-is-contested.md
└── drawings/level-2-routes-by-what-is-contested-component.svg
tests/test_model_the_domain_skill.py
changes/1096.change.md
```

**Structure Decision**: Each addition goes in the file that already owns its topic.

## The text

### `process.md` §4, after the paragraph on transactions that span Aggregates

> ### When something else has to react
>
> Name a domain event when a fact in this model makes another Aggregate, another
> context, or a person act later. If nothing reacts to the fact, it's a state
> change, and it needs no event. A log line or an audit row isn't a domain event.
> The events in section 2 are facts in the story. The model keeps only the ones
> something reacts to.
>
> For each event, write:
>
> 1. A past-tense name in the language, such as `Booking confirmed`.
> 2. The identity of what it happened to, and when it happened.
> 3. The facts a consumer needs, as they were at that moment. A consumer that
>    asks back later can read newer state than the event describes.
> 4. Who consumes it, and what they do.
>
> Then ask what the consumer does when the event arrives late, twice, or out of
> order, and what happens if the change is saved and the event is lost. Each
> answer is a business rule or an open question, so the person who knows the
> domain decides it.
>
> An event that crosses a context is a contract. Answer section 3's relationship
> questions for that one crossing, and put the event on the Context Map.
>
> Naming an event doesn't require a message broker or Event Sourcing. If a
> quality such as latency or durability decides how it's delivered, that
> question goes to `architecture-design`.

### `process.md` §2, step 8

"Sketch the behavior and the boundaries" becomes "Sketch the behavior or the boundaries where a sketch answers a question. `visual-language.md` says which one."

### `visual-language.md`, at the end of "Every sketch answers a named question"

> Pick the sketch from the question, and draw the fewest that answer it:
>
> | The question | Draw |
> | --- | --- |
> | Where do meaning, authority, and translation change? | Context Map |
> | What happens, in what order, and what reacts to it? | Event timeline |
> | What must stay consistent together? | Aggregate and its invariants |
> | Which transitions are legal? | State diagram |
> | Which copy is authoritative, and which are derived? | Data flow |
> | What does one term mean, or what does one rule say? | nothing, since a sentence or a table answers it |

### `evidence.md`, after "What reopens a model"

> ## Keeping an accepted page current
>
> Update the page in the same PR as the change that makes it out of date:
>
> 1. If the change alters what a modeled term, rule, or relationship means, run
>    a round to decide the new meaning, as *What reopens a model* says. Once it's
>    decided, update the entries it affects. Then update `Last checked against the code`,
>    naming the part you checked.
> 2. If the change adds, renames, or removes a context or an outside party, ask
>    the person who knows the domain to accept it first. Then add an `Amended`
>    line with the date, what changed, and who accepted it. Records and branches
>    use these names, so list the records that still use an old one in the PR
>    body. wfctl can't place a record with an unknown name, so it prints that
>    record on every branch.
> 3. If the change alters none of these, or the repository has no domain page,
>    there's nothing to update.
>
> If the code contradicts the model and nobody decided that it should, reopen
> level 2 instead of editing the page to match.
>
> ## Which lines wfctl reads
>
> Most of the page is for people. wfctl reads three lines, and only above the
> first `##` heading:
>
> - `State`: only the exact value `accepted` counts. With any other value,
>   including `reflects accepted records`, wfctl ignores the page's names.
> - `Contexts`: the names that records and branches can use for a context.
> - `Outside parties`: the same, for a party outside the capability.
>
> `SKILL.md` gives the format a name has to follow.
>
> A repository's own checks can read more. If one does, say so on the page, next
> to the part it reads.

### `domain-model-template.md`, under the `Person who knows the domain` line

> Amended: <optional — date, what changed, and who accepted it>

### `SKILL.md`, the Explore row of the depth table

"one sketch" becomes "a sketch if one answers a question", so the table doesn't require a drawing the new guidance says to skip.

### `source-map.md`

1. Vernon 6, Domain Events: `process.md` §4 and `ddd-heuristics.md`. It carries when to name an event, what it records, and what a consumer does with late, repeated, out-of-order, or lost ones. Event Sourcing is a persistence technique and is left out.
2. Evans 15, Distillation: Highlighted Core, Cohesive Mechanisms, and Segregated Core aren't carried yet, and wfctl #1096 tracks them. Abstract Core is a whole-codebase move and is left out.
3. Vernon 4 and Evans 2 don't change.

### The routing record

Already edited and committed at `34ad7b0b`, with two follow-ups: Segregated Core is named as open too, and the claim that nothing reads the modeling document is corrected, since wfctl reads its header. The maintainer accepts it.

## Order of work

1. Commit the failing tests (C1 - C6).
2. Write the text, and see the tests pass.
3. Install the skills, and run the walkthrough with fresh agents that haven't read this plan.
4. Fix what the walkthrough shows, then write the release note.
5. `wfctl verify`, then the review groups once the orchestrator gives a slot.

## Verification

```bash
uv run pytest -q tests/test_model_the_domain_skill.py tests/test_skill_cross_references.py tests/test_record_placement.py
uv run wfctl install-skills && uv run wfctl doctor
wfctl arch check-accept level-2-routes-by-what-is-contested
uv run wfctl verify
```

The walkthrough gives each fresh agent the installed skill and one case, and no hint about what's being tested:

| Case | Expected |
| --- | --- |
| Confirming a booking makes billing issue an invoice later | a past-tense event, its facts, its consumer, late, repeated, out-of-order, and lost delivery, and a Context Map entry |
| A control in the same booking capability, which earns a Tactical round: a guest edits the note on an unconfirmed booking, and nothing reacts | the rule is modeled, with no domain event and no new sketch |
| A page where a term's decided meaning changes, a context is renamed and the person says yes, and a button label changes | the term and `Last checked against the code` updated, the rename asked about first and then written on an `Amended` line, and no page edit for the label |
| A repository with no domain page, and the same term change | no page is created for the maintenance rule |

## Complexity Tracking

None.
