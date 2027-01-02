---
status: proposed
governs: evidence-and-derivation
---

# One function applies the trunk's minimum before the overrides

## Context

`review-panel-from-trunk` says a branch can add reviewers and can't remove any, and that only an approved override can run fewer. So the panel comes from three sources, and the order they apply in decides who has the last word. `wfctl review start` runs the panel and `wfctl config review` shows it, and the two have to agree (`1154-override-applied-once`).

## Verified

1. `_declared_groups_or_exit` in `cli.py` replaces the trunk's copy of a group with the working tree's. `review start`, `review groups`, `relay`, and `config review` all get their groups from it.
2. `apply_overrides` in `evidence/_overrides.py` takes the resolved groups, and records `wfctl.json` as the source of any count no override set.
3. `required` in `_review_config.py` joins the trunk's groups with the ones only the branch lists. The result doesn't say which groups are the trunk's.
4. `_availability` in `_review.py` decides per model, so either every reviewer on a model can run or none can.
5. `_resolve` in `_review_config.py` reports a problem when a group lists a model with no command. A trunk group can't reach `review start` in that state.

## Assumed

None.

## Direct baseline

`_declared_groups_or_exit` compares the two copies itself and adds the missing reviewers in place. The trial patch for #1128 does this in about 40 lines. `config review` would still name `wfctl.json` as the source of a count that came from the trunk.

## Decision

One function in `_review_config.py`, `with_minimum`, takes the trunk's groups and the branch's. It returns the groups to run, the source of each count, and a warning for each setting it replaced. `_declared_groups_or_exit` calls it, so all four commands get the same panel. `apply_overrides` then runs on the result, and takes each count's source from it as an argument.

The trunk's groups come from a read that doesn't check `review.rounds`. `review start` refuses an invalid value on its own, and the other three commands still show the trunk's panel while the user fixes it. The minimum also covers `security` and `code` when the trunk's file doesn't list them, with wfctl's default reviewers.

If the branch doesn't list a group the trunk lists, the trunk's group runs as it is. `with_minimum` adds a warning only when the branch removed the group, which means `wfctl.json` listed it at the commit where the branch left the trunk. The caller reads that commit's file, and only when a group is missing. If wfctl can't read which groups the file lists, the warning says it can't tell whether the branch removed the group.

It adds missing reviewers to the end of the branch's list. When nothing is missing, the order and the reviewer IDs stay as they are today.

After the overrides apply, `review start` checks each model the trunk or an override asks for. If one can't run, it refuses. A model only the branch asks for goes through `_availability` as it does today.

## Diagram

```mermaid
flowchart LR
  subgraph baseline
    t1[("trunk's wfctl.json")] -- "read by" --> d1["_declared_groups_or_exit compares both"]
    b1[("branch's wfctl.json")] -- "read by" --> d1
    d1 -- "groups, no source" --> o1["apply_overrides"]
    o1 -- "panel" --> s1["review start"]
    o1 -- "panel, wrong source" --> c1["config review"]
  end
  subgraph decision
    t2[("trunk's wfctl.json")] -- "read by" --> m2["with_minimum (new)"]
    b2[("branch's wfctl.json")] -- "read by" --> m2
    m2 -- "groups, sources, warnings" --> o2["apply_overrides"]
    o2 -- "panel" --> s2["review start"]
    o2 -- "panel, right source" --> c2["config review"]
  end
```

The two graphs have the same arrows. The decision adds one function, and the result carries the source and the warnings with it. A change to how the minimum works touches one function in both. A change to what a count's source can be touches one place in the decision and two in the baseline, because `config review` would have to work out the source again.

## Considered

- **Apply the minimum inside `apply_overrides`.** That function already tracks sources. We didn't choose it because the order would be hidden inside one loop, and applying the minimum last would block the smaller panels the maintainer approves on purpose.
- **Mark each reviewer as required or optional.** We didn't choose it because availability is decided per model, so the set of required models already answers the question.

- **Warn whenever the branch doesn't list a group.** This needs no extra read. We didn't choose it because every branch cut before the trunk added a group would be warned about a removal it never made.

## Consequences

`config review --show-origin` can name the trunk as a count's source, and an override's "as committed" line has to compare against the trunk's count when the trunk's applies.

If a later change calls `apply_overrides` without `with_minimum`, the branch's count is back. The verification below catches that for the four commands that exist today.

## Verification

A test lowers the count on a branch and checks that `review start`, `review groups`, `relay`, and `config review` all use the trunk's reviewers. A second test adds an approved override and checks that the smaller panel runs. A third removes a group on the branch and checks for the warning, and a fourth adds the group to the trunk after the branch was cut and checks that nothing prints. A fifth puts an invalid `review.rounds` on the trunk, and checks that `review groups`, `relay`, and `config review` still use the trunk's reviewers.

## Log

- 2026-12-30  proposed  — #1488 level 3
- 2026-12-30  proposed  — the maintainer asked for a warning when a branch removes a group the trunk lists, and none when it inherits one
- 2026-12-30  proposed  — revised after plan review round 1. The record says how the trunk's groups are read when `review.rounds` is invalid, where a count's source comes from, and what happens when an old `wfctl.json` can't be read
