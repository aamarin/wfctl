# Testing review: Implementation waits for a testing review

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 7e9540e8edc6c2e71aa6bbf31afef8baa0e28f1d | test plan |
| design.md | 5a5a6ef15f13eebbe4767f2f28e54b17d339e140 | design |
| spec.md | 356d43e257b6e4c203eaa9df8624a7a68b55930a | requirements |
| agreed-scope.md | 72a403fd1ff4477d692581ad3799f4b8b57744a2 | agreed issue text |
| plan.md | 59b76636b309050f6f7297323b5e007f5ee076ea | implementation plan |
| research.md | 43611311d6217c1afe02b2c39148d78c320c531d | research |
| data-model.md | c6790f78195413d8418de850595eb42ba7ebf397 | data model |
| quickstart.md | ab16a469ad89e06c03bc7bff943b52c81b181c09 | walkthrough steps |
| contracts/status-hold.md | 3f4d5eeca2103a4d477062a6c249aa232896bbe6 | contract |
| contracts/testing-review-command.md | 8eff53174190964adbf0c632e15ed09f0dad3ee0 | contract |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/a-rule-is-expressed-as-a-check.md | 81e9a7d67301935f73a6e3b97c9b06284310879f | record |
| docs/architecture/design/1367-implement-reader-holds-unreviewed-plan.md | fd7cd2f8442de55cfc89b443c18cf9445e4fed57 | design record |
| docs/architecture/pre-code-testing-review.md | 591192cdede707a8296057dfcc035855a8e0f386 | record this change amends, not in the plan's Inputs |

Every row of the plan's own `Inputs` table matches the file on disk.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of c7bf855d7461e6aa430ff12f1c05c506b32861bc
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · BLOCKER · fixed

- About: O20, O21, C15, C16
- Evidence: test-plan.md § Obligations gives O20 the case C15 and O21 the case
  C16, both `planned`. The rows for C15 and C16 sit inside the `Obligations`
  table, between O17 and O21, with four cells under a six-column header.
  test-plan.md § Cases ends at C14. `plan-contract.md` says "wfctl leaves a
  shorter row out", so neither table gives wfctl these cases.
- Why it matters: by the cross-reference check, two `planned` obligations have
  no case. A reader working from `Cases` writes 14 tests, and the contract row
  (FR-014) and the stall digest (research R4) go unshown.
- Response: fixed. C15 and C16 are now the full four-cell rows in `Cases`, and
  O20 and O21 name them. TR-021 covers a separate one-way reference.

### TR-002 · MAJOR · fixed

- About: O15, C10
- Evidence: test-plan.md § Obligations O15 covers "states 1 and 2" only, and
  C10 reads "implement states 1 and 2 stop with the exception and name the
  right command". `contracts/testing-review-command.md` also gives "Planned
  part doesn't match" and "Anything else" as stops that name `/testing-review`
  with the exception. FR-010 covers every unreviewed test plan. C15 compares
  the command with the contract row, but O20 lists no states either.
- Why it matters: `speckit.implement.md` could still name `/plan-review` for
  an outdated review under the exception, while `next_command` names
  `/testing-review`. C10 would pass with the two disagreeing.
- Response: fixed. O15 lists the pending, older, mismatched, and unrecognized
  states, and C10 covers every row of the contract's table with and without the
  exception.

### TR-003 · MAJOR · fixed

- About: C1, O4, P10
- Evidence: test-plan.md § Failure families P10 says C1 covers "a
  `test-plan.md` with bytes that aren't UTF-8", but the C1 row in § Cases
  lists five states and that isn't one of them. Two states the sources give are
  also missing: `data-model.md` routes "No file, or an empty one" to
  `/test-planning`, and O4 covers only a missing file. The spec's first edge
  case says the last of several `Reviewed` lines counts, and no obligation or
  case names it.
- Why it matters: a test written from the C1 row skips all three. An empty plan
  could be sent to `/testing-review`, an unreadable one could crash
  `status`, and an old matching line above a newer one could lift the hold.
- Response: fixed. C1 lists an empty plan, a plan whose bytes aren't UTF-8, and
  several `Reviewed` lines in both orders. O1, O2, and O4 state the outcomes.

