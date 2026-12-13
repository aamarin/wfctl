# Snapshot installs

The maintainer approved the snapshot at
f543fded7668a3ea27bd54e0887214d7d500849f, the PR head, in this session on
2026-12-13. Other worktrees install it from
`$(wfctl state-dir)/snapshots/1167-f543fde` with the commands in
`quickstart.md`, and record each install below.

| Where | Commit | content_hash | Result |
| --- | --- | --- | --- |
| throwaway repository in the session's scratch folder | 6a332c35 | `54f326657d6f155e8cbf10a593374ff8233e8f11d1ade2505be1437e0a394681` | `doctor` current on both layers, the new skill mirrored, neither retired skill present |
| the same repository, rolled back with the released wfctl 0.32.0 | release | not recorded | `doctor` current, `resolving-engineering-findings` removed, both retired skills back |
| a new throwaway repository in the session's scratch folder | f543fded7668a3ea27bd54e0887214d7d500849f, the PR head | `752638af4cf6ae6e68872437a9f77ea801578aa7a1b1f7c3e1e89b26200d4568` | `doctor` current on both layers, the new skill mirrored, neither retired skill present. The snapshot is at `$(wfctl state-dir)/snapshots/1167-f543fde` |
| the same repository, rolled back with the released wfctl 0.32.0 | release | not recorded | `doctor` current on both layers, `resolving-engineering-findings` removed, both retired skills back |
