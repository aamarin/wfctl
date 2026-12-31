# Reviews run at least the panel and rubric main asks for

Contexts: evidence-and-derivation, design-method, install-and-drift, consumer-repo

## Problem Statement

A branch can make its own review stricter, but not weaker. The maintainer can trust that each review ran at least the reviewers `main` asks for, and that they were given a rubric the branch couldn't change. The saved copy shows which instructions a review was given, not that a reviewer followed them.

## Recommended Direction

`wfctl review start` builds the panel in a fixed order: `main`'s reviewers as the minimum, then the branch's additions, then the overrides the maintainer approved. If the branch asks for less, `main`'s settings run and a warning says so.

A reviewer that `main` or an approved override asks for is required. If its program isn't installed, the review doesn't start until the user installs it, approves an override, or signs off. A reviewer only the branch asks for can still be left out with a warning.

Reviewers read a trusted copy of the rubric, saved with the run. It comes from `main` when `main` tracks the skill, and from the installed wfctl package otherwise. The package counts wherever it's installed, as long as its files match the metadata saved at install and it wasn't built from the branch. A branch that changes a rubric is reviewed under the current one, and its change applies once it merges.

## Boundaries and Ownership

- **How many reviewers a group needs, and which rubric they follow:** `main` decides. The branch shouldn't, since the agent under review writes it.
- **Which text is the trusted copy:** wfctl decides, from `main` or its own package. The agent running the review shouldn't choose how its own work is judged.
- **Whether a smaller panel is acceptable:** the maintainer decides, through an approved override or a sign-off.

The level-2 records are `docs/architecture/review-panel-from-trunk.md`, which holds the threat model, and the amended `docs/architecture/review-commands-from-trunk.md`. The maintainer accepted both on 2026-12-30. The first was amended on 2026-12-31 for the installed package, and that amendment waits for the maintainer to accept it.

## Key Assumptions to Validate

- [ ] A reviewer follows `../` links inside the saved copy and doesn't open the worktree's skills. A live scenario shows this, once the maintainer approves the run.
- [x] Copying the skills folder adds no noticeable delay to `review start`. Reading and writing the copy took under 0.05 seconds on this repository.

## MVP Scope

1. The minimum panel, applied before the overrides, in the four commands that read the panel.
2. The refusal when a required reviewer can't run.
3. The trusted copy, its warning, and its entry in the run record.
4. The refusals when `main`'s settings can't be trusted, only in `review start`. `review groups` and `config review` still work, so the user can read the panel while fixing the problem.
5. The panel skill, `fanning-out-code-review`, names the saved copy's path for each reviewer, and describes required and optional reviewers.
6. `docs/reference.md`, `AGENTS.md`, `THREAT_MODEL.md` (T22), the list of security controls in `threat-model.md`, and a release note.

## Not Doing (and Why)

- `AGENTS.md` and `CLAUDE.md` as review inputs. Branches change them along with the code, so #1491 researches them first.
- Checking a plugin's files. wfctl has no trusted copy to compare them with.
- Trust in the local copy of `main` (#715), forged reports (#658), how an override is approved (#1418), and the guard's rules (#1128).
- The rubrics of the plan review and the testing review before code. They don't run through `wfctl review start`, and #1491 researches them.

## Effect on existing repositories

1. **A repository with no `review` key** keeps wfctl's default of three Claude reviewers per group. Claude needs no program, so the new refusal for a missing reviewer can't happen there.
2. **A repository that lists Codex or another model on `main`** can't start that group on a machine without the program. Today the review runs smaller and still counts.
3. **A worktree with out-of-date skills** gets a warning that its rubric differs, until someone runs `wfctl install-skills`. The review uses the installed package's text either way.
4. **A clone with no `origin`, no default branch, or a partial fetch** can't run reviews until that's fixed.
5. **An invalid `review.rounds` on `main`** stops reviews. Today wfctl warns and uses 4.
6. **A repository whose own rubric leads to a skill it hasn't committed** can't start that group until the skill is on `main`. This includes a skill reached through another one. Every skill wfctl ships leads only to other shipped skills.
7. **Every repository** keeps about 1.3 MB more for each review run, and gets the rubric protection only once `wfctl install-skills` updates its panel skill.
8. **A project whose installed wfctl was changed, has no install metadata, or was built from the branch** can't start reviews until someone reinstalls wfctl, unless its trunk tracks the skills. A project that keeps wfctl's source in its own checkout and installs it from there is in this group.

We checked item 8 before accepting it (`research.md` R14). A normal install works wherever it is, so both of the README's install commands keep working. PFMS and wfctl's own repository aren't affected. The refusals are predictions until the code exists, and the third walkthrough in `quickstart.md` tests them.

**What this protects against.** #1488 covers accidents and what a branch can do through ordinary settings and installs. #658 covers an agent on the maintainer's account that sets out to change the review, through privilege separation. A branch can still choose an older wfctl. That isn't a changed install, and the PR diff and the run record both show it.

## Software design decisions

- docs/architecture/design/1488-minimum-before-overrides.md — one function applies the trunk's minimum before the overrides
- docs/architecture/design/1488-run-saves-trusted-skills.md — each review run saves the whole trusted skills folder

## Open Questions

None block the design.
