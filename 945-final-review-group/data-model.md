# Data model: A first review group runs once, before the others

## Group (`wfctl/_review_config.py`)

| Field | Type | Change |
| --- | --- | --- |
| `name` | `str` | unchanged |
| `skill` | `str` | unchanged |
| `reviewers` | `tuple[Reviewer, ...]` | unchanged |
| `first` | `bool`, default `False` | new. True only for the trunk's group with `"when": "first"`. |

Validation, as `wfctl check config` findings:

1. `when` with any value other than `"first"`: `review group '<name>': when must be "first"`.
2. More than one group with `"when": "first"`: `review groups '<a>' and '<b>' are both first; only one group can run first`.
3. `"when": "first"` on `security` or `code`: `review group '<name>': security and code can't be first`. A first group's sign-off skips that group alone, so a first `security` would let a person skip security alone, which `first-review-group-sign-off.md` decided against.

All three checks run in `parse`, so they apply to every copy of `wfctl.json` wfctl reads: the trunk's, the branch's, and the working tree's (R-008).

Rules:

- `required(trunk, head)` sets `first=False` on every group only `head` lists.
- `_review_groups_or_exit` takes `first` from the required group, never from the working tree.

## Review coverage

`(last_reviewed per group, signed-off commits, first-group signed-off commits)`, from `coverage_from_state` or `coverage_from_notes`. The third value is new (R-009). The rule reads all three and writes none.

## First-group sign-off (new)

| Where | Shape |
| --- | --- |
| State directory | `reviews/first-sign-off.json`: `{"sha": "<commit>", "group": "<name>", "at": "<time>"}`. A later one replaces it. |
| Review note | the line `signed off for <group> by a person` on the signed-off commit |

Rules:

- `wfctl review sign-off --group <name>` writes both, and only when `<name>` is the trunk's first group and it still owes a commit. When it owes nothing and the file is at the head, the command writes the note again and leaves the file alone.
- `coverage_from_notes` reads the line only when `<group>` is a group in its list with `first` set, and ignores it otherwise.
- `coverage_from_state` reads the file only when its `group` matches such a group.
- It doesn't change `sign-off.json` or any group's round window.

## State of the first group on one branch

1. Unreviewed: no complete run and no sign-off on the branch. It owes every branch commit, and `review start` refuses the other groups.
2. Reviewed: a complete run, an ordinary sign-off, or a first-group sign-off is on the branch. It owes nothing, and the other groups can start. After a first-group sign-off, the other groups still owe every commit.
3. A rebase that drops the reviewed commit returns it to unreviewed.
