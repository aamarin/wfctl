# Quickstart: seeing each case

These steps use a scratch branch in a worktree with the change installed
(`uv tool install --force .` from the branch, since the guard runs the
installed wfctl).

1. Edit a sentence in the Decision of an accepted record, such as
   `docs/architecture/install-modes.md`, and commit. Run `wfctl pre-open`. It
   lists `record-unlogged-edit` with the `amended` line to append.
2. Append `- <today>  amended     — clarifies the scope` to its `Log`, and
   commit. Run `wfctl pre-open` again. The fix problem is gone, and the record
   is listed as `install-modes (amended, not accepted since)`.
3. Have the user accept the record (`wfctl arch accept install-modes`). Run
   `wfctl pre-open`. Neither record check lists it.
4. Delete an earlier `amended` line from its `Log`, and commit. Run
   `wfctl pre-open`. It lists the rewritten `Log` as a fix.
5. On a fresh branch, append only `- <today>  implemented — #255` to an
   accepted record's `Log`. Run `wfctl pre-open`. Neither record check lists it.
