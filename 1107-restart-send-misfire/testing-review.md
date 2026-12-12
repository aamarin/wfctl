# Testing review: Test plan: The session restart runs the command it sends, or says why it can't

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 64a4f3196dc42cd9fa0f635133db7da3e76e7e7f | test plan |
| design.md | 30fc795e93875b871cb7c4ed8e2179cea5114f41 | design |
| spec.md | 53975baff3bbf6b45284984e2991662c105065fc | requirements |
| plan.md | cecbff1c0264d6a7d30009e89e1a82f6ba505352 | plan |
| research.md | 8776f5df1e9139b9d7efa66d929f5a3f26a37f85 | research |
| data-model.md | e8f7a31a790b3b87961ddd1e54865b6e5a74be84 | data model |
| quickstart.md | 533ec73af0045169f314432213ce606b335d70e1 | quickstart |
| contracts/restart-notices.md | 68292328543f45700b10f60a3a8cce953aec2adf | contract |
| issue #1107 | eb0bd3c07d449a6469f66b09dc4d3dc7dd20341a | issue |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 | testing policy |
| docs/architecture/design/1107-restart-checks-end-refusal-first.md | 997597596082b6131066caf6311ba5bfac042645 | design record |

Every identity in the plan's `Inputs` table matches the file on disk.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of c8f2bec2580d92496f75b2378ccea41038f33649
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · MAJOR · fixed

- About: O16, C13
- Evidence: the earlier report found that C13's reused test asserts only exit 1
  and no summary, and that no test asserts `_NO_SESSION`. test-plan.md §
  Obligations now marks O16 `planned` with C13 and C14, and § Cases C14 runs
  `wfctl end` with no `start` and with another holder and asserts each message
  and exit 1. C13 stays for the no-takeover half.
- Why it matters: the swap or merge of the two messages in `end_cmd`'s refactor
  now fails a test.
- Response: fixed by O16 `planned` and the new C14. `tests/test_session_is_open.py::test_end_refuses_rather_than_taking_over`
  exists.

### TR-002 · MAJOR · fixed

- About: O5, C4
- Evidence: test-plan.md § Cases C4 now builds a real event log for each of
  the four relations and asserts the values from data-model.md: exit 1 for
  `none` and `other`, 0 for `self` and `unknown`, and `decide`'s matching
  decision.
- Why it matters: a predicate that refused `unknown` now fails.
- Response: fixed by C4's expected values. A narrower gap, the `unknown` row
  covering one of its two causes, is TR-013.

### TR-003 · MAJOR · fixed

- About: O6, C5
- Evidence: test-plan.md § Cases C5 is now parametrized over six rows: another
  holder, no `start`, own `end`, a matching `WFCTL_SESSION_ID`, no identity
  variable, and `CLAUDE_CODE_SESSION_ID` under `WFCTL_AGENT=claude`.
- Why it matters: a hook that always read `"unknown"` fails the first three.
- Response: fixed by the C5 rows. A row the plan leaves out is TR-010.

### TR-004 · MAJOR · fixed

- About: O19, C5
- Evidence: test-plan.md § Obligations O19 and § Cases C5 now call `run_hook`
  twice on one state folder and assert the second call prints nothing and
  appends no second `hold-session`.
- Why it matters: a hook that printed without recording the decision now fails.
- Response: fixed by O19 and C5.

### TR-005 · MAJOR · fixed

- About: O9, C7
- Evidence: test-plan.md § Cases C7 now asserts three calls, each starting
  `send <handle>` and carrying its text, with nothing else run, and says the
  delivery's exact arguments are added after C8.
- Why it matters: a sender that dropped the handle or a text now fails.
- Response: fixed by C7's delivery-independent assertions. Whether C7 fails
  before its code is TR-011.

### TR-006 · MAJOR · fixed

- About: O10, C8
- Evidence: test-plan.md § Obligations O10 now expects `/end-session restart`,
  then after the recorded stop exactly `/clear` then `/start-session`, in 5 out
  of 5 cycles, matching spec.md US2 scenario 2 and SC-002.
