---
status: proposed
governs: design-method
---

# The Assessment names the plan part it judged

## Context

A test plan's `Assessment` describes the plan the testing reviewer read. When
`/test-planning` refines the plan afterwards, the old `Assessment` stays, since
the planning agent never writes that section. This means a plan refined after
its review can read `adequate` while carrying obligations nobody assessed. #912
describes this gap, and #878's acceptance asks that a changed input be
detected.

The reviewer can't record the identity of the whole `test-plan.md`, because the
file keeps changing after the review for reasons that leave the plan the same:

1. The review writes the `Assessment` section into the file it just hashed.
2. The implementing agent fills in `Implementation` after the code is written.
3. The planning agent adds questions under `Open clarifications`.

`877-plan-records-input-identity.md` already identifies every other input by its
git blob id, and `a-rule-is-expressed-as-a-check.md` asks that a rule be
checkable where its violation is visible in an artifact. The identity chosen
here has to be something a step can recompute with one command, today by an
agent and later by a wfctl check.

## Verified

- The plan contract orders the sections `Inputs`, `Policy`, `Obligations`,
  `Cases`, `Failure families`, `Escalations`, `Assumptions`, `Completion
  criteria`, `Assessment`, `Open clarifications`, and `Implementation`
  (`test-planning/references/plan-contract.md`). The planning agent writes
  every section before `Assessment`.
- The testing reviewer adds a missing `Assessment` before `Open
  clarifications`, or before `Implementation` when that is missing too, or at
  the end (`testing-review/references/report-format.md`). So the three
  sections other writers change always sit after the part the planning agent
  wrote.
- The implementing agent's gap analysis writes its supplemental cases and the
  escalations it finds under `Implementation`, never above `Assessment`
  (`test-planning/references/plan-contract.md`, `Implementation` rule 7). The
  analysis runs once the code exists, and implement checks the planned part
  again whenever it's re-entered, after a task reopens the step or in the next
  wave of a decomposed feature, which shares its parent's plan. Where the rows
  sit keeps them out of every one of those checks. Before #878, the analysis
  wrote into `Cases` and `Escalations`, and the code review's second run found
  each later wave stopping on its own evidence.
- While a task runs, the implementing agent can still write above `Assessment`:
  an escalation for an outcome no source states, or a change to an
  obligation's `Level` (`implementing-the-plan.md`). Each is a change to what the plan
  commits to before the code that depends on it, so it counts as a
  refinement. Implement's check sends it back to `/plan-review`, and on the
  no-spec route the check at the start of the design passes' step 5 has the
  testing reviewer reassess it.
- `/plan-review` reads the `Testing adequacy` row of its scan file's last
  `## Review` section when `testing-review.md` is missing. A `Deferred
  (testing review did not run: …)` row there lets the plan's other inputs
  choose the mode, so a testing reviewer that can't run doesn't keep revise
  from fixing the plan's own findings (`commands/plan-review.md` section 1).
  The row is the one FR-011 adds, and this is its second reader.
- `/plan-review` leaves the `test-plan.md` row out of its input check, because
  the review changes the file after recording it (`commands/plan-review.md`
  section 1). Before #878, the command named #912 as the gap there.
- `sed -e '/^## Assessment$/,$d' -e '/^## Open clarifications$/,$d' -e
  '/^## Implementation$/,$d'` prints its input up to the first of those three
  headings, and the output piped to `git hash-object --stdin` gives the same id
  whatever the later sections hold. Two sample plans that differed only below
  `## Assessment` hashed to the same id, and #877's own plan hashed the same
  under this form and a one-expression form.
- The worktree guard refuses `sed` with a path in the spec folder, since the
  spec root here is its own worktree. It allows `cat <path>` piped into the
  same `sed`, which is how `/plan-review` already hashes its inputs.

## Assumed

- Claude Code matches an `allowed-tools` grant that names this exact `sed`
  command, with no wildcard, against the `sed` stage of the pipe, so the grant
  can't run `sed -i` on a file. The three-expression form carries no
  parentheses, which a `Bash(...)` grant would have to hold. If the matcher
  doesn't split the pipe, an unattended run stops at the first recompute and
  asks for the command, which is visible rather than silent.
