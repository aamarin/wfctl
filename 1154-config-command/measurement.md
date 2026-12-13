# Measurement summary for 1154-config-command

- Extraction: 1062-measure 2, at 2026-12-13T17:29:53Z, in 0.92 s, with no model call [tool]
- Mode: recovery, over an interval chosen afterward (2026-12-11T19:36:49Z to 2026-12-13T17:29:53Z) [agent]
- Interval: 2026-12-11T19:36:49Z to 2026-12-13T17:29:53Z
- Sources: 13 sessions, 43 subagents, and 2,126 model calls, each counted once [tool]
- Not counted: 0 calls before the interval, 0 after it or between intervals, 2,409 repeated records of a counted call, 0 copies in a branched or forked session, and 3 records the agent wrote without an API call [tool]

## Environment

- Agent versions: 2.1.346 12074 log entries [tool]
- Models: claude-opus-5-5 1567, claude-sonnet-5-5 559 calls [tool]
- Skills, `base` layer: wfctl 0.32.0, bundle `51e1ad4b5216`, installed 2026-12-13T05:27:18.647804+00:00 [tool]
- Skills, `claude` layer: wfctl 0.32.0, bundle `51e1ad4b5216`, installed 2026-12-13T05:27:18.647804+00:00 [tool]
- Install during the interval: 2026-12-12T23:10:54Z, wfctl 0.32.0, working copy [tool]
- Install during the interval: 2026-12-12T20:32:28Z, wfctl 0.32.0, working copy [tool]
- Install during the interval: 2026-12-13T05:27:20Z, wfctl 0.32.0, working copy [tool]

## Usage by stage

The token counts are what the agent recorded [tool]. The script assigns each stage by its rules, and nobody recorded it.

| Stage | Agent | Calls | Input | Cache writes | Cache reads | Output |
|---|---|---|---|---|---|---|
| correction | coordinator | 132 | 274 | 234,151 | 23,854,693 | 128,008 |
| correction | subagents | 27 | 54 | 194,070 | 1,363,104 | 20,678 |
| implementation | coordinator | 113 | 238 | 708,204 | 20,068,757 | 71,414 |
| planning | coordinator | 186 | 420 | 1,282,355 | 33,695,932 | 135,495 |
| review | coordinator | 545 | 1,112 | 1,786,624 | 80,900,322 | 241,032 |
| review | subagents | 954 | 1,926 | 5,041,366 | 94,860,215 | 1,011,942 |
| unattributed | coordinator | 2 | 4 | 47,078 | 74,689 | 172 |
| verification | coordinator | 134 | 272 | 291,482 | 24,011,726 | 139,741 |
| delivery total |  | 2,093 | 4,300 | 9,585,330 | 278,829,438 | 1,748,482 |
| compaction |  | 1 | 3,305 | 135 | 320,762 | 4,292 |
| measurement turns | coordinator | 33 | 66 | 285,306 | 6,615,747 | 34,303 |

Compactions: 1, of which 0 have no recorded usage [tool].

The agent reported a final context size for 43 subagents, adding up to 5,503,018 tokens. For 43 of them, it equals the token count of the subagent's last call. Those subagents used 102,493,355 tokens across all their calls [tool].

## People and time

- Prompts: hook 43, person 78. The agent recorded the sender for 100 of them, and the script inferred the rest [tool]
- Agent time: 16h 29m 26s on delivery and 4m 46s on measurement, from each prompt to the agent's last call before the next one. It includes tool runs and permission prompts [tool]
- Waiting on the person: 35h 56m 54s across 75 of 78 prompts, longest 6h 41m 47s, 6h 41m 45s, 5h 37m 59s. It includes reading time [tool]
- Idle until a hook prompted the agent: 0m 36s [tool]
- Review runs started: code 7, security 11; sign-offs: 3; reviewer slots: claude 36, codex 8 [tool]
- Commits: 45, of which 34 came after the first review run [tool]
- Verify runs: full 1, light 17; session restarts by wfctl: 12 [tool]
- First and last counted call: 2026-12-11T19:37:00Z, 2026-12-13T17:29:50Z [tool]

## Unknown

- Skill bundle hash for the `base` layer before 2026-12-13T05:27:18Z: it was reinstalled during the interval, and wfctl keeps only the latest install's manifest
- Skill bundle hash for the `claude` layer before 2026-12-13T05:27:18Z: it was reinstalled during the interval, and wfctl keeps only the latest install's manifest
- codex reviewer slots (8): these run outside Claude Code, so their usage isn't in these transcripts. A Claude subagent standing in for one is counted under review
- Waiting time before 3 prompts: each opened a session, so no earlier message in the same session marks when the wait began
- The person's active effort: no log records when someone was reading or working, so waiting time is an upper bound on it, not a measure

