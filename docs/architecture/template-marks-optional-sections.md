---
status: accepted
diagram: data-flow
governs: design-method, consumer-repo
---

# The PR template says which sections a change can leave out

## Decision

The repository's PR template says which of its sections a description can
leave out, and when. A section's comment block marks it with a line that starts
`Omit this section when`, followed by the condition. The `opening-a-change`
skill leaves a marked section out when its condition holds, and answers every
other section, writing N/A where there is nothing to say.

A template with no marker lines keeps the current behavior, so every section is
answered. The headings listed in `change_sections` are still checked by
`wfctl check-body`, so a marker on one of them has no effect on the check.

## Boundary

```mermaid
flowchart LR
    subgraph repo["consumer repository"]
        T["PR template<br/>sections, order,<br/>omit conditions"]
        C["wfctl.json<br/>change_sections"]
    end
    subgraph wfctl["wfctl"]
        S["opening-a-change<br/>writes the body"]
        K["check-body<br/>required sections"]
    end
    T -. "read before writing" .-> S
    C -. "read at check time" .-> K
    S --x|"its own section list"| T
```

The dotted arrows are files read later. The crossed edge is what the skill
never does: it carries no list of sections, so it can't override the
template's.

## Context

Currently, `opening-a-change` tells the agent to fill every section of the
template, writing "None" or "N/A" rather than deleting one, because a deleted
section reads as an answer. That rule fills a small change's description with
empty headings, which is the boilerplate #1109 asks to remove.

#1109 asks for the opposite default, so irrelevant sections are left out.
However, the sections a project needs are the project's choice, and the
skill can't tell a section the project wants answered every time from one it
only wants when it applies. The skill also never carries its own section list,
since a second copy of the template's sections falls behind without anyone
noticing.

## Direct baseline

Change one sentence in the skill: "Leave out a section you have nothing for,
unless `change_sections` lists it." The template stays as it is, and no
marker exists.

We didn't choose this because it applies to every template a project has, and
most of those were written for the current rule. An older wfctl template asks
"How Has This Been Tested?" with no condition, and under the baseline an agent
with nothing to say there drops it. As a result, the reviewer loses a section
the project chose to require, and only `change_sections` protects it, which
most projects never set.

## Owns truth

The repository's template decides which sections every change answers and
which ones depend on the change. The project wrote the template for its own
reviewers, and editing it is how the project changes the answer.

wfctl shouldn't decide this, since it would have to keep its own list of
sections, which is the copy the skill is forbidden to grow. `change_sections`
can't decide it either. It lists the sections a check refuses to let go empty,
which is a smaller set than the sections a reviewer expects to read.

## Considered

- A skill rule with no marker (the baseline). We didn't choose this because it
  changes how every existing template is read, without the project's consent.
- An `optional_sections` key in `wfctl.json`, beside `change_sections`. It is
  sound, and machine-readable. We didn't choose this because the condition is
  prose ("when the change adds no drawing-worthy structure"), and the person
  editing the template's section is the one who knows it. Splitting a section
  from its condition puts them in two files that drift apart.
- A marker in the heading itself, such as `## Before / After (optional)`. We
  didn't choose this because the heading is rendered in the PR, so the label
  ends up in every description.

## Consequences

The shipped template and this repository's template mark each section that
can be left out. A test checks that no heading in `change_sections` carries a
marker, since that marker would contradict the check.

An agent working in a repository seeded from an older wfctl template finds no
markers, so it answers every section, as it does now.

## Log

- 2026-12-09  proposed    — the level-2 gate for #1109
- 2026-12-09  accepted    — by the agent under auto-approve, with no person asked
