# Research

Read at 52e49a56 on 2026-12-30.

## R1: Where the minimum applies

- **Decision**: `with_minimum` in `wfctl/_review_config.py` runs on the groups `_declared_groups_or_exit` resolves, before `apply_overrides`.
- **Rationale**: `design/1488-minimum-before-overrides.md`. All four commands that read the panel already go through `_declared_groups_or_exit`.
- **Alternatives considered**: inside `apply_overrides`, or in `cli.py`. That record rejects both.

## R2: How wfctl gets the trunk's own groups

- **Decision**: a small function in `_review_config.py`, `trunk_groups(repo_root, trunk_ref)`, returns `_parse_at(repo_root, trunk_ref, None, rounds=False)`. `_write_review_override` uses it too.
- **Rationale**: `_parse_at` is the existing reader, so nothing new parses the file. `review start` refuses an invalid `review.rounds` on its own (R7), and the other three commands have to keep showing the trunk's panel while the user fixes it.
- **Alternatives considered**: `required_at(repo_root, trunk_ref, trunk_ref)`, which `_write_review_override` calls today. It checks `review.rounds` for its second argument, so an invalid value returns no groups and a problem. A run of the function showed this. The three commands would then either stop or apply no minimum. We also considered a flag on `Group` that marks the trunk's groups. Every reader of `Group` would then carry a field one caller needs.

## R3: How wfctl reads the trunk's skills

- **Decision**: list the files with `git ls-tree -r -z`, and read them with one `git cat-file --batch`.
- **Rationale**: `git checkout-index` applies the worktree's `.gitattributes`. In a test repository, an uncommitted `*.md text eol=crlf` changed the text it wrote for a file from `main`, and `git cat-file` returned the file as committed. Other attributes, such as an encoding, go through the same step.
- **Alternatives considered**: `git archive`, which leaves out files the branch marks `export-ignore`, and `_export`, which uses `checkout-index`.

## R4: What the copy costs

- **Decision**: save the whole skills folder with each run.
- **Rationale**: reading and writing all 143 files (1.35 MB) took 0.024 to 0.030 seconds in three runs. `design/1488-run-saves-trusted-skills.md` gives the other reasons.
- **Cost**: about 1.3 MB per run, kept as long as the reports. This machine has 656 saved runs, so the same history would use about 0.9 GB. Nothing deletes old runs today, and this change doesn't add a cleanup.

## R5: How the copy stays out of the report counts

- **Decision**: `is_private_report` skips the `rubric/` folder directly inside a run's folder, so a review group named `rubric` still has its reports counted. `_folders.py` also builds that folder's path, since `1175-review-folders-value` keeps every path under `reviews/` in one module. `is_sensitive` doesn't change.
- **Rationale**: `is_private_report` counts files in the private folder. `is_sensitive` decides what may be pushed from the state repository, and widening that list could let a report through.

## R6: How a refusal avoids using a round

- **Decision**: `start` checks required reviewers after the up-to-date and round-limit checks, and before `_tally_round`. `review start` resolves the rubric before it calls `start`.
- **Rationale**: `_tally_round` is the first write that counts.

## R7: An invalid `review.rounds` on the trunk

- **Decision**: once the groups are read, `review_start_cmd` refuses when `trunk_rounds` returns a warning, and prints the text of R7 in `contracts/cli.md`. `trunk_rounds` doesn't change.
- **Why after the groups**: `trunk_rounds` returns a warning for three problems: a file it can't read, a `review` key that isn't an object, and an invalid `review.rounds`. Reading the groups already refuses the first two as R6, so only the third is left.
- **Why not the warning's own text**: it ends with "wfctl uses the default of 4", which isn't true once the command refuses.
- **Rationale**: `wfctl status` and the round message also call `trunk_rounds`, and they should keep working while the user fixes the file.

## R8: A clone with no trusted trunk

- **Decision**: one function in `_review.py`, `untrusted_trunk(repo_root, branch)`, returns why the clone's trunk can't be trusted, or None. `review_start_cmd` calls it before anything else reads the trunk, and refuses with its message. It returns a reason in five cases, checked in this order:
  1. There's no remote named `origin`.
  2. `origin` doesn't fetch every branch.
  3. The clone has no `origin/HEAD`.
  4. Origin's default branch is the branch under review.
  5. The first ref `trunk_refs` returns isn't under `refs/remotes/origin/`.
