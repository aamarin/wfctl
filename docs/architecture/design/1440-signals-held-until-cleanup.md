---
status: accepted
governs: evidence-and-derivation
---

# A fault run holds signals until its command is gone

## Context

`wfctl fault run` could hang forever when a signal arrived at the wrong moment,
and it then saved no results (#1440). `run_command` in
`wfctl/evidence/_fault_copy.py` starts the test command and waits for it with
Python's `Popen.wait`. The signal handler in `_faults.py` raises an exception,
which can come out of any line of Python, including one inside `Popen.wait`.

`Popen.wait` takes an internal lock for each check of the command. If the
exception comes out right after Python takes the lock, the lock is never
released. The cleanup in `run_command` then waits for that lock with no time
limit.

A second signal can do similar damage. Closing a terminal can send SIGHUP
twice, once from the system and once from the shell. If the second one arrives
while `run_command` kills the command, it cuts the cleanup short. If it arrives
while Python stops one of the run's `git` steps, the same lock is left taken.

No architecture record constrains how `run_command` waits.
`fault-outcome-from-test-report.md` covers who decides a fault's outcome, which
doesn't change.

## Verified

- CPython 3.13.18 and 3.11.18, `Popen._wait` and `Popen._internal_poll`: both call
  `self._waitpid_lock.acquire(False)` and enter the `try` that releases it on
  the next line, so an exception between the two leaves the lock taken.
- CPython 3.13.18, `Popen._wait` with a limit: it sleeps between checks, for
  0.05 seconds at most.
- `wfctl/evidence/_faults.py`, `_guarded`: its handler raises `_Stopped` for
  SIGINT, SIGTERM, and SIGHUP. It's the only code that calls `run_command` with
  handlers of its own.
- `wfctl/evidence/_fault_copy.py`, `run_command`: before this change, it held
  signals while the command started and gave them back before the wait.
- The unchanged `run_command` hung in 6 of 6 workers, about once in 2,800
  calls, always at the untimed `proc.wait()` in the cleanup (#1440).
- `wfctl/evidence/_fault_copy.py`, `_git`: before this change, it used
  `subprocess.run` with no limit. One signal there stopped `git` cleanly. With a
  second one sent while Python stopped `git`, it hung on both Python versions.
- A log of every program one fault run starts, with `/proc` unreadable: besides
  `git` and the test command, it starts `ps` for a process's start time, and
  `uname`, which Python runs to describe the platform for a record.

## Assumed

- A command killed with SIGKILL ends promptly. A process stuck in the kernel,
  such as on a network drive that stopped answering, would falsify it. wfctl
  would then wait for it and hold any further Ctrl-C.

## Direct baseline

`run_command` keeps `proc.wait(timeout=...)` and the caller's handlers during
the wait. The cleanup calls `os.waitpid` on the command instead of
`proc.poll()` and `proc.wait()`, so it never needs Python's lock. That's about
three changed lines.

## Decision

`run_command` holds SIGINT, SIGTERM, and SIGHUP from before the command starts
until the command is gone and `on_end` has run. While they're held, a handler
only notes which signal arrived, so nothing raises inside Python's
`subprocess` code.

wfctl waits in its own loop, which checks the command, the time limit, and the
noted signals, and sleeps for at most 0.05 seconds between checks. A noted
signal ends the loop. wfctl then kills the command's group, waits for it, calls
`on_end`, and puts the caller's handlers back. It sends itself the noted signals
in order until the caller's handler raises, as it did before.

The system holds back the three signals while the handlers are being swapped, so
a signal that lands partway can't leave some of them behind.

The `git` steps on the copy run the same way. A noted signal kills `git`, and
wfctl waits for it before the caller's handler gets the signal, so `git` is never
left writing a copy that wfctl is deleting. `git` reads and writes temp files
rather than pipes, so the same loop can wait for it. With a pipe, Python 3.11 and
3.12 stop sending a large patch after the first check, and `git` waits forever
for the rest.

Without `/proc`, such as on macOS, wfctl runs `ps` to read when a process
started. It runs the same way as `git`, with a limit of 5 seconds, since it runs
while signals are held. If `ps` passes the limit, the start time is unknown. A
later run never kills a process whose start time is unknown, because it can't
confirm that wfctl started it. If a signal cuts `ps` short, the step raises
instead, so a cleanup that didn't finish is left for the next run.

wfctl reads the platform before it sets its handlers, so `uname` never runs while
signals are held.

`wfctl verify` reads start times too, and a signal it ignores, such as SIGHUP
under `nohup`, stays ignored there. A fault run sets its own handlers, so SIGHUP
stops it even under `nohup`, as it did before this change.

If the caller's handler returns instead of raising, the step raises
`InterruptedError` itself. A step that a signal cut short is therefore never read
as `git` failing or as a patch that doesn't apply.

`_guarded` sets its handler before the batch reserves any ID. The handler raises
at most once, and only while the batch runs. Everywhere else it only notes the
signal, so nothing interrupts the reservation, the records, or the cleanup. The
batch checks for a noted signal right before it reserves any ID, so a stop there
leaves nothing to record.

Python drops an exception raised while it frees an object, such as the process
object of a `git` step that just ended. That's why the batch also checks the
noted signal before it starts each test command and again at the end.

## Diagram

```mermaid
flowchart TB
  subgraph baseline ["baseline: cleanup avoids Python's lock"]
    direction TB
    bh["caller's handler, raises"]
    bs["start: signals held"]
    bw["wait: Popen.wait"]
    bc["cleanup: os.waitpid, then on_end"]
    bs --> bw --> bc
    bh -->|"can raise inside"| bw
    bh -->|"can raise inside"| bc
  end
  subgraph decision ["decision: signals held until cleanup ends"]
    direction TB
    dh["caller's handler, raises"]
    ds["start: signals held"]
    dw["**wait: wfctl's loop (new), signals held**"]
    dc["cleanup: kill, wait, then on_end, signals held"]
    dr["**handlers put back, signal sent on (new)**"]
    ds --> dw --> dc --> dr
    dh -->|"raises only after"| dr
  end
```

The graphs differ in where the caller's handler can raise. In the baseline, it
can raise in two places, the wait and the cleanup, and each needs code that
survives an exception on any line. In the decision, it can raise in one, after
the cleanup is done. The change this absorbs is a new step in the wait or the
cleanup, such as another call into `subprocess`. In the baseline, someone has to
work out what a signal does to that step. In the decision, a signal can't
interrupt it.

## Considered

- `os.waitpid` in the cleanup. This is the direct baseline. We didn't choose it
  because a second signal could still end the cleanup before `on_end`, which
  clears the command's process group from the run's lock.
- Hold signals only around each `poll`, with the caller's handlers active
  during the sleep. A signal would stop the command at once instead of within
  0.05 seconds. We didn't choose it because the cleanup would still start with
  the caller's handlers active, so a second signal could cut it short.
- Release `Popen._waitpid_lock` in the cleanup. We didn't choose it because the
  lock is private to Python and can change in any release.
- Block the signals in the system for the whole run with
  `signal.pthread_sigmask`. We didn't choose it because the test command would
  start with them blocked too, and its own Ctrl-C handling would stop working.
- Keep `subprocess.run` and the raising handler for the `git` steps, and ignore a
  second signal while the first one is being handled. We didn't choose it because
  a signal that arrives while `git` is starting leaves no process to kill, and
  `git` keeps writing. It also left a second Ctrl-C with no effect on a `git`
  cleanup that never ends.

## Consequences

A signal can no longer leave a fault run hanging in Python's wait. A second
signal no longer skips the cleanup either.

A stop now takes up to 0.05 seconds to be noticed. The loop also checks a
step with no time limit, such as each `git` step, about 20 times a second, where
Python used to sleep until it ended. Python already checked a command with a limit that often.

The failure mode is the first assumption above. If a killed command never ends,
only SIGKILL stops wfctl. The next run then records the reserved faults, as it
does after any hard kill. A `git` cleanup step that never ends is different, since
a second Ctrl-C kills it.

Before the batch reserves its faults, wfctl only notes a signal. A Ctrl-C while it
waits up to 2 seconds for another run's lock, or cleans up after an earlier run,
takes effect once that step ends.

If a signal arrives just before a stalled `ps` starts, `ps` runs until its limit, so
the stop takes up to 5 seconds.

The maintainer accepted two limits on the exit code. Neither one loses a result:

1. If a signal arrives during the final cleanup, the run still exits 0. Every
   fault already has its result by then.
2. If two different signals arrive, and the second one lands while `run_command`
   puts the handlers back, the exit code and the saved reason name the second.

A signal whose exception Python dropped doesn't stop the batch at once. The batch
finishes its current `git` steps first and never starts another test command.

## Verification

- A test sends each of the three signals right after Python takes its lock, and
  the command still stops.
- A test sends a second signal during the cleanup, and `on_end` still runs.
- A test sends a second signal while Python stops `git`, and both faults in the
  batch still get a record.
- A test sends a signal at each line of `_guarded` in turn, and every reserved
  fault has a record, the copy is gone, and the caller's handlers are back.
- A test sends a signal while `git` is starting, and wfctl still waits for that
  `git`.
- A test gives a slow `git` a patch larger than a pipe holds, and the run ends.
- A test loses the first signal's exception and stops a `git` step with a second
  one, and no fault is recorded as invalid.
- A test sends a second signal during a `git` cleanup that never ends, and the run
  exits.
- A test stalls `ps` and sends a signal. The run exits, `ps` and the test command
  are gone, both faults have a record, and the next run starts.
- A test stalls `ps` with no signal, and the run still finishes.
- A test sends a signal while `ps` checks a killed run's command, and the next run
  still stops that command.
- A test checks that wfctl's own loop waits for every program a fault run starts.
- A test sends a signal while Python frees a `git` or test process, and the batch
  starts no further test command and exits 143.
- The random probe in #1440 finds no hang in 180,000 calls on Python 3.13, and
  again on 3.11.

## Log

- 2026-12-28  proposed  — #1440, how `run_command` waits without a signal raising inside `subprocess`
- 2026-12-28  amended  — #1440, `ps` runs like `git` and has a limit, and wfctl reads the platform before it holds signals, after the PR's review found that a stalled `ps` could hold up a stop
- 2026-12-28  accepted  — the maintainer approved it in the #1440 session, subject to the `ps` correction above, and accepted the two limits on the exit code
- 2026-12-28  amended  — #1440, only the wording: which ignored signals stay ignored, and how long a stalled `ps` can delay a stop. The decision is unchanged
