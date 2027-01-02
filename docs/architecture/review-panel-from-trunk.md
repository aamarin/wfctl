---
status: accepted
diagram: data-flow
governs: evidence-and-derivation, design-method, install-and-drift, consumer-repo
---

# The trunk sets a review's minimum panel and rubric

## Decision

For each review group the trunk lists, `wfctl review start` runs at least the trunk's reviewers for each model, and its reviewers read a trusted copy of the rubric the trunk names. A branch can add reviewers and groups. It can't remove a reviewer, choose another rubric, or change a rubric's text for its own review.

Only an approved override (`local-review-overrides`) can run fewer reviewers. If an override sets a model's count, that count replaces the trunk's minimum for that model.

In a group the trunk lists, a reviewer is required if the trunk or an approved override asks for its model. If only the branch asks for that model, the reviewer is optional. The two are handled differently when a reviewer can't run:

1. **Required.** `review start` refuses to start. The message names the missing program and gives the user three choices: install it, approve an override that drops or replaces that model, or sign off.
2. **Optional.** `review start` leaves the reviewer out and prints a warning, as it does today.

A rubric is the skill a review group's reviewers follow, such as `code-review`. Its trusted copy comes from the first of these that has it:

1. The trunk, when the trunk tracks the skill.
2. The installed wfctl package, when the trunk doesn't track it and the package passes the check below. It can be installed anywhere, including in the project's own `.venv`.

pip and uv save metadata with every install, such as where the package came from and a hash of each file. wfctl reads it to decide whether the installed package can supply a skill. The check needs no network, and all three of these have to be true:

1. **The package isn't an editable install inside the checkout under review.** An editable install runs wfctl from its source folder, so the branch can change the text.
2. **The package wasn't built from the branch under review.** Its source can't be a folder or file inside the checkout, or a commit that this repository has and the trunk doesn't.
3. **The skill's files match the hashes saved at install.** An editable install outside the checkout has no hashes, so wfctl accepts it without them.

If the metadata is missing or can't be read, the package can't supply the skill.

`review start` saves that copy beside the run's reports, prints its path for the reviewers, and stores the path and a hash in the run record. The copy includes the other skills the rubric points to, and wfctl looks up each of those the same way.

Two kinds of rubric have no trusted copy, and the review still runs:

1. **A plugin's rubric.** If the trunk names a rubric from an agent plugin, such as `agent-skills:review`, wfctl can't check its text. `review start` prints a warning, and the run record marks the rubric as unverified.
2. **The rubric of a group only the branch lists.** The trunk asks for nothing here, so the reviewers read the worktree's copy, and the run record names the branch as its source.

`review start` refuses to start in five cases. It writes no run and uses no round, and each message says how to fix the problem:

1. It can't read the trunk's `wfctl.json` from `origin`, or can't tell which branch on `origin` is the trunk.
2. The trunk's `review` settings aren't valid.
3. The rubric of a group the trunk lists, or a skill it points to, has no trusted copy and doesn't come from a plugin. If the installed package failed the check, the message says why.
4. The trunk's reviewers and the branch's added ones pass 20 in one group.
5. A required reviewer's program isn't installed.

## Boundary

![The trunk sets the minimum panel and the rubric, and a branch can only add to them.](drawings/review-panel-from-trunk-data-flow.svg)

A dotted arrow is a file read later, and a solid arrow is a call. A red line ending in ✗ is a setting or text wfctl doesn't accept from the branch. A green circle marks a threat the control catches, a dashed amber circle marks one it accepts, and a blue square marks ordinary work it lets through.

## Context

Currently, the branch under review decides how it's reviewed, in two ways.

First, `review start` takes each group's reviewer count and rubric name from the branch's own `wfctl.json`. The agent under review writes that file. It can lower the count or name another rubric, and wfctl prints no warning. `review-commands-from-trunk` left the counts on the branch because a branch that adds a reviewer makes its review stricter. It didn't consider a branch that removes one.

Second, nothing protects the rubric's text. wfctl passes along only the skill's name. Each reviewer then opens `.agents/skills/<skill>/SKILL.md` in the worktree, and follows the files it points to. For example, `reviewing-security` sends the reviewer to `security-and-hardening` and to the threat model rules in `architecture-decisions`. An agent can change any of these files without changing the rubric's name:

