# Command output

`origin/main` stands for whichever ref wfctl read. Every refusal exits 1, writes no run, and uses no round.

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
⚠ code: this worktree's clean-code differs from the trusted copy, so reviewers are given the trusted copy
⚠ code: this worktree has no code-review, so reviewers are given the trusted copy
⚠ code: wfctl can't check the text of agent-skills:review, since it comes from a plugin. The run records it as unverified
```

The line for a removed group prints only when the branch removed it. A branch that never listed the group prints nothing.

New refusals:

```text
✗ codex: `codex` not found on PATH, and origin/main asks for 2 codex reviewers in security
  Install it, or ask the user to approve an override that drops or replaces codex, or to sign off:
    wfctl config review security -a codex -c 0 -b
    wfctl review sign-off
```

For the trunk's first group, the last line is the existing hint for signing off on that group alone. If an override asked for the model, the first line names the override instead of `origin/main`.

```text
✗ code: origin/main names the rubric house-rules, but doesn't track it, and wfctl doesn't ship it
  Commit .agents/skills/house-rules/ to origin/main, or ask the user to sign off.
✗ code: the rubric code-review points to house-rules, which has no trusted copy
  Commit .agents/skills/house-rules/ to origin/main, or ask the user to sign off.
✗ review group 'code' has 21 reviewers: 12 from origin/main and 9 this branch adds. A group has at most 20
  Remove some of the reviewers this branch adds in wfctl.json.
✗ review.rounds on origin/main isn't a whole number of 0 or more
  Fix it on origin/main.
✗ no default branch on origin to read the setting from; run git remote set-head origin --auto
```

The refusal for more than 20 reviewers also stops `review groups`, `relay`, and `config review`, as a count above 20 in `wfctl.json` does today.

## `wfctl config review --show-origin`

The source of a count is `origin/main` when the trunk's count replaced the branch's. Otherwise it's `wfctl.json`, `clone`, or `branch`, as today.

## Unchanged

The header line, the roster lines, the override warnings, and the line for an optional reviewer that can't run.
