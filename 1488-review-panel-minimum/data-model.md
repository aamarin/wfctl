# Data model

## Applying the minimum

For each group the trunk lists:

1. Start from the branch's reviewers for that group, in the branch's order. If the branch's `wfctl.json` doesn't list the group, or the branch has no such file, use the trunk's group as it is. Warn only if the branch removed it, as described below.
2. For each model the trunk asks for, add reviewers to the end until the count reaches the trunk's.
3. Take the rubric name from the trunk.
4. Number the reviewers again. If nothing was added, the IDs are the same as today.
5. A total above 20 is a problem that names the group.

A group only the branch lists doesn't change. The approved overrides apply after this.

`with_minimum` returns the groups, the group and model pairs whose count came from the trunk, a warning for each replaced setting, and any problems.

## Removed groups

The branch removed a group if all three are true:

1. The trunk's `wfctl.json` lists it.
2. `wfctl.json` lists it at the merge base, the commit where the branch left the trunk.
3. The working tree's `wfctl.json` doesn't list it, or the file is gone.

"Lists" means the file has an entry for the group. A default that wfctl fills in for `security` or `code` doesn't count. If the second is false, the trunk added the group later, and nothing prints. wfctl reads the merge base only when the first and third are true.

## Required models

In a group the trunk lists, a model is required if it has reviewers in the final panel and either is true:

1. The trunk asks for that model.
2. An override sets its count.

Every other model is optional.

## Trusted copy

`rubric/` in the run's private report folder, with one folder per skill. It holds the installed package's skills, with each skill the trunk tracks replaced by the trunk's.

1. A skill is replaced as a whole. Files from two sources never mix inside one skill.
2. Only regular files are copied. A symbolic link on the trunk is left out.
3. A `.agents/skills/<skill>` link is rewritten as a relative one only when the copy holds that skill. A bare `.agents/skills/`, which refers to the project's own skills, stays as it is.

The hash is a SHA-256 over each file's path and content, in sorted order, after the links are rewritten.

## Run record

`run.json` gains two fields. An older record has neither, and every reader treats that as today.

```json
{
  "rubric": {
    "source": "trunk",
    "path": "<reports folder>/rubric/code-review/SKILL.md",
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
| `rubric.source` | `trunk`, `package`, `plugin`, or `branch` |
| `rubric.path`, `rubric.hash` | Only for `trunk` and `package` |
| `rubric.differs` | The rubric and directly linked skills whose worktree copy differs or is missing. Empty when all match. Only for `trunk` and `package` |
| `rubric.unverified` | `true`, only for `plugin` |
| `replaced` | The warning lines for replaced settings and removed groups. Left out when there are none. Separate from `overrides`, since an entry there means a person approved the change |

`rubric` says which instructions the run was given. No field says whether a reviewer followed them.