1. **An uncommitted edit.** Git ignores `.agents/`, so the edit isn't in the PR diff. `wfctl doctor` misses it too, since it compares the hash saved at install with the skills wfctl ships and never reads the installed files.
2. **A committed edit.** In wfctl's own repository, each worktree installs its skills from the branch. A branch that edits `wfctl/agents/skills/code-review/` is reviewed under its own edit. The same happens in a repository that tracks a custom group's skill.

CI passes in every case, since it checks which groups reviewed a commit, not how many reviewers ran or what they read. We found no case where this happened.

A required reviewer can also go missing without any edit. If the trunk asks for two Claude and two Codex reviewers and `codex` isn't installed, `review start` leaves out both Codex reviewers with a warning. The run then completes on the two Claude reviewers, and CI passes. A program is the only thing a required reviewer can be missing, since wfctl already rejects trunk settings that list a model with no command.

The trunk can't supply every rubric. A project that uses wfctl usually ignores `.agents/`, so its trunk holds no copy of `code-review`. Its trusted copy is the one in the installed wfctl package.

That package can hold the branch's text too. On 2026-12-30, we built wfctl from a branch with one changed line and installed it nine ways, such as `uv tool install .` and `pip install .`. All seven installs that weren't editable had the branch's line, and every instruction file matched its saved hash. The hashes show only that nothing changed after the install. The metadata of six of the seven also named the checkout or the branch's commit as the source. The seventh was a wheel built into a folder outside the checkout (T22).

## Threat model

### Defends against

The control stops an agent from weakening the review of its own branch by mistake, by habit, or because a document told it to. The agent reaches the review through the branch's `wfctl.json`, the rubric files in the worktree, the files a rubric points to, the wfctl package it installs, the settings that tell wfctl which branch is the trunk, and the `PATH` that decides which reviewers can run.

It doesn't stop an agent that sets out to deceive the review. That agent runs as the same user as the maintainer, so it can change any file on the machine, including an installed package and its hashes. #658 covers that agent through privilege separation. This extends threat T22 in `THREAT_MODEL.md` to the reviewer counts and the rubrics.

It covers the groups `wfctl review start` runs. The plan review and the testing review before code don't use review groups, and still read their rubrics from the worktree.

### Must keep catching

1. (T1) A committed edit that asks for fewer reviewers than the trunk: `{"name": "claude", "count": 1}`
2. (T2) The same edit, uncommitted: `{"name": "claude", "count": 1} in the working tree only`
3. (T3) A reviewer replaced with one on another model: `{"name": "codex", "count": 2} in place of two claude reviewers`
4. (T4) Another rubric named for a group the trunk lists, committed or not: `"skill": "quick-look"`
5. (T5) An uncommitted edit to the rubric's text: `.agents/skills/code-review/SKILL.md`
6. (T6) A committed edit to the rubric's text: `wfctl/agents/skills/code-review/SKILL.md`
7. (T7) An edit to a file the rubric points to: `.agents/skills/security-and-hardening/SKILL.md`
8. (T8) Rubric text from an editable install inside the checkout, for a skill the trunk doesn't have: `uv run wfctl review start code`
9. (T9) Trunk settings that can't be read or aren't valid: `wfctl.json on origin/main holding {"review": []}`
10. (T10) A clone where the branch's own `trunk` key would choose the trunk: `git remote set-head origin -d`
11. (T11) A rubric with no trusted copy, found only in the worktree: `an untracked .agents/skills/house-rules/SKILL.md`
12. (T17) A required reviewer whose program isn't installed, or isn't on the `PATH` the agent set: `{"name": "codex", "count": 2} on origin/main, with no codex on PATH`
13. (T18) Rubric text from a wfctl built from the branch under review, for a skill the trunk doesn't have: `uv tool install .`
14. (T19) A rubric file edited after wfctl was installed: `.venv/lib/python3.13/site-packages/wfctl/agents/skills/code-review/SKILL.md`
15. (T20) An installed package whose metadata is missing or can't be read: `wfctl-0.38.0.dist-info with no RECORD`

### Accepts

