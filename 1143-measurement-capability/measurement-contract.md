# Measurement storage and contract (#1143)

Status: approved by the maintainer on 2026-12-12, with five conditions that this version reflects. Nothing is implemented yet.

With this change, wfctl records what each delivery cost (tokens and agent time) and how much review it got (review runs and their elapsed time), so we can compare two delivery methods. It provides the evidence for judging a method and makes no judgment itself. It doesn't measure human effort.

## What the measurement answers

`measurement.md` answers three questions, in this order:

1. Why did we run each verification?
2. What did it accomplish?
3. What did it cost?

A fact is essential if knowing it could change a recommendation about the method: review type and iteration, tokens and time per iteration, why another iteration ran, new, repeated, and resolved findings, defects a correction introduced, the verification outcome, and the method and model versions.

Everything else is secondary, such as who started a review, how long one reviewer took, what each reviewer loaded, and the timing of each workflow step. wfctl keeps a secondary fact when a source already records it, and adds no new recording for it.

## Decisions

1. **Three files** in the branch's spec folder, with Git history as their history.
2. **Automatic collection, with no publication of its own.** For issues labelled `measure`, wfctl collects when a review run completes, when a session ends, and at pre-open. Collection only writes files. They're published by what already publishes specs.
3. **One records file holds every input** to the summary, so the summary can be rebuilt from it.
4. **Requested and observed models** are both recorded.
5. **Finding dispositions** are a separate issue, #1159, built in parallel.

## Files

| File | Holds | Read when |
| --- | --- | --- |
| `measurement.json` | Totals, identities, availability, intervals, and references | Always |
| `measurement-records.jsonl` | One line per record, in the kinds below | Investigating or reproducing |
| `measurement.md` | Generated from `measurement.json` | A person looks |

A collection adds to the records already there and never drops one. Agent logs get deleted, so a record collected once may be the only copy. A source that was gone before it was ever collected makes its values `unavailable`, never 0.

## Collection and publication

| When | Command |
| --- | --- |
| A review run completes | `wfctl review check` |
| A session ends | `wfctl end` |
| Pre-open | `wfctl pre-open` |
| By hand | `wfctl measure`, with `--recover START END` for a missed interval |

A failed collection prints one `⚠` line and the command carries on. No collection makes a model call, commits, or pushes.

Publication is the existing lifecycle: the `store-specs` step, `wfctl store specs` by hand, and the store that runs when a worktree is removed. If publication fails, the files stay on disk. Measurements collected after the last publication stay local until the next one.

The measurement files hold token counts, times, model and agent versions, the skill bundle's hash, branch and commit names, finding counts, and verify results. They hold no message text, finding text, commands, paths, credentials, or relay reasons.

## Records

