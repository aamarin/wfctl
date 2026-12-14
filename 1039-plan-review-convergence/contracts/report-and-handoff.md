# Contract: the report, the handoff, and the MAJOR table

## Between the skill and the command

The report keeps both lines wfctl reads, as `references/report-format.md` gives them, unchanged: the `plan.md` row of `## Reviewed inputs`, and `BLOCKER: <n>` under `## Summary`.

```
| plan.md | <blob id> | technical strategy |
...
BLOCKER: <n>
```

A finding gains one optional line after `Corroborated by`. `references/report-format.md` defines what it names and how a family is counted:

```
- Repeats: PR-005 (P1 text check misses alternate forms)
```

## Between the command and the user, when auto-approve is off

Before acting, the command shows one table of undecided MAJORs and reassessments, and no BLOCKER:

| Finding | Priority | Proposed | Reason or check |
| --- | --- | --- | --- |
| PR-004 "…" | MAJOR | fix | … |
| PR-006 "…" | MAJOR | defer to a new issue | nonmaterial: … |
| PR-007 "…" | MAJOR | reassess, then continue | family PR-002, PR-005 holds two fixed |

The user answers each row with accept, a different disposition, or "stands". The command acts on no row before the answer.

## At every hand-back, and so at the cap

Every review-mode or revise-mode hand-back that leaves an open BLOCKER or MAJOR lists each one with its disposition, in the same columns. The third review's hand-back is the table the user reads at the cap, so the cap needs no trigger of its own. wfctl's hold stays as it is.

## A decision only a person makes, in any approval mode

A finding put to the maintainer, or a reassessment that chooses `escalate`, is an item in `plan.md`'s "Open for the maintainer" section. The reviewer grades each unanswered item a BLOCKER, and grades a material unresolved security weakness a BLOCKER too. wfctl's existing hold on an open BLOCKER does the rest. The agent never answers such an item, edits the plan to make it moot, or runs `wfctl step sign-off` to clear it.

## Between wfctl and everything else

Nothing changes. `wfctl/_plan_review.py` reads the two lines above and nothing else.
