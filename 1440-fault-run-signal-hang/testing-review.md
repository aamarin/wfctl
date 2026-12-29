# Testing review: A stop signal always ends a fault run and saves its results

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 9dc147b67478a5eaef8751052775d82ac5f838c3 | test plan |
| agreed-scope.md | 203fe1b9ba54a1b07907774fac2c74778de50854 | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| ../880-isolated-mutation-design/spec.md | f32063d2a1fe6e55b4a28e91438364328b7efddc | requirements for `wfctl fault run` |
| ../880-isolated-mutation-design/research.md | 24dba4caaf2007e5ee4e41a92b606c82c7f1bd1f | requirements for `wfctl fault run` |
| exceptions/spec.md | 6bbe24abc7d9508e42c24e3fe09a958a977f1059 | no-spec reason |

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: light
- Review type: re-review of e4d25bc52e690233497ac546a4ee3864f4086a15 after the refinement
- Context: fresh
- Rubric: The cross-references; Requirement and risk coverage and Expected outcomes over O1 - O11; the walkthrough rule from Test levels; Failure families P1, P2, P3, P4, and P7; Completion criteria

## Findings

The evidence under a `fixed` finding quotes the plan as it read when the finding
was raised. Its `Response` says what the refinement changed.

### TR-001 · BLOCKER · fixed

- About: O1, O5, O7, C6, C7
- Evidence: research.md R5 item 2 says wfctl handles the three signals by
  "writing an `inconclusive` record for every ID the batch reserved and hasn't
  recorded", and spec.md FR-008 says a run stopped by a signal records its
  unfinished faults before it exits. test-plan.md § Cases sends the first
  signal only while the command runs (C1, C2, C3, C5, C10, C11, and C13). C7
  sends one while the handlers are swapped, but it asserts only that all three
  handlers are the caller's again, not that the caller got the signal. No case
  sends a first signal as the command ends by itself, as it passes its time
  limit, or during the cleanup that follows either one.
- Why it matters: the current code gives the caller's handler every signal
  that arrives after the command starts. A fix that notes signals and passes
  them on later can drop one that arrives after its last check. Ctrl-C would
  then be ignored and the batch would go on to the next fault, with every
  planned case passing.
- Response: O9 now states that a first signal arriving during the cleanup isn't
  lost. C14 sends one during the cleanup of a command that finished and of one
  that passed its limit, and asserts that `on_end` ran once and the caller's
  exception comes out. C7 also asserts that the caller gets the signal.

### TR-002 · MAJOR · fixed

- About: O3, C4
- Evidence: test-plan.md § Obligations O3 says a second signal "during the
  cleanup doesn't cut it short". test-plan.md § Cases C4 sends it only "while
  the cleanup kills the group". The cleanup in `run_command` has two more
  steps, the wait for the killed command and `on_end`.
- Why it matters: the wait takes the same Python lock as the original hang,
  and `on_end` clears the group from the run's lock. A fix that protects only
  the kill would pass C4, and a second signal could still cut either step
  short.
- Response: O3 now covers "any step of the cleanup", and C4 names the kill, the
  wait, and `on_end`. C4's wording leaves a narrower gap, reported as TR-008.

### TR-003 · MAJOR · fixed

- About: Assumptions, Completion criteria
- Evidence: agreed-scope.md § What's left item 4 says "Check whether other
  wfctl code raises from a signal handler while it waits on a command."
  test-plan.md § Assumptions says this code "is checked by reading it", but no
  obligation, case, or completion criterion covers it.
- Why it matters: every completion criterion could be met with this check
  never done and nothing recorded. The handler that raises is installed for
  the whole batch, so it's also active while wfctl waits for `git` in the copy.
- Response: O10 now traces item 4. C15 reads every place in `wfctl/` that waits
  on a command, including the `git` calls in `_fault_copy.py`, and says where
  the result goes. The completion criteria require that result.

### TR-004 · MINOR · fixed

- About: O5
- Evidence: test-plan.md § Obligations O5 cites "issue #1440: the same handler
  covers all three signals" for the caller's handlers being back after the run.
  agreed-scope.md says that only to explain that Ctrl-C can hang too. It says
  nothing about putting handlers back.
- Why it matters: a reader who follows the source can't confirm the outcome.
  The outcome itself has support. research.md R5 item 2 needs the batch's
  handlers active between commands, and C12's docstring describes the bug when
  they weren't put back.
- Response: O5 now cites research.md R5 item 2 and the test C12 names.

### TR-005 · MINOR · fixed

