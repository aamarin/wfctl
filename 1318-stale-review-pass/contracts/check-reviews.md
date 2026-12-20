# `wfctl check reviews`

```
wfctl check reviews [--base <branch>] [--rules-commit <commit>] [--default-branch <name>]
```

`--rules-commit` and `--default-branch` are used together or not at all.

| Case | Exit | Output |
| --- | --- | --- |
| Neither option | as today | as today |
| One option only | 1 | `✗ can't check reviews: --rules-commit and --default-branch go together` |
| Rules commit unreadable | 1 | `✗ can't check reviews: the review rules commit <value> isn't in this checkout` |
| `origin/<default>` missing | 1 | `✗ can't check reviews: origin/<default> doesn't exist` |
| Rules older than the head's `main` | 1 | `✗ can't check reviews: this PR contains <default> <sha7>, but the review rules come from <default> <sha7>, which doesn't include it. Update the branch or push a commit to run the check again, since a re-run uses the same rules.` |
| Rules current, all reviewed | 0 | today's lines, then `  Judged by the review rules at <default> <sha7>.` |
| Rules current, commits owed | 1 | today's list, with the same line before the closing advice |
