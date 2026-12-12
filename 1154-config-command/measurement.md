# Measurement summary for 1154-config-command

- Extraction: 1062-measure 2, at 2026-12-12T18:36:51Z, in 0.45 s, with no model call [tool]
- Mode: recovery, over an interval chosen afterward (2026-12-11T19:36:49Z to 2026-12-12T13:31:29Z) [agent]
- Interval: 2026-12-11T19:36:49Z to 2026-12-12T13:31:29Z
- Sources: 3 sessions, 6 subagents, and 275 model calls, each counted once [tool]
- Not counted: 0 calls before the interval, 78 after it or between intervals, 620 repeated records of a counted call, 0 copies in a branched or forked session, and 0 records the agent wrote without an API call [tool]

## Environment

- Agent versions: 2.1.346 2547 log entries [tool]
- Models: claude-opus-5-5 35, claude-sonnet-5-5 240 calls [tool]
- Skills, `base` layer: wfctl 0.32.0, bundle `3fad2d0c08a6`, installed 2026-12-11T19:36:46.649479+00:00 [tool]
- Skills, `claude` layer: wfctl 0.32.0, bundle `3fad2d0c08a6`, installed 2026-12-11T19:36:46.649479+00:00 [tool]

## Usage by stage

The token counts are what the agent recorded [tool]. The script assigns each stage by its rules, and nobody recorded it.

| Stage | Agent | Calls | Input | Cache writes | Cache reads | Output |
|---|---|---|---|---|---|---|
| implementation | coordinator | 23 | 50 | 175,599 | 4,822,817 | 8,423 |
| planning | coordinator | 186 | 420 | 1,282,355 | 33,695,932 | 135,495 |
| review | subagents | 52 | 110 | 872,721 | 5,219,046 | 123,382 |
| unattributed | coordinator | 2 | 4 | 47,078 | 74,689 | 172 |
| verification | coordinator | 8 | 16 | 41,744 | 1,791,422 | 23,469 |
| delivery total |  | 271 | 600 | 2,419,497 | 45,603,906 | 290,941 |
| compaction |  | 1 | 3,305 | 135 | 320,762 | 4,292 |
| measurement turns | coordinator | 4 | 8 | 11,163 | 728,267 | 1,852 |

Compactions: 1, of which 0 have no recorded usage [tool].

The agent reported a final context size for 6 subagents, adding up to 952,757 tokens. For 6 of them, it equals the token count of the subagent's last call. Those subagents used 6,215,259 tokens across all their calls [tool].

## People and time

- Prompts: hook 6, person 23. The agent recorded the sender for 26 of them, and the script inferred the rest [tool]
- Agent time: 8h 07m 37s on delivery and 0m 24s on measurement, from each prompt to the agent's last call before the next one. It includes tool runs and permission prompts [tool]
- Waiting on the person: 16h 27m 38s across 22 of 23 prompts, longest 6h 41m 47s, 6h 41m 45s, 2h 09m 37s. It includes reading time [tool]
- Idle until a hook prompted the agent: 0m 06s [tool]
- Review runs started: none; sign-offs: 0; reviewer slots: none [tool]
- Commits: 4, of which 0 came after the first review run [tool]
- Verify runs: none; session restarts by wfctl: 2 [tool]
- First and last counted call: 2026-12-11T19:37:00Z, 2026-12-12T13:31:28Z [tool]

## Unknown

- Review runs and correction: reviewer subagents ran, but wfctl recorded no review run in the interval, so fixes after the review are counted as implementation
- Waiting time before 1 prompts: each opened a session, so no earlier message in the same session marks when the wait began
- The person's active effort: no log records when someone was reading or working, so waiting time is an upper bound on it, not a measure

digest: 581f3777dda5f9e055238b6d9698f2e5c5d39df07241fe1cae42f2f8dd4006dc

## Added evidence

The sections above are the extractor's output. The sections below were put together by the agent from the normalized records, the scan files, the wfctl event log, and the previous session's transcript. Nothing was rerun.

The interval ends at the previous session's last record. The next record is at 2026-12-12T18:16:30Z. The maintainer reports that the session stopped because tokens ran out. The logs don't record why it stopped.

The script only writes a summary, so the records file beside this one (`measurement-records.jsonl`) was cut to the same interval. Its `host` record still counts log entries from after the interval.

### Tokens by model and role

| Model | Role | Calls | Input | Cache writes | Cache reads | Output |
|---|---|---|---|---|---|---|
| claude-opus-5-5 | coordinator | 35 | 74 | 549,138 | 3,778,535 | 23,696 |
| claude-sonnet-5-5 | coordinator | 188 | 424 | 1,008,801 | 37,334,592 | 145,715 |
| claude-sonnet-5-5 | subagent | 52 | 110 | 872,721 | 5,219,046 | 123,382 |

These rows exclude the 4 measurement-turn calls that the extractor reports separately, so they add up to the delivery total.

The six subagents were three plan reviews and three pre-code testing reviews.

### Model changes

1. The coordinator used claude-opus-5-5 from 2026-12-11T19:37Z to 2026-12-12T05:23Z.
2. It used claude-sonnet-5-5 from 2026-12-12T12:05Z to the end of the interval.
3. The reviewer subagents ran on claude-sonnet-5-5. Their launch records show no model was named.

Why the coordinator's model changed is unavailable.

### Skill identity

wfctl 0.32.0, bundle `3fad2d0c08a6`, installed just before the interval began. The manifest shows no later install.

### Planning, testing, and review iterations

| Pass | Rounds | Result |
|---|---|---|
| clarify | 1 | satisfied; 2 asked, 2 answered, 1 deferred |
| plan review | 3 | see below |
| pre-code testing review | 3 | findings TR-001 to TR-029 |
| analyze | 1 | satisfied; 1 finding, fixed |
| code and security review | 0 | none started |

Each review was triggered by the pipeline step that requires it.

| Plan review | Verdict | Open blocker / major / minor | Fixed since the last round |
|---|---|---|---|
| 2026-12-12T13:11Z | unsatisfied | 7 / 13 / 10 | 0 |
| 2026-12-12T13:18Z | unsatisfied | 2 / 13 / 7 | 13 |
| 2026-12-12T13:22Z | satisfied | 0 / 13 / 8 | 3 |

Corrective actions:

1. After round 1: new obligations and cases in `test-plan.md`, spec edges 12 to 14, two new sections in `plan.md`, and new read and write rules in `contracts/cli.md`.
2. After round 2: new obligations and cases for the two blockers, and a wider guard match in `plan.md`.
3. After analyze: one task changed in `tasks.md`.

The last review left 13 major and 8 minor findings open. None blocked.

### Compactions, restarts, and prompts

1. One compaction, at 2026-12-12T13:23:46Z.
2. wfctl restarted the session twice, at about 12:30Z and 12:54Z, with the context past the 200,000-token threshold.
3. wfctl held off restarting while reviewers were running, at 13:04Z and 13:20Z.
4. The extractor counts 23 prompts from a person and 6 from hooks.
5. Auto-approve was turned off at 13:25:35Z.

### Delivery and verification at interruption

1. Head: `cc5812f4`, pushed to `origin/1154-config-command`. No PR.
2. Tasks: none ticked in the stored `tasks.md` (0 of 28).
3. Tests: the last run of `tests/test_overrides.py`, at 13:26:32Z, gave 14 failed, 4 passed, and 13 errors. The commit holds failing tests on purpose.
4. `wfctl verify`: never run. ruff and mypy results are unavailable.
5. Specs: stored after the push.
