# The shared issue format

Use this format when the repository has no issue template of its own. A
repository's template always wins, and `SKILL.md` says where to look for one.

Write each section for a reader who has none of your context: a person
deciding whether to take the issue, or an agent starting it in a fresh session.
Keep a sentence only if removing it would change what that reader decides or
does. An issue covers one verifiable outcome, so its acceptance criteria all
check the same result. Findings that share a root cause belong in one issue.

The seven sections come in this order, each as a `##` heading. A section with
nothing to say keeps its heading and says why in one line.

## Goal

One or two sentences on what is true once the issue is done, in the present
tense, as if it already were. Name who notices, such as the user running a
command or the agent reading a skill.

## Context

What happens today and why it matters, starting from what goes wrong. Name the
command, file, or issue where the reader can see it, and the cost in practical
terms. Leave out how you found it, unless the reader needs that to reproduce
it.

## Visualization

A drawing that adds information the prose doesn't, sized to the issue. Pick
its form with
[`choosing-a-drawing.md`](../../design-levels/references/choosing-a-drawing.md).
SVG is the preferred format, drawn by
[`drawing-style.md`](../../design-levels/references/drawing-style.md). An SVG
already committed and pushed is linked by its commit URL. A new SVG is
referenced in the body as `![<alt text>](<file>)` and uploaded with
`wfctl issue create --attach <file> --alt "<alt text>"`, as the skill's
drawing rule describes.

A one-line fix gets one small drawing or none. When there's none, write one
line giving the reason:

```
No drawing: a one-word copy fix, and a drawing would repeat the title.
```

## Scope

What the issue covers and what it doesn't, as two short lists. End with its
dependencies: the issues or PRs that must land first, and the ones waiting on
this one, each as a link. A research issue opens this section with the line its
type file gives.

## Decisions and constraints

What is already decided, and the limits the work stays inside. Mark each premise
the issue rests on, one per line, either as checked, with where you checked it
and when, or as assumed, with what would show it's wrong:

```
Verified: `list` returns at most 20 issues (github.json, 2026-12-08).
Assumed: Jira's search accepts free text. Not checked; a Jira search returning nothing for a known title would show it's wrong.
```

Name who decides each open choice, such as the maintainer or the user.

## Acceptance criteria

A checklist of what must be true for the issue to close. Each item states one
observable outcome and ends with how it's verified, such as a test, a command
and its expected output, or a walkthrough someone runs:

```
- [ ] When nothing matches, `wfctl issue search 'budget cents'` exits 0 and its last line is `search: none for "budget cents"`. Verified by `tests/test_tracker.py::test_search_sends_words_on_several_lines_as_one_line`.
```

Mark an item `Should` when the issue can close without it, and leave the rest
as must-haves.

## References

Links to the issues, PRs, records, and files the reader needs, each with a few
words on why it matters. Leave out anything the sections above already link.

## Changes since filing

This section is added only after filing, when a decision recorded in a later
comment changes the issue's scope, a premise, its priority, its dependencies,
or its acceptance criteria.

First rewrite each section the decision changes, such as Scope or the
acceptance criteria, so the body states only the current direction. A dropped
criterion is removed, not left open beside its replacement. Then add one dated
line here that says what changed and links the comment, newest last:

```
## Changes since filing

2026-12-07: priority moved from freshness to cost; criterion 3 dropped (<link to the comment>).
```

A reader who opens only the body sees the current direction, and this section
keeps the history. Add the entry in the same step as the comment, and never to
an issue you aren't commenting on unless someone asks.
