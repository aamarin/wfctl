wfctl fault run can hang and lose results when its terminal closes

`wfctl fault run` can hang when its terminal closes, and it then saves no results for the faults it was running. The hang is rare because it depends on the exact moment the signal arrives. We reproduced it locally, and it's the most likely cause of a test failure on `main`. The CI log doesn't show where the command was stuck, so that link isn't confirmed.

## The CI failure

`TestUs2Interruption::test_sighup_with_stdout_closed_still_records_every_reserved_fault` in `tests/test_fault_run.py` failed on Python 3.13, on merge commit 68a68fd0. The test closes the command's output, sends SIGHUP (the signal a closing terminal sends), and expects `wfctl fault run` to exit within 15 seconds. The command was still running after 15 seconds.

1. Failed run: [attempt 1](https://github.com/aamarin/wfctl/actions/runs/52305741354/attempts/1), [Python 3.13 job](https://github.com/aamarin/wfctl/actions/runs/52305741354/job/161763516552). 1 test failed and 14,735 passed.
2. Rerun on the same commit: [attempt 2](https://github.com/aamarin/wfctl/actions/runs/52305741354/attempts/2), [Python 3.13 job](https://github.com/aamarin/wfctl/actions/runs/52305741354/job/161846043199). All 14,736 tests passed.

The passing rerun doesn't resolve this issue, since the hang is intermittent. The original failure, in case the log expires:

```text
[gw1] linux -- Python 3.13.18
>           proc.wait(15)
tests/test_fault_run.py:1353:
E   subprocess.TimeoutExpired: Command '[... 'from wfctl._entry import main; main()', 'fault', 'run', '.../s.patch', '.../b.patch']' timed out after 15 seconds
1 failed, 14735 passed, 11 skipped, 22 xfailed
```

## How the hang happens

1. `run_command` in `wfctl/evidence/_fault_copy.py` waits for the test command with `proc.wait(timeout=...)`. Python's `subprocess` checks the command repeatedly, and takes an internal lock for each check.
2. wfctl's signal handler raises an exception. If the signal arrives right after Python takes the lock, and before it enters the `try` block that releases it, the lock is never released.
3. The `finally` block in `run_command` kills the test command, then calls `proc.poll()`. That returns `None` because the lock is taken.
4. `run_command` then calls `proc.wait()` with no timeout, which waits for the same lock forever.

The code that records the stopped faults runs after this point, so it never runs. The hung process also keeps the lock on `run.lock`, and a later `wfctl fault run` on that branch refuses to start while another process holds it.

The same handler covers SIGINT and SIGTERM, so Ctrl-C should be able to cause the same hang. We tested only SIGHUP.

## What we tested

All of this ran on Linux with Python 3.13.18. We didn't test Python 3.11.

**The command fails to stop: reproduced.**

1. We called the unchanged `run_command` repeatedly while another process sent SIGHUP at a random moment in the first 4 milliseconds. All six workers hung, after 87 to 7,314 calls each, or about 1 hang in 2,800 calls. Every stack trace showed the `proc.wait()` call in step 4. Python checks most often in those first milliseconds, so the rate in normal use should be lower.
2. We ran the unchanged test with a pause added at the moment described in step 2, so its own signal arrived there. It failed with the same 15-second timeout as CI, and neither `F1.json` nor `F2.json` was written. With the same pause added just before Python takes the lock, the test passed in 0.51 seconds.

**The test runs out of time on a busy machine: not reproduced.** We ran the unchanged test 24 times, four at a time, on two CPUs shared with eight busy loops. It passed every time, and the slowest took 3.7 seconds. This makes a slow runner less likely, but doesn't rule it out.

<details>
<summary>Script for the first test</summary>

Run it from the repository root with `PYTHONPATH=. python race.py 30000 1 0.004 <empty folder>`. A hang prints the stack after 15 seconds and exits 1.

```python
"""Repeat wfctl's run_command while another process sends SIGHUP at a random
moment after the command starts. A hang prints the stack and exits 1."""
import faulthandler, os, random, signal, sys, time
from pathlib import Path
from wfctl.evidence._fault_copy import run_command
class Stopped(Exception): pass
def h(s, f): raise Stopped()
signal.signal(signal.SIGHUP, h)
n, seed, spread = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
work = Path(sys.argv[4]); work.mkdir(parents=True, exist_ok=True)
r, w = os.pipe()
main = os.getpid()
kid = os.fork()
if kid == 0:
    os.close(w); signal.signal(signal.SIGHUP, signal.SIG_DFL); rnd = random.Random(seed)
    while os.read(r, 1):
        end = time.perf_counter() + rnd.random() * spread
        while time.perf_counter() < end: pass
        try: os.kill(main, signal.SIGHUP)
        except ProcessLookupError: break
    os._exit(0)
os.close(r)
worst = 0.0; done = 0; t0 = time.monotonic()
for i in range(n):
    faulthandler.dump_traceback_later(15, exit=True)
    (work / "iter").write_text(str(i))
    t = time.monotonic()
    try:
        run_command(["sleep", "30"], work, 30, work / "log", lambda p, s: os.write(w, b"x"), lambda: None)
    except Stopped: done += 1
    worst = max(worst, time.monotonic() - t)
faulthandler.cancel_dump_traceback_later()
print(f"ok n={n} stopped={done} worst={worst:.3f}s total={time.monotonic()-t0:.0f}s py={sys.version.split()[0]}")
os.close(w)
```

</details>

## What's left

1. Choose a fix for the hang. The timeout and the test stay as they are, since the test is reporting a real problem.
2. Add a test that makes the signal arrive at that moment every time.
3. Check SIGINT, SIGTERM, and Python 3.11.
4. Check whether other wfctl code raises from a signal handler while it waits on a command.

Keep this issue open until the hang is fixed or the maintainer decides how to handle it. No fix has been approved yet.