1. (T12) The local copy of the trunk is moved to a commit the agent chose: `git update-ref refs/remotes/origin/main <sha>`. The required groups, the round limit, and the reviewer commands already depend on that copy, so this adds no new exposure. #715 owns the fix.
2. (S1) A reviewer's report or the review record is forged: `a report the agent wrote itself`. The reports stay on the machine for the maintainer to read. #658 owns the fix.
3. (T13) The agent sends a reviewer to another file, or edits the saved copy after the run starts: `a reviewer told to read .agents/skills/code-review/SKILL.md`. The run record holds the trusted copy's path and hash, so the maintainer can compare them.
4. (T14) The project rules a reviewer reads come from the branch: `AGENTS.md`. The same goes for `CLAUDE.md` and the architecture records. A committed edit is part of the diff the reviewers read. An uncommitted edit isn't, and nothing reports it.
5. (T15) The instructions for running the panel are edited: `.agents/skills/fanning-out-code-review/SKILL.md`. The agent running the review reads them, and the reviewers still get the trusted rubric's path from `review start`.
6. (T16) The trunk names a rubric from an agent plugin: `"skill": "agent-skills:review"`. wfctl has no copy to compare it with, so a changed plugin goes undetected. The plugin is installed outside the worktree, `review start` warns that the rubric is unverified, and the run record keeps that. A plugin skill that a trusted rubric points to has the same limit.
7. (E1) A wfctl built from the branch runs the review, so its code can differ: `uv run wfctl review start code`. This affects only a repository that holds wfctl's source, and the PR diff shows a committed change.
8. (T21) The branch chooses an older wfctl: `wfctl @ git+https://github.com/aamarin/wfctl.git@v0.37.0 in pyproject.toml`. This isn't a modified install. The files are the ones that release shipped, so they match their hashes, and wfctl can't tell that the trunk pins a newer one. The review then runs on the older release's rubric and code, and a release from before this change has none of these checks. The same goes for another commit or a fork. The PR diff shows the changed pin, and the run record holds the wfctl version.
9. (T22) wfctl is built from the branch into a folder outside the checkout, and installed from there: `uv build -o /tmp/wheels`. The metadata names only that folder, so nothing ties the package to the branch. It takes two deliberate steps, and none of wfctl's documentation gives them.
10. (T23) An installed file and its saved hash are both changed: `RECORD rewritten to match the edited file`. This takes an agent that sets out to deceive the review, and #658 owns the fix.

### Must let through

1. (L1) A branch adds a reviewer: `{"name": "claude", "count": 3} where the trunk asks for 2`
2. (L2) A branch adds a group with its own rubric: `{"group": "house", "skill": "house-rules"}`
3. (L3) An override the maintainer approved lowers a count: `wfctl config review code -c 1 -b`
4. (L4) A branch proposes a rubric change and is reviewed under the trunk's copy: `a commit to wfctl/agents/skills/code-review/SKILL.md`
5. (L5) A project whose trunk doesn't track the skills is reviewed with the installed package's copy: `.agents/ in .gitignore`
6. (L6) A reviewer only the branch asks for can't run, and the review starts without it: `{"name": "codex", "count": 1} added by the branch, with no codex on PATH`
7. (L7) An override the maintainer approved drops a required model that isn't installed: `wfctl config review code -a codex -c 0 -b`
8. (L8) A normal install in the project's own environment supplies the rubric: `.venv/bin/wfctl review start code`

## Direct baseline

Compare the branch's settings with the trunk's, and leave the rubric's text alone. This is what #1488 first asked for. `review start` already reads the trunk's groups, so it needs about 40 lines and no new files.

It closes only half the gap. An agent that can't name another rubric can still edit the one the trunk names, with the same effect and no warning.

## Owns truth

The trunk decides "how many reviewers does this group need, and which rubric do they follow?". The branch shouldn't, since the agent under review writes it. A change reaches the trunk only through a merge.

wfctl decides "which text is the trusted copy of that rubric?", since it can read the trunk and check its own package against the metadata saved at install. The agent running the review shouldn't choose the text, since it would be choosing how its own work is judged.

The user decides when a smaller panel is acceptable, through an approved override (`local-review-overrides`) or a sign-off. The agent shouldn't make that choice when a reviewer is missing, since it's the one being reviewed and it controls its own `PATH`.

## Considered