| Kind | Holds |
| --- | --- |
| `enrollment` | An interval's start and end, and whether the label or `--recover` set it |
| `extraction` | Cutoff, extractor version, classification rules version, and the installed skills at that moment |
| `call` | One model call: session, role, requested and observed model, token counts, stage flags |
| `prompt`, `compaction`, `final-context`, `host`, `install` | As the current script writes them |
| `event` | One wfctl event, such as a step, verify run, restart, sign-off, or PR created |
| `review-run` | One review iteration, as [Review iterations](#review-iterations) lists |
| `review-report` | Slot, whether it was relayed, verdict, and finding counts by severity |
| `commit` | Hash and time, so corrections after a run can be counted |
| `artifact` | The blob ID of each file the summary cites, including the trunk's `wfctl.json` |

Records keep identities, not contents. A blob ID shows which plan was reviewed and doesn't preserve its text (#1042).

## Review iterations

The summary lists every iteration of plan review, testing review, code review, and security review, including ones that never finished. Each `review-run` record is one iteration, built from what wfctl already keeps. #1143 adds no second record of a review.

Three kinds of source: wfctl **collects** it from a record, an agent has to **state** it, or it's **unavailable**.

| About an iteration | Plan review | Code and security review | Source |
| --- | --- | --- | --- |
| That it ran, and when | A section of the plan review scan | Run record | Collected |
| What changed since the last one | Input IDs that differ between sections | Commits between the two heads | Collected |
| What made it due | First, changed input, unchanged input, last run unfinished, or unavailable when either section lists no inputs | First, new commits, last run unfinished, after a sign-off, or unavailable when either run's start time isn't UTC | Collected |
| Why it was started | A `Trigger` line in the scan section | One value given to `wfctl review start` | Stated |
| Method | wfctl version, skill bundle hash, trunk `wfctl.json` | Same, saved when the run starts | Collected, once saved at the start |
| Reviewers and models | Reviewer calls in the agent's log | Run record, plus the linked calls | Collected, link `inferred` |
| Tokens and time | Linked reviewer calls | Linked reviewer calls, start and completion | Collected. The coordinator's share is `inferred`, outside reviewers are unavailable |
| Findings | ID, severity, open or fixed | Verdict and severity counts per report | Collected. Identity across runs comes from #1159 |
| Corrections | Changed input IDs in the next section | Commits before the next run | Collected. Which finding each fixes comes from #1159 |
| Findings caused by earlier fixes, a count | A line in the next scan section | A value given to the next `wfctl review start` | Stated. It doesn't say which fix, and the last round's is `unavailable` |
| How it ended | Its verdict | Completed, replaced by a later run, signed off by a person or the agent, or open at the cutoff | Collected |

Why it was started is one of `first`, `correction`, `changed-input`, `asked`, or `other`, with no free text. A run that didn't say is `unavailable`. Who asked, and whether each reviewer had a fresh context, aren't recorded anywhere today, so they stay `unavailable`.

Three things stay incomplete:

1. **Earlier testing reviews.** `testing-review.md` is replaced on every run. An earlier run keeps only the date and the test plan ID that the scan sections hold, so it's `partial`. The same applies to the detailed plan review report.
2. **A plan review that was interrupted** writes no section. Its reviewer calls still show in the agent's log, so it's listed as unrecorded and `inferred`.
3. **Interrupted and abandoned runs** look the same. Both are "never completed".

| Question | Where the evidence comes from |
| --- | --- |
| What did the reviewer read? | #1122 keeps each version of the spec files. #1121 keeps review commits that would be discarded |
| Is this finding new, repeated, or fixed? | #1159 |
| Did the iteration add confidence, fix an incomplete correction, catch a new defect, or repeat work? | #1088's retrospective decides. #1143 records none of these labels |

## Intervals, cutoffs, and versions

1. **Intervals.** A branch can have several, from adding and removing the label or from `--recover`. Each carries its own source.
2. **Cutoff.** An open interval has `end: null` and records the time its evidence was read up to.
3. **Versions.** `schema` covers the files' shape. `rules` covers how a call is assigned a stage or role. They change independently, and two measurements are compared by stage only under the same `rules`.
4. **Comparing.** A recovered measurement is comparable when both cover the same phases of work and the compared values are `measured`. The summary states the scope and each value's availability, and the person comparing decides.

## Models

| Field | Source | When it's missing |
| --- | --- | --- |
| Observed, per call | The agent's log | The call isn't counted as measured |
| Requested, for a subagent | The launch record, which holds a name, an alias such as `opus`, or that none was named | `unavailable` |
| Requested, for the main agent | Not recorded anywhere I found | `unavailable` |
| Requested, for a reviewer slot | The review run's reviewer list, such as `claude` or `codex` | Always recorded |
| Observed, for a reviewer slot | The calls of the subagent linked to that slot | `unavailable` for an outside reviewer, or when the link is ambiguous |

The summary lists each change of observed model within a session, with its time, and each reviewer slot whose observed model doesn't match the one requested, such as a Claude stand-in for Codex. A mismatch is reported only when both are known.

## Reproduction

`measurement.json` is rebuilt from `measurement-records.jsonl` alone, using the extractor and rules versions it names. `records.sha256` covers the records file, and `digest` covers the summary's content apart from the time it was written. The records themselves can't be rebuilt once the agent logs are gone.

## Availability and attribution

1. **Availability** is `measured`, `estimated`, `partial`, or `unavailable`. An unavailable value is `null` with a reason. A total over values with any gap is `partial`.
2. **Attribution** is `recorded` when a tool wrote it, `stated` when an agent said it about its own work, and `inferred` when a rule assigned it, such as a token count's stage.
3. **Versioning.** Adding a field keeps the schema number. Renaming, removing, or changing what a value counts raises it. A reader refuses a number it doesn't know.

## Time values

| Value | Counts | Leaves out |
| --- | --- | --- |
| Agent time | From each prompt to the agent's last call before the next one, including tool runs and permission prompts | Time between turns |
| Review elapsed time | From a review run's start to its recorded completion, including any delay before the completion check | Runs never recorded as complete, which are `unavailable` |
| Waiting on the person | From the agent stopping to the next prompt | How much of it the person spent working. It's an upper bound, not effort |

## Example

One delivery, #1062, with figures from the summary the one-off script produced. Values in `<>` are placeholders. It had no review runs and 4 verify runs (1 full, 3 light). The 110 observed calls are the same ones the stage table splits (24 + 2 + 0 + 84).

```json
{
  "schema": 1,
  "rules": "classify 1",
  "extractor": "wfctl <version>",
  "branch": "1062-opt-in-measurement",
  "head": "<commit>",
  "intervals": [
    {"start": "2026-12-10T01:31:55Z", "end": null, "cutoff": "2026-12-10T02:24:19Z", "source": "label"}
  ],
  "records": {"file": "measurement-records.jsonl", "format": "measure-records 2", "sha256": "<digest>"},
  "identity": {
    "agents": {"claude-code": ["2.1.341"]},
    "models": {
      "observed": {"claude-opus-5-5": 110},
      "requested": {"value": null, "availability": "unavailable", "reason": "not-recorded"},
      "changes": [],
      "reviewer_mismatches": []
    },
    "skills": {"value": "6e52978e8133", "availability": "measured"}
  },
  "values": {
    "output_tokens.delivery": {"value": 10869, "unit": "tokens", "availability": "measured", "attribution": "inferred", "source": "agent"},
    "output_tokens.measuring": {"value": 87962, "unit": "tokens", "availability": "measured", "attribution": "inferred", "source": "agent"},
    "active_effort": {"value": null, "unit": "seconds", "availability": "unavailable", "reason": "not-recorded"}
  },
  "reviews": [],
  "digest": "<sha256>"
}
```

"Measuring" is what the agent spent measuring that delivery by hand, in turns of its own. `measurement.md` shows the same values as tables.

## Validation against the existing baselines

Checked on 2026-12-12 against the baselines in the spec store for #1042, #1062, #1065, #1080, #1088, and #1108. Their agent logs are no longer on this machine, so their token figures couldn't be re-extracted. This checks that each kind of value they report has a place in the contract.

| Baseline value | In the contract |
| --- | --- |
| Tokens by role, stage, model, and reviewer run | `call`, linked to `review-run` |
| Subagent final context sizes | `final-context` |
| Elapsed time by stage, verify runs and durations, restarts, sign-offs, auto-approve changes, PR opened | `event` |
| Review runs, heads, verdicts, severity counts per report, empty slots | `review-run`, `review-report` |
| Commits made after each review run | `commit` |
| Prompts, waits, compactions | `prompt`, `compaction` |
| wfctl version, skill bundle hash, trunk `wfctl.json` | `extraction`, `install`, `artifact` |
| Distinct findings, dispositions, fix that introduced a finding | Not here. Identities and dispositions come from #1159, and attribution stays with #1088 |
| CI results, outside reviewers' usage, money, calls no log holds | Not collected, listed as `unavailable` |
| Sessions outside the branch's worktree, such as the one that wrote the handoff | Not collected, and the summary says so |

Two findings changed the design:

1. **Missing logs read as zero.** The current script, re-run for #1042, #1065, and #1080, printed 0 calls and 0 tokens. The command has to report `unavailable`, and a test has to cover it.
2. **Installed skills can change mid-delivery.** #1065 lost the earlier bundle hash to a reinstall, so each extraction records the hash installed at that moment. A change between two extractions makes the value `partial`.

## What it can't show

1. **Whether a method improved outcomes.** That needs finding dispositions (#1159) and the adjudication #1088 does by hand.
2. **Plan text between reviews** (#1042).
3. **Skill identity across a reinstall between extractions** (#1125).
4. **Defects found after merge** (#871, #1088).
