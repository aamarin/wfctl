# Contract: what `wfctl measure` reports for findings and installs

This is the shape added to `measurement.json`. Every value nobody recorded reads as unavailable or unknown, and none reads as 0.

## Per run, under `reviews[]`

```json
"dispositions": {
  "availability": "measured",
  "raised": 3, "distinct": 2, "repeated": 1,
  "by_disposition": {"applied": 2, "rejected": 1},
  "by_evidence": {"test": 2, "code": 1},
  "slots": {
    "c1": {"raised": 2, "distinct": 1, "repeated": 1, "by_disposition": {"applied": 1, "rejected": 1},
           "requested": "claude-opus-5-5", "observed": ["claude-opus-5-5"]}
  }
}
```

A run with no `findings.json` reads `{"availability": "unavailable", "reason": "not-recorded"}`. One that doesn't parse reads `unavailable` with `unparsable` or `unknown-format`. One whose report changed after recording reads `partial` with `report-changed`, and keeps its counts.

## Top level, `findings`

```json
"findings": {
  "groups": {"code": {"raised": 5, "distinct": 4, "repeated": 1, "by_disposition": {...}}},
  "security": {
    "raised": {"per_run": {"security/1": 3}, "per_slot": {"security/1/s1": 2, "security/1/s2": 1}},
    "confirmed": 1, "unknown_classification": 1,
    "by_disposition": {"applied": 1, "rejected": 1, "unverified": 1},
    "by_evidence": {"unverified": {"issue": 1}}
  },
  "effort": [
    {"id": "code/001/c1/1", "commit_count": 1, "verification": "verified",
     "tokens": {"availability": "unavailable", "reason": "not-attributable"}},
    {"id": "security/001/s1/1", "commit_count": 1, "verification": "withheld",
     "commits": "withheld",
     "tokens": {"availability": "unavailable", "reason": "not-attributable"}}
  ]
}
```

A withheld field reads as the string `withheld`. In a repository whose trunk sets `file_security_findings: true`, a security finding withholds nothing, so its effort entry reads like the `code` one.

## Under `identity`, `installs`

```json
"installs": [
  {"ts": "2026-12-14T09:00:00Z", "layer": "base", "version": "0.31.0", "hash": "unknown", "source": "transcript"},
  {"ts": "2026-12-14T15:00:00Z", "layer": "base", "version": "0.32.0", "hash": "<sha256>", "source": "event"}
]
```

`hash` is `unknown` only for an install found only in a transcript.
