# Quickstart: see both checks

1. On a branch with a saved agreed scope, open `test-plan.md` in the folder `wfctl feature-paths` prints, and remove `AC2` from every obligation's `Source`.
2. Run `wfctl scope check`. It prints the scope line, then `✗ acceptance-coverage: 1 of 6 …` naming AC2, and exits with the scope's code.
3. Put `AC2` back and run it again. Coverage prints one `✓` line.
4. Add a `Case evidence` row reading `ran at <a commit before your last code commit>` and run `wfctl pre-open`. It reports `stale-walkthrough` for that case and lists the later commit.
5. Change the row to `ran at <HEAD>` and run `wfctl pre-open` again. Both checks pass.
