# Command output

`origin/main` stands for whichever ref wfctl read.

## `wfctl review start <group>`

One new line follows `reports:`, and the panel skill gives its value to each reviewer:

| Rubric | Line |
| --- | --- |
| From the trunk or the package | `rubric: <reports folder>/rubric/<skill>/SKILL.md` |
| Of a group only the branch lists | `rubric: .agents/skills/<skill>/SKILL.md` |
| From a plugin | `rubric: <plugin>:<skill>` |

New warnings print before the override warnings:

```text
⚠ code: this branch would run 1 claude reviewer, but origin/main asks for 2, so origin/main's count replaces it
⚠ code: this branch would use the rubric quick-look, but origin/main names code-review, so origin/main's rubric replaces it
⚠ code: this branch removed the group from wfctl.json, but origin/main lists it, so origin/main's settings run
⚠ code: this branch doesn't list the group, but origin/main does, so origin/main's settings run. wfctl can't read wfctl.json at a1b2c3d, where the branch left origin/main, so it can't tell whether the branch removed the group
⚠ code: this worktree's clean-code differs from the trusted copy, so reviewers are given the trusted copy
⚠ code: this worktree has no code-review, so reviewers are given the trusted copy
⚠ code: wfctl can't check the text of agent-skills:review, since it comes from a plugin. The run records it as unverified
```

The line for a removed group prints only when the branch removed it. A branch that never listed the group prints nothing.

A plugin's rubric gets the plugin's line and warning in every group, including one only the branch lists.

## Refusals of `wfctl review start`

Every refusal follows the same four rules:

1. It exits 1, writes no run, and uses no round.
2. The first line names what's wrong. The lines under it say how to fix it.
3. wfctl prints a fix only if it works in that situation. The case for each refusal follows the printed fix, then checks that the same command starts the review.
4. wfctl checks the causes in this order and prints the first one it finds.

| ID | Cause | Case |
| --- | --- | --- |
| R1 | The clone has no remote named `origin` | C62 |
| R2 | `origin` doesn't fetch every branch | C25 |
| R3 | The clone has no `origin/HEAD` | C24 |
| R4 | Origin's default branch is the branch under review | C57 |
| R5 | The trunk that `wfctl.json` names has no branch on `origin` in this clone | C56 |
| R6 | The trunk's `wfctl.json` can't be read, or its `review` key isn't valid | C22, C51 |
| R7 | `review.rounds` on the trunk isn't valid | C23 |
| R8 | A group has more than 20 reviewers | C30 |
| R9 | The trunk tracks the rubric, or a skill it leads to, in a form wfctl can't use | C59 |
| R10 | The installed wfctl has the skill, and its install metadata doesn't back it up | C29, C72, C74, C75, C76, C78 |
| R11 | Neither the trunk nor wfctl has the skill | C20, C52, C53, C54 |
| R12 | A linked file is only in the worktree | C68 |
| R13 | A required model has no command on the trunk | C69 |
| R14 | A required model's program isn't installed | C7, C31, C35 |

The refusals wfctl already has, such as the one for a branch that names no issue, keep their text and their place. R13 and R14 come after the checks for new commits, the first group, and the round limit.

### R1 to R5: the clone's trunk can't be trusted

```text
✗ this clone has no remote named origin, so wfctl can't tell which branch is the trunk
  Add it with git remote add origin <url>, then run git fetch origin and git remote set-head origin --auto.
✗ origin doesn't fetch every branch, so its default branch can't be trusted; run git config remote.origin.fetch '+refs/heads/*:refs/remotes/origin/*' and git fetch
✗ no default branch on origin to read the setting from; run git remote set-head origin --auto
✗ this clone says origin's default branch is 1488-review-panel-minimum, the branch under review
  Run git remote set-head origin --auto. If origin's default branch really is this one, review from another branch.
✗ wfctl.json on origin/main sets trunk to develop, but this clone has no origin/develop
  Run git fetch origin. If origin has no develop branch, fix trunk in wfctl.json on origin/main.
```

The second and third are the messages wfctl prints today for the security settings.

### R6 to R8: the trunk's settings don't give a panel

R6 keeps the message wfctl prints today, which names the file and the problem.

```text
✗ review.rounds on origin/main isn't a whole number of 0 or more
  Fix it in wfctl.json on origin/main.
✗ review group 'code' has 21 reviewers: 12 from origin/main and 9 this branch adds. A group has at most 20
  Remove some of the reviewers this branch adds in wfctl.json.
```

R8 also stops `review groups`, `relay`, and `config review`, as a count above 20 in `wfctl.json` does today. R1 to R5 and R7 don't.

### R9 to R12: the rubric has no trusted copy

The first line says which skill, then why. If the rubric itself is the problem, it starts `code-review has no trusted copy`. If a link leads to the skill, it names the rubric, the skill, and the file that holds the link:

