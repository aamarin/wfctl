---
status: approved
governs: design-method, agent-host
---

# The history analysis lives in its own top-level folder

## Context

#1438 needs one page of instructions and a usage guide. It runs for a developer who chooses it, and #1302 leaves shipping it to everyone for later. The instructions follow #1371's rules, which are in this repository's `docs/` folder.

`developer-confirms-profile-guidance.md` decides what enters a profile. This record decides only where the skill's files go. The profile a scan produces goes in the developer's private folder, never here.

## Verified

- `pyproject.toml` packages only `wfctl*` (`include = ["wfctl*"]`), and `MANIFEST.in` grafts only folders under `wfctl/`. A test build during the design confirmed that a new top-level folder stays out of the wheel.
- `wfctl install-skills` copies every skill under `wfctl/agents/skills/` into each project, and copies nothing from `docs/`.

## Assumed

- #1371's rules merge at `docs/architecture/scans/1371-evaluation.md`, from PR #1459. If the file or the heading moves, one link changes here, and a test fails until it does.
- An agent in a clean session follows a skill it's given by path. The first run on made-up history checks that.

## Direct baseline

Add the skill under `wfctl/agents/skills/`, with the others. It would need no new folder. However, `install-skills` would copy it into every project of every wfctl user, and the rules would need a second copy there, since `docs/` isn't installed.

## Decision

A folder named `history_analysis/` sits at the top of the repository. It holds `SKILL.md` and `README.md`, and no code. `SKILL.md` links to #1371's rules instead of repeating them. The made-up repositories and their expected results are under `tests/`, away from the folder the scanning agent opens.

## Diagram

![The analysis skill stays outside the installed package and reads #1371's rules where they are.](../drawings/1438-history-analysis-own-folder.svg)

The decision is built for changes to the instructions and the rules. In the baseline, a changed rule crosses three arrows: into the package's second copy, through `install-skills`, and into every project. In the decision, it crosses one, because the skill links to the rules.

## Considered

- **The direct baseline, inside wfctl.** We didn't choose this because it installs for everyone, and it needs a second copy of the rules.
- **A separate repository.** This would work, and it would keep wfctl smaller. We didn't choose it because the skill uses #1371's rules and this repository's tests and review.
- **Under `docs/`, beside the research.** This would also work. We didn't choose it because a developer who looks for something to run wouldn't look there.

## Consequences

- A developer needs a clone of this repository to use the skill. The usage guide says so.
- The folder holds no code, so ruff, mypy, CI, and the light verify run need no change.
- If #1302 later ships the skill to everyone, it moves into `wfctl/agents/skills/` with the rules, and a new record replaces this one.

## Verification

- A test follows the link from `SKILL.md` to the rules, and fails if the file or the heading is gone.
- Someone starts the skill from a clean session by following only the usage guide.

## Log

- 2026-12-28  proposed  — the analysis skill needs a home that isn't installed for everyone (#1438)
- 2026-12-29  proposed  — shortened to the folder decision, since the skill no longer ships commands (#1438)
- 2026-12-29  approved  — Andre, in the #1438 session
