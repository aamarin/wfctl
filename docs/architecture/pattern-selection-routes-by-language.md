---
status: accepted
diagram: data-flow
governs: design-method
supersedes: level-4-owns-pattern-selection
---

# One pattern-selection skill serves every language

## Decision

Level 4 picks a mechanism with one skill, `pattern-selection`, in every
language. The skill's neutral core holds the method, the constraints, and the
departure route. A reference per language, such as `references/python.md`,
holds only what that language changes about them. The implementing agent picks
the reference from the route table in the skill, by the language of the file
being edited, and reads it beside the core. If the language has no reference,
the agent reads the core alone.

The skill ships three references: Python, TypeScript, and C++17 and later. The
TypeScript and C++ references say at the top that no consuming repository has
used them yet, and what would count as using them.

## Boundary

![One pattern-selection skill serves every language, and the implementing agent picks the reference.](drawings/pattern-selection-routes-by-language-data-flow.svg)

The dotted arrows are files the agent reads. The red edge is the claim the
skill refuses: `install-skills` in wfctl never picks the language, so every
repository installs the whole skill with all three references.

## Context

Previously, `level-4-owns-pattern-selection.md` placed pattern selection at
level 4 and gave it to a Python skill, `python-pattern-selection`. Currently, an
implementer in any other language reaches level 4, reads `clean-code` for how
the code reads, and then meets only `wfctl verify` and `code-review`, which both
run after the code exists. That record's reason for level 4 was about timing,
not Python: the mechanism is chosen before any check runs, so guidance that
arrives at review time arrives as rework.

The gap is also missing records. A departure from a constraint is the only
level-4 choice that gets written down, either in the commit message or under
`<arch-root>/implementation/`. `python-pattern-selection` is the only skill that
names that route. In a TypeScript or C++ change there is no constraint to depart
from, so no implementation note can be written, and an empty `implementation/`
folder looks the same as a change that needed none. A TypeScript session in a
consuming repository asked why nothing was written, which is how this surfaced
(#416).

Most of `python-pattern-selection` isn't about Python. Its Authority section,
its departure route, and 11 of its 13 constraints apply in any language, such as
an explicit call before a message bus, or ordinary query code before CQRS. Only
two constraints rest on Python features: first-class functions make a callable
a Strategy, and named arguments replace a Builder. Two red flags are Python's
too, `pickle` and "Pythonic". The domain page already records that pattern
selection is meant to be language agnostic, with the Python catalog as one
reference for it.

## Direct baseline

Keep `python-pattern-selection` as it is, and rewrite the sentence in
`design-levels` §4 that says no other language has a pattern-selection skill
yet, so it names what a non-Python implementer reads instead: `clean-code`, then
the two checks. No skill moves, no reference is written, and §4 stays the same
length. Every other language keeps no mechanism guidance and no route to an
implementation note.

## Owns truth

The implementing agent decides which language reference to read, from the file
it's editing. It's the only party that knows that file's language at the moment
the mechanism is chosen.

The host's description match can't decide it. A skill description is matched
against what the agent is doing, not against the repository's language, so a
per-language description either fires on any mention of the language or doesn't
fire at all.

`install-skills` shouldn't decide it either. It runs once per repository, and a
repository has more than one language. pfms is a Vue and TypeScript app with
shell scripts, and wfctl is Python with shell scripts. Installing one language's
reference would leave the other files with none. A language declaration in
`wfctl.json` has the same problem, since it's per repository and not per file,
and nothing writes one today.

The neutral core decides what the cheaper shape is and where a departure gets
written. A reference adds the reasons a shape is cheaper or costlier in its
language. A reference shouldn't add a gate, a verdict, or a second departure
route, because then a departure in one language would land somewhere different
from the same departure in another.

## Considered

- **A skill per language, such as `typescript-pattern-selection` beside the
  Python one.** This extends what #370 built for Python, and it works. We
  didn't choose it because each new skill copies the Authority section, the
  departure route, and the 11 neutral constraints, and the copies drift. Each one also adds a
  paragraph to `design-levels` §4, which every level-4 pass reads whatever its
  language. A language with no skill still gets no departure route.
- **A neutral skill for other languages, keeping `python-pattern-selection`.**
  This avoids renaming a skill that consuming repositories already have. We
  didn't choose it because the two skills would carry the same method, both
  would match a Python change, and an agent that loads both reads the same
  constraints twice.
- **`install-skills` installs only the references the repository's languages
  need.** This keeps the installed tree smaller. We didn't choose it because
  wfctl would need to detect languages, which is a new heuristic that's wrong
  for any repository with an unusual layout. The references are a few hundred
  lines of markdown, so the saving is small.
- **The direct baseline.** It costs nothing. We didn't choose it because the
  argument for level 4 holds in every language, and the baseline leaves the
  departure route Python-only.

## Consequences

The skill keeps the three limits `level-4-owns-pattern-selection.md` set, now
for every language:

1. It creates no verdict vocabulary. `design-levels` owns the gates.
2. It runs no second design loop and has no exit that leaves no artifact.
3. It routes to neither `architecture-decisions` nor
   `software-design-decisions`. It informs a choice, and nothing more.

Its description still sits inside the exclusion `architecture-design` already
draws, "local pattern selection".

`python-pattern-selection` is renamed to `pattern-selection`. A consuming
repository loses the old name the next time it runs `install-skills --prune`
with the same `--agent` it installed, or the `Remove the recorded one(s)` line
`wfctl doctor` prints, and its `/python-pattern-selection` command becomes
`/pattern-selection`.
The renamed skill stays wfctl's own, for the reason `vendor-upstream-skills`
gives for the old name, and the TypeScript and C++ references were written here
with no upstream source, so neither needs a row in `NOTICES.md`.

`design-levels` §4 names one route in every language. A test reads the route
rather than the prose, since the old "no equivalent skill yet" sentence became
false twice without any test noticing.

A new language reference is added when a consuming repository makes a real
decision in that language. It covers that language's own pressures, not a
translation of Python's. TypeScript and C++ ship before any such decision
because the user asked for them, and each one says so at the top until a
consuming repository has used it.

## Log

- 2026-12-06  proposed    — #416. The user chose one skill with a reference per
  language over a skill per language, and chose Python, TypeScript, and C++17 and
  later for the first references.
- 2026-12-06  accepted    — approved at the permission prompt · drawing drawings/pattern-selection-routes-by-language-data-flow.svg sha256:486bdd6a4c1f