```text
✗ code: code-review has no trusted copy: origin/main tracks it as a symbolic link, which wfctl doesn't follow
  Commit the skill's files to origin/main in its place, or ask the user to sign off.
✗ code: code-review has no trusted copy: origin/main tracks it without a SKILL.md
  Commit .agents/skills/code-review/SKILL.md to origin/main, or ask the user to sign off.
✗ code: house-rules has no trusted copy: origin/main doesn't track it, and wfctl doesn't ship it
  Commit .agents/skills/house-rules/ to origin/main, with git add -f if Git ignores it, or ask the user to sign off.
✗ code: code-review leads to house-rules, which has no trusted copy: origin/main doesn't track it, and wfctl doesn't ship it. The link is in clean-code/SKILL.md
  Commit .agents/skills/house-rules/ to origin/main, with git add -f if Git ignores it, or ask the user to sign off.
✗ code: code-review leads to house-rules/references/limits.md, which only this worktree has. The link is in code-review/SKILL.md
  Commit .agents/skills/house-rules/ to origin/main with that file in it, or remove the link there, or ask the user to sign off.
```

R9 and R10 use the same first line as R11 when a link leads to the skill. The path in an R9 fix is the one the trunk tracks, which can be under `wfctl/agents/skills/`.

R10 has five reasons. wfctl checks them in this order and prints the first one it finds after `code-review has no trusted copy: origin/main doesn't track it, and `:

| Reason | Text |
| --- | --- |
| The metadata is missing, was changed, or can't be read | `this wfctl's install record is missing or damaged` |
| An editable install inside the checkout | `this wfctl runs from source files in the checkout under review, at vendor/wfctl` |
| Built from a folder or file inside the checkout | `this wfctl was built from the checkout under review, at vendor/wfctl` |
| Built from a commit that this repository has and the trunk doesn't | `this wfctl was built from a1b2c3d, a commit that isn't on origin/main` |
| One of the skill's files is missing or doesn't match its saved hash | `this wfctl's code-review/SKILL.md isn't the one that was installed` |

The fix reinstalls wfctl in the environment it runs from. For the last four reasons, it's one command:

```text
  Reinstall wfctl from GitHub, or ask the user to sign off:
    uv pip install --reinstall-package wfctl --no-cache --python <python> git+https://github.com/aamarin/wfctl.git
```

If the install record is missing or damaged, the installer can fail on it. The user deletes the record first:

```text
  Delete wfctl's install record and reinstall wfctl from GitHub, or ask the user to sign off:
    rm -r <site-packages>/wfctl-0.38.0.dist-info
    uv pip install --reinstall-package wfctl --no-cache --python <python> git+https://github.com/aamarin/wfctl.git
  This installs the newest wfctl. If this project uses another version, add @ and its tag to the end of the address.
```

1. `<python>` is the full path of the Python that runs this wfctl. The command works in a project's `.venv` and in the environment `uv tool install` makes. wfctl quotes each path for the shell.
2. The `rm` line prints only if the running wfctl has a metadata folder.
3. If `INSTALLER` says `uv`, the command is the one above. Otherwise, it's `<python> -m pip install --force-reinstall --no-deps --no-cache-dir <address>`. If that Python has no pip, it's the uv command.
4. The address names a commit only when a file was changed or is missing, and the metadata gives one. It's then `git+<the address in the metadata>@<commit>`, so the project keeps its version. By then, the metadata and the source have passed their checks. For every other reason, the metadata can't be trusted or names the branch's own build, so the address is the one above.
5. For the three reasons about the checkout, one more line prints: `If this project's settings install wfctl from there, have them name a release, or the next uv run brings it back.`

R10 applies only to a skill the package ships. If the package doesn't ship it, R11 applies, since reinstalling wfctl wouldn't help.

### R13 and R14: a required reviewer can't run

```text
✗ codex: review.commands on origin/main has no command for it, and an override asks for 2 codex reviewers in security
  Add the command on origin/main, or ask the user to approve an override that drops codex, or to sign off:
    wfctl config review security -a codex -c 0 -b
    wfctl review sign-off
✗ codex: `codex` not found on PATH, and origin/main asks for 2 codex reviewers in security
  Install it, or ask the user to approve an override that drops or replaces codex, or to sign off:
    wfctl config review security -a codex -c 0 -b
    wfctl review sign-off
```

If the missing model is the only one in the group, wfctl refuses to drop it, since that leaves no reviewers. The message then gives two commands, and the first adds a replacement:

```text
    wfctl config review rabbit -a claude -c 2 -b
    wfctl config review rabbit -a codex -c 0 -b
```

If an override asked for the model, the R14 line names the override in place of `origin/main`. For the trunk's first group, the last line is the existing hint for signing off on that group alone.

## `wfctl config review --show-origin`

The source of a count is `origin/main` whenever `origin/main` supplied it, including for a group the branch doesn't list. Otherwise it's `wfctl.json`, `clone`, or `branch`, as today.

## Unchanged

The header line, the roster lines, the override warnings, and the line for an optional reviewer that can't run.
