# Data model

The feature adds no file and no field. It adds one wording to an existing file and reads two existing files.

## Agent accept, a `Log` line

An agent accept is a line in a record's `## Log` section, written by `_append_log` in the usual shape:

```
- 2026-11-30  accepted    — by the agent under auto-approve, with no person asked · drawing drawings/decision-x-data-flow.svg sha256:3f2a…
```

- The word is `accepted` for a proposed record or an amended accepted one, and `redrawn` for an accepted record whose drawing changed.
- The note starts with `AGENT_ACCEPT`, followed by the drawing fingerprints `_sign_off_note` adds.
- `agent_accepted(record)` is True when the last `accepted` or `redrawn` line's note starts with `AGENT_ACCEPT`. A later line from the person's accept makes it False.

The agent's accept can make three transitions, each on a record the trunk's tree didn't have at the merge base and with no `## Threat model`:

| From | To | Log word |
| --- | --- | --- |
| `proposed` | `accepted` | `accepted` |
| `accepted`, last Log line `amended` | `accepted` | `accepted` |
| `accepted`, drawing changed | `accepted` | `redrawn` |

## Approval mode, read only

- `mode.json` in the branch's state dir: `auto_approve` must be `true`. A `revoked` string says why wfctl turned it off.
- `events.jsonl`: the newest `mode` event must turn the mode on and carry no `by` field.

The agent's accept writes neither file.

## Trunk membership, computed

`on_trunk_at_base(repo_root, path)` gives one of three answers. It asks git on each call and stores nothing.

| Answer | Meaning | The agent's accept |
| --- | --- | --- |
| True | the trunk's tree at the merge base has this path | refuses |
| False | the trunk's tree at the merge base doesn't have this path | goes on to the next check |
| None | no trunk, no merge base, an unreadable tree, or a path outside the repository | refuses |
