---
status: proposed
pattern: memoization
governs: evidence-and-derivation, session-continuity, worktree-guard
---

# A process watcher drops kept Git answers

## Context

`command-reuses-git-answers.md` lets a command reuse Git's answers until
something may have changed them. This record says how `core` learns about a
change.

wfctl changes a repository in many places. Notes, fetches, pushes, commits,
settings, and state files are written by code in several contexts, and about 35
files start Git. A place that `core` doesn't hear about leaves a stale answer in
use, and nothing prints an error.

## Verified

- Python's audit hook (`sys.addaudithook`) reported `git commit`, `git notes`,
  `git config`, `Path.write_text`, `os.replace`, `Path.unlink`, `flock`, and a
  program started from another thread. It didn't report `os.write` to a file
  that was already open (throwaway folder, 2026-12-30).
- The hook raised a 457 ms `wfctl status --json` to 461 ms, the median of 12
  alternating runs. The command raised 4,700 events.
- `wfctl/_review.py:308` `_git` already takes an `answers` argument that names
  the exit codes that count as an answer, such as 1 for "no such ref".
- `wfctl/session/_session_report.py:424` reads the tracker from a thread pool,
  so `wfctl status --session` runs lookups and other programs at once.
- `wfctl/_verify.py:451` starts each verify command with `subprocess.Popen` and
  doesn't wait inside that call.
- 99 places in the tests replace a `run`, `Popen`, or `git` function, so the
  lookup has to find `subprocess.run` when it's called.

## Assumed

- No wfctl code reads Git between opening a file and writing to it, in a
  command that turns reuse on. A trace of both commands that finds a lookup
  while a written file is open would show it.
- The few drops that aren't needed, such as `mkdir` on a folder that exists,
  don't push a command over its limit. The process counts in the PR would show
  it.

## Direct baseline

`core` gets a dictionary of answers and a function that clears it. Each place
that changes the repository or waits for a lock calls the function afterwards.
A test runs the commands and fails when a change isn't followed by a call.

## Decision

One new module, `wfctl/core/_git_answers.py`, holds three functions, and the
`core` package exports them:

1. `reusing_answers(results=False)` turns reuse on for a `with` block. The
   `status` and `review start` commands wrap their work in it. `results=True`
   also lets the block keep worked-out results, and only `status` passes it. An
   inner block joins the outer one, and leaving the outer block drops
   everything, even after an error.
2. `ask_git(folder, *args, answers=(0,), fresh=False)` runs one read-only Git
   lookup. It refuses a Git command that isn't on its short read-only list. The
   strict checks pass `fresh=True`, so they always run and don't cause a drop.
3. `kept_result(key, compute)` keeps a worked-out result under the same rules.

An answer is kept under its arguments, its folder, every environment variable,
and how its output is decoded. The folder is compared as written, so two
spellings of one folder cost an extra lookup and can't share an answer.

The watcher is one audit hook, added the first time a command turns reuse on. It
drops everything on a file opened for writing, a rename, a delete, a new folder,
a lock, or any program that `ask_git` didn't start. Four details keep it safe:

1. Each drop raises a counter. `ask_git` keeps an answer only if the counter
   hasn't moved since the lookup started, so a change made during a lookup
   isn't missed.
2. Only the thread that turned reuse on can reuse an answer. Other threads
   always ask Git, and their changes still cause a drop.
3. A program started without waiting for it, meaning any start that doesn't come
   from `subprocess.run`, turns reuse off until the block ends.
4. With reuse off, all three functions run the lookup or the calculation every
   time. Code called outside the two commands, the worktree guard included,
   works as it does today, and never adds the watcher.

The lookups that `status` and `review start` repeat move to `ask_git`. Others can
move later. Until then, an unmoved lookup causes a drop, which costs time and
never gives a stale answer.

## Diagram

```
          baseline: writers report            decision: core watches

stable    ┌──────────────┐                    ┌─────────────────────┐
(core)    │ kept answers │                    │ kept answers        │
          │ + clear()    │                    │ + watcher (new)     │
          └──────────────┘                    └─────────────────────┘
             ▲   ▲  ▲  ▲                         ▲
═ core ══════╪═══╪══╪══╪═════════════════════════╪═══════════════════
             │   │  │  │ calls clear()           │ asks
volatile  asks   │  │  │                         │
     ┌─────────┐ │  │  │                     ┌─────────┐ ┌───────┐
     │ readers │ │  │  │                     │ readers │ │ notes │
     └─────────┘ │  │  │                     └─────────┘ ├───────┤
        ┌───────┐│  │  │                                 │ locks │
        │ notes ├┘  │  │                                 ├───────┤
        ├───────┤   │  │                                 │ fetch │
        │ locks ├───┘  │                                 └───────┘
        ├───────┤      │
        │ fetch ├──────┘
        └───────┘
```

The two graphs differ by one arrow for each kind of writer. In the baseline,
every writer depends on `core`, so adding a new way to change the repository
means adding an arrow, and a missing one gives a stale answer. In the decision,
writers have no arrow, so adding one touches nothing.

## Considered

- **Writers report their changes, with a test that catches a missing report.**
  It has no hidden mechanism and no cost per event. We didn't choose it because
  the test sees only the paths it runs, and the paths that fail there are the
  ones nobody thought of.
- **Send every Git command through one function, and drop on the ones that
  write.** Equally clear for Git itself. It misses locks, files that wfctl
  writes, and other programs, and it means moving all 35 files at once.
- **Replace `subprocess.run` while a command runs.** It's how the simulation
  worked. We didn't choose it because the tests replace the same function, and
  whichever came second would win.
- **Check file times under `.git` before each reuse.** It would also see changes
  made by other sessions. We didn't choose it because Git's file layout isn't a
  promise, and a repository that stores refs in the newer reftable format has a
  different one.
- **`functools.lru_cache`.** It keeps an answer for the whole process, and it
  can't tell a failure from an answer.

## Consequences

A new writer needs no change to stay correct, and a command turns reuse on in
one line.

The behavior is harder to see from the code, since nothing at the write says
that it drops the kept answers. The module's docstring explains the rules, and a
test covers each kind of change.

The failure to expect is a kind of change that Python doesn't report. The answer
then stays stale until the command ends.

## Verification

- A test for each kind of change: HEAD, a ref, a note, a setting, and a fetch.
  Each one asks, changes the repository, and asks again in one command. The new
  value has to come back.
- A test that a lock wait, a program started from another thread, and a program
  that isn't waited for each cause a new lookup.
- A test that a lookup that fails or times out first is run again.
- A test that two commands in one process share nothing.
- A test that the worktree guard never adds the watcher.
- A test that records each process `status --json` and `review start` start, and
  fails on a repeat with no change in between.

## Log

- 2026-12-30  proposed  — #1411: `core` needs to know when a kept answer may be stale
