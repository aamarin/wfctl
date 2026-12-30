---
status: proposed
diagram: data-flow
governs: evidence-and-derivation, session-continuity, worktree-guard
---

# wfctl reuses Git answers within one command

## Decision

While a wfctl command runs, the shared `core` package can keep each answer Git
gives and reuse it until something may have changed it. A command turns this on
for its own run, and `core` drops every kept answer when the command ends.

`core` drops every kept answer as soon as the command writes a file, waits for
a lock, or starts any program other than a read-only Git lookup. The next
reader asks Git again. `core` notices these changes itself, so the code that
makes a change doesn't have to report it.

Four rules limit what is reused:

1. The strict review checks always ask Git. They refuse a shallow clone,
   replaced commits, and a grafts file, since each one can hide a commit from
   a reviewer.
2. A result worked out from Git's answers, such as the list of commits a review
   group hasn't reviewed, can be kept only by `wfctl status`. It is dropped with
   the answers it came from, and working it out again runs the strict checks
   again.
3. A failed or timed-out lookup is never kept.
4. Five callers never turn reuse on: the worktree guard; `wfctl check reviews`,
   which the `review` job on GitHub runs; `wfctl review check`, which writes the
   note that job trusts; `wfctl review sign-off`; and `wfctl verify`.

`wfctl status` and `wfctl review start` turn it on first. Every other command
works as it did before.

## Boundary

![core keeps Git's answers for one command and drops them on any change, and no reader decides that an answer is still good](drawings/command-reuses-git-answers-data-flow.svg)

A solid arrow is a call the sender waits for. The red edge is the claim `core`
refuses: a reader can't tell `core` that an answer is still good.

## Context

A wfctl command starts a new Git process for every lookup, and most lookups
repeat an earlier one. In the tests with the most review history, one `wfctl
status --json` started 250 Git processes to get 43 different answers. Users and
agents wait for the repeats, and so does every test that runs these commands.

Reuse is risky because a stale answer looks the same as a fresh one. In a review
check, a stale answer could let an unreviewed commit through. That's why this
record says who decides when an answer can be reused, and not only that it can.

### How this fits `session-state-is-re-derived`

That record says session state "is derived at read time, on every read", and
"Nothing is carried forward from an earlier write". We checked this decision
against each part:

1. **On every read.** The record describes a read as a command call. Its drawing
   shows `start`, `status`, and `resume` reading Git and the spec files "on every
   call". Here, every command still starts with no answers and asks Git for each
   one it uses.
2. **Nothing carried forward from an earlier write.** Nothing is saved, so the
   next command has nothing to carry forward. Within a command, a write drops
   every kept answer.
3. **No session file is authoritative.** This decision adds no file.

wfctl already works this way for the spec files. The `build_evidence` function
reads `tasks.md` once for all eight pipeline readers, so that two readers in one
`status` can't disagree about it.

A stricter reading is possible, where every function that needs a value has to
ask Git itself. Two parts of the record support it:

1. "On every read" can mean every lookup.
2. The record explains that a remembered value can't notice when another session
   changes the worktree, and that only reading again can. A kept answer has the
   same weakness until the command ends.

We propose the first reading because the record is about values kept between
commands, such as the `current.md` file it removed. A kept answer lasts for one
command, and `wfctl status --json` took 460 ms when we measured it. The stricter
reading would also rule out `build_evidence`.

Accepting this record confirms the first reading. If the maintainer prefers the
stricter one, this decision conflicts with `session-state-is-re-derived` and
shouldn't be accepted as written.

### How this fits `review-step-reads-guard-state`

That record requires `wfctl status` and the worktree guard to give the same
answer for the same branch, using the same files and the same function. Both
still call the same function and read the same files. The guard asks Git every
time, while `status` may reuse an answer from earlier in the same command.

The two can differ only when another session changes the branch while `status`
runs. That can happen today too, since `status` prints what it read a moment
earlier.

## Direct baseline

Every lookup keeps starting its own Git process, and no component owns the
question of whether an answer can be reused. Answers are never older than the
moment they're used. The cost is the repeats: 224 ms of a 460 ms `wfctl status
--json` goes to Git, and 144 ms of that is repeats (this branch, quiet machine,
2026-12-30).

## Owns truth

`core` decides "can this answer still be used?". A reader can't, because it sees
only its own lookup. It doesn't know whether another part of the command has
written a commit, fetched, or waited for a lock since the answer arrived.

Each command decides "does reuse apply to this run?". `core` can't, because it
doesn't know which commands decide whether a PR can open or merge.

Git remains the only source of the answers. `core` never works one out from an
earlier answer.

## Considered

- **Pass each answer to the functions that need it.** This is the most explicit
  option. A function's signature shows what it uses, there's no hidden state,
  and it saves the same Git processes. We didn't choose it for these reasons:
  1. Correctness: a passed value has no way to expire. `wfctl review start`
     reads the repository, waits for a lock, and reads again. A value passed
     across that wait is stale, and only a reviewer would notice.
  2. Maintainability: in the traces, 86 functions in 13 files sit between
     `wfctl status --json` and a repeated lookup, and 84 in 12 files for `wfctl
     review start`. That's the upper limit on the signatures to change.
  3. Future extension: each new reader or command would need the same threading.
     With this decision, a command turns reuse on in one line.

  It remains the better choice inside a single function, or between two
  neighbors, where nothing can change in between.
- **Keep answers, and have each writer report its change.** It avoids watching
  the process, and it's equally correct while every writer remembers. We didn't
  choose it because a forgotten report gives a stale answer with no error. When
  the watcher sees a change that doesn't matter, the only cost is another lookup.
- **Read the repository with a library instead of running Git.** We tested
  pygit2, dulwich, and GitPython. pygit2 was the fastest, at about 0.3 ms per
  lookup. It takes 79 ms to import, though, and it follows a grafts file that
  wfctl tells Git to ignore, so it hid an unreviewed commit in our test.
  dulwich took 801 ms to read the tree's status, against 22 ms for Git.
  GitPython still starts Git.
- **Keep answers between commands.** It would save the most, and the issue rules
  it out. It would also conflict with `session-state-is-re-derived`.

## Consequences

Measured with a simulation of these rules over today's code, on 2026-12-30.
Every `status --json` payload was identical with and without reuse.

| `wfctl status --json` | Today | Lookups kept | Commit lists kept too |
| --- | --- | --- | --- |
| Test with the most review history | 250 | 75 | 51 |
| Clone of this repository at the round cap | 100 | 40 | 28 |

The issue's limit is 60 processes, so `status` needs rule 2 to meet it. The PR
measures the finished code again.

Four limits remain:

1. `core` can't see a change made by another session while a command runs. The
   next command sees it. This applies to a kept commit list too, so `wfctl
   status` can show a review state that another session changed a moment
   earlier. It can't let a PR through, since the guard and CI never reuse an
   answer.
2. Python doesn't report a write to a file that was already open. A command
   that reads Git between opening a file and writing it could keep an answer
   from before the write.
3. A program the command starts without waiting for it can change the
   repository later. Starting one turns reuse off until the command ends.
4. Python can't remove the watcher once it's added, so it stays until the
   process exits. It does nothing while no command has reuse on. It added 4 ms
   to a 457 ms `status --json`.

No security control changes. The guard's refusals, the terminal checks, and the
`review` job never reuse an answer, and `wfctl review start` still reads the
review commands and the round cap from the trunk. That's why this record has no
threat model.

## Log

- 2026-12-30  proposed    — #1411: a command repeats most of its Git lookups, and reusing an answer needs one owner for when it goes stale
