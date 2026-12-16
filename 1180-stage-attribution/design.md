# wfctl measure labels each call's activity from evidence

Contexts: evidence-and-derivation

Mode: auto-approve. Each gate's answer below is written in place of a pause, and the reviewer approves it at the PR. One decision, `step-events-carry-task-counts`, waits for the maintainer, as the issue requires for new evidence.

## Problem Statement

When someone runs `wfctl measure`, each stage figure in the report matches what the agent was doing. Two branches can be compared stage by stage, whether each was reviewed early or once at the end. A figure that no record supports reads as `unattributed` with its reason, and the report shows what share of the tokens that is.

## Recommended Direction

We chose option 2 from the issue: reconstruct each call's activity from the records wfctl already keeps, and add evidence only where those records can't tell two activities apart.

Every delivery call gets two labels. The pipeline position is the step the branch was at, from the last `start` or `resume` event before the call. The activity is planning, implementation, review, correction, or verification. It comes from an ordered list of evidence rules, where a record that names the call outranks the same agent's surrounding records, and those outrank the pipeline position. Each activity carries its basis: `recorded`, `inferred`, or `unattributed` with a reason.

We didn't choose option 1, the reset when `implement` resumes, because the records show it mislabels the most common case. On #1167, every `start` for `implement` after the first review came from a session restart in the middle of a fix loop, with every task done, so a reset would count that fix loop as new build work. Option 3 is used for the one gap the records leave: when `implement` reopens after a completed review, no record says whether a new task or an uncommitted fix reopened it. `step-events-carry-task-counts` proposes two integer task counts on the step events, and it waits for the maintainer's approval. Until it's accepted, that case reads as `unattributed` with the reason `no-evidence-after-review`.

### What the records show today

The three delivered branches in this batch, under `classify 2`:

| Branch | Calls | Review calls | Review output tokens | Coordinator output after the first review with no write, commit, or verify, counted as review |
| --- | --- | --- | --- | --- |
| 1078 | 670 | 407 (61%) | 194,525 | 36,985 |
| 354 | 593 | 399 (67%) | 216,898 | 44,145 |
| 1167 | 3,413 | 2,639 (77%) | 1,618,269 | 382,442 |

The collector drops evidence wfctl already writes. The `verify` event's `seconds` is dropped, since the allowlist names `duration`. Commit records keep only the sha and time, so the `Corrects` trailer that every fix commit now carries (`fix-commit-names-corrected-rule`) never reaches the records.

The `end` event's `step` is the status line, and the records store it unchanged. On #1167 it holds "light pass needed at 2cdae44 — run `wfctl verify --light`", which is a command in a measurement record. `measurement-evidence-kept-with-specs` says the records never hold one, so this change keeps only the step's name. That fix is coordinated with #1175.

### Found while specifying: a checkpoint erases its turn

`_claude.py` marks every call in a turn that runs a measurement as measuring overhead. This branch's own checkpoint at 13:34 counted all 81 of its calls as measuring and reported 0 output tokens, after the checkpoint before it had reported 38,175. An agent that measures at checkpoints in one long turn loses that turn from the delivery. Only the call that runs the measurement is overhead after this change, and `measuring_time` is that call's share. The spec carries it as US7 and FR-019.

## Level 1: what changes for the user

The `measurement.md` cost section, before, on 1078:

```
| Stage | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| planning | 130 | 70535 | 1393 |
| review | 407 | 194525 | 3889 |
| correction | 22 | 19904 | 196 |
...
Stages are assigned by rules, and nobody recorded them.
```

After:

```
| Activity | Calls | Output tokens | Seconds | Recorded | Inferred |
| --- | --- | --- | --- | --- | --- |
| planning | 130 | 70,535 | 1,393 | 0 | 70,535 |
| review | 301 | 160,210 | 3,201 | 112,400 | 47,810 |
| correction | 96 | 41,770 | 702 | 0 | 41,770 |
| unattributed | 12 | 6,104 | 95 | – | – |
...
Attribution covers 98% of output tokens: 33% recorded, 65% inferred.
Unattributed: no-evidence-after-review 4,210, concurrent-sessions 1,894.
Usage collection: measured.

| Position | Calls | Output tokens | Seconds |
| --- | --- | --- | --- |
| planning | 130 | 70,535 | 1,393 |
| implementation | 74 | 37,500 | 640 |
| review | 464 | 236,134 | 4,566 |
```