digest: c528ac75385b709afcec34da1c868a6536538207daa8116095ba37ebb5fee9f7

## Added evidence

Everything above is the extractor's output. The sections below were put together from the normalized records, the wfctl event log, the review reports, and the git history. No review was run and nothing was installed for this measurement.

This report replaces the one extracted at 2026-12-13T17:01:02Z. We keep that report as `measurement-2026-12-13T1701.md`, with its records in `measurement-records-2026-12-13T1701.jsonl`. We keep the 2026-12-12 baseline as `measurement-2026-12-12.md` with its records in `measurement-records-2026-12-12.jsonl`. That baseline is the first part of this interval. Its 271 delivery calls match this run's count for the same span.

| Span | Calls | Input | Cache writes | Cache reads | Output |
|---|---|---|---|---|---|
| baseline, to 2026-12-12T13:31Z | 271 | 600 | 2,419,497 | 45,603,906 | 290,941 |
| since the baseline | 1,822 | 3,700 | 7,165,833 | 233,225,532 | 1,457,541 |

### Tokens by model, role, and stage

Delivery calls only. The stage is assigned by the extractor's rules.

| Model | Role | Stage | Calls | Input | Cache writes | Cache reads | Output |
|---|---|---|---|---|---|---|---|
| claude-opus-5-5 | coordinator | planning | 33 | 70 | 502,060 | 3,703,846 | 23,524 |
| claude-opus-5-5 | coordinator | correction | 125 | 258 | 209,700 | 22,610,557 | 117,678 |
| claude-opus-5-5 | coordinator | review | 453 | 922 | 1,357,196 | 67,875,775 | 213,135 |
| claude-opus-5-5 | coordinator | verification | 94 | 190 | 120,131 | 17,262,129 | 66,472 |
| claude-opus-5-5 | coordinator | unattributed | 2 | 4 | 47,078 | 74,689 | 172 |
| claude-opus-5-5 | subagent | correction | 27 | 54 | 194,070 | 1,363,104 | 20,678 |
| claude-opus-5-5 | subagent | review | 833 | 1,676 | 3,622,220 | 84,323,789 | 826,209 |
| claude-sonnet-5-5 | coordinator | planning | 153 | 350 | 780,295 | 29,992,086 | 111,971 |
| claude-sonnet-5-5 | coordinator | implementation | 113 | 238 | 708,204 | 20,068,757 | 71,414 |
| claude-sonnet-5-5 | coordinator | correction | 7 | 16 | 24,451 | 1,244,136 | 10,330 |
| claude-sonnet-5-5 | coordinator | review | 92 | 190 | 429,428 | 13,024,547 | 27,897 |
| claude-sonnet-5-5 | coordinator | verification | 40 | 82 | 171,351 | 6,749,597 | 73,269 |
| claude-sonnet-5-5 | subagent | review | 121 | 250 | 1,419,146 | 10,536,426 | 185,733 |

The coordinator's model changed between sessions, and the logs don't record why.

### Planning passes

Clarify ran once, analyze once, plan review three times, and the pre-code testing review three times (findings TR-001 to TR-029). The baseline has the detail. None was reopened.

### Review runs, findings, and fixes

The counts are findings as each reviewer reported them, collected by the agent from the report text. They aren't deduplicated, so two reviewers naming one defect count twice. Times are UTC, and runs are in the order they started. A trigger is inferred from the order of events, since wfctl doesn't record one.

Security findings by severity:

| Run | Start | Reports | High | Medium | Low | Trigger | Fix commits that followed |
|---|---|---|---|---|---|---|---|
| 1 | 12-12 19:10 | 4 of 4 (2 Codex) | 3 | 9 | 2 | review step before the PR | c13d58e6, 2ccb71b9 |
| 2 | 12-12 20:32 | 2 of 4, never completed | 0 | 4 | 1 | fix commits | a0b75352, 9828ca8b |
| 3 | 12-12 20:53 | none, restarted as run 4 | unavailable | unavailable | unavailable | fix commits | none |
| 4 | 12-12 20:54 | 2 of 2 | 0 | 4 | 1 | run 3 restarted without Codex | b44f005e, a500d60b |
| 5 | 12-12 22:14 | 2 of 2 | 0 | 1 | 1 | sign-off, then more commits | e30e6ff5, 910ce4bc, 4114906e, 6db36e2c |
| 6 | 12-12 23:02 | 2 of 2 | 0 | 1 | 1 | fix commits | bb64642c, 8bfae122 |
| 7 | 12-13 00:00 | 2 of 2 | 0 | 3 | 2 | fix commits | 6c6c7e75, 0e98029d, 158b53b8 |
| 8 | 12-13 01:08 | 2 of 2 | 0 | 2 | 0 | fix commits | 0ccf87ee, 1f496973 |
| 9 | 12-13 04:08 | 2 of 2 | 2 | 2 | 1 | sign-off, then more commits | 52156dd9, 9a441fa9 |
| 10 | 12-13 06:00 | 2 of 2, approved | 0 | 0 | 0 | fix commits | none |
| 11 | 12-13 14:13 | 2 of 2, approved | 0 | 0 | 0 | CI fix, after a sign-off | none |

