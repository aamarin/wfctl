# Pilot observations: 1370-one-verify-per-worktree

## 2026-12-23T15:30Z plan review run 1

- Method: convention 6248254f [agent]; wfctl 0.34.0, bundle 3bdf56e7e6ef, installed 2026-12-22T22:39Z [tool]
- Model: claude-opus-5-6, coordinator and reviewers [tool]
- Trigger: no review recorded yet; started by the agent after the maintainer said yes [agent]
- Reviewers: one testing reviewer and one plan reviewer, each in a fresh context; the first plan reviewer stopped when its session ended, and a second one replaced it [agent]
- Time: 2026-12-23T07:38Z to 2026-12-23T14:59Z, including about 7 hours with nothing running [tool]
- Record: `scans/plan-review.md`, Review 2026-12-23T14:59Z; 7 MAJOR, 4 MINOR [tool]
- Feedback: none linked. The maintainer answered in the session [agent]
- Note cost: unknown (not timed). Written after the run, from records

## 2026-12-23T15:30Z plan review run 2

- Method: same install as run 1 [tool]
- Model: claude-opus-5-6, coordinator and reviewers [tool]
- Trigger: `plan.md` changed since the last review [tool]; the maintainer approved this round and set what it had to check [agent]
- Reviewers: one testing reviewer and one plan reviewer, each in a fresh context [agent]
- Time: 2026-12-23T15:15Z to 2026-12-23T15:23Z [tool]
- Record: `scans/plan-review.md`, Review 2026-12-23T15:23Z; 3 MINOR, none caused by the fixes [tool]
- Feedback: none linked. The maintainer answered in the session [agent]
- Note cost: unknown (not timed). Written after the run, from records

## 2026-12-24T00:53Z security review run 1

- Method: wfctl 0.34.0, bundle 1b5c33f53996 [tool]
- Model: two Claude and two Codex reviewers [tool]
- Trigger: first run of the group on the branch [tool]
- Time: 2026-12-24T00:50Z to 2026-12-24T00:53Z [tool]
- Record: no findings [tool]
- Feedback: none linked [agent]
- Note cost: unknown (not timed). Written after the run, from records

## 2026-12-24T00:57Z code review run 1

- Method: wfctl 0.34.0, bundle 1b5c33f53996 [tool]
- Model: two Claude and two Codex reviewers [tool]
- Trigger: first run of the group on the branch [tool]
- Time: 2026-12-24T00:54Z to 2026-12-24T00:57Z [tool]
- Record: 8 findings, 6 applied and 2 rejected. Two of the 6 repeat another reviewer's finding [tool]
- Feedback: the maintainer approved one change to a file the spec had left out of scope [agent]
- Note cost: unknown (not timed). Written after the run, from records