- No plan places one of the three later headings above a section the planning
  agent writes. A plan that did would leave part of its obligations outside the
  identity. The contract fixes the order, and the reviewer reports a plan that
  breaks it as a finding (`pre-code-rubric.md`, cross-reference 5), including
  a heading quoted inside a fenced block.
- An edit to `Open clarifications` alone doesn't change what the plan commits
  to. A question that changes an obligation reaches the plan when its answer is
  written into a source, and the refinement then changes the part above.

## Direct baseline

The reviewer records the whole file's blob id before it writes `Assessment`. A
later step compares that id with the file as it is now. However, the id stops
matching as soon as the review writes `Assessment`, and again whenever
`Implementation` is filled in, so every comparison reports a change. The rule
would be ignored after its first false alarm.

## Decision

The planned part of a test plan is everything before the first line that reads
`## Assessment`, `## Open clarifications`, or `## Implementation`. Its identity
is the git blob id of those bytes:

```bash
cat test-plan.md | sed -e '/^## Assessment$/,$d' -e '/^## Open clarifications$/,$d' -e '/^## Implementation$/,$d' | git hash-object --stdin
```

The testing reviewer records this identity in two places. The first is the
`test-plan.md (planned part)` row of the `Reviewed inputs` table in
`testing-review.md`. The second is the last line of `Assessment`, which reads
`Reviewed: test-plan.md (planned part) <id> on <timestamp>`.

Four steps recompute it and compare. `/plan-review` compares it with the
`testing-review.md` row after its input check, so a plan refined after the
review is reviewed again rather than revised. Implement stops on a mismatch on
the spec route and says to run `/plan-review`. Steps 4 and 5 of the design
passes reassess on a mismatch on the no-spec route, step 4 before the failing
test and step 5 once the code works.

## Diagram

```
          baseline                               decision

          ┌───────────────┐                      ┌───────────────┐
          │ test-plan.md  │                      │ test-plan.md  │
          │ (whole file)  │                      │ planned part  │ (new)
          └───────────────┘                      └───────────────┘
            ▲    ▲     ▲                                 ▲
  hashes    │    │     │ changes                hashes   │
════ planning agent writes above Assessment ═════════════╪═══════════
            │    │     │                                 │
  ┌─────────┴┐ ┌─┴─────┴─────┐                ┌──────────┴┐ ┌──────────────┐
  │ reviewer │ │ Assessment, │                │ reviewer  │ │ Assessment,  │
  │          │ │ Implement.  │                │           │ │ Implement.   │
  └──────────┘ └─────────────┘                └───────────┘ └──────────────┘
                writers below                                 (not hashed)
```

The baseline hashes a file that three writers change, so the reviewer's identity
depends on two writers who aren't changing the plan, and every one of their
writes reads as a changed plan. The decision hashes only the part above the
divider, so it removes those two arrows and leaves one: the reviewer depends on
the planning agent's text alone.

## Considered

- Hashing the whole file except the `Assessment` section, which #912 lists as
  its first option. We didn't choose it because `Implementation` is filled in
  after the review, so the identity would change when the code is written.
- Keeping a byte copy of the plan beside it, as `/plan-review` does with
  `plan-review.plan.md`. We didn't choose it because the copy adds a file whose
  only use is the comparison the identity already makes, and a step would still
  need to strip the later sections before comparing.
- A wfctl check in the plan review pass that reads the identity, which #912
  lists as its second option. We didn't choose it for #878 because the test plan
  is still read only by agents (`test-plan-in-spec-folder.md`). The identity is
  defined so that the check in #912 can read the same line.

## Consequences

A plan refined after its assessment is detected by the next step that reads it,
on both routes. The planning agent can still write `Assessment` by hand, and
nothing checks that today. That half of #912 stays open, and a wfctl check that
reads the `Reviewed` line is its fix.

## Verification

1. Refine a plan's `Obligations` after an assessment and recompute the
   identity. It no longer matches the `Reviewed` line.
2. Fill in `Implementation` and `Open clarifications` after an assessment and
   recompute it. It still matches.
3. Run `/plan-review` after a refinement that left `plan.md` unchanged. It
   chooses the review mode rather than the revise mode.

## Log

- 2026-12-06  proposed  — #878 gives the testing reviewer an identity for the plan it judged that later writers don't change
