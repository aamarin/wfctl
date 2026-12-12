# Data model: A Stop hook keeps an autonomous run moving

The feature adds two kinds of event to the branch's event log, one field to a reading, one value to the status payload's `attention.kind`, and one field to each step in the payload. Nothing else is stored.

## Prompt event

One line in `events.jsonl` in the branch's state dir, written by `wfctl hook user-prompt` for each prompt the user submits.

| Field | Value |
| --- | --- |
| `ts` | written by `append_event` |
| `event` | `"prompt"` |
| `session` | the `session_id` from the hook's input |
| `kind` | `"pipeline"` or `"user"` |

The prompt text isn't stored, since the Stop hook only needs the kind, and a stored prompt would copy whatever the user typed into a file that `wfctl store` may push.

The newest `prompt` event for a session decides who owns the current turn. With none, the turn is the user's.

## Auto-continue event

One line in `events.jsonl`, written by `wfctl hook auto-continue` each time it blocks a stop.

| Field | Value |
| --- | --- |
| `ts` | written by `append_event` |
| `event` | `"auto-continue"` |
| `session` | the `session_id` from the hook's input |
| `digest` | the first 16 hex digits of the SHA-256 of `current`, `next_command`, and the `name`, `state`, and `progress` of each step and the `name` and `state` of each sub-step in `steps`, serialized with sorted keys. A step's `reason`, `remedy`, and `annotation` are left out, because a failed verify names its commit there, and each new commit would restart the count. `progress` is in, so a run that finishes a task, a review run, or a plan review counts as moving while its step stays in progress |

The hook counts only the sends for its session that come after that session's newest `prompt` event. When the 3 newest of those carry the digest the hook just computed, it lets the stop through. So a pipeline prompt, or any change in the pipeline, starts the count again.

A compacted conversation keeps its `session_id`, so its count carries through the compaction. A cleared conversation gets a new `session_id` and has no events, so its count starts at 0. The restart hook then types `/start-session`, which is a pipeline prompt.

## Assessment.approval

`Assessment` in `wfctl/_evidence.py` gains `approval: str | None = None`, holding the command a person runs to clear the hold. The review reader sets it on every capped reading that carries a reason, to the same sign-off command its remedy names. Every other reader leaves it None.

## Attention kind `approval`

`Attention(kind, step, detail)` in `wfctl/_pipeline.py` gains a fourth kind. The rank is `blocked`, `approval`, `manual`, `stalled`.

| Source | When | `step` | `detail` |
| --- | --- | --- | --- |
| the current step's `Assessment.approval` | any mode | the current step | the command, such as the review sign-off |
| a proposed record the branch adds or edits that `agent-accept` would refuse: one the added-only listing leaves out, any record while the mode has no grant, or one `agent_accept_blocker` refuses | auto-approve on | the current step | `wfctl arch accept <slug>` for the first such record by slug |
| an `Outstanding` row in the newest session of `scans/clarify.md` | auto-approve on | `clarify` | `/speckit.clarify`, run attended, then the scan file's path and the row's category |

The first row that applies wins, in the order above.

If `blocked` outranks the approval, status re-derives `attention` on every read, so the approval comes back once the block clears. Meanwhile, a proposed record stays listed in the `architecture accepted` fact, and a clarify question stays in the scan file. A block on the review step replaces that step's reason and remedy with its own, so the sign-off isn't readable in `steps[]` until the block clears. No field is added for it.

`STATUS_PAYLOAD_VERSION` and `wfctl/contracts/status-payload.json` go from `1.4` to `1.5`. The bump is the whole signal for the new kind, since the contract file lists key paths and types, not values.

## Step field `progress`

Each entry in `steps[]` gains `progress: int | null`, a count that goes up while the step stays in progress. Three steps take many turns without changing state, and each one sets its own count:

| Step | `progress` | Source |
| --- | --- | --- |
| `implement` | done tasks | `Evidence.tasks_done`, the count the step's "12/46 done" display already shows |
| `review` | review runs finished on the branch | the `review-complete` events in the branch's event log, which `_review.check` appends once per run when its last expected report arrives |
| `plan` | plan reviews finished | the `## Review` sections in `scans/plan-review.md`, one per review the `/plan-review` command records |

Every other step carries null. For example, a review run that finishes security round 1 moves `review`'s progress from 0 to 1, though the step reads `in_progress` before and after.

A started review run doesn't count, only a finished one. While its reviewers run, the hook lets the agent's stops through (contract step 4), so no send is spent waiting on them. That holds only if Claude Code's `background_tasks` lists every kind of reviewer. A Claude reviewer is a subagent. A reviewer on another model, such as this repository's Codex reviewers, is a shell command the agent starts in the background, and the transcript fallback in research R2 counts only subagents. The live-input check in research R2 records whether `background_tasks` lists a background shell command. If it doesn't, the `fanning-out-code-review` skill starts each command reviewer inside a subagent, so the hook sees it as running work either way.

The contract file adds the path `steps[].progress` with type `number | null` in the same 1.5 bump. The auto-continue hook reads it for its digest, so it doesn't have to parse the display text.
