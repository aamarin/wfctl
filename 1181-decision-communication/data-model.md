# Data model: Decision communication

## Inventory entry

One table per shipped skill folder or command file in `tests/asking_inventory.toml`. The key is the path relative to `wfctl/agents/`, such as `skills/opening-a-change` or `commands/speckit.clarify.md`.

| Field | Type | Required | Meaning |
| --- | --- | --- | --- |
| `asks` | bool | yes | Whether following this file can lead the agent to ask the user |
| `why` | string | yes | One line saying why, and for `asks = false`, any asking phrase the file mentions |
| `reached_through` | string | no | Path relative to `wfctl/agents/` of the wfctl file that links for this one |
| `exception` | string | no | `#<n>`, the issue whose branch owns the missing link |
| `types` | list of strings | when `asks` is true | Drawn from `decision`, `recommendation`, `comprehension`, and `approval` (plan.md § Changes after the first plan review 2) |
| `conflict` | string | no | An instruction in the skill that contradicts the standard, quoted, such as a fixed question string |

Validation rules:

1. Every skill folder and command file has exactly one entry, and every entry has a file (FR-006).
2. If `asks` is true, the entry passes only when the file links, or `reached_through` names a file that links, or `exception` is set (FR-007).
3. `exception` matches `^#\d+$` (FR-008).
4. `exception` appears with the same key in `origin/main`'s inventory, unless `main` has no inventory (FR-009). The rule compares the key, not the issue, so a branch can change the issue an exception names. That's how a handover such as #1246 to #1147 is recorded: the branch edits the value, and the reviewer sees the change in the inventory diff and in the FR-019 table the PR body carries (PR-012).
5. `exception` is absent when the file links (FR-010).
6. If `asks` is false and the file contains a backstop phrase, `why` contains that phrase (FR-011).

A skill folder links when any Markdown file in it contains the installed path `.agents/skills/start-session/references/asking-the-user.md`, and no path in it names the file elsewhere.

## State changes

An exception has two states:

1. Present, while its owner hasn't added the link.
2. Removed, once the link lands. Rule 5 forces the removal, and rule 2 then holds the skill to its link.

There's no way back to present, since rule 4 rejects an exception `main` doesn't have.