- **Why that order**: these are R1 to R5 in `contracts/cli.md`, which sets the order for every refusal. A clone can match both 4 and 5. Only the fix for 4 helps there, since the `trunk` setting that 5 points at is the branch's own.
- **Rationale**: `review-commands-from-trunk` refuses when `refs/remotes/origin/<trunk>` is missing. `review_trunk` returns no `source` only in the first three cases, so checking `source` alone misses the last two. In a throwaway repository, each of those two read a local branch with no warning:
  1. `origin/HEAD` names the pushed branch under review, and that branch's `wfctl.json` sets `trunk` to a local branch.
  2. `main` declares `"trunk": "develop"`, and the clone has no `origin/develop`, so wfctl reads the local `develop`.
- **Which branch**: the function compares origin's default branch with the branch Git has checked out and with the one wfctl resolved, since `WFCTL_BRANCH` can change only the second.
- **A missing `origin`**: it gets its own message, because the commands that fix a narrow fetch or a missing `origin/HEAD` can't work without a remote.
- **`trunk_allows`**: it keeps its own checks. Its messages are about the setting it reads, and it's off in the trunk's own checkout, where `review start` already refuses for a different reason.
- **Alternatives considered**: changing `review_trunk` to refuse. `wfctl status`, the sign-off, and the worktree guard read it too, and none of them should stop working in such a clone.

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
- **A merge base file wfctl can't read**: the trunk's group runs, and the warning says wfctl couldn't tell whether the branch removed it. A branch can't change an old commit, so a refusal would have no fix, and printing nothing could hide a removal.
- **Alternatives considered**: warning whenever a group is missing, which would warn on every branch cut before `main` added a group. Searching the branch's commits for the one that removed it, which misses an uncommitted removal and reads every commit.

## R13: Which text counts as a link to a skill

- **Decision**: the rule under "Which text is a link to a skill" in `data-model.md`. wfctl follows links to the end, and refuses when one leads to a skill with no trusted copy.
- **Evidence**: a script applied the rule to all 50 shipped skills at 2bd83b7f on 2026-12-30:
  1. From `code-review`, `reviewing-security`, or `testing-review`, the links reach 21 skills, and the package has all of them. No shipped rubric is refused.
  2. Four mentions of `../drawings/` or `../../drawings/` land on a name that isn't a skill, and all three rubrics reach one. Treating every `../` path as a skill would refuse every review.
  3. `reviewing-security` links to the threat model rules only as `../architecture-decisions/references/threat-model.md`. Counting only paths that end in `SKILL.md` would miss an edit to that file, which `review-panel-from-trunk` names as one an agent can change.
  4. Six other `../` paths land outside the skills folder.
- **Why follow links to the end**: the record says wfctl looks up each skill the rubric points to the same way. If wfctl checked only the first link, a second one could still lead to a skill only the worktree has, with no warning.
- **Reading the worktree**: one row of the rule looks at whether the worktree has a folder. That can only add a refusal. If the folder isn't there, there's no text a reviewer could be sent to.
- **A linked file the trusted skill doesn't have**: wfctl refuses when the worktree has the file, for the same reason. If the worktree doesn't have it either, the link is broken for everyone and wfctl ignores it.
- **Alternatives considered**: refusing only for the rubric's own links and warning about the rest. The review would still run on text the agent can edit.

## R14: When the installed wfctl can supply the rubric

- **Decision**: a normal install counts wherever it is. wfctl checks it against the metadata pip and uv save at install, as `data-model.md` says. The maintainer decided this on 2026-12-31. It replaces the first version of `review-panel-from-trunk`, where a package inside the checkout never counted.
- **Why not by location**: an agent on the maintainer's account can edit an install outside the checkout too. The old rule also stopped reviews in a project that installs wfctl in its own `.venv`, as the README's `pip` command can.
- **Verified** on 2026-12-30 and 2026-12-31, in throwaway repositories. For the first table, we changed one packaged line on a branch of wfctl and installed that branch nine ways:

