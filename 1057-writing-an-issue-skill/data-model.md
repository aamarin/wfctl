# Data model: Writing an issue

This feature adds no stored state of its own except one key in `wfctl.json`. The rest are values that live for one command or one draft.

## Search outcome

How one `wfctl issue search` ended. `wfctl.tracker.search` returns it as a `SearchResult`, a frozen dataclass.

| Field | Type | Meaning |
| --- | --- | --- |
| `code` | `str` | One of `matches`, `none`, `incomplete`, `no-tracker`, `unsupported`, `bad-config`, `failed`, or `timeout`. |
| `lines` | `tuple[str, ...]` | The match lines, as the backend printed them, with blank lines dropped and at most `limit` kept. Empty for every code except `matches` and `incomplete`. |
| `detail` | `str \| None` | What went wrong, such as the backend's stderr, for `bad-config`, `failed`, and `timeout`. |
| `tracker` | `str \| None` | The active tracker's name, so the `unsupported` remedy can name it. |

Rules:

1. `matches` always has at least one line, and fewer than `limit`.
2. `incomplete` can have no lines, when a backend exits 3 having printed nothing.
3. `none` is returned only for exit 0 with no non-blank lines.
4. A code outside the list is never returned.

## Match

One line of a search outcome, in the backend's own words. wfctl never parses it. The GitHub script prints `#<number> <state> <title>`, and the skill reads the number from that shape on GitHub only.

## Security findings setting

A key in the repository's committed `wfctl.json`.

| Key | Type | Default | Read from |
| --- | --- | --- | --- |
| `file_security_findings` | `true` or `false` | absent, which counts as `false` | the trunk, for filing; the working tree, for `check config` and `install-skills` |

Rules:

1. Only `true` allows filing. `false`, a missing key, any other type, and an unreadable file all refuse.
2. `wfctl check config` reports any value other than `true` or `false` as `file_security_findings must be true or false`.
3. `install-skills` writes it only from `--security-findings on|off` or from the user's answer when it asks.

`trunk_security_findings` returns a `TrunkSecurityFindings`, a frozen dataclass:

| Field | Type | Meaning |
| --- | --- | --- |
| `allowed` | `bool` | Whether the trunk sets the key to `true`. |
| `ref` | `str \| None` | The ref it read, such as `origin/main`, or `None` when no trunk could be read. |
| `reason` | `str` | What it found, for the refusal line, such as `file_security_findings isn't set on origin/main`. |

## Issue draft

The title and body the skill writes before filing. It lives in the conversation and is never stored. Its body follows the repository's template when one exists (research R7), and otherwise the shared format in `references/issue-format.md`:

1. Goal
2. Context
3. Visualization, holding a mermaid or ASCII drawing, or one `No drawing: <reason>` line
4. Scope, ending with the dependencies
5. Decisions and constraints, with each premise marked `Verified:` and its source, or `Assumed:` and what would show it wrong
6. Acceptance criteria, each one a checkbox ending in how it's verified
7. References

A research draft also opens its Scope with the line saying it authorizes no code changes or new issues until the findings are reviewed. A body that has changed after filing gains a `## Changes since filing` section, with one dated line per change that links the comment.

## Filing outcome

The state the skill reports after it tries to file. It's never stored.

The skill decides whether the draft is a security finding before it reads the search outcome. A security finding passes `--security` on every write that follows, whether `wfctl issue create`, `wfctl issue comment`, or `wfctl issue edit`. wfctl refuses each of them unless the trunk allows it, so the duplicate branch can't publish a finding the create branch would hold.

```
  security finding? ── yes ──► every write below passes --security
          │
          ▼
                         search outcome
          ┌──────────────────────┼───────────────────────────┐
     matches/none        a match covers it        incomplete or couldn't run
          │                      │                           │
          │           attended: ask first            report the search,
          │           auto: no question              then continue
          │◄─────────────────────┼───────────────────────────┘
          │                      ▼
          │            wfctl issue comment ── trunk refuses ──► held
          │                      │ posted
          │                      ▼
          │            duplicate: the comment's link
          ▼
  user asked, approved a list naming it, or auto-approve?
          │ no ──► waiting for a yes ── yes ──┐
          │ yes                               │
          ▼◄──────────────────────────────────┘
  wfctl issue create ── trunk refuses ──► held: ask where to report it
          │        └─── refused by the host ──► not filed, report-block
          │ succeeded
          ▼
  filed: link, or "can't confirm" when no key came back
```

A comment the host refuses is reported the same way as a refused create, with the block recorded as `issue-comment`.

| State | Reported as |
| --- | --- |
| Filed | the link, the searches run, and "no match for these words" or the matches read and set aside |
| Duplicate | the existing issue, and either the question about commenting or the comment's link |
| Filed without a confirmed search | the link, and each search's outcome with its remedy |
| Waiting for a yes | the draft, and the question |
| Refused | "not filed", and the block recorded with `wfctl report-block issue-create` |
| Held as a security finding | "not filed" or "not commented", the reason wfctl gave, and the question about where to report it |
