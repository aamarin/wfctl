# Data model

## Applying the minimum

The minimum applies to every group the trunk has. That always includes `security` and `code`. If the trunk's `wfctl.json` leaves one out, or the trunk has no such file, wfctl's default of three Claude reviewers is the trunk's count for it.

For each of those groups:

1. Start from the branch's reviewers for that group, in the branch's order. If the branch's `wfctl.json` doesn't list the group, or the branch has no such file, use the trunk's group as it is. Warn only if the branch removed it, as described below.
2. For each model the trunk asks for, add reviewers to the end until the count reaches the trunk's.
3. Take the rubric name from the trunk.
4. Number the reviewers again. If nothing was added, the IDs are the same as today.
5. A total above 20 is a problem that names the group.

A group only the branch lists doesn't change. The approved overrides apply after this.

`with_minimum` returns the groups, the source of each count, a warning for each replaced setting, and any problems. `apply_overrides` takes those sources as an argument, and uses one wherever no override sets the count.

The source of a count is the trunk's ref, such as `origin/main`, whenever the trunk supplied it. That covers a count that replaced the branch's, a model the branch left out, and a group the branch doesn't list. The source is `wfctl.json` when the branch's own count runs, and when neither file lists the group, as today.

## Removed groups

The branch removed a group if all three are true:

1. The trunk's `wfctl.json` lists it.
2. `wfctl.json` lists it at the merge base, the commit where the branch left the trunk.
3. The working tree's `wfctl.json` doesn't list it, or the file is gone.

In this section, "lists" means the file has an entry for the group. A default that wfctl fills in for `security` or `code` doesn't count. If the second is false, the trunk added the group later, and nothing prints. wfctl reads the merge base only when the first and third are true.

wfctl reads only the group names from the merge base's file, so a mistake elsewhere in that file doesn't matter. If wfctl can't read the names at all, such as when the file isn't valid JSON, the trunk's group still runs. The warning then says wfctl couldn't tell whether the branch removed it. Refusing would leave the user with no fix, since a branch can't change an old commit.

## Required models

In a group the trunk has, a model is required if it has reviewers in the final panel and either is true:

1. The trunk asks for that model.
2. An override sets its count.

Every other model is optional. That includes every model in a group only the branch lists, even when an override sets its count.

A model can't run if its program isn't on `PATH`, or if the trunk's `review.commands` has no command for it. wfctl already rejects a trunk that lists a model with no command, so a required model can only be in the second state when an override asks for it. That happens when the trunk drops the command after the override was approved.

## Trusted copy

`rubric/` in the run's private report folder, with one folder per skill. It holds each skill the installed package can supply, with each skill the trunk tracks replaced by the trunk's.

1. The trunk tracks a skill when it has an entry at `.agents/skills/<skill>`. If it has none there, wfctl looks at `wfctl/agents/skills/<skill>`, where wfctl's own repository keeps its skills. The first one found is used.
2. A skill is replaced as a whole. Files from two sources never mix inside one skill.
3. Only regular files are copied. A symbolic link on the trunk is left out.
4. `review start` refuses if the trunk tracks the rubric, or a skill its links lead to, as a symbolic link, or if that skill's `SKILL.md` is one. It also refuses if the trunk tracks the rubric's folder with no `SKILL.md`. It never uses the package's text in place of a skill the trunk tracks.

### When the installed package can supply a skill

Where the package is installed doesn't matter. wfctl reads three files from the metadata folder that pip and uv write at install, such as `wfctl-0.38.0.dist-info`. None of them needs the network:

1. `direct_url.json` says where wfctl was installed from, and whether the install is editable. An install from a package index has no such file.
2. `RECORD` lists every installed file with its hash, including `direct_url.json`.
3. `INSTALLER` names the tool that installed wfctl. wfctl uses it only to choose the reinstall command, so a missing one doesn't stop a review.

The metadata has to belong to the wfctl that's running. It does if its folder is beside the package's folder, or if it describes an editable install and the folder it names holds the running package. wfctl ignores any other copy's metadata.

wfctl checks these in order, and the first failure means the package can't supply the skill:

| Check | Fails when |
| --- | --- |
| The metadata can be read | There's no metadata for the wfctl that's running, or `direct_url.json` isn't valid. For an install that isn't editable, also when `RECORD` is missing, one of the skill's files has no hash in it, or `direct_url.json` doesn't match its own hash there |
| The package isn't source in the checkout | The install is editable, and the package's folder is inside the checkout under review |
| The package wasn't built from the branch | The source is a folder or file inside the checkout, or a commit that this repository has and the trunk doesn't |
| The files are the installed ones | One of the skill's files is missing or doesn't match its hash. An editable install skips this check, since `RECORD` doesn't list its files |

Paths are compared after symbolic links are followed. "The checkout" is the worktree under review, so a package built from another worktree isn't built from this branch.

A package can also come from a Git repository on this machine, such as `git+file:///home/me/app/vendor/wfctl`. If that repository is in a folder inside the checkout, the source counts as inside it, whatever the commit is. If it's the checkout's own repository, only the commit decides.

