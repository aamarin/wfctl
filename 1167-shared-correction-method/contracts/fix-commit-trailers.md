# Contract: fix commit trailers

Readers: a later session on the branch, the other review groups, and later
#1159. Writer: the agent making a fix.

## Grammar

The trailers sit in the commit message's last paragraph, before
`Co-Authored-By` and any other trailer the repository adds. Each key appears
once per value.

```
Corrects: <rule>          one per rule the commit changes
Left-open: <case>         one per case the finding named that the fix didn't handle
Reassessed: <rule>        on the commit that records a reassessment's outcome
```

`<rule>` matches `^[a-z0-9]+(-[a-z0-9]+)*/[a-z0-9]+(-[a-z0-9]+)*$`. `<case>` is
free text on one line.

## Count

Three git commands, run one at a time. `<rule>` is the rule's name.

```bash
git merge-base origin/HEAD HEAD
git log <base>..HEAD -1 --format=%H --grep='^Reassessed: <rule>$'
git log <since>..HEAD ^<base> --oneline --grep='^Corrects: <rule>$'
```

1. The first prints `<base>`. If it fails, the count has not run, and the
   agent doesn't treat it as zero. It fails when the clone has no
   `origin/HEAD` (`git remote set-head origin --auto` sets it), has no common
   commit with it (a shallow clone), or has no remote. In a repository whose
   declared trunk isn't the remote's default branch, the trunk's ref replaces
   `origin/HEAD`.
2. The second prints the latest commit that reassessed the rule, or nothing.
3. The third prints one line for each correction in the window. `<since>` is
   `<reassessing commit>^` when the second command printed one, so that commit
   counts when it also corrects the rule, and `<base>` otherwise. `^<base>`
   leaves out trunk commits that a later merge of the trunk brought in.

The match is a whole line, so `guard/notes-write` never counts
`guard/notes-write-alias`. A commit with no trailer adds nothing.

## Examples

```
fix(guard): refuse a git notes write through an alias (#1128)

The guard matched `git notes add` and missed the same write through a git
alias. Added a test for the alias form, and one showing `git notes show`
through an alias is still allowed.

Corrects: guard/notes-write
Left-open: a notes write through a shell function the session sourced
Co-Authored-By: …
```

```
refactor(guard): refuse notes writes at the ref, not the command (#1128)

Reassessment: guard/notes-write, 2 earlier corrections (a1b2c3d, d4e5f6a).
Outcome: no agent writes a review note by any route.
Failure: matching command text can't list every route to a write.
Earlier fixes assumed the set of command forms is finite.
Alternatives: keep matching; refuse refs/notes/ at push; check note authorship in CI.
Decision: redesign, refuse at the ref. Obligations: test_guard_refuses_notes_write_*.

Reassessed: guard/notes-write
Corrects: guard/notes-write
Co-Authored-By: …
```

A commit carrying both `Reassessed` and `Corrects` for one rule starts the new
window and is its first correction.
