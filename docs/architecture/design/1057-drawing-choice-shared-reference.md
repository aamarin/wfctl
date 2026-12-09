---
status: proposed
governs: design-method, evidence-and-derivation
---

# Issues and PRs pick a drawing from one shared reference

## Context

#1057 asks the issue skill to share drawing guidance with `opening-a-change` rather than keep a second version. It also asks to keep the guidance on which drawing to pick separate from the instructions for rendering it, so issue and PR authors can both use it.

Today the guidance on which drawing to pick is a section of the PR skill, "Choosing a drawing". The section mixes general rules, such as drawing when the reader has to hold a set, a count, or a branch in mind, with rules that only make sense in a PR body, such as Before / After reading `N/A` for a change that only rewords text. How to draw an SVG is already one shared file, `design-levels/references/drawing-style.md`, which four skills link instead of copying.

## Verified

- `wfctl/agents/skills/opening-a-change/SKILL.md:374` opens `## Choosing a drawing`, a 51-line section. Its general rules cover when to draw, the form-selection table, "Tabular content goes in a table", and enumerating real states. Its PR-only rules cover Before / After and the What, Why, and Impact sections.
- Five places cite the section by name: the drawing rule's docstring and its finding text in `wfctl/_shape.py:75` and `:104`, the `check-body` help text in `wfctl/cli.py:9933`, the PR template comment in `wfctl/agents/configs/github/.github/pull_request_template.md:64`, and the tests `tests/test_shape.py:78-96` and `tests/test_skill_cross_references.py:66`.
- `wfctl/agents/skills/design-levels/references/drawing-style.md` opens: "This file is the one set of rules for drawing an SVG that a record, a design record, or an architecture view links ... none of them keeps a copy."

## Assumed

- The general rules read correctly outside a PR. If a rule turns out to depend on a PR's sections, it stays in `opening-a-change` instead of moving. Writing the shared file will show this.
- A repository that installed the PR template before this change keeps the old pointer until `install-skills` refreshes it. That pointer still leads to `opening-a-change`, which links the shared file, so the reader still reaches the rules.

## Direct baseline

The issue skill links to `opening-a-change`'s "Choosing a drawing" section, and nothing moves. No citation changes, and the guidance keeps one owner.

## Decision

The general rules move to `wfctl/agents/skills/design-levels/references/choosing-a-drawing.md`, beside `drawing-style.md`. One file says which drawing to pick, and the other says how to render an SVG. `opening-a-change` keeps a short "Choosing a drawing" section holding its PR-only rules and a link to the shared file. `writing-an-issue` links the shared file and adds its own issue-only rules, such as recording a reason when an issue has no drawing. The five citations name the shared file.

## Diagram

```
               baseline                                   decision

stable                                               ┌─────────────────────────┐
                                                     │ choosing-a-drawing.md   │
                                                     │ (new)                   │
                                                     └─────────────────────────┘
                                                      ▲ links   ▲ links   ▲ cites
═══ skills share references through design-levels ═══╪═════════╪═════════╪══════
                                                      │         │         │
volatile  ┌──────────────────┐  links  ┌──────────┐ ┌──────────┐ ┌───────┐ ┌──────────┐
          │ opening-a-change │◄────────│ issue    │ │ opening- │ │ issue │ │ _shape,  │
          │ (general + PR)   │◄─┐      │ skill    │ │ a-change │ │ skill │ │ template │
          └──────────────────┘  │      └──────────┘ │ (PR only)│ └───────┘ │ tests    │
                                └─cites─┐           └──────────┘           └──────────┘
                                 ┌──────┴───┐
                                 │ _shape,  │
                                 │ template │
                                 │ tests    │
                                 └──────────┘
```

The two graphs differ by one file and by where the arrows point. In the baseline, the issue skill and the five citations depend on the PR skill, so an edit to a PR-only rule sits in the file every issue writer reads. In the decision, all three depend on the shared file above the line, and the PR skill keeps only what a PR needs. The change the decision is built to absorb is a new rule about choosing a drawing. It lands in one file in both graphs, but in the baseline the issue skill also picks up every PR-only edit.

## Considered

- **The issue skill links into `opening-a-change` (the direct baseline).** No citation changes. We didn't choose it because an agent writing an issue would read rules that only apply to a PR body, such as Before / After reading `N/A`, and the PR skill would stay the owner of guidance it no longer uses alone.
- **The issue skill keeps its own copy.** #1057 rules this out, since two versions drift apart.
- **A separate skill for drawings.** A skill loads on its own trigger, and picking a drawing is a step inside writing a PR or an issue, not a task an agent starts. A reference file is how `drawing-style.md` is already shared.

## Consequences

- One edit changes how both issues and PRs pick a drawing.
- The five citations and two tests change in this branch, and a repository's installed PR template carries the old pointer until `install-skills` refreshes it.
- `design-levels/references/` now holds two shared drawing files, so a reader has to know which one answers which question. Each file's opening line says so.

## Verification

- `tests/test_shape.py` and `tests/test_skill_cross_references.py` assert the new file exists, holds the rule `_shape.py` quotes, and is linked from both skills.
- Drafting a real issue with the skill, as #1057's definition of done asks, shows whether the shared rules read correctly outside a PR.

## Log

- 2026-12-08  proposed  — #1057: level 3 of the issue skill's design, approved in conversation
