# Trace agreed criteria into the test plan and flag stale walkthroughs

Contexts: evidence-and-derivation, design-method

Mode: auto-approve was on when this ran, so each gate's answer is written here and the maintainer approves it at the PR. The maintainer answered the scope questions in chat and in two prompts on 2026-12-18, quoted below.

## Problem Statement

Before any code is written, the agent knows which agreed acceptance criteria have no planned test, and before the PR opens, it knows which walkthroughs ran on code that has since changed. The maintainer no longer reopens the issue to compare each criterion with the delivery.

## Recommended Direction

wfctl adds two checks built on the agreed scope from #1183, and reuses the existing planning and review flows to report them.

1. **`acceptance-coverage`**: wfctl numbers the agreed criteria `AC1`, `AC2`, and so on, and checks that each has a test plan obligation whose `Source` names it. `wfctl scope check` prints the result, so plan review, analyze, and every other skill that already runs that command see it. Pre-open runs it as a check the agent fixes.
2. **`stale-walkthrough`**: pre-open reads each `Case evidence` row that names the commit it ran at, and reports the row stale when code outside `tests/`, `docs/`, and `changes/` changed between that commit and HEAD, merges from `main` included.

The whole-delivery assessment, which marks each criterion met, partial, or unmet at PR time, stays with #1147. #1183 already ships the PR-time pass where each criterion is marked met or open, so this branch adds only the two earlier checks.

Decisions from the maintainer, 2026-12-18:

1. Narrow #1278 to these two checks ("yes, narrow it and start the brainstorm", chat).
2. A walkthrough row is stale after any later code commit, not only one touching the files it names (Q1, "Any later code commit").
3. Coverage is a wfctl check, not plan review prose (Q2, option 1).
4. No review group for the check, and its name is `acceptance-coverage` ("Right", chat, in reply to that recommendation).

## Behavior

### `wfctl scope check`, which plan review and analyze run

Every criterion has an obligation:

```
✓ scope: issue #1278 matches the agreed scope
✓ acceptance-coverage: 6 of 6 agreed criteria have an obligation in the test plan
```

True. The count is the whole report, so a fully covered delivery needs no longer one.

A criterion has no obligation:

```
✓ scope: issue #1278 matches the agreed scope
✗ acceptance-coverage: 1 of 6 agreed criteria has no obligation in the test plan
    AC2  Before implementation, have the agent compare the original issue and agreed…
  add an obligation whose Source names AC2, or ask the maintainer to amend the issue
```

True. It names the criterion by number and its first words, and gives both ways out. The second way is the maintainer's, so the line says "ask".

A criterion has only withdrawn obligations:

```
✗ acceptance-coverage: 1 of 6 agreed criteria has no obligation in the test plan
    AC3  Carry that comparison into the whole-delivery assessment in #1147…
         O5 named it and is withdrawn (merged into O2)
  add an obligation whose Source names AC3, or ask the maintainer to amend the issue
```

True. A merge into another obligation moves the criterion's number to that obligation's `Source`, so a withdrawn row alone covers nothing.

A criterion is covered only by an escalated obligation:

```
⚠ acceptance-coverage: 5 of 6 agreed criteria have an obligation; 1 waits on the maintainer
    AC4  Have the agent complete available checks within its authority…
         O7 is escalated. Decides: maintainer
```

True. The agent can't settle it, and the line says who does.

An obligation names a criterion the agreed scope doesn't have:

```
✗ acceptance-coverage: O4 names AC9, and the agreed scope has 6 criteria
```

True. This is a typo or a plan written against an older scope, and the agent fixes it.

The test plan was written against an earlier agreed scope:

```
⚠ acceptance-coverage: the test plan was written against an earlier agreed scope, so coverage isn't checked
  run: /test-planning
```

True. After an amendment the criteria can be renumbered, so a count against the old plan could report a criterion covered by the wrong obligation.

No test plan yet, before `/test-planning` has run:

```
ℹ acceptance-coverage: no test plan yet, so there is nothing to check
```

True, and it changes nothing about the exit code.

The agreed scope has no acceptance criteria heading, or nothing is saved:

```
ℹ acceptance-coverage: the agreed scope lists no acceptance criteria, so there is nothing to cover
```

When no agreed scope is saved, the scope line above already says so, and the coverage prints no line of its own.

A row in `Obligations` with fewer cells than the table's header, or a test plan with no `Obligations` heading, counts as no obligation. The criteria it might name then show as uncovered, so a broken table never reads as a covered one.

The exit code stays the scope's in every state: 0, 1, or 2, as today.

### `wfctl pre-open`

Pre-open lists the two checks beside the existing ones. A covered plan with current walkthroughs adds two `✓` lines and nothing else.

An uncovered criterion is a problem of kind `fix`, with the same lines the scope check prints. A criterion waiting on the maintainer is of kind `person`, so under auto-approve it goes in the PR body. A missing test plan is a `fix`, since every route writes one:

```
✗ acceptance-coverage: no test plan
  run: /test-planning
```

A walkthrough ran before a later code commit:

