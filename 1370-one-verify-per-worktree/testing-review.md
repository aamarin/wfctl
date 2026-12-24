# Testing review: One verify at a time in a worktree

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 2252378a960a48ca5b0abf97f27907c6c520c73a | test plan |
| agreed-scope.md | a2ff245819f452dae066629df0d92869ed735dba | agreed scope |
| design.md | 79e46b8dab090f6b35c5d4949663be9066f795f0 | design |
| docs/architecture/one-verify-per-worktree.md | 26da4c727e1cf42591df1e57758878110430e0b9 | record |
| spec.md | 3a8c06d663d26c47e51682c452763bed79a6f4ee | requirements |
| plan.md | cfe2b0cb79689d474f337d2f8b67209ff0a97c41 | implementation plan |
| research.md | 8c6d7e6df7623282e18f7e803f971e1e839e215f | research |
| data-model.md | 234c3b1bcdaab7030315a468dda3aa975f0a2361 | data model |
| quickstart.md | 2008a1a175db2b70012861281e624038abf4d1a8 | manual checks |
| contracts/messages.md | 9c883b2975664f0ffa6e0d55ce9a66f9c32a5c18 | message contract |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of ad648be5f89e795ef6459466e2b2fe2926c63097
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · MAJOR · fixed

- About: O3, C1
- Evidence: test-plan.md § Cases C2 didn't check the kind and record path when
  the first run was a light one.
- Why it matters: a message that always said "full" and `verify.json` would
  have passed every case, leaving FR-003 unmet for light runs.
- Response: C1 now runs all four pairings and checks the first run's kind,
  commit, start time, and full record path in each one. O3 names C1 and says
  "whether that run is full or light".

### TR-002 · MAJOR · fixed

- About: O20, C20
- Evidence: test-plan.md § Cases had no case for a reused process ID, a null
  `pid_started`, or a new holder on the second try.
- Why it matters: code that checked only whether the process ID exists, or that
  printed from the first read, would have passed every case.
- Response: O20 states the outcome for all three states, with plan.md and
  data-model.md as sources. C20 has one parameter for each.

### TR-003 · MAJOR · fixed

- About: O17, C16
- Evidence: test-plan.md § Obligations O17 covered only a background verify,
  while agreed-scope.md covers any background command.
- Why it matters: part of the agreed behavior could have been missing with every
  case passing.
- Response: O17 now includes the rule for any other background command and cites
  agreed-scope.md and contracts/messages.md. C16 checks both rules.

### TR-004 · MAJOR · fixed

- About: O19, C21, C22
- Evidence: test-plan.md § Cases C18 and C19 don't show `wfctl fault run`
  refusing a held lock or freeing its own.
- Why it matters: plan.md changes `RunLock.acquire` and `RunLock.release`, and a
  regression in either one would have left both cases passing.
- Response: O19 now also names C21 and C22. This review read both bodies in
  tests/test_fault_run.py. C21 holds the lock and asserts exit 1 and the exact
  refusal, with readable and damaged details. C22 makes a run fail after it takes
  the lock, then takes the same lock without waiting, which works only if the run
  freed it.

### TR-005 · MAJOR · fixed

- About: O6, C5
- Evidence: test-plan.md § Cases marked C5 `yes` under `Fails before`, but its
  behavior already holds.
- Why it matters: C5 couldn't meet the completion criterion, and nothing showed
  that it can fail.
- Response: `Fails before` is now blank for C5. The wrong-lock list runs it
  against a check that treats leftover details as a held lock. A killed run
  leaves its details in the file, so C5 fails against that lock.

### TR-006 · MAJOR · fixed

- About: O21, C20
- Evidence: test-plan.md § Obligations had no row for escaping text from the lock
  file, which data-model.md § Details requires.
- Why it matters: a record path with square brackets could have printed with a
  part missing.
- Response: O21 states the outcome, and C20 has a parameter whose details hold
  square brackets and a control character.

### TR-007 · MINOR · fixed

- About: O4, C3
- Evidence: test-plan.md § Cases didn't say how C3 fails on an assertion before
  the messages exist.
- Why it matters: a test that imported the messages would have failed on a missing
  name.
- Response: the plan now says C3 calls the verify command and "asserts that the
  message printed before it checks the wording".

### TR-008 · MINOR · fixed

- About: O4, C3
- Evidence: test-plan.md § Obligations O4 covered the refusals and not the warning
  SC-004 names.
- Why it matters: a later warning could have promised a result with no case
  failing.
- Response: O4 cites SC-004 and includes the warning, and C3 covers "no refusal or
  warning".

### TR-009 · MINOR · open

- About: C1, C2, C4, C9, C13
- Evidence: test-plan.md § Cases says each integration command "writes a file when
  it starts and waits for another file before it ends". Nothing refuses the second
  verify before the change, so it runs that same command and waits too. If the test
  creates the file only after the second verify returns, both wait forever.
  test-plan.md § Completion criteria asks for a commit where each `yes` case
  "failed on an assertion about the behavior". The gap existed before the edits
  and was missed in the first review.
- Why it matters: written literally, these cases hang or end in a timeout before
  the change, which doesn't meet the criterion. The author would see it on the
  first run, so it can't hide a defect.
- Response: add one sentence saying that a second start of the command records
  itself and ends at once, so the case fails on its assertion that no second
  command ran.

### TR-010 · MINOR · open

- About: O14, C13
- Evidence: test-plan.md § Cases C13 says "a command it started survives".
  `run_verification` in wfctl/_verify.py uses `subprocess.run`, which kills the
  command it started when Ctrl-C interrupts it. Only a process that command
  started can survive, such as `pytest` under `uv run`. The gap existed before the
  edits and was missed in the first review.
- Why it matters: a case whose own command is meant to survive can't be built. The
  lock would be freed, and C13 would fail against correct code. The author would
  see that on the first run after the change.
- Response: have C13's command start a child that inherits the lock, interrupt only
  `wfctl`, and check that the lock stays held until the child ends.

## Disagreements

- C6 overlaps C5. Once a killed run's command has ended, nothing it started is
  running, the old details are still in the file, and the lock is free. That is
  the state C6 sets up, and the plan runs both against the same wrong lock. C5
  could show O7 too, with the P3 and P9 rows naming C5 instead of C6. This is
  optional, so it isn't reported as a gap.
- C2 could be folded into C1, since both start a second verify against a running
  one. This is optional too.
- O19 says `wfctl fault run` behaves "as before". research.md R3 says the
  `Busy(None)` change also covers it, so its result for a held lock with
  unreadable details does change. C8 shows that shared behavior through verify.
