# Implementation Plan: One pattern-selection skill for every language

**Branch**: `416-level4-mechanism-catalog` | **Date**: 2026-12-06 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `spec.md` in this folder

## Summary

`python-pattern-selection` becomes `pattern-selection`, a skill whose core
applies in any language, with three references beside it: Python, TypeScript,
and C++17 and later. The core keeps the method, the 13 constraints in
language-neutral wording, the neutral red flags, and the one departure route.
Each reference holds only what its language changes. `design-levels` §4 names
one route in every language, and every other place that named the old skill
names the new one. The rename reaches consuming repositories through
`install-skills --prune`.

The change is almost all markdown under `wfctl/agents/`. The only Python is
one entry in `_MIRRORED_SKILLS` and its comments in `wfctl/cli.py`, and the
tests that pin it.

## Technical Context

**Language/Version**: Python 3.11+ for the one code change and the tests; the
skill itself is markdown
**Primary Dependencies**: none new
**Storage**: N/A
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run
mypy`; new tests in `tests/test_skill_cross_references.py`; the mirror pin in
`tests/test_install_skills.py`; three walkthroughs (install upgrade, `git
check-ignore`, the installed skill on a Python choice) and one review
**Target Platform**: every agent host wfctl installs into (Claude Code, Bob
Shell, and the base `.agents/` layer)
**Project Type**: CLI with bundled skills
**Performance Goals**: N/A. The route table keeps the cost of loading the skill
to the core plus one reference.
**Constraints**: the level-2 record `pattern-selection-routes-by-language`
(proposed, supersedes `level-4-owns-pattern-selection`); edits to
`design-levels` stay in the level-4 rows and §4, away from the level-2 section
#150 changes; minimal-complexity bias
**Scale/Scope**: 1 skill renamed with 3 new references, 4 skills edited, 1
command wrapper renamed, 1 Python constant, 2 test files, `.gitignore`, the
research index, and a release note

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

This repository has no `.specify/memory/constitution.md`. The gates below come
from `AGENTS.md` (Definition of done, Testing conventions, Releasing) and the
accepted `testing-policy`, and Complexity Tracking records that substitution.

- [x] Validation plan exists: `uv run pytest -q`, `uv run ruff check wfctl/
      tests/`, `uv run mypy`, the new cross-reference tests, the mirror pin, the
      three walkthroughs, and one full `wfctl verify` are named in
      `test-plan.md` and quickstart.md.
- [x] Complexity is justified: no new abstraction, infrastructure, or
      dependency. The three reference files follow `clean-code`'s existing
      route-table form, and the record's Considered section gives why one skill
      beats one per language.
- [x] Ownership is stated: the implementing agent picks the reference from the
      file's language, since neither the description match nor `install-skills`
      knows it; the core alone decides the departure route (record, Owns
      truth).
- [x] A skill change is exercised: `uv run wfctl install-skills` and a
      walkthrough of the installed skill (AGENTS.md, Definition of done).
- [x] A failing test is committed before the change that makes it pass
      (`testing-policy`).
- [x] The release note is `changes/416.change.md` (AGENTS.md, Releasing). The
      rename changes a name existing users rely on, so the category is
      `change`.

Post-design re-check: all gates still pass. Phase 1 added no structure beyond
the three references.

## Project Structure

### Documentation (this feature)

```text
416-level4-mechanism-catalog/
├── design.md
├── spec.md
├── plan.md              # this file
├── research.md          # Phase 0
├── data-model.md        # Phase 1
├── quickstart.md        # Phase 1
├── contracts/
│   └── skill-route.md   # Phase 1: what §4 and the route table promise
├── test-plan.md
└── tasks.md             # /speckit.tasks
```

### Source Code (repository root)

```text
wfctl/agents/skills/
├── pattern-selection/              # renamed from python-pattern-selection/
│   ├── SKILL.md                    # route table, then the neutral core
│   └── references/
│       ├── python.md               # validated here
│       ├── typescript.md           # unvalidated note first
│       └── cpp.md                  # unvalidated note first; C++17 floor
├── design-levels/SKILL.md          # level-4 gate row, §4, "Where the levels land"
├── design-passes/SKILL.md          # step 5, the refactor pass
├── python-package-layout/SKILL.md  # three mentions of the old name
└── model-the-domain/references/source-map.md   # one row
wfctl/agents/commands/
└── pattern-selection.md            # renamed from python-pattern-selection.md
wfctl/cli.py                        # _MIRRORED_SKILLS entry and its comments
tests/
├── test_skill_cross_references.py  # new route tests (C1, C2, C4 - C7, C12)
└── test_install_skills.py          # mirror pin (C3)
.gitignore                          # bob layer entries
docs/references/README.md           # one line noting the rename
changes/416.change.md
```

**Structure Decision**: the skill keeps one directory, as every skill does, and
adds a `references/` folder the way `clean-code` does. No new Python module.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| No constitution file; gates taken from `AGENTS.md` and `testing-policy` | The template asks for gates with a source | Leaving only the template's three gates would drop the repository's own release-note and skill-exercise rules |
