# Data model: restart-send-misfire

## Holder relation (existing, read only)

Computed by `evidence.session_open_for(agent_dir, presented, branch)` from the
event log. It has four values:

| Value | Meaning | `wfctl end` |
| --- | --- | --- |
| `none` | No `start` on the branch | refuses |
| `self` | This conversation's identity is on the last `start`, with no `end` after it | passes |
| `other` | A different identity is on the last `start`, or this conversation's `end` followed it | refuses |
| `unknown` | The caller or the recorded holder has no identity | passes |

`end_refuses(holder)` in `wfctl.session` returns true exactly for `none` and
`other`.

## Restart decision (existing, one new kind)

One `session-restart` event per decision, written by the hook. This change adds
one kind:

| Kind | Sends | Notice | Written when |
| --- | --- | --- | --- |
| `hold-session` (new) | nothing | the User Story 1 string | the restart would begin and `end_refuses(find_holder())` |

The event carries the same fields as every other decision: `session`,
`decision`, `occupancy`, `threshold`, and `handle` (null).

## State transitions on the begin branch

The begin branch is the part of `decide` that runs when this session has no
`end` decision yet. Its checks run in this order:

```
over the threshold, no end decided for this session
  │
  ├─ end_refuses(holder) ──► hold-session already decided? ──► nothing
  │                                     └─ no ──────────────► hold-session
  ├─ children out ─────────► (unchanged hold-children rules)
  └─ handle found ─────────► end        (no handle: skip, unchanged)
```

The earlier `hold-session` silences the notice only while `wfctl end` still
refuses. If the user runs `/start-session` after the notice, the relation
becomes `self`, the first check no longer applies, and the next reply end over
the threshold starts the restart as usual (spec, Edge Cases). If the
conversation later loses the branch again, it gets no second notice, as the
record's Consequences say.