To check the commit, wfctl asks Git whether this repository has it. In a partial clone, Git would try to download a commit it doesn't have. That's why the check runs with Git's downloads off, inside `offline_git` in `wfctl/core/_paths.py`. A commit Git can't find that way is one this repository doesn't have.

wfctl hashes the same bytes it copies, so a file can't change between the check and the copy. For an install that isn't editable, it copies only the files `RECORD` lists, and an extra file is ignored. It skips `__pycache__`, since pip lists compiled files there with no hash.

The checks run for each skill. One changed file stops a review only if the rubric leads to that skill and the trunk doesn't track it. wfctl's own repository tracks every skill, so no check can stop a review there.

If the package fails, wfctl still reads which skills it ships, but only to choose the message. It never copies their text.

**A changed file and an older version are different.** A changed file doesn't match its hash, and the review is refused. An older wfctl matches every hash, because those are the files its release shipped. wfctl accepts it, and `method.wfctl` in the run record already holds its version (T21 in `review-panel-from-trunk`).

The hash is a SHA-256 over each file's path and content, in sorted order, after the links are rewritten.

### Which text is a link to a skill

wfctl looks for two forms in every text file of a skill's folder:

1. `.agents/skills/<name>`, with or without a path after it. Nothing but `./` can come before it as part of the same path, so `/home/me/app/.agents/skills/clean-code/` isn't a link.
2. A `../` path. wfctl resolves it from the folder of the file that holds it. It points to `<name>` when it lands inside the `<name>` folder directly under the skills folder, and `<name>` isn't the skill that holds the file.

A name is lowercase letters, digits, and hyphens. That's why a bare `.agents/skills/` and a placeholder such as `.agents/skills/<skill>` aren't links.

If the package ships the skill and can't supply it, and the trunk doesn't track it, any path to it is a link with no trusted copy, so `review start` refuses. Otherwise, what happens next depends on whether the copy has a folder with that name:

| The copy | The path | Result |
| --- | --- | --- |
| Has the folder, and the file the path names | Either form | It's a link, and wfctl follows it |
| Has the folder without that file, and the worktree has the file | Either form | `review start` refuses, since only the worktree has the text |
| Has the folder without that file, and the worktree doesn't have it either | Either form | wfctl follows the link to the skill and ignores the missing file |
| Doesn't have it | `.agents/skills/<name>`, or a `../` path that ends in `<name>/SKILL.md` | It's a link with no trusted copy, so `review start` refuses |
| Doesn't have it | Any other `../` path, and the worktree has `.agents/skills/<name>/` | The same refusal, since only the worktree has the text |
| Doesn't have it | Any other `../` path, and the worktree has no such folder | It isn't a skill, so wfctl ignores it |

A path that names only a skill's folder has no file to look for, so the first row covers it.

For example, a shipped skill mentions `../../drawings/`, which is a folder for architecture drawings and not a skill. A path that lands outside the skills folder, such as `../../docs/rules.md`, is ignored too.

wfctl follows links from the rubric to each skill it reaches, and from there to the next, until it finds no new one. Every skill it reaches has to be in the copy.

### Rewriting the links

wfctl rewrites each `.agents/skills/<name>` link as a relative one when the copy has that skill. It does this in every file of the copy, including files in a subfolder such as `references/`, and works out the path from where the file is. A `../` path already points inside the copy, so it stays as it is. So does a bare `.agents/skills/`, which refers to the project's own skills.

### Comparing with the worktree

wfctl compares the rubric, and each skill it links to directly, with `.agents/skills/<skill>/` in the worktree. It compares the text before the links are rewritten.

Only the files in the trusted copy count. The skill differs if one of them is missing from the worktree or has other content there. A file only the worktree has doesn't count, since the reviewers aren't given it. `install-skills` leaves such a file behind when a release drops it, so counting it would print a warning that running the command again can't clear.

## Run record

`run.json` gains two fields. An older record has neither, and every reader treats that as today.

```json
{
  "rubric": {
    "source": "trunk",
    "path": "rubric/code-review/SKILL.md",
    "hash": "<sha-256 of rubric/>",
    "differs": ["code-review"]
  },
  "replaced": [
    "code: this branch would run 1 claude reviewer, but origin/main asks for 2, so origin/main's count replaces it"
  ]
}
```

| Field | Rule |
| --- | --- |
| `rubric.source` | `trunk`, `package`, `plugin`, or `branch`. A plugin's rubric is always `plugin`, even in a group only the branch lists |
| `rubric.path` | Relative to the run's report folder, since the folder's full path can differ on another machine (`1175-review-folders-value`). Only for `trunk` and `package` |
| `rubric.hash` | Only for `trunk` and `package` |
| `rubric.differs` | The rubric and directly linked skills whose worktree copy differs or is missing. Empty when all match. Only for `trunk` and `package` |
| `rubric.unverified` | `true`, only for `plugin` |
| `replaced` | The warning lines for replaced settings, for removed groups, and for a group wfctl couldn't tell was removed. Left out when there are none. Separate from `overrides`, since an entry there means a person approved the change |

`rubric` says which instructions the run was given. No field says whether a reviewer followed them.
