# Contract: what the two checks print

## `wfctl scope check`

The coverage lines follow the scope lines. The exit code is the scope's: 0 when the issue matches or the change is settled, 1 when the issue changed, 2 otherwise. Coverage never changes it.

| State | Lines |
| --- | --- |
| all covered | `✓ acceptance-coverage: 6 of 6 agreed criteria have an obligation in the test plan` |
| some uncovered | `✗ acceptance-coverage: 1 of 6 agreed criteria has no obligation in the test plan`, then per criterion `    AC2  <first 80 characters>`, then `         O5 named it and is withdrawn (<reason>)` for each withdrawn obligation, then `  add an obligation whose Source names AC2, or ask the maintainer to amend the issue` |
| some waiting | `⚠ acceptance-coverage: 5 of 6 agreed criteria have an obligation; 1 waits on the maintainer`, then `    AC4  <text>` and `         O7 is escalated. Decides: maintainer` |
| unknown number | `✗ acceptance-coverage: O4 names AC9, and the agreed scope has 6 criteria` |
| earlier scope | `⚠ acceptance-coverage: the test plan was written against an earlier agreed scope, so coverage isn't checked`, then `  run: /test-planning` |
| no plan | `ℹ acceptance-coverage: no test plan yet, so there is nothing to check` |
| no criteria | `ℹ acceptance-coverage: the agreed scope lists no acceptance criteria, so there is nothing to cover` |
| no agreed scope | no coverage line |

When uncovered and waiting criteria both exist, the `✗` block prints first, then the `⚠` block. Singular and plural follow the count: "1 of 6 … has", "2 of 6 … have".

## `wfctl pre-open`

| Check | Problem | Kind | Subject |
| --- | --- | --- | --- |
| `acceptance-coverage` | a criterion no obligation covers | fix | `AC<n> has no obligation` |
| `acceptance-coverage` | a criterion only escalated obligations name | person | `AC<n> waits on the maintainer` |
| `acceptance-coverage` | an obligation names an unknown number | fix | `O<k> names AC<n>` |
| `acceptance-coverage` | the plan predates the agreed scope | fix | `test plan predates the agreed scope` |
| `acceptance-coverage` | no test plan | fix | `no test plan` |
| `stale-walkthrough` | code changed after `ran at` | fix | `C<k> walkthrough is stale` |
| `stale-walkthrough` | the commit isn't in the branch's history | fix | `C<k> walkthrough is stale` |

A problem's `lines` are the same lines `wfctl scope check` prints for that criterion. A stale walkthrough's lines are:

```
✗ stale-walkthrough: C4 ran at 1a2b3c4, and 3 later commits change code
    5e6f7a8 fix(guard): refuse a wrapped accept
    9d8c7b6 Merge branch 'main' into 1278-acceptance-trace
    …and 1 more
  rerun the walkthrough and update its row, or say in the row why it wasn't rerun and who decides
```

or, for a commit outside the history:

```
✗ stale-walkthrough: C4 ran at 1a2b3c4, which isn't in this branch's history
  rerun the walkthrough and update its row, or say in the row why it wasn't rerun and who decides
```

No agreed scope saved, or no acceptance criteria, gives `acceptance-coverage` no problem, since the `agreed-scope` check already reports a missing scope.