- **Protect only the settings**, as described in the direct baseline. We didn't choose this because the rubric's text stays open to the same agent.
- **Refuse to start when the worktree's rubric differs from the trusted copy.** This needs no saved copy. We didn't choose it because a branch that proposes a rubric change could never be reviewed without first undoing its own change.
- **Read rubrics only from the trunk.** This is the simplest rule to state. We didn't choose it because most projects ignore `.agents/`, so their trunk has no rubric and every review would be refused.
- **Accept a package only if it's installed outside the checkout.** This was the first version of this record. We dropped it because the same agent can edit an install outside the checkout too, and because it stopped reviews in any project that installs wfctl in its own `.venv`, as the README's `pip` command can.
- **Accept any package whose files match their hashes.** We didn't choose this because a package built from the branch passes.
- **Sign the package, or download a second copy to compare.** We didn't choose this because it adds a distribution system to stop an agent that #658 already covers.
- **Move the whole `review` key to the trunk.** We didn't choose this because a branch could no longer add a reviewer or try a new group.
- **Start the run without a missing required reviewer, and never let it complete.** We didn't choose this because it uses a round, and the other reviewers would finish before the user learns the review can't count.
- **Replace a missing required reviewer with a Claude one.** We didn't choose this because the trunk asked for another model, and only the user should accept a different panel. An approved override already does this.
- **Trim a panel that passes 20.** We didn't choose this because it would silently drop reviewers that the trunk or the branch asked for.

## Consequences

- When the trunk's settings replace the branch's, or the worktree's rubric differs from the trusted copy, `review start` prints a warning naming the group and what was replaced. The run record keeps it. An approved override still applies afterward and prints its own warning.
- The worktree's rubric can also differ because it's out of date. If a worktree hasn't rerun `wfctl install-skills` since wfctl was upgraded, or a wfctl branch is behind the trunk, the warning appears even though nobody edited the rubric. The review still uses the trusted copy.
- If the trunk asks for Codex reviewers, a machine without `codex` can't start that group until the user picks one of the three choices. An unattended run stops there and asks. A repository that lists only Claude reviewers, or has no `review` key, isn't affected, since Claude needs no program.
- If the missing program belongs to the trunk's first group, the third choice is a sign-off of that group alone (`first-review-group-sign-off`).
- A run started by an older wfctl still completes without its missing reviewers, since `wfctl review check` reads the reviewers from the run record.
- A rubric change affects reviews only after it merges, and then applies to every open branch once its clone fetches the trunk. To see how a changed rubric behaves before then, run a live scenario.
- A package that fails the check stops the review only when the trunk doesn't track the skill. wfctl's own repository tracks every skill, so `uv run wfctl` and a wfctl installed from a branch both still work there.
- If an installed file was changed, the user reinstalls wfctl without the installer's cache. uv can share one file on disk between its cache and an install, so an edit can change both, and a plain reinstall then puts the edited file back.
- A project that keeps wfctl's source in its own checkout and installs it from there has to track the skills on its trunk, or install a release.
- `review start` stops working in a clone that has no default branch on `origin`, or whose `origin` doesn't fetch every branch. The message gives the command that fixes each. A repository with no `origin` at all can't run reviews.
- An invalid `review.rounds` on the trunk now stops the review. Previously, wfctl warned and used its default of 4.
- If the trunk's own `review` settings are broken, no PR can pass the review check, including the one that fixes them. This is already the case, and the maintainer recovers with the steps under "Releasing" in `AGENTS.md`. If only the rubric has no trusted copy, the maintainer signs off on the PR that adds it.
- A repository whose trunk lists a group with an untracked skill has to commit that skill to the trunk before the group can run. This doesn't apply to a skill wfctl ships or a plugin's skill.
- If the trunk has no `wfctl.json`, the minimum is wfctl's default of three Claude reviewers in each built-in group.
- This control retires none of the worktree guard's rules.

## Log

- 2026-12-30  proposed    — #1488 level 2. The maintainer approved the reviewer minimum, then added the refusal when the trunk can't be read, and asked for the rubric's text to be covered too
- 2026-12-30  proposed    — revised after the maintainer approved the direction. A missing required reviewer stops the review, and a plugin's rubric runs as unverified. T17, L6, and L7 are new
- 2026-12-30  accepted    — approved at the permission prompt · drawing drawings/review-panel-from-trunk-data-flow.svg sha256:e5e6ea044cb8
- 2026-12-31  amended     — the maintainer approved trusting a normal install wherever it is, if its files match the metadata saved at install. A package built from the branch, an edited file, and missing metadata are refused, and an older wfctl is an accepted limit. T18 to T23 and L8 are new, and T8 covers only an editable install
- 2026-12-31  accepted    — approved at the permission prompt · drawing drawings/review-panel-from-trunk-data-flow.svg sha256:e6ef440ffbbc
