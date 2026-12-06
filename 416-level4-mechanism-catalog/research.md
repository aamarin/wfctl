# Research: One pattern-selection skill for every language

Technical Context had no open questions. These entries record the decisions
Phase 1 is written against.

## R1. How the old skill's content splits

- Decision: the core keeps all 13 constraints, reworded where the wording named
  Python. The second constraint becomes "Prefer direct construction before
  Factory or Builder machinery", and each reference says what replaces a
  Builder in its language. The red flag "'Pythonic' is used as a substitute for
  a trade-off" becomes "the language's idiom is used as a substitute for a
  trade-off" in the core, and `references/python.md` keeps the Pythonic wording
  and its paragraph. `pickle` moves to `references/python.md`. The two source
  paragraphs move to `references/python.md`, and the core says the constraints'
  sources are there.
- Rationale: FR-007 requires every item to land in the core or the Python
  reference, and SC-003 counts them. Keeping all 13 constraints in the core
  means every language reads the same list, and a reference only comments on
  it.
- Alternatives considered: moving the first two constraints into
  `references/python.md` entirely. We didn't choose it because "a function
  before a Strategy hierarchy" holds in TypeScript and C++ too, and removing it
  from the core would leave those languages without it.

## R2. What the route table keys on

- Decision: the language of the file being edited, with a note for a file that
  embeds one language in another (a Vue single-file component's `<script
  lang="ts">` reads the TypeScript reference). The last row is "any other
  language: the core alone".
- Rationale: record, Owns truth; spec edge cases.
- Alternatives considered: keying on the repository's main language. We didn't
  choose it because pfms and wfctl both mix languages.

## R3. What the TypeScript and C++ references can cite

- Decision: they cite no page or guideline number. Each says its notes come
  from the language's own features and names no source as checked. The C++
  reference names Iglberger's *C++ Software Design* as further reading, since
  `docs/references/README.md` already cites it for the design levels.
- Rationale: no copy of either source is available in this environment, and a
  citation that wasn't checked is a claim the reader can't trust.
- Alternatives considered: citing guideline numbers from memory. We didn't
  choose it because a wrong number is worse than none.

## R4. How a consuming repository loses the old name

- Decision: no code change. `install-skills --prune` deletes a recorded path
  wfctl no longer ships, and `_scan_owns` covers the Claude mirror copy.
  Walkthrough C8 confirms it.
- Rationale: `wfctl/cli.py`, the prune scan and `_scan_owns`.
- Alternatives considered: shipping a stub `python-pattern-selection` that
  points at the new skill. We didn't choose it because a stub matching every
  Python change is the double load the record rejects.

## R5. The release note category

- Decision: `changes/416.change.md`, not `416.addition.md` as the handoff
  suggested.
- Rationale: AGENTS.md says `change` is for something an existing user relies
  on that behaves differently, and the old command's name goes away.
- Alternatives considered: `addition`, since the TypeScript and C++ references
  are new. The note mentions them, but the category follows what a user of the
  old name notices first.
