---
status: accepted
diagram: data-flow
governs: evidence-and-derivation, consumer-repo
---

# wfctl runs deliberate faults in a copy and classifies them

## Decision

An agent challenges the tests by writing a fault, a small patch that breaks the
source code on purpose, and handing it to wfctl. wfctl applies the patch in a
throwaway copy of the branch's last commit, runs the selected tests there, and
classifies the outcome from the test runner's report. wfctl never writes the
fault into the production worktree. The copy isn't a sandbox, though. The test
command runs as you with your environment, so a test that writes to an absolute
path can still change files there, and a test that reaches an external service
or a shared database still does. The one change is the temp folder: wfctl sets
`TMPDIR`, `TMP`, and `TEMP` to a new folder in the system temp folder for each
run, and empties it before each test run. Agents choose which faults to try and judge what a surviving fault
means, and wfctl never accepts an outcome from them.

The same copy runs exploratory probes, which add tests and leave the source
alone. A failing probe is a candidate finding, not a confirmed defect, until a
committed test reproduces it in the production worktree or the maintainer
confirms it.

## Boundary

```mermaid
flowchart LR
  subgraph agent ["agent (implementer or testing reviewer)"]
    choose["chooses a fault from the changed code and its risks"]
    judge["judges a surviving fault: gap, equivalent, or escalate"]
  end
  subgraph wfctl ["wfctl"]
    copy["copies the last commit into the state dir"]
    check["checks the patch touches no test file"]
    base["runs the selected tests without the fault"]
    run["runs the same tests with the fault"]
    classify["reads the test report and classifies"]
    rec[("faults/F&lt;n&gt;.json in the branch's state dir")]
  end
  subgraph tree ["production worktree"]
    src["source and tests, unchanged"]
  end
  choose -->|"patch and test selection"| check
  check --> copy --> base
  base -->|"baseline passed"| run
  base -->|"baseline failed or timed out"| rec
  run --> classify --> rec
  rec -.->|"read after the run"| judge
  agent -.-x|"killed, survived, or equivalent as a claim: refused"| rec
  wfctl -.-x|"writes into the worktree: never"| src
```

The refused edge is the decision. An agent reports which fault it wants run
and later judges a surviving fault, but the execution outcome comes only from a
run wfctl performed. The dotted edges are reads after the fact.

## Context

The testing methodology in #623 asks for evidence that the tests detect
defects, not only that they pass. Its step 5 says to select standard and
domain-aware faults once the code exists, keep the tests unchanged, investigate
the survivors, and isolate the faults from the shared worktree. Nothing in
wfctl runs a fault today. An agent that wants to try one edits the source in its
own worktree, runs the tests, and reverts.

That in-place approach causes three problems:

1. If the session is interrupted between the edit and the revert, a deliberate
   defect stays in the shared worktree, where the next commit can pick it up.
2. The edited tree is dirty, so the review evidence and the verify verdict that
   name the branch's commit no longer describe what is on disk.
3. The agent decides for itself whether the run killed the fault. A red test
   run looks the same whether a test assertion caught the fault or the fault
   broke the import. A probe on this branch showed the difference: removing
   the `chmod` from `write_atomic` failed 4 tests in `tests/test_io.py`
   with assertion failures, while a syntax error in the same file made pytest
   exit 4 with no test report at all. Counting both as killed is failure
   pattern P3 from the #871 catalog, where a count stands in for the condition
   it was meant to show.

The reviewers that read code also matter here. Codex reviewers run with
`codex exec --sandbox read-only`, so they can't write a copy or run tests.
This decision doesn't relax that sandbox.

## Direct baseline

Write guidance, not code. The testing review skill tells the agent to make a
temporary branch or a scratch copy by hand, apply the fault there, run the
tests, and report killed or survived in its review report. wfctl gains nothing.

This keeps the shared worktree clean only when the agent remembers to work
elsewhere, and the outcome is still the agent's own reading of a red run. A
reviewer of the report can't tell a fault that failed an assertion from one
that failed to import, unless it reruns every fault itself. That's why the
decision below puts the run and the classification in wfctl.

## Owns truth

wfctl runs the fault and records what the test runner reported against which
commit, patch, and test selection. The agent shouldn't classify the run, since
it would be grading its own tests, and a sentence saying "killed" reads the same
whether or not the tests ran. As with the verify verdict
(`wfctl-runs-the-verification.md`), the outcome has to come from running the
command, not from a claim about having run it.

The agent chooses the faults and judges a surviving fault. wfctl can't do
either one. Choosing a fault means reading the change's risks, its test plan,
and the failure patterns, and judging a survivor means deciding whether the
changed behavior matters to a user. Both are judgments about intent, which
the test report doesn't record. The implementing agent shouldn't judge its own
survivors either. The independent testing reviewer does, and the maintainer
decides any survivor that turns on an undocumented business rule or accepts a
material risk.

## Outcomes

wfctl records one of four execution outcomes for each fault. They stay
separate, and none of them is a judgment:

1. `killed`: at least one selected test passed without the fault and reported
   a test failure with it.
2. `survived`: every selected test that passed without the fault still passed
   with it. The run exited 0, or its report holds a test failure, which
   explains a nonzero exit.
3. `invalid`: the fault couldn't be tested. The patch didn't apply, it changed
   a test file, the run exited nonzero and wrote no report, or the run produced
   errors and no test failure, such as an import or collection error. A run
   that the system kills before it writes a report, such as for using too much
   memory, is also `invalid`.
