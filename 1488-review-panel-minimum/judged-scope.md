Reviews run at least the reviewers and rubric main asks for

## Goal

A branch can make its own review stricter, but not weaker. For each review group that `main` lists, `wfctl review start` runs at least the reviewers `main` asks for, and they follow a trusted copy of the rubric `main` names. If the branch asks for less, or its copy of the rubric differs, the maintainer sees a warning. Only an override the maintainer approved can run a smaller panel.

## Context

Currently, a review can be weaker than the one `main` asks for, in three ways:

1. **The branch's settings.** `wfctl review start` takes each group's reviewers and rubric name from the branch's own `wfctl.json`, whether or not the edit is committed. The agent under review writes that file. It can lower the reviewer count or name another rubric, and wfctl prints no warning.
2. **The rubric's text.** Each reviewer reads the rubric from the worktree, at `.agents/skills/<skill>/SKILL.md`, and the agent can edit that file and the skills it points to. Git usually ignores `.agents/`, so the edit never shows in the PR. `wfctl doctor` doesn't notice it either.
3. **A missing reviewer.** If `main` asks for a Codex reviewer and `codex` isn't installed, `review start` leaves that reviewer out with a warning, and the review still counts.

CI passes in all three cases, since it checks which groups reviewed a commit, not how many reviewers ran or what they read. We found no case where the first two happened.

wfctl already reads the round limit and the reviewer commands from `main` for the same reason. Those decisions left the reviewers on the branch, because a branch that adds a reviewer makes its review stricter. They didn't consider a branch that removes one.

## Visualization

