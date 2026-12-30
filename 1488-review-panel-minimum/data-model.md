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

Every other model is optional.

## Trusted copy

`rubric/` in the run's private report folder, with one folder per skill. It holds the installed package's skills, with each skill the trunk tracks replaced by the trunk's.

1. The trunk tracks a skill when it has an entry at `.agents/skills/<skill>`. If it has none there, wfctl looks at `wfctl/agents/skills/<skill>`, where wfctl's own repository keeps its skills. The first one found is used.
2. A skill is replaced as a whole. Files from two sources never mix inside one skill.
3. Only regular files are copied. A symbolic link on the trunk is left out.
4. `review start` refuses if the trunk tracks the rubric, or a skill its links lead to, as a symbolic link, or if that skill's `SKILL.md` is one. It also refuses if the trunk tracks the rubric's folder with no `SKILL.md`. It never uses the package's text in place of a skill the trunk tracks.

The hash is a SHA-256 over each file's path and content, in sorted order, after the links are rewritten.

### Which text is a link to a skill

wfctl looks for two forms in every text file of a skill's folder:

1. `.agents/skills/<name>`, with or without a path after it.
2. A `../` path. wfctl resolves it from the folder of the file that holds it. It points to `<name>` when it lands inside the `<name>` folder directly under the skills folder, and `<name>` isn't the skill that holds the file.

A name is lowercase letters, digits, and hyphens. That's why a bare `.agents/skills/` and a placeholder such as `.agents/skills/<skill>` aren't links.

What happens next depends on whether the copy has a folder with that name:

| The copy | The path | Result |
| --- | --- | --- |
| Has the folder | Either form | It's a link, and wfctl follows it |
| Doesn't have it | `.agents/skills/<name>`, or a `../` path that ends in `<name>/SKILL.md` | It's a link with no trusted copy, so `review start` refuses |
| Doesn't have it | Any other `../` path, and the worktree has `.agents/skills/<name>/` | The same refusal, since only the worktree has the text |
| Doesn't have it | Any other `../` path, and the worktree has no such folder | It isn't a skill, so wfctl ignores it |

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
