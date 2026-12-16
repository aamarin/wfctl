# Implementation Plan: Boundary guidance in architecture-design

**Branch**: `1219-ports-and-adapters` | **Date**: 2026-12-15 | **Spec**: [spec.md](spec.md)
**Input**: `spec.md`, `design.md`, and `test-plan.md` in this folder, and `docs/architecture/design/1219-boundary-guidance-in-steps.md`

## Summary

The change adds two short passages to one skill file, `wfctl/agents/skills/architecture-design/SKILL.md`. Step 3 tells the agent which requirements call for comparing a boundary, and keeps the direct design otherwise. Step 5 names the checks that the chosen boundary calls for. Tests cover the text, and three walkthroughs with fresh agents show whether an agent follows it. No code changes.

## Technical Context

**Language/Version**: Markdown for the skill, and Python 3.11+ for the tests
**Primary Dependencies**: none added
**Storage**: N/A
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, `uv run wfctl doctor`, and the walkthroughs in `quickstart.md`
**Target Platform**: every agent host that wfctl installs skills for
**Project Type**: CLI with a bundled skills tree
**Performance Goals**: N/A. The skill has no runtime
**Constraints**: no new skill file, reference file, pipeline step, gate, or required output. The text names no wfctl issue and assumes no language. Minimal-complexity bias
**Scale/Scope**: one skill file, one test file, and one release note

## Constitution Check

The repository has no `.specify/memory/constitution.md`. The gates below come from `AGENTS.md` and `docs/architecture/testing-policy.md`.

- [x] Validation plan exists: the commands under Testing, and the 16 cases in `test-plan.md`.
- [x] Complexity is justified: the change adds no abstraction, dependency, or file to the skill.
- [x] Ownership is stated: the change adds no state or derived value. `design.md` lists which skill owns each question.
- [x] Failing tests come first: C1 - C7 and C13 - C15 are committed failing before the text.
- [x] The installed skill is exercised: C8 - C10 run after `uv run wfctl install-skills`.
- [x] The change commits a release note: `changes/1219.change.md`.

Post-design re-check: unchanged.

## Project Structure

### Documentation (this feature)

```text
<FEATURE_DIR>/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── quickstart.md      # the walkthrough cases
├── test-plan.md
├── scans/
└── tasks.md           # /speckit.tasks
```

There is no `data-model.md` or `contracts/`, because the change adds no data and no interface.

### Source Code (repository root)

```text
wfctl/agents/skills/architecture-design/SKILL.md   # steps 3 and 5
tests/test_architecture_design_skill.py            # C1 - C7, C13 - C15
changes/1219.change.md                             # new
```

**Structure Decision**: the text goes in the existing steps, as `1219-boundary-guidance-in-steps.md` decides.

## The text

Step 3, after the paragraph that starts "Before comparing, ask once whether a known solution already fits":

> Go through every material driver and every business invariant the change
> touches, not only the top-ranked driver. Each need below adds an approach to
> compare with the direct design:
>
> 1. **A rule must be decided or tested without the technology that supplies its
>    facts.** Compare functional separation: the rule takes plain facts,
>    including "unknown" and "stale", and returns a result. The caller does the
>    I/O.
> 2. **An external dependency must be replaceable, or tests can't run it or make
>    it fail on demand.** Compare Ports and Adapters: the application owns the
>    contract in its own terms, and one adapter per technology translates.
>    Source dependencies point toward the rule, as in Clean Architecture,
>    without requiring its layers.
> 3. **Capabilities must ship independently of the core.** Compare configuration
>    and built-in dispatch first, then an extension contract (a microkernel).
>    Say who versions the contract, what happens when an extension fails, and
>    which decisions an extension can't make. A contract isn't a sandbox.
>
> When more than one need applies, each alternative to the direct design covers
> all of them, so the comparison stays at three or fewer.
>
> Keep the direct design when it already meets the need, or when no driver or
> invariant states one. Wanting easier tests justifies the first approach, not a
> port. Separating a rule inside one component moves no boundary, so on its own it
> needs no level-2 record. Don't move a transaction or an authorization check just
> to make a rule easier to test. `.agents/skills/clean-code` covers how to arrange
> the code once the boundary is settled.

Step 5, after the paragraph that starts "When the decision protects an architectural characteristic":

> Name the checks for what the chosen approach uses, and no others:
>
> 1. **Functional separation**: the rule on its own, and its integration with the
>    surrounding application.
> 2. **Ports and Adapters**: the contract the application owns, and the adapter
>    against the real dependency.
> 3. **Microkernel**: extension compatibility, failure behavior, and the
>    decisions the core keeps.
>
> Don't ask for an adapter test where no adapter exists. One check doesn't stand
> in for another, and a check nobody has run stays an assumption.
> `.agents/skills/test-planning` chooses the cases, levels, and techniques.

The step 3 text is the draft the maintainer approved on 2026-12-15, with four edits the agent made:

1. The sentence on more than one need is new (FR-015).
2. The sentence saying that separating a rule needs no level-2 record is new (FR-016).
3. The pointer to `clean-code` is new (FR-011).
4. "which doesn't require its layers" became "without requiring its layers", as `design.md` words it. The draft read as a claim about Clean Architecture.

The step 5 text follows the checks by boundary that the maintainer gave the same day. Its first sentence says "what the chosen approach uses" instead of "boundary", since functional separation inside one component isn't one. Auto-approve is on since 2026-12-15, so the maintainer approves or changes the wording in the PR.

## Order of work

1. Commit the failing tests for C1 - C7 and C13 - C15. Each must fail on an assertion about the text.
2. Add the two passages, and confirm that the tests pass.
3. Run `uv run wfctl install-skills`, then C8 - C10 as `quickstart.md` describes.
4. If a case misses, follow R4 in `research.md`.
5. Commit the release note.
6. Review the diff for C11 and the marks in `design.md` for C12.
7. If `main` moves and the branch needs another rebase, run `uv run wfctl install-skills` again afterward, since `doctor` compares the installed skills with the rebased source. The branch was rebased on 2026-12-15, after PR #1213 merged and before any test was written. #1213 changed the routing record and three neighboring skills (`design-levels`, `design-passes`, and `model-the-domain`), but not `architecture-design`.
8. Run `uv run wfctl verify` and `uv run wfctl doctor`.

## Complexity Tracking

No violations.
