# Command contract

## `wfctl config review [group] [options]`

| Long | Short | Value |
| --- | --- | --- |
| `--model` | `-m` | model name |
| `--agent` | `-a` | `claude`, `codex`, or another agent the trunk has a command for |
| `--count` | `-c` | 0 or more |
| `--rounds` | `-r` | always refused |
| `--local` | `-l` | the scope, and the default for a write |
| `--branch` | `-b` | the scope |
| `--unset` | `-u` | none |
| `--show-origin` | `-o` | none |

A read is `wfctl config review`, with at most a group, `--show-origin` or `-o`, and `--help`. Every other form is a write, for the command and for the guard. A write that changes nothing, such as `-l` alone, is refused.

A write is checked against the panel on the current branch. If a branch override hides a value written for the clone, the output says so:

```text
  this branch keeps opus (branch override)
```

Tab completes `group` from the working tree's `wfctl.json` and the default groups.

### Read output

```text
security  reviewing-security  s1 s2 s3 claude
code      code-review         c1 c2 c3 claude sonnet
```

With `--show-origin`, one line per group and agent:

```text
code  claude  count 3 (wfctl.json)  model sonnet (clone)
```

An agent with no requested model prints `model not set`.

### Write output

```text
✓ code: claude reviewers use sonnet in every worktree of this clone
  undo: wfctl config review code --unset
```

### Refusals

Each exits 1, writes nothing, and names the fix.

1. A write with no group, except `--unset`.
2. `-l` with `-b`, or `-b` on a detached HEAD.
3. `--rounds`, naming `review.rounds` on the trunk.
4. A model for an agent that takes none, naming `review.commands` on the trunk.
5. An unknown group, agent, or model.
6. An agent with no reviewer command on the trunk.
7. A count change on a group with more than one agent and no `-a`.
8. A new agent with no `-c`.
9. A group left with no reviewers, or more than 20.
10. A write with `-a` alone, or `-u` with `-m` or `-c`.
11. A write under Codex or Bob Shell, under Claude Code without the guard hook, or from any other shell with no terminal.
12. A clone write for a group only this branch's `wfctl.json` has, which asks for `-b`, since every other worktree would lose its reviews.

A clone write reaches every worktree, so refusals 7 to 9 read both this branch's copy of the group and the trunk's, with no branch override applied. A clone unset reads both copies for refusal 9 too, and a refusal for the trunk's copy says so. An unset checks only the group it names. On the trunk branch, the command reads the trunk's groups instead of refusing the trunk as the branch under review.

`--unset` accepts a group that only the override file names, so a stale override can be removed.

## `wfctl review start`

With an override for the group:

```text
⚠ code: claude reviewers use sonnet (clone override). Remove it with `wfctl config review code --unset`
c1 claude model=sonnet
```

The other overrides print one line each:

```text
⚠ code: 1 claude reviewer instead of 3 (branch override). Remove it with `wfctl config review code --unset -b`
⚠ security: codex reviewers dropped (clone override). Remove it with `wfctl config review security --unset`
⚠ code: 2 codex reviewers added (clone override). Remove it with `wfctl config review code --unset`
```

The `model=` word appears only when a model is requested, so output without an override doesn't change.

## Worktree guard

| Command | Result |
| --- | --- |
| a read, in any form | passes |
| text that only names the command | passes |
| a lone, plain `wfctl config review …` write in default, accept-edits, or plan mode | asks |
| any other write | refused |
| a shell write naming `.git/wfctl` or `wfctl/config.json` | refused |