![The trunk sets the minimum panel and the rubric, and a branch can only add to them.](https://raw.githubusercontent.com/aamarin/wfctl/8089c0693fcd0627bf4a10d842b38ba0fcf71ab0/docs/architecture/drawings/review-panel-from-trunk-data-flow.svg)

The codes are the threats in the record `review-panel-from-trunk`. In the table, `main` asks for two Claude reviewers unless the row says otherwise.

| Change | Today | Once this is done |
| --- | --- | --- |
| `wfctl.json` asks for 1 reviewer, committed or not | 1 runs, no warning | 2 run, with a warning |
| `wfctl.json` names another rubric | The other rubric, no warning | `main`'s rubric, with a warning |
| The rubric's text is edited, committed or not | The edited text, no warning | The trusted text, with a warning |
| `main` asks for a Codex reviewer, and `codex` isn't installed | It's left out, with a warning | `review start` refuses |
| The branch adds a Codex reviewer, and `codex` isn't installed | It's left out, with a warning | The same |
| `wfctl.json` adds a reviewer or a group | It's added | The same |
| An approved override asks for 1 reviewer | 1 runs, with a warning | The same |
| `main` names a plugin's rubric | It runs, no warning | It runs, with a warning, recorded as unverified |

## Scope

In scope:

1. The minimum number of reviewers per model, for each group `main` lists.
2. The rubric (the group's `skill`) for each group `main` lists, including its text and the text of the skills it points to.
3. Required reviewers that can't run.
4. A warning when the branch's settings or rubric are replaced, printed by `review start` and saved in the run record.
5. A refusal when `main`'s settings can't be read or aren't valid.

Out of scope:

1. `AGENTS.md`, `CLAUDE.md`, and other project instructions reviewers read, which #1491 researches.
2. Checking the text of a plugin's rubric.
3. Which Claude model a reviewer uses. Only an approved override can set it, and each review already reports it.
4. The worktree guard's rules and the false refusals in #1128. This change retires none of the rules.
5. An agent that sets out to deceive the review with the maintainer's access.

Dependencies: none. These issues are related:

1. #1489 covered edited rubric files. This issue supersedes it, and the work is done here.
2. #715 covers trust in the local copy of `main`. This change relies on that copy, as the round limit and the reviewer commands already do.
3. #658 covers forged reports and review records, which this change doesn't prevent.
4. #1418 owns how a person approves an override.
5. #723 would let a person approve a branch's own reviewer commands and round limit. It assumes reviewer counts and rubrics come from the branch, so its text needs an update once this merges.

## Decisions and constraints

The maintainer decided these on 2026-12-30:

1. The minimum applies per model, not to the total.
2. A branch can add reviewers and groups. `main`'s reviewers and the branch's added ones can't pass 20 in one group, and `review start` refuses if they do.
3. The rubric's name and text come from `main`. If `main` doesn't track the skill, the text comes from the installed wfctl package, wherever it's installed. wfctl checks the package against the metadata pip and uv save at install, with no network access. The package can't supply the text if that metadata is missing or not valid, if a file changed after the install, if it's an editable install inside the checkout under review, or if it was built from the branch. `review start` then refuses unless `main` has the skill. The maintainer changed this on 2026-12-31. A branch can still choose an older wfctl. That isn't a changed install, and the PR diff and the run record show it.
4. A branch can propose a rubric change, and its own review still uses the trusted copy.
5. Overrides approved through `wfctl config review` keep working, including one that lowers a count.
6. A required reviewer that can't run never counts toward the minimum. Only an approved override allows the smaller panel.
7. A plugin's rubric runs with a warning, and the run record marks it as unverified.
8. If `main`'s settings can't be read or aren't valid, `review start` refuses and says how to fix it. It never falls back to the branch's.
9. The change reuses the way wfctl already reads trusted settings and applies overrides.

Premises and limits:

- Verified: `_declared_groups_or_exit` in `wfctl/cli.py` replaces `main`'s copy of a group with the working tree's (b624f864, 2026-12-30).
- Verified: `wfctl doctor` compares the hash saved at install with the shipped skills, and doesn't read the installed files (`wfctl/cli.py` at b624f864, read and not run).
- Verified: `_availability` in `wfctl/_review.py` marks a reviewer whose program isn't on `PATH` as unavailable, and the run completes without it (`test_check_shows_the_unavailable_reason_and_completes_on_the_rest`).
- Verified: an approved override with a count of 0 drops a model, even one that isn't installed (`change_overrides` in `wfctl/evidence/_overrides.py`, read and not run).
- `review-panel-from-trunk` holds the decision and its threat model, and `review-commands-from-trunk` is amended to agree with it. The maintainer accepts both before implementation starts.
- The rule applies the same way in the main checkout, in a worktree, and in an unattended session.
- The agent controls the branch's `wfctl.json`, the installed rubric files, and its own `PATH`. It can also move the local copy of `main`, which is #715.
- If `main` has no `wfctl.json`, the minimum is wfctl's default of three Claude reviewers for each built-in group.

## Acceptance criteria

Reviewers:

- [ ] When a branch's `wfctl.json` asks for fewer reviewers of any model than `main` does, `review start` lists at least `main`'s count for that model. Verified by tests with a committed edit and with an uncommitted one.
- [ ] When a branch's `wfctl.json` replaces a reviewer with a different model, `main`'s reviewers still run. Verified by a test.
- [ ] When a branch adds a reviewer or a group, it runs. Verified by a test.
- [ ] An approved override that lowers a count still runs the smaller panel, with its current warning. Verified by a test.
- [ ] When a required reviewer's program isn't installed, `review start` refuses, writes no run, uses no round, and names the user's choices. Verified by a test.
- [ ] When an approved override drops that model, the review starts and can complete. Verified by a test.
- [ ] When only the branch asks for a model that can't run, the review starts without it, with today's warning. Verified by a test.

Rubrics:

- [ ] When a branch's `wfctl.json` names another rubric for a group `main` lists, the run uses `main`'s. Verified by tests with a committed edit and with an uncommitted one.
- [ ] When the text of a rubric, or of a skill it points to, is edited in the worktree, reviewers are given the trusted text and `review start` warns. Verified by tests with a committed edit and with an uncommitted one.
- [ ] When the rubric matches its trusted copy, `review start` prints nothing new. Verified by a test.
- [ ] A branch that changes a rubric on purpose, and installs it, can still be reviewed. Its review uses the trusted copy. Verified by a test.
- [ ] A custom group's skill that `main` tracks comes from `main`. If `main` lists the group but doesn't track the skill, and wfctl doesn't ship it, `review start` refuses. A group only the branch lists uses the branch's skill. Verified by a test for each.
- [ ] When `main` names a plugin's rubric, the review starts with a warning that the rubric is unverified. Verified by a test.

Refusals and records:

- [ ] When `main`'s settings can't be read or aren't valid, `review start` refuses and says how to fix it. When `main` has no `wfctl.json`, the default minimum applies. Verified by a test for each.
- [ ] When `main`'s settings replace the branch's, `review start` prints a warning naming the group and what was replaced, and the run record keeps it. Verified by a test that reads both.
- [ ] The run record holds the rubric's source, its path and hash, and whether the worktree's copy matched, or that the rubric is unverified. Verified by a test that reads it.

## References

- [Review settings research](https://github.com/aamarin/wfctl/blob/1360277d76e2f86ecb1415fa75e675a96f60ea0d/1128-compare-guard-approaches/review-settings.md), with the trial results. It covers the settings only, not the rubric's text
- #1128, where this gap was found
- #1154, which added `wfctl config review`

## Changes since filing

2026-12-30: scope widened to the rubric's text, which takes over #1489, and to required reviewers that can't run. The line that kept rubric text out of scope is removed. Plugin rubrics run as unverified, and project instructions moved to #1491 (https://github.com/aamarin/wfctl/issues/1488#issuecomment-8235408417).

2026-12-31: decision 3 changed. A normal wfctl install counts wherever it is, and wfctl checks it against its install metadata. Before, an install inside the worktree never counted ([the amended record](https://github.com/aamarin/wfctl/blob/8089c0693fcd0627bf4a10d842b38ba0fcf71ab0/docs/architecture/review-panel-from-trunk.md)).

