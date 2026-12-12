# Contract: the level-4 mechanism route

What an agent at level 4 can rely on, and the test that holds each promise.

| Promise | Held by |
| --- | --- |
| `design-levels` §4 names `.agents/skills/pattern-selection` in every language | C1 |
| No shipped file names `python-pattern-selection` | C2 |
| `Skill(pattern-selection)` resolves on the Claude layer, and `/pattern-selection` isn't shadowed there | C3 |
| The route table links each reference, each link resolves, and a row covers a language with no reference | C4 |
| TypeScript and C++ references say they're unvalidated before any advice | C5 |
| The departure route is in the core only | C6 |
| `design-passes` step 5 names `.agents/skills/pattern-selection` | C7 |
| The description names level 4, keeps the "Not for" exclusions, and names no language | C12 |

Command wrapper: `/pattern-selection`, with `disable-model-invocation: true` like
the old one, pointing at `.agents/skills/pattern-selection/SKILL.md`.

Not promised: that the TypeScript or C++ advice is right. Each reference says so
at the top until a consuming repository uses it.
