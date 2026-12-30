# Research

Read at 52e49a56 on 2026-12-30.

## R1: Where the minimum applies

- **Decision**: `with_minimum` in `wfctl/_review_config.py` runs on the groups `_declared_groups_or_exit` resolves, before `apply_overrides`.
- **Rationale**: `design/1488-minimum-before-overrides.md`. All four commands that read the panel already go through `_declared_groups_or_exit`.
- **Alternatives considered**: inside `apply_overrides`, or in `cli.py`. That record rejects both.

## R2: How wfctl gets the trunk's own groups

- **Decision**: call `required_at(repo_root, trunk_ref, trunk_ref)`, which returns only the trunk's groups.
- **Rationale**: `_write_review_override` already does this, so there's no new reader.
- **Alternatives considered**: a flag on `Group` that marks the trunk's groups. Every reader of `Group` would then carry a field one caller needs.

## R3: How wfctl reads the trunk's skills

- **Decision**: list the files with `git ls-tree -r -z`, and read them with one `git cat-file --batch`.
- **Rationale**: `git checkout-index` applies the worktree's `.gitattributes`. In a test repository, an uncommitted `*.md text eol=crlf` changed the text it wrote for a file from `main`, and `git cat-file` returned the file as committed. Other attributes, such as an encoding, go through the same step.
- **Alternatives considered**: `git archive`, which leaves out files the branch marks `export-ignore`, and `_export`, which uses `checkout-index`.

## R4: What the copy costs

- **Decision**: save the whole skills folder with each run.
- **Rationale**: reading and writing all 143 files (1.35 MB) took 0.024 to 0.030 seconds in three runs. `design/1488-run-saves-trusted-skills.md` gives the other reasons.
- **Cost**: about 1.3 MB per run, kept as long as the reports. This machine has 656 saved runs, so the same history would use about 0.9 GB. Nothing deletes old runs today, and this change doesn't add a cleanup.

## R5: How the copy stays out of the report counts

- **Decision**: `is_private_report` skips a run's `rubric/` folder. `is_sensitive` doesn't change.
- **Rationale**: `is_private_report` counts files in the private folder. `is_sensitive` decides what may be pushed from the state repository, and widening that list could let a report through.

## R6: How a refusal avoids using a round

- **Decision**: `start` checks required reviewers after the up-to-date and round-limit checks, and before `_tally_round`. `review start` resolves the rubric before it calls `start`.
- **Rationale**: `_tally_round` is the first write that counts.

## R7: An invalid `review.rounds` on the trunk

- **Decision**: `review_start_cmd` refuses when `trunk_rounds` returns a warning. `trunk_rounds` doesn't change.
- **Rationale**: `wfctl status` and the round message also call it, and they should keep working while the user fixes the file.

## R8: A clone with no trusted trunk

- **Decision**: `review_start_cmd` refuses first when `review_trunk` returns no `source`, with the existing `NO_DEFAULT_BRANCH` and `NARROW_FETCH` messages.
- **Rationale**: `trunk_allows` already refuses this way for the two security settings.

## R9: Existing repositories

- **Decision**: no migration and no new setting.
- **Rationale**: a repository with no `review` key gets the default three Claude reviewers from both the trunk and the branch, so nothing is replaced. Claude needs no program, so the refusal for a missing reviewer can't happen there.
- **Order of upgrade**: the installed panel skill tells reviewers which path to read. Until `install-skills` runs, an old skill still sends them to the worktree's rubric. `/start-session` runs it, and `doctor` reports the old skill.

## R10: A branch that doesn't list a group

- **Decision**: it gets the trunk's group. `_declared_groups_or_exit` uses the working tree's copy only for a group its `wfctl.json` names.
- **Rationale**: `load` fills in the default three Claude reviewers for a group the file leaves out. If `main` asks for two Claude and two Codex reviewers, a branch cut before that change would run five reviewers and be warned that it asks for no Codex, though it never asked for anything.
- **Warning**: only when the branch removed the group (R12). The maintainer decided this on 2026-12-30.
- **What changes**: such a branch runs three Claude reviewers today, whatever `main` asks for. It will run `main`'s panel, which can be smaller than three.
- **Alternatives considered**: keeping the default and adding what's missing, which gives the false warning.

## R11: Test setup

- **Decision**: `review_repo` in `tests/test_review.py` writes a small `code-review` and `reviewing-security` into the fake package and into the repository's ignored `.agents/skills/`.
- **Rationale**: the shared `bundle` fixture has only `test-skill`, so every existing `review start` test would otherwise be refused. One helper builds the repository those tests use.

## R12: How wfctl tells a removed group from an inherited one

- **Decision**: compare which groups `wfctl.json` lists in three places: the trunk, the merge base, and the working tree. A group in the first two and not the third was removed.
- **Rationale**: a branch cut before `main` added the group doesn't list it at the merge base, so it stays silent. After the branch merges `main`, the merge base moves forward and does list it, so a later removal is caught.
- **Cost**: one small function that returns the listed names, one `git merge-base`, and one read of a file at a commit, which `_parse_at` already does. The two git calls run only when a group the trunk lists is missing from the branch's file.
- **No merge base**: `review start` already refuses in a shallow clone, where the merge base can be missing. The other three commands don't print this warning, so they treat the group as inherited.
- **Alternatives considered**: warning whenever a group is missing, which would warn on every branch cut before `main` added a group. Searching the branch's commits for the one that removed it, which misses an uncommitted removal and reads every commit.