```
✗ stale-walkthrough: C4 ran at 1a2b3c4, and 3 later commits change code
    5e6f7a8 fix(guard): refuse a wrapped accept
    9d8c7b6 Merge branch 'main' into 1278-acceptance-trace
    …and 1 more
  rerun the walkthrough and update its row, or say in the row why it wasn't rerun and who decides
```

True. It names the merge from `main`, since the maintainer chose to count those.

A walkthrough ran at a commit that isn't in the branch's history:

```
✗ stale-walkthrough: C4 ran at 1a2b3c4, which isn't in this branch's history
  rerun the walkthrough and update its row, or say in the row why it wasn't rerun and who decides
```

True. After a rebase the old commit is gone, so nothing shows the walkthrough ran on code the branch still has.

Only tests, docs, or release notes changed since a walkthrough: no line, and the row counts as current. A row that says the walkthrough wasn't run has no commit, so the check skips it, and the PR body already names it under the test plan contract.

### Level-3 requirements these states generate

1. The criteria are read from `agreed-scope.md`, as the `- [ ]` and `- [x]` items under the first `##` heading whose text contains "Acceptance criteria", case ignored, numbered by position.
2. `Source` may name several sources, such as `AC2, FR-003`, so the check finds every `AC<n>` token in the cell.
3. `Disposition` decides the state: `withdrawn (…)` covers nothing, `escalated` waits on the maintainer, and every other value covers.
4. The coverage compares the test plan's `Inputs` row for `agreed-scope.md` with the current file's blob id before it counts anything.
5. The stale check diffs the code, `git diff --name-only <commit> HEAD`, and lists the commits with `git log <commit>..HEAD` on the same paths. A pair of commits that cancel out leaves the code the same, and the row stays current.
6. `git merge-base --is-ancestor <commit> HEAD` decides whether the commit is in the branch's history.

## Boundaries and Ownership

Level 2 wrote two records:

1. wfctl checks whether every agreed criterion has an obligation. The agent shouldn't, since it wrote the plan and would be grading its own work (`plan-covers-agreed-criteria.md`).
2. wfctl checks whether the code changed since a walkthrough ran. The row's commit is the agent's claim, and git shows whether the code changed after it (`walkthrough-evidence-goes-stale.md`).

The agent decides which obligation covers a criterion, and the testing reviewer judges whether it covers it well. The maintainer decides whether a criterion leaves the scope.

The domain model needed no change. "Agreed scope" and "test plan" keep their meanings, and the change adds no term the domain page models.

## Software design decisions

- docs/architecture/design/1278-coverage-prints-with-scope-check.md — coverage prints with `wfctl scope check` from a new `_coverage.py`, the stale check lives in `_walkthrough.py`, and both read the test plan through one table reader

| Checked | Assumed |
| --- | --- |
| Eight skills and commands grant `wfctl scope check` | Callers read scope check's exit code as the scope's state |
| `_scope.py:331` maps the state to 0, 1, or 2 | Plan review and analyze turn a `✗` coverage line into a finding |
| `_scope.py:469` has its own `Inputs` table loop | Issues on this repository list criteria as checkboxes under an "Acceptance criteria" heading |
| `_pre_open.py:65` adds a check as one entry in `CHECKS` | A walkthrough row always writes `ran at` followed by a 7 - 40 character commit id |
| `Case evidence` rows name `ran at` commits (plan contract item 5) | |
| The agreed scope for #1278 lists 6 criteria as `- [ ]` items | |

## Key Assumptions to Validate

- [ ] Issues in this repository list criteria as checkboxes under an "Acceptance criteria" heading. Test it by running the reader over the agreed scopes in the spec store for #1183, #1212, and #1181.
- [ ] A `ran at` commit id is always 7 - 40 hex characters. Test it by grepping `Case evidence` rows in the spec store.
- [ ] Plan review and analyze act on the `✗` line. Test it with a walkthrough of plan review over a plan that leaves one criterion uncovered.

## MVP Scope

In scope:

1. The coverage check in `wfctl scope check` and in pre-open.
2. The stale walkthrough check in pre-open.
3. One table reader for the test plan, used by the existing `Inputs` reader too.
4. Skill text: `test-planning` writes `AC<n>` in `Source`; plan review and analyze treat a `✗ acceptance-coverage` line as a finding; the plan contract describes both checks and drops "wfctl's code doesn't parse the plan".
5. The demonstration the issue asks for: a criterion missing from the plan, a stale walkthrough like #1276's, and a fully covered delivery, as tests and one walkthrough.

## Not Doing (and Why)

- The whole-delivery assessment at PR time. #1147 owns it, and #1183 already ships the per-criterion pass.
- A review group for the check. The check needs no judgment, and a group adds a round per commit (maintainer, 2026-12-18).
- Checking unit test rows or review rows for staleness. The full verify reruns every test at HEAD, and the review check covers every commit after a review.
- Matching a walkthrough to the files it exercised. The maintainer chose any later code commit.
- Numbering criteria in the issue itself. The position in the agreed scope is enough, and the issue text stays the maintainer's.

## Open Questions

- #1278's issue text still holds all six criteria, including the whole-delivery work that now belongs to #1147. Until the maintainer amends the issue, this branch's own coverage check reports those criteria, and the test plan escalates them to the maintainer rather than planning work for them. This doesn't block the design.