4. `inconclusive`: the run couldn't decide. The tests failed without the fault,
   the run passed wfctl's time limit, the runner exited 0 and wrote no
   report or wrote one wfctl can't parse, every test passed but the runner
   exited nonzero, or the session was interrupted before wfctl wrote the
   record. A runner exits nonzero with every test passing when something
   outside the tests fails, such as a coverage threshold or a session
   teardown, and the fault may have caused it.

`equivalent` isn't an execution outcome. It is a reviewer's judgment on a
`survived` fault, meaning the fault doesn't change any behavior a user can
observe. The reviewer records it in the testing review report, naming the fault
and the commit, never in wfctl's record. A fault the maintainer accepts as a
risk is recorded as accepted risk and never as equivalent.

A probe records `passed`, `failed`, `invalid`, or `inconclusive`. It has no
baseline, since its tests don't exist without the patch. That's why wfctl
counts only the probe's own tests, the ones whose name appears in a line the
patch adds and in no test file of the commit before the patch. A mention in
the docs or a release note doesn't count. Any other test in the
report may have failed before the patch, or be an existing test the patch
edited or an added comment mentions, so it says nothing about the probe. If
the report gives a name under more than one class or file, wfctl can't
tell which test the patch adds, so none of them counts. A failure of the
probe's own test is `failed`. With none, an error in the probe's own test is
`invalid`. With neither, a run where only other tests failed or reported
errors, where none of the probe's own tests passed, or that exited nonzero is
`inconclusive`, never `passed`. A `failed` probe is a candidate finding.

## Considered

- The direct baseline, guidance alone. We didn't choose it because the outcome
  would stay the agent's reading of a red run, and the probe above shows that a
  broken import and a caught fault both exit nonzero.
- Running the fault in the production worktree and reverting it afterward.
  We didn't choose it because an
  interrupted run leaves the defect in the shared worktree, and the dirty tree
  invalidates the review and verify evidence that names the commit.
- Letting the testing reviewer classify each run from the runner's output,
  with wfctl only making the copy. This is sound and cheaper. We didn't choose
  it because the reviewer would still decide killed against invalid by reading
  text, which is the self-report the verify verdict already rejected, and a
  second reviewer couldn't check it without rerunning the fault.
- Adopting a mutation tool, such as mutmut 3.10.0, as the whole mechanism. We
  didn't choose it because it is Python only, and wfctl serves repositories in
  any language. A tool still fits under this decision: its mutants are patches,
  and `mutmut apply <name>` followed by `git diff` in a scratch copy turns one
  into a patch that wfctl can run like any other fault.
- Relaxing the read-only sandbox so Codex reviewers can run faults themselves.
  We didn't choose it because the methodology requires a separately approved
  design for that, and nothing here needs it. A read-only reviewer names the
  faults it wants in its report, and the coordinating agent runs them.

## Consequences

The `wfctl.json` file gains a `faults` key that declares the test command, its
report format, and the run limits. wfctl reads it from the trunk, the same way
it reads reviewer commands (`review-commands-from-trunk.md`). As a result, every
fault in a batch runs the same command, and each record names the ref that
command came from. Two batches on one branch can run different commands if the
trunk's key changes between them.

Reading the key from the trunk records which command ran. It doesn't protect
the run from the agent, for three reasons:

1. The command runs the branch's own code, including its test configuration
   and lockfile, which the agent can edit.
2. wfctl adds each `--tests` value to the command as written, so the agent can
   pass extra runner options.
3. The records are files in the state directory, which the agent can write.

That's why no step or gate reads an outcome, as the last paragraph below says.

The outcome records sit in the branch's state directory beside `verify.json`
and `reviews/`, so `wfctl store specs` never commits them. Each one names the
commit, the patch's hash, the test selection, the command, and the outcome. The
post-code testing reviewer in #879 reads them, and reruns a fault from its kept
patch before relying on its outcome.

No step, gate, or threshold reads a fault outcome. Whether active fault
execution earns its cost is what the pilot in #881 measures, and a mutation
threshold or a required run is a separate decision.

## Log

- 2026-12-06  proposed    — drafted by /speckit.brainstorm for #880
- 2026-12-07  accepted    — approved at the permission prompt
- 2026-12-08  amended     — corrected four claims against the code: the copy isn't a sandbox, a run the system kills with no report is `invalid`, a probe with errors is `invalid`, and one command is shared per batch, not per branch
- 2026-12-08  accepted    — approved at the permission prompt
- 2026-12-08  amended     — from an independent source review: a run that exits nonzero with every test passing is `inconclusive`, not `survived` or `passed`; a probe's outcome counts only the tests whose names its patch adds; and the copy passes the user's environment to the tests
- 2026-12-08  amended     — from the code group's run 008: `survived` allows a nonzero exit that a test failure in the report explains, a probe's test is one whose name its patch adds and doesn't remove and that names a test in one file only, an error in another test leaves a probe `inconclusive`, and the tests get their own temp folder
- 2026-12-08  amended     — from the code group's run 009: a probe's test is one whose name appears nowhere in the commit before the patch, rather than one its patch doesn't remove, and a name shared across classes counts as shared
- 2026-12-08  amended     — from the code group's run 011: a name counts as already in the commit only when a test file holds it, not a doc or a release note
- 2026-12-08  accepted    — approved at the permission prompt
