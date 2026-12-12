# Data model

## Override file

`<git common dir>/wfctl/config.json`

A write holds a lock on `<git common dir>/wfctl/config.lock` while it reads and replaces the file, so two worktrees writing at once don't lose a change. The first write creates the lock, and it stays after the last override is removed. Deleting it would let one writer lock the old file and another lock a new one.

```json
{
  "version": 1,
  "review": {
    "clone": { "code": { "claude": { "model": "sonnet" } } },
    "branches": { "1154-config-command": { "security": { "claude": { "count": 2 } } } }
  }
}
```

| Field | Rule |
| --- | --- |
| `version` | `1`. Any other value makes the file unreadable. |
| `clone`, `branches.<name>` | Maps a group to a map of agent to override. |
| `count` | A whole number, 0 or more. 0 drops the agent. |
| `model` | A name from the agent's list (R3). |

An unknown key or a wrong type makes the file unreadable. An empty group or scope is removed when written, and a file with nothing left is deleted.

## Applying it

1. Start from the group's reviewers, grouped by agent in the order they first appear.
2. For each agent and each field, take the branch value, then the clone value, then `wfctl.json`.
3. Append an agent the group didn't have. It needs a count, and an override with only a model for such an agent is a problem.
4. A count of 0 drops the agent.
5. Number the ids again, such as `c1`, `c2`.
6. A total of 0, or more than 20, is a problem, and so is a group the file names that no list has.

A branch scope applies only on the branch it names. A detached HEAD has none.

## Effective panel

Each reviewer holds `id`, `model` (the agent), `command`, and `requested_model`, which is empty when no override sets one. The panel also holds the source of each agent's count and model: `branch`, `clone`, or `wfctl.json`.

## Run record

`run.json` gains `requested_model` on each reviewer that has one, and `overrides`, a list of the warning lines the start printed. A record with neither is the same as before, and a later override never rewrites it.