The numbers after are illustrative. The comparison in the PR gives the real ones.

The states the report can be in, each read for whether it tells the truth:

1. No calls collected. "No calls were counted." The attribution line is absent, since there is nothing to attribute. True.
2. Calls collected, usage partial. The attribution line covers the calls collected, and "Usage collection: partial (unreadable-lines)" sits on its own line. Missing usage and uncertain classification stay separate, as the issue asks. True.
3. Records collected before this change, with no `Corrects` on commits. More calls read as `unattributed`, and the reasons say why, such as `concurrent-sessions` when two coordinator sessions overlap and nothing says which one ran the review. The line doesn't present those calls as review. True.
4. A verification command ran and failed. The call is `verification` with basis `inferred`. The "Verify runs: 7, of which 6 passed" line comes from the verify events, so a failed run isn't shown as a pass. The report says the activity counts attempts. True.
5. A plan or testing review before any code review. Its reviewer's calls are `review`, `recorded` through the pass writer, and the coordinator's calls stay `planning`. True.

The compact lines `wfctl measure` prints gain one line, "attributed 98% of output tokens (33% recorded)", so the gap is visible without opening the report.

Level-3 consequences of level 1: the summary has to carry a basis per row, a `position` table, and an attribution block with the unattributed reasons; the records have to carry `Corrects` on commits, and an event's record ID must not change when its stored fields do; and verify outcomes have to stay in their own list, apart from the activity.

## Level 2: who owns the activity

`call-activity-from-evidence` (accepted under auto-approve) decides it. wfctl computes each call's activity from the retained records, and neither the agent nor the evaluating agent does. A review starting on the branch never sets the activity of another agent's call.

`step-events-carry-task-counts` (proposed, for the maintainer) decides the one piece of new evidence: `start` and `resume` record how many tasks `tasks.md` lists and how many are incomplete.

No other boundary moves. The summary stays derived from the records file (`1143-summary-derives-from-records`), and collection still publishes nothing (`measurement-evidence-kept-with-specs`).

## Level 3: the evidence rules

`1180-activity-evidence-ladder` puts the rules in a new module, `wfctl/evidence/_measure/_activity.py`. The rules run in this order, and the first one that returns a label wins:

1. Report link. A subagent linked to one review run's report slot is `review`, `recorded`.
2. Pass writer. A subagent that wrote a plan or testing review pass is `review`, `recorded`.
3. Reviewer description. A subagent whose description names a review is `review`, `inferred`.
4. Verification command. A call that runs `wfctl verify`, `pytest`, `ruff check`, or `mypy` is `verification`, `inferred`.
5. Fix commit. A coordinator call that commits, matched by time to exactly one commit that carries a `Corrects` trailer, is `correction`, `inferred`.
6. Run window. A coordinator call between a run's `review-start` and its `review-complete` is `review`, `inferred`, when it's the only coordinator session with calls in the window. Two sessions give `unattributed`, `concurrent-sessions`. A run that never completed gives `unattributed`, `run-never-completed`.
7. Correction window. A coordinator call after a completed run, up to the next `review-start` or a step event past `review`, is `correction`, `inferred`, when the run reported a finding or a `Corrects` commit follows in the window. The same single-session condition applies.
8. Task counts, if `step-events-carry-task-counts` is accepted. A coordinator call after `implement` reopened with an incomplete task is `implementation`, `inferred`. The rule ranks after 7, since findings still waiting for a fix are the more specific evidence.
9. Subagent's coordinator. Any other subagent takes its coordinator's label at the subagent's first call, as `inferred`, or its coordinator's `unattributed` reason.
10. Pipeline position. Before any review run has started, a coordinator call is `planning` or `implementation` from its position, `inferred`. At position review, pre-open, or complete it's `unattributed`, `no-activity-evidence`. After a review run has started, the call is `unattributed`, `no-evidence-after-review`. With no step event before it, the call is `unattributed`, `no-step-event`.

