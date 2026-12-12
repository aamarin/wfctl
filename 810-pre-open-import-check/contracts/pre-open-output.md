# Contract: what `wfctl pre-open` prints for the import checks

The command's existing shape is unchanged: problems to fix first, then
problems that need a person, then the count line. Exit codes are unchanged.
The trailer under `⚠ needs a person` changes for every person problem.

## Nothing found, or no script on the trunk

```
✓ pre-open: nothing found at 1a2b3c4, recorded
```

Exit 0.

## A rule failure

```
✗ to fix
  import check: an import breaks the Context Map
  <each line check_imports.py printed, indented two spaces>
1 problem at 1a2b3c4, recorded
```

Exit 1.

## An unapproved widening, auto-approve off

```
⚠ needs a person
  approve-imports: this branch adds 1 line the import check reads, and nobody has approved it
    _new.py evidence
  To keep it, the user runs `wfctl arch approve-imports` in their own terminal.
  To drop it, revert it and make the change another way.
  ask the user about each one
  ask the user before opening the PR
1 problem at 1a2b3c4, recorded
```

Exit 1.

## An unapproved widening, auto-approve on

Same lines, with `auto-approve is on, so this goes in the PR body` in place of
the two `ask the user` lines. Exit 0.

## The import check can't run

```
✗ the pre-open checks couldn't finish: import-approval: <what the script or git printed>
```

Exit 1. The prefix names the check: `import-rules: ` or `import-approval: `.
A missing trunk ref fails before any check runs, so its error has no prefix,
as it does today.

Each addition prints as the `--json` pass lists it, with non-printing
characters written as escapes, such as `\x1b`.

## `wfctl check-body`

With an `import-approval` problem in the result, a body that doesn't contain
`approve-imports` gets:

```
pre-open: the body doesn't mention approve-imports, which needs a person
```
