# Data model: One pattern-selection skill for every language

The feature stores no data. These are the files an agent reads, and the rules
each one follows.

## Neutral core (`pattern-selection/SKILL.md`)

- Frontmatter: `name: pattern-selection`, and a description that names level 4,
  says it applies in any language, names no language, and keeps the "Not for"
  exclusions (FR-012, clarification 2).
- Sections, in order: the route table, Overview, When to Use, Authority, Writing
  down a departure, Pattern selection constraints, Red flags, Common
  rationalizations, Verification.
- Rules: the only file with a departure route (SC-004). Links each reference by
  relative path from the route table.

## Route table

- One row per reference: the language, and the link `references/<file>.md`.
- One last row for any other language, pointing at the core alone.
- Rule: every file under `references/` has a row, and every row's link
  resolves (C4).

## Language reference (`pattern-selection/references/<language>.md`)

- Opens with a title and a status paragraph. Python's says it's exercised on
  every change in wfctl. TypeScript's and C++'s say it's unvalidated, what
  counts as use, and that a later change naming that use removes the paragraph
  (FR-005, clarification 1).
- Then: what the language changes about each constraint it affects, its own red
  flags, and its sources.
- Rules: no `## Writing down a departure` section, no gate, no verdict (FR-006).
  `cpp.md` states its C++17 floor and marks each note that needs C++17.

## State

A reference has two states: unvalidated and validated. The only transition is
unvalidated to validated, made by a change that names the consuming
repository's decision. Python starts validated.
