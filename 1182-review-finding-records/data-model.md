# Data model

## Round file

`<spec folder>/findings/<review>/<NNN>.json`, where `<review>` is `plan-review` or `testing-review`, and `<NNN>` starts at `001`.

| Field | Value |
| --- | --- |
| `format` | `findings 1` |
| `group` | the report's file name, `plan-review.md` or `testing-review.md` |
| `run` | the round number |
| `recorded_at` | UTC time of the first recording, kept when the round is updated |
| `reports` | the report's file name and SHA-256 |
| `entries` | one per finding, in report order |

## Entry

| Field | Value | When present |
| --- | --- | --- |
| `id` | `plan-review.md/002/PR-043` | always |
| `finding` | `PR-043` | always |
| `severity` | `blocker`, `major`, or `minor` | always |
| `status` | `open` or `fixed` | always |
| `disposition` | one of the six `findings 1` values | when the agent gave one |
| `evidence` | `kind`, and `ref` when not withheld | with a disposition |
| `same_as` | an earlier entry's `id` | when the finding repeats or the agent linked it |
| `commits`, `commit_count`, `rule`, `summary`, `security`, `vulnerability`, `withheld` | as in a code review entry | as in a code review entry |

## Derived readings

| Reading | Rule |
| --- | --- |
| undecided | `status` is `open` and there is no `disposition` |
| repeated | `status` is `open` and `same_as` names an earlier round |
| raised | `status` is `open` |
| fixed | `status` is `fixed` |

## Round lifecycle

1. No file: the round is unrecorded.
2. The first recording writes the next number.
3. Recording the same report again updates that file. Decisions the new table doesn't mention stay.
4. A changed report starts the next number, and the earlier file isn't changed again, except to withhold details when a later round marks one of its findings as security.
