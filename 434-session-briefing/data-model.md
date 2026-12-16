# Data model: Session briefing and the stale handoff check

Nothing new is stored. Both entities are worked out on every `wfctl status
--session` call from the event log, the handoff, git, and the tracker, as
`session-state-is-re-derived` requires.

## Start route

One per report, in the payload's `start` key.

| Field | Type | Meaning |
| --- | --- | --- |
| `route` | string | One of `handoff`, `pipeline`, `check`, `ask-default`, `ask` |
| `reason` | string | Why this route, in one plain clause, such as `no handoff on this branch` |
| `next_command` | string or null | The pipeline's next command, as plain `status` names it; null when the story is complete |
| `stale_since` | string or null | The last stop's `ts`, set only for `check` |
| `window_since` | string or null | The `ts` of the `end` the window starts at, for `check`; null when the window is the whole branch |
| `window_scope` | string | `branch` on an issue branch, `trunk` on a trunk branch, `last-20` when no trunk was found; it picks the words the `Start` line prints |
| `window_commits` | list | For `check`, up to 20 commits in the window as `{sha, subject}`, newest first; empty otherwise |
| `window_commit_total` | integer | For `check`, how many commits the window holds, which is more than the list's length when the list was cut short; 0 otherwise |
| `window_actions` | list | For `check`, up to 20 logged actions after the window's start as `{ts, name}`, newest first, where `name` is the `notify-action`'s `action` or the event kind with its group, such as `review-complete code`; empty otherwise |
| `window_action_total` | integer | For `check`, how many logged actions the window holds; 0 otherwise |
| `window_complete` | boolean | For `check`, true when neither list was cut short and `window_scope` isn't `last-20`; false otherwise |
| `push_state` | string or null | For `check`, `pushed`, `<n> ahead`, `<n> behind`, `<a> ahead, <b> behind`, `no upstream`, or `unknown` when git didn't answer; null otherwise |

How the route is chosen, in order. The first rule that holds decides:

1. On an issue branch with no first action (no handoff, an empty one, or a
   TODO still the placeholder), the route is `ask` when the issue read's
   status is anything but `ok` or the issue body is empty. Otherwise it's
   `pipeline`. The body is empty when the status is `ok` and the untrimmed
   issue text after its `--` line is blank. Text with no `--` line never
   counts as empty.
2. On a trunk branch with no first action, the route is `ask`.
3. On a trunk branch whose last stop wasn't `continued`, the route is
   `ask-default`.
4. When `stale_handoff_since` returns a time, the route is `check`.
5. Otherwise the route is `handoff`.

The issue branch and the continued trunk branch share rules 4 and 5.

## Notice

Zero or more per report, in the payload's `notices` key, in this order.

| `kind` | When | Text |
| --- | --- | --- |
| `stale-handoff` | `stale_handoff_since` returns a time | the handoff hasn't changed since the last stop at `<ts>` |
| `in-flight` | the In Flight section holds an entry other than "Nothing; between tasks" | In Flight has `<n>` entries from the last session, quoted in the handoff below |
| `in-flight-unfilled` | `in_flight_unfilled` is true | the last handoff left In Flight unfilled, so whatever that session was in the middle of wasn't recorded |
| `session-holder` | `session_holder` is `other`, `none`, or `unknown` | the holder and what it means for the gates |
| `tracker` | an issue, parent, or PR read has a status other than `ok`, `none`, or `not-applicable` | `<Issue/Parent/PR>: <code>`, so that line's state is unknown |
| `untracked-commits` | a listed commit has `mentions_issue` false | `<n>` commits don't mention `#<issue>` |
| `uncommitted` | the uncommitted list isn't empty | `<n>` uncommitted changes |

Each entry is `{kind, text}`. The `tracker` kind can appear up to three times,
once per read. `text` is wfctl's own words, and it quotes no tracker or
handoff text, so it prints with markup off like the rest of the report.