Rule 9 is why unrelated subagent work isn't review or correction from role or timing alone. It takes its coordinator's label only when the coordinator's own records support one.

Verified and assumed claims are in the record. One more assumption is specific to the rules: a commit's time, to the second, falls between the committing call and that session's next call. If two sessions commit within the same second, rule 5 declines both, and the window rules decide.

## Boundaries and Ownership

| Value | Computed by | Why not the other side |
| --- | --- | --- |
| Each call's activity and basis | `wfctl measure`, from the records | The agent would grade its own method, and the evaluating agent reads figures, not records |
| Pipeline position | `wfctl measure`, from step events | Already in the records, and it needs no judgment |
| Incomplete-task counts at each step event | `wfctl start` and `resume`, when logging (proposed) | The measurement can't read `tasks.md` as it stood at each event |
| Whether a commit corrects a finding | The fix commit's `Corrects` trailer, written by the agent under `resolving-engineering-findings` | Already decided by `fix-commit-names-corrected-rule`, and the records keep only whether it's there |

## Contracts and coordination

This stream owns `_activity.py`, the `stage` and `position` breakdowns, the `attribution` block, and `RULES`. It changes three shared places in small ways:

1. `_sources.py`: the verify event keeps `seconds`, and `step` keeps only the step's name, with the record ID computed as before. `commit_records` gains `corrects`.
2. `_summary.py`: `_breakdowns` calls `attribute`, and `_stage` goes away.
3. `_render.py`: the stage table and the attribution lines.

#1159 changes `_sources.py` for finding records and install events, and `_summary.py` for `_reviews`. Neither touches the lines above, and the contracts comment on #1180 asks #1159 to confirm before either stream edits them. If both streams need `commit_records`, #1159's correcting-commit links read the same `corrects` field rather than a second parse of the trailer.

#1175 is told about the `end` event's command text and that no new kind of sensitive evidence is added. Session IDs are already in every call record.

#1038 and #1062 read `breakdowns.stage`. Its name and its buckets stay, each row gains `basis`, and `rules` says `classify 3`, so a consumer comparing two branches compares only summaries with the same rules.

## Key Assumptions to Validate

- [ ] Coordinator sessions on one branch rarely overlap. The comparison over 1078, 354, and 1167 counts `concurrent-sessions`.
- [ ] Reconciliation happens inside the run window or right after it. The comparison samples coordinator calls around five `review-complete` events by hand.
- [ ] Every fix commit since #1174 carries `Corrects`. `git log --format='%(trailers:key=Corrects)'` over the 1167 branch's `fix` commits.

## MVP Scope

In: the evidence rules 1 - 7, 9, and 10; the record fields above; the summary and report changes; `classify 3`; tests for every acceptance criterion except the first; and the comparison of the three branches under `classify 2` and `classify 3`.

Rule 8 and the event field it reads come in with the same PR only if the maintainer accepts `step-events-carry-task-counts` before implementation finishes. Otherwise the first acceptance criterion stays open, and the PR says so.

## Not Doing (and Why)

- Agents reporting their own activity. The issue rules it out, and it fails the first driver in the record.
- A best guess for every call. The maintainer asked for `unattributed` over an unsupported label.
- Finding attribution by group and reviewer. #1159 delivers it.
- Judging whether a stage's cost was worth it. That's #1088.
- Splitting coordinator elapsed time from summed agent time differently. `_agent_time` already keeps subagent time out of the coordinator's total, and this change keeps that.

## Open Questions

- The maintainer accepts or rejects `step-events-carry-task-counts`. This decides whether the first acceptance criterion is met in this PR.

## Software design decisions

- docs/architecture/call-activity-from-evidence.md — wfctl labels each call's activity from the records that name it or its agent
- docs/architecture/step-events-carry-task-counts.md — step events record the task count and the incomplete-task count, for the maintainer
- docs/architecture/design/1180-activity-evidence-ladder.md — activity is chosen by an ordered list of evidence rules in its own module
