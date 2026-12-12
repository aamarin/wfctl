# Override the review panel on one machine

Contexts: evidence-and-derivation, worktree-guard, agent-host

## Problem

The review-effectiveness trial (#1038, #1062) needs a different panel, such as Claude reviewers on Sonnet, across the worktrees of one clone, without committing trial settings or rebasing each branch.

## Behavior

`wfctl config review [group] [options]`. With no options it shows the effective panel, and `--show-origin` shows where each value comes from.

| Long | Short | Meaning |
| --- | --- | --- |
| `--model` | `-m` | reviewer model |
| `--agent` | `-a` | reviewer agent |
| `--count` | `-c` | reviewer count |
| `--rounds` | `-r` | refused, trunk-protected (#723) |
| `--local` | `-l` | all worktrees of the clone (default for writes) |
| `--branch` | `-b` | this branch |
| `--unset` | `-u` | remove what the command names |
| `--show-origin` | `-o` | show each value's source |

1. A write names a group. With no group it is refused and lists the groups.
2. Precedence is branch, then local, then `wfctl.json`.
3. Without `-a`, the agent is inferred from the model. `-c` on a mixed group is refused and names the agents.
4. `--unset` takes no value. With no group it clears every review override at the scope, the one write allowed without a group.
5. `-c 0` drops one agent from a group. A group can't reach zero reviewers.
6. `--rounds` and a Codex `-m` are refused as trunk-protected.
7. An override file wfctl can't read stops `wfctl review start`. It never falls back to the committed panel.
8. An override stays until `--unset`.
9. Every `review start` that uses an override prints a `⚠` line and stores it in the run record.
10. Each write waits for the user's approval. Writes are refused from Codex and Bob Shell.
11. The run record holds the requested model, and each reviewer is started with it. The observed model comes only from the #1143 measurement, and a mismatch is reported, never blocks.

Narrows #791 to dropping a reviewer from a running review.

## Structure

The override file is `wfctl/config.json` under the clone's shared `.git` directory. `cli.py` only routes. The guard decides read or write and asks only for writes, and also refuses a shell command that writes the file.

## Software design decisions

- docs/architecture/design/1154-override-applied-once.md — one function applies local overrides to the resolved panel

## Architecture records

- docs/architecture/local-review-overrides.md
- docs/architecture/reviewer-model-requested-and-observed.md
