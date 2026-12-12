# Measurement summary for 1062-opt-in-measurement

- Extraction: 1062-measure 2, at 2026-12-10T02:24:19Z, in 1.18 s, with no model call [tool]
- Mode: prospective, selected by the `measure` label on #1062 [tool]
- Interval: 2026-12-10T01:31:55Z to open
- Sources: 3 sessions, 0 subagents, and 110 model calls, each counted once [tool]
- Not counted: 47 calls before the interval, 0 after it or between intervals, 211 repeated records of a counted call, 0 copies in a branched or forked session, and 0 records the agent wrote without an API call [tool]

## Environment

- Agent versions: 2.1.341 951 log entries [tool]
- Models: claude-opus-5-5 110 calls [tool]
- Skills, `base` layer: wfctl 0.32.0, bundle `6e52978e8133`, installed 2026-12-10T00:49:48.872581+00:00 [tool]
- Skills, `claude` layer: wfctl 0.32.0, bundle `6e52978e8133`, installed 2026-12-10T00:49:48.872581+00:00 [tool]

## Usage by stage

The token counts are what the agent recorded [tool]. The script assigns each stage by its rules, and nobody recorded it.

| Stage | Agent | Calls | Input | Cache writes | Cache reads | Output |
|---|---|---|---|---|---|---|
| implementation | coordinator | 24 | 48 | 110,673 | 3,362,615 | 10,046 |
| verification | coordinator | 2 | 4 | 4,374 | 132,516 | 823 |
| delivery total |  | 26 | 52 | 115,047 | 3,495,131 | 10,869 |
| compaction |  | 0 | 0 | 0 | 0 | 0 |
| measurement turns | coordinator | 84 | 172 | 203,283 | 13,718,529 | 87,962 |

Compactions: 0, of which 0 have no recorded usage [tool].

The agent reported a final context size for 0 subagents, adding up to 0 tokens. For 0 of them, it equals the token count of the subagent's last call. Those subagents used 0 tokens across all their calls [tool].

## People and time

- Prompts: hook 6, person 5. The agent recorded the sender for 9 of them, and the script inferred the rest [tool]
- Agent time: 11m 40s on delivery and 11m 04s on measurement, from each prompt to the agent's last call before the next one. It includes tool runs and permission prompts [tool]
- Waiting on the person: 25m 18s across 5 of 5 prompts, longest 8m 12s, 7m 59s, 6m 29s. It includes reading time [tool]
- Idle until a hook prompted the agent: 0m 05s [tool]
- Review runs started: none; sign-offs: 1; reviewer slots: none [tool]
- Commits: 2, of which 0 came after the first review run [tool]
- Verify runs: full 1, light 3; session restarts by wfctl: 2 [tool]
- First and last counted call: 2026-12-10T01:31:57Z, 2026-12-10T02:24:18Z [tool]

## Unknown

- The person's active effort: no log records when someone was reading or working, so waiting time is an upper bound on it, not a measure

digest: b3bc919296eb2108e2d95f77a87d9d544bc541448d512a9909c0395b1d0a09f4
