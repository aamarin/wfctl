---
status: proposed
governs: design-method, agent-host
---

# The history analysis lives in its own top-level folder

## Context

#1438 needs instructions for an agent, two commands, a made-up example, and a usage guide. It has to run for one developer who chooses it, and #1438 leaves out installing it for everyone. #1302 gives that a later issue.

Two records decide what the commands enforce: `agent-reads-only-approved-history.md`, which replaces `history-use-follows-permission.md` once it's accepted, and `developer-approves-saved-guidance.md`. The evidence rules come from #1371. They were approved for the first evaluation, and a later version of the analysis skill can widen them, so they have to be replaceable in one place.

This record decides where the analysis skill's files go. The personalized `SKILL.md` that a run produces goes in the developer's private folder, never here. Deciding when an agent loads it is wfctl's, and belongs to another issue.

## Verified

- `pyproject.toml` packages only `wfctl*` (`include = ["wfctl*"]`), and `MANIFEST.in` grafts only folders under `wfctl/`. A test build during the design confirmed that a new top-level folder stays out of the wheel.
- `live_scenarios/` is already a top-level folder with its own command line, and `[tool.mypy]` lists it in `files`.
- `wfctl.json` names the folders ruff checks, `wfctl/ tests/ live_scenarios/`, in both `verify` and `verify_light`.
- `wfctl install-skills` copies every skill under `wfctl/agents/skills/` into each project.
- #1371 keeps its script at `docs/architecture/scans/1371-evidence-rules/evidence_rules.py` on its branch. Its folder name can't be imported, so its own test loads it by path.

## Assumed

- #1371's script merges at that path. If it moves, one constant changes here.
- An agent whose first prompt names the copied skill reads it and follows it. It can't load this repository's instructions, since the operating system blocks everything outside the run's folder. The first run on the made-up example checks both.

## Direct baseline

Add the feature to wfctl. A `wfctl history` command group holds the two commands, and `wfctl/agents/skills/` holds the instructions. This reuses the command line, the tests, and the install that already exist, and adds no folder.

However, `install-skills` would then copy the analysis skill into every project, for every wfctl user. Each fix to it would wait for a wfctl release, and reach a developer only after they install again.

## Decision

A folder named `history_analysis/` sits at the top of the repository, beside `live_scenarios/`. It holds the instructions, the commands, the example, and the usage guide. It uses only Python's standard library, and imports nothing from `wfctl`. It needs Git and bubblewrap installed on the machine.

One module loads #1371's script by path, and no other module applies an evidence rule. `analyze` copies the instructions into the prepared folder as a skill, and the agent's first prompt tells it to follow them.

## Diagram

![The history analysis leaves the installed package, so a change to it reaches only the developer who runs it.](../drawings/1438-history-analysis-own-folder.svg)

The decision is built for changes to the instructions or the evidence rules, since a later version can change both. In the baseline, such a change crosses three arrows: into the package, through `install-skills`, and into every project. In the decision, it crosses one, when `analyze` copies the instructions into one developer's prepared folder. The two graphs also differ by one boundary crossing, because nothing in the decision goes into the installed package.

## Considered

- **The direct baseline, inside wfctl.** We didn't choose this because it installs for everyone, which #1438 leaves out.
- **Instructions only, with no scripts.** We didn't choose this because a bare request in the research sent a confidential file to the model and saved unconfirmed preferences.
- **A separate repository.** This would work, and it would keep wfctl smaller. We didn't choose it because the analysis skill uses #1371's script and wfctl's tests and review, and a second repository would need its own copies.
- **Under `docs/`, beside the research.** We didn't choose this because ruff, mypy, and the tests don't treat `docs/` as code that has to keep working.

## Consequences

- A developer needs a clone of this repository to run the analysis. The usage guide says so.
- The light verify run has to map the new folder to its tests, in `.github/scripts/changed_tests.py`.
- CI has to install bubblewrap for the tests that need it, and fail if any of them is skipped.
- `ruff` and `mypy` have to list the new folder, in `pyproject.toml`, `wfctl.json`, `AGENTS.md`, and CI.
- If #1302 later ships the method to everyone, the instructions move into `wfctl/agents/skills/`, and this record is superseded.
- The analysis skill can break if #1371's script changes its inputs. A test that runs #1371's examples through the loading module catches that.

## Verification

- A test builds the wheel from a copy and fails if any `history_analysis/` file is in it.
- A test fails if a module in `history_analysis/` imports `wfctl` or a package outside the standard library.
- A test fails if any module except the loading one applies an evidence rule, by swapping in a script that refuses everything and checking that no candidate survives.
- A second developer runs the example from a clean session by following only the usage guide.

## Log

- 2026-12-28  proposed  — the analysis skill needs a home that isn't installed for everyone (#1438)