### TR-004 · MAJOR · fixed

- About: O14, C9
- Evidence: an earlier test-plan.md § Obligations O14 set the BLOCKER rule at `unit`,
  and C9 only read the skill's text, although FR-009 describes what the agent
  does. test-plan.md § Obligations O27 now has wfctl hold `implement` on an open
  BLOCKER, and O25 covers what the agent does.
- Why it matters: the skill's text was the only stop, and `next_command` pointed
  the agent at code.
- Response: fixed. C21 and C22 read the hold from the status payload, C6 reads the
  hook, and the C17 walkthrough shows the agent asking and writing no code.

### TR-005 · MAJOR · fixed

- About: O17, C14, AC3
- Evidence: test-plan.md § Obligations O17 expects four things: the record
  describes the check and the standalone review, drops the skip from the stops
  that rely on the agent, has an `amended` line, and passes
  `wfctl arch check`. C14 shows only "the record names the check and not the
  skip among the stops that rely on the agent". AC3 is "Verified by `wfctl arch
  check` and a walkthrough", and neither § Cases nor § Completion criteria
  runs that command. It isn't one of the five commands the policy says
  `wfctl verify` runs.
- Why it matters: every case could pass with the standalone review or the
  `amended` line missing from the record, or with `wfctl arch check` failing.
- Response: fixed. C14 reads the check, the standalone `/testing-review`, the
  list of stops, and the `amended` line. Completion criterion 3 runs
  `wfctl arch check` on both records.

### TR-006 · MAJOR · fixed

