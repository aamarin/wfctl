# One pattern-selection skill for every language
Contexts: design-method

## Problem Statement

An implementer in any language reaches level 4 and gets a mechanism catalog
before writing the code. The catalog names the cheaper shape for each choice,
and a departure from it gets written down, whatever the language.

Today only Python gets that. `design-levels` §4 sends a Python implementer to
`python-pattern-selection`, and every other language gets `clean-code` and then
two checks that run after the code exists. Because the departure route lives
only in the Python skill, a TypeScript or C++ change has no way to write an
implementation note at all (#416, and its comment).

## Recommended Direction

Rename `python-pattern-selection` to `pattern-selection` and split it in two:

1. `SKILL.md` holds the neutral core: Overview, When to Use, Authority, Writing
   down a departure, the 13 constraints phrased for any language, the neutral
   red flags, Common rationalizations, and Verification. It opens with a route
   table keyed on the language of the file being edited, the way `clean-code`
   opens with one keyed on the unit of work.
2. `references/python.md`, `references/typescript.md`, and `references/cpp.md`
   hold what each language changes. That means which constraints its language
   features make cheaper or costlier, its own red flags, and its sources.

The user chose this shape over a skill per language, and chose Python,
TypeScript, and C++17 and later as the first three references (2026-12-06). The
TypeScript and C++ references ship marked unvalidated, since no repository that
uses wfctl has made a real decision with them yet.

Most of the Python skill isn't Python. Its Authority section, its departure
route, and 11 of its 13 constraints hold in any language. Only the callable and
named-argument constraints rest on Python features, plus two red flags,
`pickle` and "Pythonic". So the split moves very little text, and every
language gets the departure route.

## Level 1: what an implementer sees

| State | Before | After |
|---|---|---|
| Python file, level 4 | `python-pattern-selection` | `pattern-selection`, then `references/python.md` |
| TypeScript file | `clean-code`, then `wfctl verify` and `code-review` | `pattern-selection`, then `references/typescript.md`, which says at the top that it's unvalidated |
| C++17 or later | same as TypeScript | `pattern-selection`, then `references/cpp.md`, unvalidated |
| C++ older than 17 | same as TypeScript | `references/cpp.md` says which of its notes need C++17 and that the core still applies |
| Go, Rust, or any language with no reference | same as TypeScript | `pattern-selection` core alone, and the route table says so in its last row |
| A repository with several languages | Python files only | the agent picks the reference by the file it's editing, so a Vue file and a shell script each get their own row |
| A departure in any language | Python only: commit message or `<arch-root>/implementation/` | the same route in every language, stated once in the core |
| A repository that installed the old skill | `/python-pattern-selection` works | `install-skills --prune` removes the old name, and `/pattern-selection` replaces it |
| `design-levels` §4 | a Python paragraph and the sentence "There is no equivalent pattern-selection skill for another language yet" | one route, `pattern-selection`, in every language, beside `clean-code` |

Each row has a level-3 consequence. The route table is the selector, so it
needs a row per reference and a row for "no reference". The unvalidated note is
the first line of each new reference, so the agent reads it before the advice.
§4's route is pinned by a test that reads the route rather than the prose.

`python-package-layout` stays as it is. It covers how a Python package presents
itself, and nothing in #416 asks for a package-layout skill in another
language.

## Boundaries and Ownership

The level-2 answer is a proposed record,
`docs/architecture/pattern-selection-routes-by-language.md`. It supersedes
`level-4-owns-pattern-selection.md`, so the agent can't accept it, and it waits
for the user's accept.

1. The implementing agent picks which language reference to read, from the file
   it's editing. The description match can't, since a description doesn't know
   the repository's language. `install-skills` shouldn't, since a repository has
   several languages and a declaration in `wfctl.json` would be per repository,
   not per file.
2. The neutral core decides what the cheaper shape is and where a departure
   gets written. A reference adds the reasons a shape is cheaper or costlier in
   its language, and adds no gate, verdict, or second departure route.
3. `design-levels` keeps every gate. The skill creates no verdict vocabulary and
   routes to neither record skill.

## Level 3: claims checked and assumed

Checked against the code:

1. `_MIRRORED_SKILLS` in `wfctl/cli.py` names `python-pattern-selection`, and
   the comments on `clean-code` and `python-package-layout` point at it by name.
   All three move to the new name.
2. `tests/test_install_skills.py` pins the mirrored set in
   `_SUPPRESSED_ON_A_MIRRORING_LAYER`, and `tests/test_skill_cross_references.py`
   reads §3 and §4 of `design-levels` for the skills they name. Neither test
   names `python-pattern-selection` in §4 today, which is the gap the "no
   equivalent" sentence fell into.
3. `.gitignore` carries `.bob/skills/python-pattern-selection` and
   `.bob/commands/python-pattern-selection.md`. Both get renamed.
4. Four skills name the old path: `design-levels` (four places), `design-passes`
   step 5, `python-package-layout`, and `model-the-domain/references/source-map.md`.
   The command wrapper `wfctl/agents/commands/python-pattern-selection.md` is
   renamed too.
5. `install-skills --prune` deletes a path it recorded and no longer ships, and
   `_scan_owns` covers a mirror copy left in `.claude/skills/`. That's how a
   consuming repository loses the old name.
6. Accepted records and `docs/references/README.md` name
   `python-pattern-selection` as history. Accepted records aren't edited, so
   they stay. The research index gets a line saying the skill was renamed.

Assumed, and checked during implementation:

1. A prune in a scratch repository removes both `.agents/skills/python-pattern-selection`
   and its `.claude/skills/` mirror. Checked by running it.
2. The 11 neutral constraints read correctly with the Python wording removed.
   Checked by reading the rewritten core against each of the three references.
3. The C++ and TypeScript references cite no source that isn't on hand. No copy
   of Iglberger's *C++ Software Design* or of a TypeScript text is in this
   environment, so those references state language facts and cite no page or
   guideline number.

## Software design decisions

No level-3 record. The skill takes the shape `clean-code` already uses, and the
one real choice is the level-2 record above. The claim is recorded for
`design-method` with `wfctl step none brainstorm.software-design`.

## Key Assumptions to Validate

- [ ] An agent writing TypeScript in a consuming repository reaches
      `pattern-selection` and its TypeScript reference. Validated when a
      repository such as pfms uses it on a real decision, which is the event
      that removes the unvalidated note.
- [ ] The route table selects by language without a description per language.
      Tested by exercising the installed skill on a Python change here.
- [ ] Nothing still names `python-pattern-selection` as a live route. Tested by
      the cross-reference suite and a grep over `wfctl/agents/`.

## MVP Scope

In:

1. `wfctl/agents/skills/pattern-selection/` with `SKILL.md` and three
   references.
2. The renamed command wrapper, mirror entry, test pins, and `.gitignore`
   entries.
3. `design-levels` §4, its level-4 gate row, and its "Where the levels land"
   bullet naming one route in every language.
4. The other three skills pointing at the new path.
5. A route test for §4 that reads `pattern-selection` in the section.
6. A release note. The rename changes a skill name existing users rely on, so
   the note is `changes/416.change.md`, not an addition.

Out:

1. A package-layout skill for any language other than Python.
2. References for languages beyond the three the user named.
3. Language detection in `install-skills`.

## Not Doing (and Why)

- A skill per language, because each copies the core and lengthens §4 for every
  reader (the record's Considered section).
- An alias left at `python-pattern-selection`, because a second skill matching
  every Python change is the double load the record rejects. The release note
  names the new command.
- Editing the domain page's fact 11, which records this gap. The domain page is
  `model-the-domain`'s to update, and the fact stays true for the date it was
  checked.

## Open Questions

None blocking. The user accepts the record before the PR opens.
