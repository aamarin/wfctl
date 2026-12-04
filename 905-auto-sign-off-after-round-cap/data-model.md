# Data model

## `reviews/agent-sign-off.json` (new, in the branch's state directory)

```json
{
  "sha": "<40-hex signed-off commit>",
  "at": "<UTC ISO-8601>",
  "after": "<40-hex commit of the person's sign-off it followed, or null>"
}
```

- Written by `wfctl review agent-sign-off` only, with `write_atomic`.
- Read by `coverage_from_state`, which adds `sha` to the signed-off tips, and by the agent check, which refuses while `after` equals the current person's sign-off commit (or both are null).
- A missing file, invalid JSON, or a `sha` that isn't a string reads as no agent sign-off.
- `review-agent-sign-off` is appended to the event log with `sha` and `after`.

## `reviews/sign-off.json` (unchanged)

The person's sign-off. `latest_sign_off` and the round window read only this file.

## Review note line `signed off by auto-approve` (new)

One line on the signed-off commit's note in `refs/notes/wfctl-review`. Counted by `counted_agent_sign_offs` only after the recount in research R3.

## `review.rounds` default

`DEFAULT_ROUNDS` in `_review_config.py` goes from 3 to 4.