- About: P11
- Evidence: test-plan.md § Failure families answers P11 with C10, C12, C13, and
  C15. `plan.md` also edits `wfctl/agents/commands/plan-review.md` ("what an
  exception leaves owed") and the paragraph in `speckit.implement.md` about a
  reviewer that couldn't start ("keeps its rule and names both commands"). No
  obligation or case covers either edit.
- Why it matters: `/plan-review` could go on saying or implying that an
  exception leaves nothing owed, which contradicts the hold, with every case
  passing. The second paragraph could lose its rule or name only one command.
- Response: fixed. O24 states both edits, and C19 reads both texts.

### TR-007 · MINOR · fixed

- About: O8, C6
- Evidence: an earlier test-plan.md § Cases C6 checked only that the hook names
  `/testing-review`. C6 now also reads "`/test-planning` for a missing plan".
- Why it matters: the hook's `/test-planning` result was inferred from C1's
  payload and never observed.
- Response: fixed by the revised C6.

### TR-008 · MINOR · fixed

- About: O20
- Evidence: test-plan.md § Obligations O20 now ends "No other line of the
  `test-planning` skill changes", and § Completion criteria item 6 checks the
  branch's diff under `wfctl/agents/skills/test-planning/`.
- Why it matters: another branch owns the `test-planning` skill, and an extra
  edit there would have passed every case.
- Response: fixed by the revised O20 and completion criterion 6.

### TR-009 · MAJOR · fixed

- About: O14, O25, C9, C17
- Evidence: an earlier test-plan.md § Obligations O14 let the agent refine the
  plan once before it asked, and no case showed that a restarted session still
  ran that refinement. O14 now says the agent "asks the person right away, without
  the one refinement", so there is no refinement to track.
- Why it matters: if a session restarted between the first review and the
  refinement, nothing showed that the next one still ran the refinement.
- Response: fixed. The maintainer removed the refinement on this path, as the
  `PR-026 answered` line in test-plan.md § Open clarifications says.

### TR-010 · MAJOR · fixed

- About: O15, C10
- Evidence: test-plan.md § Obligations O15 now says the check after the last
  task stops on a planned part that doesn't match and names the command by the
  same rule. § Cases C10 reads that command with and without the exception.
- Why it matters: wfctl's hold ends once every task is complete, so this check
  is the only stop left for a plan refined late in the run.
- Response: fixed by the revised O15 and C10.

### TR-011 · MINOR · fixed

- About: O20, C15
- Evidence: an earlier test-plan.md § Obligations O20 covered only an unreviewed
  plan, while § Cases C15 expected the contract row and `speckit.implement.md` to
  "state the same stops and commands". O20 now adds that, with the exception,
  "implement stops on an open BLOCKER and names `/testing-review`".
- Why it matters: C15 asked for a stop O20 didn't state, so its author had to
  guess whether the row includes the open BLOCKER.
- Response: fixed by the revised O20, which C15 matches.

### TR-012 · MINOR · fixed

- About: O5, C1
- Evidence: test-plan.md § Obligations O5 now says "The step's annotation shows the
  task count and the reason", and § Cases C1 reads the annotation.
- Why it matters: the status line a person reads could have lost the reason or
  the task count with every case passing.
- Response: fixed by the revised O5 and C1.

### TR-013 · MAJOR · fixed

- About: O14, C9, C17
- Evidence: test-plan.md § Obligations O14 now says "With no BLOCKER open, the path
  goes on through `speckit-orchestrate`", which runs the next command wfctl gives.
  O3 and C1 show that command is `/speckit.implement`. § Cases C9 reads the text,
  and O25 and C17 check that the agent runs the command.
- Why it matters: an agent could have gone from the review to code without
  `/speckit.implement`, and skipped its scope, input, and task checks.
- Response: fixed by the revised O14, O25, C9, and C17. The contract uses only the
  answer paragraph of step 4 of `design-passes`, not its path to the failing test.

### TR-014 · MINOR · fixed

- About: O25, O26, C17
- Evidence: an earlier test-plan.md § Cases had no restart while the refinement or
  the answer was pending. § Cases C17 now starts a new session while the BLOCKER is
  open. § Obligations O26 is withdrawn, since the maintainer accepts a repeated
  question after an interruption, as the `PR-033 answered` line says.
- Why it matters: a missing marker would have allowed a second refinement, and
  a restarted session could have missed an answer the person already gave.
- Response: fixed by removing the refinement and by the maintainer's answer. A
  restarted session can repeat the question, and O27 keeps the hold in place.

### TR-015 · MINOR · fixed

- About: O24, C19
- Evidence: test-plan.md § Obligations O24 and § Cases C19 cover the
  `speckit.implement.md` paragraph about the run that comes back from a review.
  The change no longer edits `speckit.tasks.md`. `plan.md` § Risks says its
  sentence still names `/plan-review`, which "never lets code start early".
- Why it matters: that paragraph could have gone on naming only `/plan-review`,
  with every case passing.
- Response: fixed by the revised O24 and C19.

### TR-016 · MAJOR · fixed

- About: O14, O25, O28, C17, C22
- Evidence: an earlier test-plan.md § Obligations O14 started no reviewer on an
  unchanged plan, even after an answer. O14 now sends the answer to step 4 of
  `design-passes`, which says to run `/test-planning` and "have the testing
  reviewer reassess". O28 has the hold lift "when the plan is unchanged, as after a
  deferral". C22 shows that in the status payload, and C17 defers a BLOCKER.
- Why it matters: the agent would have asked the same question again after the
  person deferred the BLOCKER.
- Response: fixed by the revised O14 and O25, and by O28, C17, and C22.

### TR-017 · MINOR · fixed

- About: O17, C14
- Evidence: test-plan.md § Obligations O17 and § Cases C14 now name the open BLOCKER,
  the standalone review, and the pointer to the design passes. C14 leaves out only
  "going on past an unreviewed plan" from the stops that rely on the agent. The
  record on disk matches each of these. It also says the agent asks right away,
  which FR-013 doesn't require of the record. O14 and C9 cover that rule in the skill.
- Why it matters: a test could have failed on the correct record, or passed with
  a required part missing from it.
- Response: fixed by the revised O17 and C14.

### TR-018 · MAJOR · fixed

- About: O14, C9
- Evidence: an earlier test-plan.md § Obligations O14 left the BLOCKER open for "an
  exemption with no accepted record", and no step had the plan cite the record once
  the maintainer accepted it. O14 now sends the answer to step 4 of `design-passes`.
  That paragraph says to ask the maintainer "for that record, or for the claim to be
  dropped", and to run `/test-planning` with the answer and each open BLOCKER's ID.
  `/test-planning` changes the plan "so that evidence no longer holds", and the
  citation is what closes this one.
- Why it matters: the maintainer could have accepted the record, and the agent
  would still have asked the same question.
- Response: fixed by removing the separate steps and using the existing paragraph.

### TR-019 · MINOR · fixed

- About: O14, C9, C21
- Evidence: an earlier test-plan.md § Cases C9 read contract steps for a BLOCKER with
  no answer and for an answer the reviewer didn't accept, and named neither state.
  The contract no longer has those steps. O28 says an `answered:` line alone
  doesn't lift the hold, C22 shows it, and C21 reads a review with two open BLOCKERs.
- Why it matters: the author of C9 could have missed both states.
- Response: fixed by removing the steps, and by O28, C21, and C22.

### TR-020 · MINOR · fixed

- About: O14, O15, C10
- Evidence: an earlier test-plan.md § Obligations O15 had a changed input pass
  `/test-planning` the BLOCKERs the person had answered, including a deferred one.
  O14 now runs `/test-planning` for a changed input "with no finding ID". O15 puts
  the open BLOCKER stop "before the `Inputs` check", which passes those IDs.
- Why it matters: the agent could fix what the person deferred when an input changed.
- Response: fixed by the revised O14 and O15. The existing step 4 of `design-passes`
  can still pass a deferred BLOCKER to `/test-planning` after an answer. `plan.md`
  § Risks leaves that to its own issue, and Disagreement 3 says why it isn't a gap here.

### TR-021 · MINOR · open

- About: O11, C21
- Evidence: test-plan.md § Cases C21 shows "O3, O9, O11, O27", and its last sentence
  covers finished tasks, a host block, and no exception. § Obligations O11 lists only
  C7 in its `Cases` cell. The rubric makes a reference that only one side names a
  MINOR. The last round's fix caused this gap, since it added C21.
- Why it matters: C7 doesn't name an open BLOCKER. Someone working from O11 would
  miss that C21 is what shows finished tasks and a host block with one open.
- Response: add C21 to O11's `Cases` cell.

### TR-022 · MINOR · open

- About: O29, C23, P10
- Evidence: test-plan.md § Cases C23 includes a `testing-review.md` "with bytes that
  aren't UTF-8", but § Obligations O29 gives an outcome only for a missing report or
  "one `read_findings` refuses". `read_findings` takes text that's already decoded.
  Its existing caller, `load_report` in `wfctl/evidence/_rounds.py`, decodes with
  `errors="replace"`, so a stray bad byte in a finding's prose isn't refused.
  `research.md` R3b says wfctl and `wfctl review findings` refuse the same reports.
  The last round's fix caused this gap, since it added O29 and C23.
- Why it matters: the author of C23 could expect a hold where the existing reader
  finds every BLOCKER, or test only that nothing crashes. Neither lets an open BLOCKER
  through, since a damaged heading is still refused.
- Response: say in O29 and C23 that the report is decoded the way `load_report` does
  it. Bad bytes in a finding's heading hold the step, and bad bytes in prose don't
  change the result.

## Disagreements

1. AC1 says wfctl names the standalone testing review whenever no `Reviewed`
   line names the planned part. O4 names `/test-planning` when there is no
   plan at all. The plan follows FR-003, and there is nothing to review in that
   case, so this isn't a gap.
2. E1 still reads "no obligation covers it" while O20 does. The plan contract
   says to leave an answered entry as it is, so this isn't a gap.
3. Step 4 of `design-passes` passes every open BLOCKER to `/test-planning` after any
   answer, so an agent could change the plan for one the person deferred. That text is
   already on `main`. The changed plan no longer matches its `Reviewed` line, so the
   hold stands until a reviewer reads it, and all three acceptance criteria still hold.
   C17 records whether it happens, so this isn't a gap in the plan.
4. The same paragraph doesn't say what to do with a reply that decides nothing. O28
   covers it, since the hold lifts only when the reviewer closes the BLOCKER, and C17
   shows it. This isn't a gap.
