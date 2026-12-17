# Fail-closed approval check

The maintainer approved this check on 2026-12-16, after security review run 001.

1. Tests first: at 0c2025fb, 24 of the new or changed cases failed on the code before the fix. 22 failed because an approval still counted, or because wfctl saved one for a branch with no history. 2 failed on the Stop hook's message, and one of those also showed that the hook didn't read the history. The other 20 passed. They cover ordinary work, the one order of IDs git already handled, a new approval after the first entry is gone, and the accepted reset limit.
2. Fix: 92c77ce3. Those cases pass, in the default folder and in a shared one.
3. Two fixtures gave a branch an ID and then renamed it. The first full verify at 92c77ce3 had 29 failures from that order, and b1a9234d gives the ID after the rename.
4. Full `uv run wfctl verify` at b1a9234d: 5 of 5 checks passed, with 11243 tests passed, 1 skipped, and 22 expected failures.
5. Record: `approvals-need-branch-history`, proposed, supersedes `approvals-carry-branch-id`.