- About: C4, C5, C6, C7
- Evidence: test-plan.md § Cases gives C1 a five-second alarm and has C2 kill
  both processes if it fails. C4 - C7 have neither. C5 runs a command with
  `timeout=None`.
- Why it matters: if a handler only notes the signal and the code still calls
  `Popen.wait` with no limit, Python goes back to waiting after the handler
  returns. C5 would then block the test suite instead of failing.
- Response: C4 - C7 and the new C14 now have the same alarm and kill as C1.

### TR-006 · MINOR · fixed

- About: Completion criteria
- Evidence: test-plan.md § Completion criteria lists only cases.
  testing-policy.md § Rules also requires the five commands in the `verify`
  list. The second bullet says "Every other case passes before and after the
  fix", which includes C13, the random probe that hung in the issue.
- Why it matters: a reader can't tell from the criteria which checks have to
  run, and C13 can't meet the second bullet as written.
- Response: the criteria now include `wfctl verify`, and C13 has to pass only
  after the fix.

### TR-007 · MINOR · fixed

- About: O2, O7
- Evidence: research.md R5 item 2 says wfctl "exits 130 for SIGINT", and
  agreed-scope.md § What's left item 3 asks to check SIGINT. test-plan.md
  § Cases runs the `wfctl fault run` command with SIGHUP (C2, C3) and SIGTERM
  (C10). SIGINT appears only in the `run_command` cases, and
  tests/test_fault_run.py contains neither `SIGINT` nor `130`.
- Why it matters: no test shows that Ctrl-C ends a batch with exit 130 and
  saves its records.
- Response: C2 now runs with SIGHUP and SIGINT, and O2 and C2 expect exit 130
  and the same records for SIGINT.

### TR-008 · MINOR · fixed

- About: C4
- Evidence: test-plan.md § Cases C4 says "send a second one at one step of the
  cleanup: the kill, the wait for the killed command, or `on_end`".
  test-plan.md § Obligations O3 says "at any step of the cleanup".
- Why it matters: a test that picks one of the three steps matches C4's text and
  leaves the other two untested. O3 and the completion criteria suggest that
  the plan means all three.
- Response: C4 now says "The test runs three times, once for each step", and
  names all three.

### TR-009 · MAJOR · open

- About: O11, C16, P2
- Evidence: test-plan.md § Cases C16 sends the second SIGHUP "from inside the
  first successful `acquire` of that `git` process's wait lock", and
  test-plan.md § Failure families P2 says C16 "asserts that the forced signal
  was sent". `subprocess.run` calls `acquire` only once an exception has
  interrupted it. In a run that isn't interrupted, it takes the lock with a
  `with` statement. I confirmed both on CPython 3.13.18 and 3.11.18 with a lock
  that logs its calls.
- Why it matters: if the fix holds signals during a `git` step, nothing
  interrupts `subprocess.run`, so `acquire` is never called and the second
  signal is never sent. C16 would then fail on a correct fix. If its assertion
  were dropped to make it pass, no test would send the second signal.
- Response: have C16 send the second signal the first time Python takes that
  lock, whether through `acquire` or a `with` statement, and keep the
  assertion that it was sent.

### TR-010 · MINOR · open

- About: C16
- Evidence: test-plan.md § Cases gives C16 the "Same alarm as C1" and no kill.
  C2, which also runs `wfctl fault run`, "kills both `wfctl` and the test
  command if it fails".
- Why it matters: when C16 fails, which it has to do before the fix, a hung
  `wfctl` can stay behind. The second signal also arrives before Python kills
  `git`, so `git` can be left running too.
- Response: say that C16 runs `wfctl` in its own process, as C2 does, and kills
  `wfctl` and `git` if it fails.

### TR-011 · MINOR · open

- About: O11
- Evidence: exceptions/spec.md gives as its reason that "one function changes
  how it waits for the test command". test-plan.md § Obligations O11 needs the
  `git` steps of a fault run to survive a second signal as well, and
  `run_command` doesn't run those.
- Why it matters: the reason goes in the PR body, and it now describes a
  smaller change than the plan tests. The rest of the reason still matches the
  plan.
- Response: keep O11, and record the reason again with `wfctl spec none` so it
  covers the `git` steps.

## Disagreements

- test-plan.md § Assumptions says the plan sets no limit shorter than C3's 15
  seconds, and C1's alarm fires after five. I read the alarm as a guard against
  a hang and not as a required stop time, so this isn't a finding.
- `docs/architecture/design/1440-signals-held-until-cleanup.md` is still
  `proposed`. The plan doesn't list it, so no
  finding relies on it.
