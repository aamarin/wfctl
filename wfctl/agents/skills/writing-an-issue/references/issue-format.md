# The shared issue format

Use this format when the repository has no issue template of its own. A
repository's template always wins, and `SKILL.md` says where to look for one.

Write each section for a reader who has none of your context: a person
deciding whether to take the issue, or an agent starting it in a fresh session.
Keep a sentence only if removing it would change what that reader decides or
does. Size the issue so one fresh session can finish it, and split it when it
can't.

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

A Markdown table, mermaid, or ASCII drawing that adds information the prose
doesn't, sized to the issue. Pick its form with
[`choosing-a-drawing.md`](../../design-levels/references/choosing-a-drawing.md).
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
- [ ] `wfctl issue search "zzqx"` ends `search: none` and exits 0. Verified by `tests/test_tracker.py`.
```

Mark an item `Should` when the issue can close without it, and leave the rest
as must-haves.

## References

Links to the issues, PRs, records, and files the reader needs, each with a few
words on why it matters. Leave out anything the sections above already link.

## Changes since filing

This section is added only after filing, when a later comment changes the
issue's scope, a premise, its priority, or its dependencies. Each entry is one
dated line linking the comment that changed it, newest last:

```
## Changes since filing

2026-12-07: priority moved from freshness to cost (<link to the comment>).
```

A reader who opens only the body then sees the current direction. Add the
entry in the same step as the comment, and never to an issue you aren't
commenting on unless someone asks.
