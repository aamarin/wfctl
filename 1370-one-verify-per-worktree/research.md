# Research: One verify at a time in a worktree

No new research was needed. These are the decisions the plan relies on, and where each one was settled.

## R1. The commands inherit the lock

- Decision: pass the lock's descriptor to each command.
- Rationale: in a throwaway script, killing the process that held the lock freed it while its child kept running. With the descriptor passed on, the lock stayed held until the child ended, including through `uv run`.
- Alternatives considered: only wfctl holds the lock, which that test ruled out, and a process ID file, which someone has to clear after a crash. The accepted record covers both.

## R2. Only a normal end unlocks explicitly

- Decision: unlock explicitly when every command has ended, and only close the descriptor on an interruption.
- Rationale: an unlock frees the lock for every process that inherited it. After a normal end, that keeps a leftover background process from blocking the next run. After Ctrl-C, it would free the lock while a surviving command still runs.
- Alternatives considered: always unlock, which breaks the interrupted case. Never unlock, which lets a leftover background process block every later run.

## R3. An unreadable lock is still a held lock

- Decision: `RunLock.acquire` raises `Busy(None)` when it can't read the details of a held lock.
- Rationale: the maintainer requires a held lock to refuse every time. Handling it inside `acquire` also covers `wfctl fault run`, which already prints a message for `Busy(None)`.
- Alternatives considered: catch the error in `_verify.py`. We didn't choose this because the caller can't tell which step of `acquire` raised it.

## R4. One more try before saying "stopped"

- Decision: if the holder's process is gone, wait a tenth of a second and try the lock again.
- Rationale: a run that finishes between the two checks would otherwise be reported as stopped with tests still running, which would be false.
- Alternatives considered: accept the wrong message. We didn't choose this because the reader would look for tests that aren't there.

## R5. The lock lives in the worktree's git folder

- Decision: `<git folder>/wfctl-verify.lock`, which stays on disk after the run.
- Rationale: each worktree has its own git folder, a branch switch doesn't change it, and `git status` doesn't list files in it. `wfctl store specs` already keeps its lock there.
- Alternatives considered: the state folder, which follows the branch.