- Why it matters: a `/start-session` misfire, the harm in #1107, is now shown.
- Response: fixed by O10's extended outcome.

### TR-007 · MAJOR · fixed

- About: O13, C5
- Evidence: test-plan.md § Cases C5 now records every subprocess call and every
  appended event, and asserts no `start` or `end` event. C5's `Shows` names O13.
- Why it matters: a hook that took the branch over now fails.
- Response: fixed by C5. The exception O13 names is wrong, which is TR-012.

### TR-008 · MAJOR · fixed

- About: P11, C16
- Evidence: test-plan.md § Failure families P11 now cites C16, which reads
  `end-session`'s "When the input is `restart`" section against
  `contracts/restart-notices.md`, and runs `uv run wfctl install-skills` and a
  pane exercise if the branch edits the skill. O18 carries it at `walkthrough`.
- Why it matters: the policy's `wfctl/agents/` rule is now in the plan.
- Response: fixed by O18 and C16.

### TR-009 · MINOR · fixed

- About: C10, SC-003
- Evidence: test-plan.md § Cases now lists the four edited existing tests, O17
  traces SC-003 to C1, C6, and C15, and C10's note says it moves to `planned`
  if argv changes. All five existing tests the plan names exist at the paths
  given.
- Why it matters: an edit to an existing test is now distinguishable from a
  weakened assertion.
- Response: fixed by the edited-tests list and O17.

### TR-010 · MAJOR · open

- About: O6, O11, FR-002, US1 scenario 2, SC-001
- Evidence: test-plan.md § Cases C5's "no `start`" row runs over "one state
  folder". `run_hook` in `wfctl/session/_restart.py` returns None before
  `decide` when `state_dir.is_dir()` is false, since a branch wfctl never ran on
  has no log to remember a decision in. spec.md US1 scenario 2 says "nobody has
  run `wfctl start` on the branch" shows the notice, and SC-001 says 1 notice.
  No source says what a branch with no state folder shows.
- Why it matters: the likeliest "never started" branch has no folder, so the
  hook stays silent, and C5 passes on a folder the case creates. FR-002's
  notice is then unshown for the very case scenario 2 names.
- Response: add a C5 row with no state folder and its expected outcome, or
  escalate who decides between silence and a notice that can't be recorded.
- Decides: maintainer

### TR-011 · MINOR · open

- About: O9, C7
- Evidence: test-plan.md § Cases C7 marks `Fails before` as `yes`, but its
  assertions, `send <handle>` plus the text and nothing else, describe what
  `_send` in `wfctl/session/_restart_send.py` already runs.
- Why it matters: the policy's failing-test-first rule can't be met by a case
  that passes today, and a reader would believe it was seen failing.
- Response: mark C7 `Fails before` blank until the C8 delivery's arguments are
  added, and record the failing run then.

### TR-012 · MINOR · open

- About: O13, C5
- Evidence: test-plan.md § Obligations O13 says the hook "runs no subprocess
  except the `workmux list` handle lookup". `run_hook` also runs
  `git rev-parse --show-toplevel` through `find_repo_root`, which C5 doesn't
  fake, and the `hold-session` path never calls the handle lookup.
- Why it matters: the assertion as written fails on the existing git call or
  gets loosened until it shows nothing.
- Response: state the allowed calls as the `git rev-parse` lookup and, on the
  `end` path only, the handle lookup, and assert no `wfctl` or pane call.

### TR-013 · MINOR · open

- About: O5, C4, data-model.md
- Evidence: test-plan.md § Cases C4's `unknown` row is "`start` with no
  identity presented". data-model.md also gives `unknown` when the recorded
  holder has no identity, which `session_open_for` returns for every branch
  started before identities were recorded.
- Why it matters: a predicate or hook that treated an identity-less holder as
  `other` would hold every older branch and pass C4.
- Response: add a C4 row whose `start` carries no identity, with an identified
  caller, expecting exit 0 and `end`.

## Disagreements

None.
