# Pilot observation notes for 1062-continuous-improvement-pilot

## 2026-12-09T00:22Z code-review security run 1

- Method: convention ef027a9 [agent]; wfctl 0.31.0, bundle 45ed91da4e76, installed 2026-12-09T00:02Z [tool]; trunk wfctl.json 46e9b97d96b9 [tool]; references read: none beyond the skill [agent]
- Model: claude-opus-5-5 [agent]
- Trigger: first run, 6 commits since 60a3fbb [tool]; started by the agent, as the pipeline's next command after a reinstall the maintainer asked for [agent]
- Reviewers: s1 claude reported, s2 claude reported, s3 codex relayed [tool] (claude stand-in after Codex and Copilot both failed to run [agent]), s4 codex missing [tool]; each in its own fresh context [agent]
- Time: 2026-12-09T00:02Z, replaced by run 2 at 2026-12-09T00:12Z, last report 2026-12-09T00:05Z [tool]
- Record: no review note (run never completed), head 1d0d973 [tool]
- Feedback: 26bff8d [tool] (fixes a hard-coded `origin/main` two reviewers noted [agent])
- Note cost: written after the fact with the four entries below, about 2 min each [agent]

## 2026-12-09T00:22Z code-review code run 1

- Method: convention ef027a9 [agent]; wfctl 0.31.0, bundle 45ed91da4e76, installed 2026-12-09T00:02Z [tool]; trunk wfctl.json 46e9b97d96b9 [tool]; references read: none beyond the skill [agent]
- Model: claude-opus-5-5 [agent]
- Trigger: first run, 8 commits since 60a3fbb [tool]; started by the agent after security run 1 [agent]
- Reviewers: c1 claude reported, c2 claude reported, c3 codex relayed [tool] (claude stand-in [agent]), c4 codex missing [tool]; each in its own fresh context [agent]
- Time: 2026-12-09T00:06Z, replaced by run 2 at 2026-12-09T00:16Z, last report 2026-12-09T00:10Z [tool]
- Record: no review note (run never completed), head 43ca91e [tool]
- Feedback: 2bc4b92, 65a9524 [tool] (fix 4 warnings on the convention's fields [agent])
- Note cost: about 2 min [agent]

## 2026-12-09T00:22Z code-review security run 2

- Method: convention ef027a9 [agent]; wfctl 0.31.0, bundle 45ed91da4e76, installed 2026-12-09T00:02Z [tool]; trunk wfctl.json 46e9b97d96b9 [tool]; references read: none beyond the skill [agent]
- Model: claude-opus-5-5 [agent]
- Trigger: 10 commits since 60a3fbb, with no complete run before it [tool]; started by the agent after fixing code run 1's findings [agent]
- Reviewers: s1 claude reported, s2 claude reported, s3 codex relayed [tool] (claude stand-in [agent]), s4 codex missing [tool]; each in its own fresh context [agent]
- Time: 2026-12-09T00:12Z, replaced by run 3 at 2026-12-09T00:14Z, last report 2026-12-09T00:13Z [tool]
- Record: no review note (run never completed), head 65a9524 [tool]
- Feedback: 97b820d [tool] (keeps private paths out of free-text fields, as two reviewers noted [agent])
- Note cost: about 2 min [agent]

## 2026-12-09T00:22Z code-review security run 3

- Method: convention ef027a9 [agent]; wfctl 0.31.0, bundle 45ed91da4e76, installed 2026-12-09T00:02Z [tool]; trunk wfctl.json 46e9b97d96b9 [tool]; references read: none beyond the skill [agent]
- Model: claude-opus-5-5 [agent]
- Trigger: 11 commits since 60a3fbb, with no complete run before it [tool]; started by the agent after fixing security run 2's notes [agent]
- Reviewers: s1 claude reported, s2 claude reported, s3 codex relayed [tool] (claude stand-in [agent]), s4 codex missing [tool]; each in its own fresh context [agent]
- Time: 2026-12-09T00:14Z, replaced by run 4 at 2026-12-09T00:22Z, last report 2026-12-09T00:16Z [tool]
- Record: no review note (run never completed), head 97b820d [tool]
- Feedback: 2aa868c [tool] (writes an entry before the next run starts, as one reviewer noted [agent])
- Note cost: about 2 min [agent]

## 2026-12-09T00:22Z code-review code run 2

- Method: convention ef027a9 [agent]; wfctl 0.31.0, bundle 45ed91da4e76, installed 2026-12-09T00:02Z [tool]; trunk wfctl.json 46e9b97d96b9 [tool]; references read: none beyond the skill [agent]
- Model: claude-opus-5-5 [agent]
- Trigger: 12 commits since 60a3fbb, with no complete run before it [tool]; started by the agent after security run 3 [agent]
- Reviewers: c1 claude reported, c2 claude reported, c3 codex relayed [tool] (claude stand-in [agent]), c4 codex missing [tool]; each in its own fresh context [agent]
- Time: 2026-12-09T00:16Z, replaced by run 3 at 2026-12-09T00:24Z, last report 2026-12-09T00:21Z [tool]
- Record: no review note (run never completed), head 2aa868c [tool]
- Feedback: ef027a9 [tool] (gives an unfinished run's Record a value; this file answers a note that the branch had written none [agent])
- Note cost: about 2 min [agent]

## 2026-12-09T00:30Z code-review code run 3

- Method: convention 304739a [agent]; wfctl 0.31.0, bundle 45ed91da4e76, installed 2026-12-09T00:02Z [tool]; trunk wfctl.json 46e9b97d96b9 [tool]; references read: none beyond the skill [agent]
- Model: claude-opus-5-5 [agent]
- Trigger: 14 commits since 60a3fbb, with no complete run before it [tool]; started by the agent after security run 4 [agent]
- Reviewers: c1 claude reported, c2 claude reported, c3 codex relayed [tool] (claude stand-in [agent]), c4 codex missing [tool]; each in its own fresh context [agent]
- Time: 2026-12-09T00:24Z, replaced by run 4 at 2026-12-09T00:30Z, last report 2026-12-09T00:29Z [tool]
- Record: no review note (run never completed), head 10e9118 [tool]
- Feedback: 304739a, cd4e7fb [tool] (fix the example entry and the evaluation's stale verdict [agent])
- Note cost: about 2 min [agent]

## 2026-12-09T00:40Z code-review security run 4

- Method: convention a7c5c65 [agent]; wfctl 0.31.0, bundle 45ed91da4e76, installed 2026-12-09T00:02Z [tool]; trunk wfctl.json 46e9b97d96b9 [tool]; references read: none beyond the skill [agent]
- Model: claude-opus-5-5 [agent]
- Trigger: 14 commits since 60a3fbb, with no complete run before it [tool]; started by the agent after code run 2 [agent]
- Reviewers: s1 claude reported, s2 claude reported, s3 codex relayed [tool] (claude stand-in [agent]), s4 codex missing [tool]; each in its own fresh context [agent]
- Time: 2026-12-09T00:22Z, signed off at 2026-12-09T00:39Z, last report 2026-12-09T00:24Z [tool]
- Record: no review note (run never completed), head 10e9118 [tool]
- Feedback: none
- Note cost: about 3 min, written in the session after the restart [agent]

## 2026-12-09T00:40Z code-review code run 4

- Method: convention a7c5c65 [agent]; wfctl 0.31.0, bundle 45ed91da4e76, installed 2026-12-09T00:02Z [tool]; trunk wfctl.json 46e9b97d96b9 [tool]; references read: none beyond the skill [agent]
- Model: claude-opus-5-5 [agent]
- Trigger: 16 commits since 60a3fbb, with no complete run before it [tool]; started by the agent after code run 3 [agent]
- Reviewers: c1 claude reported, c2 claude reported, c3 codex relayed [tool] (claude stand-in [agent]), c4 codex missing [tool]; each in its own fresh context [agent]
- Time: 2026-12-09T00:30Z, signed off at 2026-12-09T00:39Z, last report 2026-12-09T00:34Z [tool]
- Record: no review note (run never completed), head cd4e7fb [tool]
- Feedback: a7c5c65, 48d1f8b [tool] (fix the run's findings, and no group reviewed them before the user signed off [agent])
- Note cost: about 2 min [agent]

## 2026-12-09T01:34Z code-review security run 5

- Method: convention 6da40ca [agent]; wfctl 0.31.0, bundle 45ed91da4e76, installed 2026-12-09T00:02Z [tool]; trunk wfctl.json 46e9b97d96b9, branch's at ce7c96e matches [tool]; references read: none beyond the skill [agent]
- Model: claude-opus-5-5 [agent]
- Trigger: 20 commits since 60a3fbb [tool]; the first round after the sign-off at 48d1f8b, started by the agent at the user's request [agent]
- Reviewers: s1 claude reported, s2 claude reported, s3 codex relayed [tool] (claude stand-in [agent]), s4 codex missing [tool]; each in its own fresh context [agent]
- Time: 2026-12-09T01:17Z, signed off at 2026-12-09T01:34Z, last report 2026-12-09T01:19Z [tool]
- Record: no review note (run never completed), head ce7c96e [tool]
- Feedback: none
- Note cost: about 2 min, written in the session after the restart [agent]

## 2026-12-09T01:34Z code-review code run 5

- Method: convention 6da40ca [agent]; wfctl 0.31.0, bundle 45ed91da4e76, installed 2026-12-09T00:02Z [tool]; trunk wfctl.json 46e9b97d96b9, branch's at ce7c96e matches [tool]; references read: none beyond the skill [agent]
- Model: claude-opus-5-5 [agent]
- Trigger: 20 commits since 60a3fbb [tool]; started by the agent after security run 5 [agent]
- Reviewers: c1 claude reported, c2 claude reported, c3 codex relayed [tool] (claude stand-in [agent]), c4 codex missing [tool]; each in its own fresh context [agent]
- Time: 2026-12-09T01:19Z, signed off at 2026-12-09T01:34Z, last report 2026-12-09T01:23Z [tool]
- Record: no review note (run never completed), head ce7c96e [tool]
- Feedback: 6248254, 3635b01 [tool] (fix the run's findings, and no group reviewed them before the user signed off [agent])
- Note cost: about 2 min, written in the session after the restart [agent]