Code findings by severity:

| Run | Start | Reports | Blocker | Warning | Nit | Fix commits that followed |
|---|---|---|---|---|---|---|
| 1 | 12-12 19:52 | 4 of 4 (2 Codex) | 7 | 9 | 12 | b0f3c82c, 1142aec6 |
| 2 | 12-12 21:09 | 2 of 2 | 1 | 0 | 13 | 63576f2c, 0ad21392 |
| 3 | 12-12 21:53 | 2 of 2 | 0 | 0 | 5 | 5283b3d4, cfaa4634 |
| 4 | 12-13 01:29 | 2 of 2 | 3 | 0 | 5 | 8e2adc41, 01f4937b |
| 5 | 12-13 04:42 | 2 of 2 | 5 | 0 | 3 | 806407aa, 454a1e1f, 21c3b55c, d4fbc50e |
| 6 | 12-13 06:06 | 2 of 2 | 0 | 0 | 3 | none |
| 7 | 12-13 14:14 | 2 of 2, approved | 0 | 0 | 2 | none |

Many fixes after security run 1 were in the worktree guard's reading of command text. The maintainer stopped patching single forms and left the rest to #1128.

The disposition of each finding (applied, accepted, or rejected) is unavailable as a record, because wfctl doesn't store it.

Two reviews ran outside wfctl on the PR. CodeRabbit hit its rate limit and reported nothing. Codex's GitHub review of 4829d8d found nothing. Their token use is unavailable.

### Sign-offs, restarts, and prompts

1. Sign-offs at cfaa463 (12-12 22:14), 01f4937 (12-13 03:48), and c0c2347 (12-13 13:45).
2. 12 session restarts and 1 compaction, the one in the baseline. The event log also records 11 restarts held for running subagents, 3 other holds, and 1 not taken.
3. The extractor counts 78 prompts from a person and 43 from hooks. Slash commands count as prompts.
4. Auto-approve was turned on at 12-12 13:05, off at 13:25, and on again at 18:16.

### Verification and CI

1. 17 light `wfctl verify` runs, 17,091 s in total, all with exit 0. Four were marked inconclusive.
2. 1 full run at d4fbc50, 2,322 s, exit 1 with 5 test failures. One was this branch's, fixed in c0c2347. Four happen only on macOS and are filed as #1166.
3. The event log has one `blocked` event, at 12-12 19:07: the host denied the agent a test replay.
4. CI on PR #1165 failed one test on 3.11 and 3.13 at c0c2347, and passed all checks at 4829d8d. After the 17:01Z report, a light verify and `wfctl pre-open` passed locally at 4829d8d, with no code change.

### Skill identity

wfctl 0.32.0 throughout. The bundle was `3fad2d0c08a6` at the start and is `51e1ad4b5216` now, after three installs from the working copy. The bundle hashes of the earlier two installs are unavailable.

### Delivery state at this checkpoint

Head 4829d8d, pushed. PR #1165 is open, marked ready, mergeable, and not merged. The implement, review, and pre-open steps are done.

### Measurement overhead and limits

1. The measurement line above holds the turns that ran a measurement script: the baseline's, the 17:01Z one's, and the part of this one made before the extraction. The calls this turn makes afterwards fall outside the interval. All are left out of delivery.
2. The interval starts at the branch's first wfctl event. Filing and triaging #1154 before that isn't counted.
3. Delivery includes work in these sessions that wasn't this feature: a request about a cloud VM, and filing #1166 and a comment on #1128.
4. Agent time includes tool runs, so it includes waiting on verify and CI.
5. This is a recovery. The issue never had the `measure` label.
6. If more work happens before merge, run the same command with a later end time and replace this report.
