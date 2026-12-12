# Isolated fault and probe runs

Contexts: evidence-and-derivation, consumer-repo

Mode: written under `auto_approve: true`. Every gate below was answered into
this file and the records it lists, and the maintainer approves at the PR. The
level-2 record stays `proposed` until the maintainer accepts it with
`wfctl arch accept fault-outcome-from-test-report`, as the handoff for this
branch asked.

## Problem Statement

An agent challenges the tests of a finished change with deliberate faults and
exploratory probes, and every outcome it reports names the commit it ran
against, says whether a test assertion caught the fault, and leaves the shared
worktree and its review evidence untouched.

## Who this is for, and what success looks like

These answers come from the issue and the epic, since nobody was asked.

1. The post-code testing reviewer (#879) is the main user. It reads the
   change, picks faults where the risk is, and needs outcomes it can trust
   without rerunning each one. Basis: #623 step 5 and its `testing-review`
   contract, which says the reviewer "does not ... mutate shared worktree".
2. The implementing agent is a second user. It can challenge its own tests
   before review, but it doesn't judge its own survivors. Basis: #623, "The
   implementing agent should not have unrestricted authority to exclude
   mutations from its own measurements".
3. The maintainer reads the outcomes at the PR and decides survivors that turn
   on an undocumented business rule or accept a risk. Basis: #623's
   completion and authority section.

Success is #880's acceptance list, run on wfctl itself:

1. An injected fault is detected by unchanged tests.
2. A survivor reveals a gap.
3. A fault that breaks setup isn't counted as killed.
4. The production worktree's source and tests stay unchanged, and cleanup
   succeeds.
5. Every outcome names its commit.
6. An interrupted session doesn't publish a success.
7. The cost and limits are recorded.

## Recommended Direction

wfctl runs each fault in a throwaway copy of the branch's last commit and
classifies the outcome from the test runner's JUnit report. A fault is a patch
that changes source files and no test file. A probe is a patch that adds or
changes test files and no source file. Both run through the same copy, the
same limits, and the same record. The agent writes the patch and chooses the
tests to run. wfctl applies it, runs a baseline without it, runs the tests
with it, and records one of four outcomes in the branch's state directory.

This puts the classification where the verify verdict already sits. A red run
means two different things, a caught fault or a broken build, and the probe on
this branch produced both from one file. An agent reading the output would be
grading its own tests, so wfctl reads the report instead
(`wfctl-runs-the-verification.md`).

The copy is a `git clone --shared` under the state directory rather than a git
worktree, because a registered worktree inside the state root turns off the
guard's state-root exemption for every session while it exists. The level-3
record carries that argument and the measurements behind it.

## Level 1: what each state prints

`wfctl fault run <patch>... --tests <selection>` prints one line per fault,
then a summary. Each line below is judged true in its state.

```
✓ F1 killed at 06d1753: 4 of 11 selected tests failed with the fault
  tests/test_io.py::test_write_atomic_sets_the_mode_before_it_replaces, and 3 more
```
True: at least one test that passed in the baseline reported a failure with
the fault.

```
⚠ F2 survived at 06d1753: all 11 selected tests passed with the fault
  A testing reviewer decides whether this is a gap, an equivalent fault, or an escalation.
```
True: the tests passed, and the line doesn't claim the tests are weak or the
fault is harmless, since neither has been judged.

```
✗ F3 invalid: the run reported no test result (exit 4, no JUnit report)
  The fault broke the build or an import, so it says nothing about the tests.
```
True: this is the syntax error case from the probe, and it isn't counted as
killed.

```
✗ F4 invalid: the patch changes tests/test_io.py, and a fault must leave the tests unchanged
```
True: the patch was recorded and not run, so a reviewer sees that the attempt
was made.

```
? F5 inconclusive: the selected tests failed without the fault (2 failures)
  Fix the baseline first, since a fault can't be judged against failing tests.
```
True: the baseline runs before any fault, and a red baseline makes every fault
in the batch inconclusive.

```
? F6 inconclusive: the run passed its 600s limit and was stopped
```

```
4 faults at 06d1753: 1 killed, 1 survived, 1 invalid, 1 inconclusive
No threshold applies. A reviewer reads each survivor.
```
True: the summary counts outcomes and draws no conclusion from the counts.

`wfctl fault probe <patch> --tests <selection>` prints the probe's outcome:

```
✓ P1 passed at 06d1753: the probe's 3 tests passed, so it found nothing
⚠ P2 failed at 06d1753: 1 probe test failed
  This is a candidate finding, not a confirmed defect. Reproduce it with a committed
  test in the worktree, or ask the maintainer.
✗ P3 invalid: the patch changes wfctl/core/_io.py, and a probe must leave the source unchanged
```

`wfctl fault list` reads the records for the branch:

```
F1  killed        06d1753  4 tests failed
F2  survived      06d1753  0 of 11 failed
F7  killed        52631a4  older commit, HEAD is now 06d1753
F8  inconclusive  06d1753  started 14:02, never finished, no outcome recorded
```

The `F8` line is the interrupted run. It is the state that would otherwise lie,
since a run killed between the fault and the record leaves nothing, and silence
would read as "no faults tried".

The refusals print before any copy is made:

```
✗ The worktree has uncommitted changes. A fault run tests a commit, so commit them first.
✗ wfctl.json on origin/main has no faults key. Add one with the test command and its report flag.
✗ Another fault run is in progress for this branch (pid 41822, started 14:02).
```

Each level-1 state generates a level-3 requirement:

1. `killed` and `survived` compare each test case against the baseline, so
   the baseline's JUnit report is kept for the batch.
2. `invalid` from a test file change needs to know which paths are tests, so
   the `faults` key declares test path patterns. wfctl doesn't guess, since it
   serves any language.
3. The interrupted state needs a marker written before the run starts, so the
   run lock records the process ID, the start time, and the fault IDs, and
   `fault list` reports a lock whose process is gone as inconclusive.
4. The dirty-tree refusal exists because the outcome names a commit, and
   uncommitted changes wouldn't be in the copy.
5. The trunk refusal exists because the command is code the run executes
   (`review-commands-from-trunk.md`).

## Boundaries and Ownership

| Value | Computed by | Why the other side can't |
|---|---|---|
| The execution outcome (killed, survived, invalid, inconclusive) | wfctl, from the JUnit report and the exit status | The agent would be grading its own tests, and its sentence reads the same whether or not the tests ran |
| Which faults and probes to try | The agent, from the changed code, the test plan's risks, and the #871 failure patterns | wfctl can't read intent or risk |
| What a survivor means (gap, equivalent, escalation) | The independent testing reviewer, in its report | The test report has no notion of user-visible behavior, and the implementing agent shouldn't judge its own survivor |
| Accepted risk, or a survivor that turns on an undocumented rule | The maintainer | No agent may waive a risk or invent a rule (#623) |
| The test command and test path patterns | The repository, in the trunk's `wfctl.json` | The agent can edit the branch, and the command runs code |

Records:

- `docs/architecture/fault-outcome-from-test-report.md` governs
  `evidence-and-derivation` and `consumer-repo`. It holds the ownership split
  above, the four outcomes, and the rejected alternatives.

## Level 3: checked and assumed

| Checked | Assumed |
|---|---|
| A shared clone of this repo is 264K of `.git` and 12M in total, and the production worktree stays clean | The production repository doesn't prune the borrowed objects during a run |
| `uv` builds a venv in the copy in 25.6s on a warm cache, and later runs take under a second | Other repositories' setup is in the same range |
| Removing the `chmod` from `write_atomic` failed 4 of 11 `tests/test_io.py` tests with `failures="4" errors="0"` | pytest reports an exception in a test body as a failure and an exception in a fixture as an error, which the classification relies on |
| A syntax error in `wfctl/core/_io.py` made pytest exit 4 with no JUnit report | Every runner the pilot uses writes no report, or only errors, when the build breaks |
| The import check test, which runs `git` in the repository, passed inside the clone | No test needs the production worktree's path |
| mutmut 3.10.0 (BSD-3-Clause) ran in the clone, generated 31,780 mutants for `wfctl/`, ran the 55 for `wfctl/core/_io.py` (41 killed, 14 survived), and took 9m22s | — |
| mutmut needs the whole package copied, since `wfctl/_evidence.py` imports `write_atomic` from `wfctl.core` | — |
| `mutmut show <name>` prints a mutant as a unified diff, so it can be replayed as a fault patch | Corrected at plan review (PR-005): its paths and line numbers are relative to the function, so `git apply` rejects it. `mutmut apply` followed by `git diff` is the replay path (research R8). |
| cosmic-ray 8.9.0 is MIT licensed, from its PyPI metadata | cosmic-ray applies each mutation to the source file in place, so it also needs a copy |
| Verify and review records sit in the branch's state directory, which `wfctl store specs` never commits | — |

The mutmut survivor `x_write_atomic__mutmut_7` changes `suffix=".tmp"` to
`suffix=None` in `tempfile.mkstemp`. That is the kind of survivor that needs a
reviewer, since it changes only the temp file's name, which may or may not
matter to a user.

## Choosing faults after the code exists

This is what the testing reviewer in #879 does with the mechanism. The
procedure belongs in that skill, and this section is the input this branch hands
to it.

1. Start from the change, not the whole repository. The candidates are the
   changed functions and the critical invariants the test plan names. Planning
   lists risks, and the faults are chosen only after the code exists.
2. For each risk, apply the standard operators that fit: flip a comparison
   boundary, change an arithmetic operator, negate or drop a Boolean condition,
   remove a validation, and return a wrong value or constant.
3. Add the domain faults the #871 failure families suggest. For example, P2
   (silence read as success) becomes "make the check pass when its input file
   is missing", P3 (presence stands in for the condition) becomes "accept any
   non-empty file", and P5 (a gate trusts an input the actor can change)
   becomes "read the value from the branch instead of the trunk".
4. Keep it small. A few faults per risk is the starting point, and the pilot
   in #881 measures whether that earns its cost. There is no exhaustive run.
5. For breadth on one high-risk module, a reviewer can run mutmut 3.10.0 in a
   copy and replay the mutants it wants through `wfctl fault run` with
   `mutmut apply` and `git diff`. The measured cost on this repository is about 9 minutes per
   module, most of it spent generating mutants for the whole package.
6. A read-only reviewer, such as Codex in its sandbox, names the faults it
   wants in its report, and the coordinating agent runs them. No sandbox
   changes.

Survivors are investigated, never excluded by the agent that wrote the code.
The reviewer marks each one as a gap (a test is missing), equivalent (no user
can observe the change, with the reason), or an escalation to the maintainer. A
deterministic exclusion, such as a generated file or a logging line, applies
only when an accepted repository policy lists it, and wfctl has none today.

## Key Assumptions to Validate

- [ ] JUnit failure against error separates a caught fault from a broken one
      on wfctl's suite. Test: the acceptance faults, including one that breaks
      a fixture.
- [ ] A copy plus a batch of 5 - 10 faults costs under 2 minutes on wfctl.
      Test: time the acceptance batch.
- [ ] Killing a run partway leaves no outcome that reads as killed, and the next
      run deletes the copy. Test: an integration test that kills the process.
- [ ] A survivor in wfctl's own code reveals a real gap. Test: run the faults
      the #871 families suggest against a recent change and record what
      survives.

## Variations considered

These are the idea-refine variations, each set aside in one line except the
chosen one.

1. Guidance only, with the agent making its own scratch copy. Set aside
   because the outcome stays the agent's reading of a red run.
2. mutmut as the engine. Set aside because it is Python only and took 9m22s
   for one module here. It stays available as a generator whose mutants are
   replayed as patches.
3. A patch runner in a shared clone, classified from JUnit. Chosen.
4. Inversion: rely on the test-first evidence alone, where each new test failed
   before its fix (#872). Set aside as a replacement because it shows the new
   tests can fail, not that they catch faults the author didn't think of. It
   stays as complementary evidence.
5. A mutation job in CI on every PR. Set aside because #880 rules out a new
   mandatory gate and a run on every PR before the pilot measures the cost.
6. A container per run. Set aside in the level-3 record because wfctl has no
   runtime dependency beyond Python.
7. Codex reviewers running faults themselves. Set aside because it needs the
   read-only sandbox relaxed, which requires its own approved design.

## MVP Scope

In:

1. A `faults` key in `wfctl.json`, read from the trunk, with the test command,
   its report placeholder, the test path patterns, and a per-run timeout.
2. `wfctl fault run <patch>... --tests <selection>`, which runs a batch in one
   copy and records each outcome.
3. `wfctl fault probe <patch> --tests <selection>`, using the same copy and
   record with the opposite file rule.
4. `wfctl fault list`, which shows each record with its commit and reports an
   interrupted run.
5. Cleanup of the copy at the end of a batch, and of a leftover copy at the
   start of the next.
6. The acceptance run on wfctl, with its cost and limits written into the PR.
7. A `docs/reference.md` entry for the three commands and the key, and a
   comment on #879 describing the outcome record.

Out: everything under Not Doing.

## Not Doing (and Why)

- A threshold, a required run, or a pipeline step that reads fault outcomes.
  #880 rules them out, and the pilot in #881 decides whether any earns its cost.
- Recording `equivalent` in wfctl's record. It is a reviewer's judgment and
  belongs in the testing review report (#879), so the record holds only what
  the run showed.
- Changes to the `testing-review` skill. #878 and #879 own that file.
- A mutmut command inside wfctl. It ties wfctl to one language, and replaying
  `mutmut apply` output through `git diff` covers the need.
- Memory and network limits. The run gets a wall-clock timeout and a process
  group kill. A memory limit through `setrlimit` behaves differently on macOS
  and Linux, and network isolation needs a container, which the level-3 record
  rejected.
- Comparing the effort and effectiveness of faults against test-first evidence.
  That comparison is #881's pilot.
- Relaxing the read-only sandbox for Codex reviewers.

## Open Questions

None block specify. The pilot in #881 settles how many faults per risk is
enough, and whether a repository policy should list deterministic exclusions.

## Software design decisions

- docs/architecture/design/880-fault-copy-is-shared-clone.md — a fault runs in a `git clone --shared` under the state directory, not a git worktree

The `consumer-repo` side makes no structural choice, since it only gains the
`faults` key, and the branch declared that with
`wfctl step none brainstorm.software-design --context consumer-repo`.
