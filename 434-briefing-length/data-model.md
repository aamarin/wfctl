# Data model: Session briefing says what matters

The change adds no stored state and no new field.

## In Flight notice

One entry in the `notices` list of `wfctl status --session --json`, and one line
under `Notices` in the text report.

| Field | Value | Changes |
| --- | --- | --- |
| `kind` | `in-flight` | no |
| `text` | `In Flight has <N entries> from the last session, in the handoff below` | yes: drops "quoted" |

The notice appears when the handoff's In Flight section has an entry other than
"Nothing; between tasks". The `in-flight-unfilled` notice, for a section still
holding the template's placeholder, is unchanged.

## Handoff

`session-summary.md` in the state dir is unchanged. The agent still writes a
question it asks, or a decision it's given, under `## In Flight` in the same
turn, and wfctl still leaves In Flight out of the stale check.
