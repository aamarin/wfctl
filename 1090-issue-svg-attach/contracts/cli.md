# CLI contract: 1090-issue-svg-attach

## New and changed commands

```
wfctl issue create --title T (--body TEXT | --body-file PATH) [--attach FILE --alt TEXT]
wfctl issue edit   <id> [--title T] [--body TEXT | --body-file PATH] [--attach FILE --alt TEXT]
wfctl issue attach <id> FILE --alt TEXT [--body-file PATH]
wfctl change attach <id> FILE --alt TEXT [--body-file PATH]
```

1. `--body-file` reads the body from a file. It's new on `create` and `edit`, and refused together with `--body`.
2. `--attach` and `--alt` come together. One without the other is a usage error (exit 2).
3. On `edit`, `--attach` needs a body (`--body` or `--body-file`), since the reference has to be in the body being written.
4. On `attach`, the file is the second positional argument, and without `--body-file` wfctl reads the current body through `content`.

## Output

Each command that attaches ends with one line, which an agent reads:

```
attach: shown <item>
attach: invalid — <rule>
attach: unsupported — <tracker> has no '<verb>' verb in '<section>'
attach: failed <item> — <backend error, first line>
attach: not-shown <item> — the body still references <target>
```

When `item` was written and the code isn't `shown`, the line before it is the retry command:

```
retry: wfctl issue attach <item> <FILE> --alt "<TEXT>" [--body-file <PATH>]
```

`FILE` and `PATH` are absolute, and every value is quoted with `shlex.quote`. `--body-file` appears when the command was given one, so a relative reference in the body resolves against the same folder on the retry. Without it, the retry reads the current body through `content`, and a relative reference resolves against the current folder. `change attach` prints `wfctl change attach` in the same place.

## Tracker config

| Section | Verb | Placeholders | Required |
| --- | --- | --- | --- |
| `verbs` | `attach` | `{id}`, `{file}`, `{alt}`, `{body_file}` | all four |
| `changes` | `attach` | `{id}`, `{file}`, `{alt}`, `{body_file}` | all four |
| `changes` | `content` | `{id}` | `{id}` |

GitHub:

```json
"verbs":   { "attach":  ["gh", "issue", "edit", "{id}", "--body-file", "{body_file}", "--attach", "{file}#{alt}"] },
"changes": { "attach":  ["gh", "pr", "edit", "{id}", "--body-file", "{body_file}", "--attach", "{file}#{alt}"],
             "content": ["gh", "pr", "view", "{id}", "--json", "title,body", "--jq", ".title + \"\\n\\n\" + .body"] }
```

## What `attach` relies on from other verbs

1. `create` prints the new item's reference as its first non-blank line, in a form the backend's own `attach` and `content` take as `{id}`. The GitHub script prints the issue URL there. The `scaffold-tracker` skill states this for a custom backend.
2. `content` prints the title, one blank line, and the body. wfctl reads the body as everything after the first blank line.

## Event log

A run that reached `shown` records the outward action `issue-attach` or `change-attach`. A `create` or `edit` that ran records `issue-create` or `issue-edit` as today, whatever the attach did.