| How it was installed | Has the branch's line | Files match their hashes | What the metadata gives as the source | Result under the rule |
| --- | --- | --- | --- | --- |
| `uv tool install .` | Yes | Yes | The checkout | Refused |
| `uv pip install .` in the checkout's `.venv` | Yes | Yes | The checkout | Refused |
| `pip install .` in the checkout's `.venv` | Yes | Yes | The checkout | Refused |
| `uv tool install git+file://<checkout>@<branch>` | Yes | Yes | The branch's commit | Refused |
| A wheel built into the checkout's `dist/` | Yes | Yes | The wheel, inside the checkout | Refused |
| A project's path source, `vendor/wfctl` | Yes | Yes | A folder inside the checkout | Refused |
| `uv run`, or a workspace member | Yes | No hashes | An editable folder inside the checkout | Refused |
| A wheel built into a folder outside | Yes | Yes | That folder | Accepted (T22) |

- **What the first table shows**: hashes alone can't find a package built from the branch, and the source in the metadata can. The last row is the only one that gets through. It takes two deliberate steps, and finding it would need a signature or a second copy, which the maintainer ruled out.
- **Other installs we tried**, with wfctl 0.38.0:

| Case | Result under the rule |
| --- | --- |
| A release installed with uv, pip, or `uv tool`, inside or outside the project | Accepted |
| The branch-built tool, reviewing another repository | Accepted, since that repository's branch didn't build it |
| One line added to an installed file | Refused, and names the file |
| `RECORD` missing, or with no hashes | Refused |
| `direct_url.json` that isn't valid | Refused |

- **Cost**: the check took 41 to 63 ms over all 198 shipped files, and raised no error with network calls blocked.
- **A trap with pip**: pip lists each compiled `.pyc` file with no hash. Our first version of the check refused every pip install for that reason, so the check skips `__pycache__`, and C74 has a pip-shaped install.
- **The fix**: uv can share one file on disk between its cache and an install. After an edit, `uv pip install --reinstall-package`, `uv tool install --force`, and `uv tool install --reinstall` each put the changed file back. Adding `--no-cache` fixed it. One command, `uv pip install --reinstall-package wfctl --no-cache --python <python> <address>`, repaired an install in a uv `.venv`, a pip `.venv`, and a `uv tool` environment.
- **A damaged install record**: we broke a pip install and a uv install of v0.38.0 in 12 ways each on 2026-12-31, and ran the commands in `contracts/cli.md`. All 24 were repaired. Six of the 12 damage the record. For those, the reinstall alone failed twice: pip exits 1 when `RECORD` is missing, and uv exits 2 when `direct_url.json` isn't valid. Deleting the metadata folder first fixed both, so the message prints that step for every damaged record.
- **When the project's settings name the folder**: `uv run` reinstalls wfctl from it, and the review is refused again. That's why the message has one more line for that case.
- **A branch that chooses another version**: a project pinned v0.38.0 on `main`, and its branch pinned v0.37.0. The branch's `.venv` got 0.37.0. Every file matches its hash, since those are the files 0.37.0 shipped. This isn't a changed install, and the metadata can't show it. The PR diff shows the change to `pyproject.toml` and `uv.lock`, and `run.json` holds the version. A release from before this change has no check at all, so a warning in this release couldn't cover it.
- **Predicted**: the refusals themselves. They need the new code, so C29, C72 to C76, and C78 test them.
- **PFMS**: not affected. Its README and its machine setup both install wfctl with `uv tool install`.
- **wfctl's own repository**: not affected, since the trunk tracks all 50 skills.
- **With #658**: this check covers accidents and what a branch can do through an ordinary install. An agent that changes a file and its hash gets past it (T23). #658 covers that agent through privilege separation.
- **Alternatives considered**:
  1. Accepting only an install outside the checkout. That was the first version.
  2. Checking the hashes and not the source. A package built from the branch passes.
  3. Signing the package, or downloading a second copy to compare. Either is a new distribution system, which the maintainer ruled out, and the check would need the network.
