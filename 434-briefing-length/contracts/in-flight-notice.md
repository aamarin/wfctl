# Contract: the In Flight notice

`wfctl status --session` prints, under `Notices`, when the handoff's In Flight
section has entries:

```
In Flight has 1 entry from the last session, in the handoff below
In Flight has 3 entries from the last session, in the handoff below
```

`wfctl status --session --json` carries the same text in its `notices` list:

```json
{ "kind": "in-flight", "text": "In Flight has 3 entries from the last session, in the handoff below" }
```

Only the text changes. The kind, the condition that raises the notice, and its
place in the list stay as they are.

## Tests that hold the contract

- `tests/test_session_report.py`, the `in-flight` row of the notice
  parametrization (test plan C6).
