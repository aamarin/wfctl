# Test plan: Define which decisions support a coding profile

Route: no-spec
Depth: exemption claim

The change adds short rules, 28 made-up examples, and their expected results to `docs/architecture/scans/1371-evaluation.md`. It removes the earlier script and its tests from the branch, and it points `1304-evaluation.md` at the new rules. The plan for the earlier scope is in this file's history on `specs-trunk`.

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 56d2893ab546d96123073a8e663dcc90a52ce0f9 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. This plan claims its exemption for a change with no runtime or agent-facing effect, since the branch now changes only two research documents and a release note. The code review group and the maintainer confirm it. The test suite, ruff, mypy, the release note check, and the import check still run.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC2, examples 1a and 1b | Everything from the run is deleted when private content is found, and when a permission is withdrawn | unit | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O2 | AC4, examples 2a and 2b | A project whose commit names a human coauthor is never read, so neither example counts | unit | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O3 | AC9, examples 3a and 3b | A coding claim needs code that shows the choice, so a comment can't stand in for it. Losing either record discards the run | unit | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O4 | AC10, examples 4a to 4c | Nothing from the run counts after a permission is withdrawn, whether the source helped the choice or counted against it. Judgment is No before that too, because of the sign of an agent | unit | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O5 | AC11, examples 5 to 10 | Each combined example gives the listed judgment, coding, and evidence results | unit | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O6 | AC11, the seven statements | Each statement holds for every combination of the labels the test sweeps, over sequences of up to two events. It covers one run, since known limit 24 is about two | unit | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O7 | AC12 | The draft's rules give the wrong result for each of the four problems | unit | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O8 | AC12 | Turning off any one of the 12 corrected rules makes a check fail | unit | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O9 | AC13, finding 3's results table | Every row still gives the report's results, apart from the three that the maintainer agreed to change from Yes to No | unit | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O10 | AC13, finding 6's six problems | None of the six comes back. For the ones about permission, the source isn't read | unit | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O11 | AC14 | Someone who didn't write the corrections works out every result from the text before seeing the expected ones, records each difference, and adds at least three examples that combine two or more rules. Each finding that would block has the five points the maintainer asked for, and the others are listed apart | walkthrough | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O12 | AC17 | The report lists each of known limits 13 to 22 as corrected, kept, or no longer applying, with a reason | walkthrough | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O13 | AC18 | The script reads no file, process, or network | unit | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O14 | AC19 | The maintainer approves the procedure for the first evaluation in a dated comment that names the commit | walkthrough | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O15 | issue #1371, "make the table part of the procedure", and AC5 | The procedure's tables and the script give the same answers: whose work a piece is, what counts, and what ends a run. Anything that says someone else wrote a piece leaves it out | unit | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O16 | Procedure, step 7 | Words the developer wrote count for judgment and never for coding | unit | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O17 | Procedure, step 1's facts kept without storage | A source without storage stops supporting a choice when the run ends | unit | withdrawn (one permission now covers storage, and a source without it isn't read, which O21 covers) | — |
| O18 | Procedure, example 6 | Words found beside never-permitted content don't count until the developer says they give nothing away | unit | withdrawn (the content now discards the run, which O1 and O5 cover) | — |
| O19 | Known limit 17, examples 4a and 4b | An answer given after seeing a source rests on that source | unit | withdrawn (no answer outlives its source, since any loss discards the run) | — |
| O20 | AC1, "each refused", with step 1's "missing" answer | A label outside the listed values, or one that's left out, is refused with a message naming it, and never read as a permission | unit | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O21 | AC1 | Out of every combination of a source's labels, only the developer's own complete projects are read, with permission, with no other person's writing, and with no AI help before 2023 | unit | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O22 | AC3 | After a run finishes, only the report and the skill stay. They can't be used until the deletion succeeds, and a failed final deletion discards the run | unit | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O23 | AC3 | After a crash, the next start deletes what's left before it reads anything | unit | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O24 | Step 3, "or may have" | A commit that names only the developer counts only for the part they name if they can't rule out that another person wrote some of it | unit | withdrawn (a project that another person wrote in, or may have, isn't read, which O21 covers) | — |
| O25 | Step 3, group 3 | Settling a conflict never credits a commit that doesn't name the developer | unit | withdrawn (nobody settles a conflict in the first evaluation, and C15 went with it. O15 covers the result) | — |
| O26 | Step 8, known limit 24 | A new run keeps nothing from the one before, and what that costs is shown | unit | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O27 | AC15 and AC16 | The report keeps the first evaluation apart from the skill's long-term goal, and lists the safeguards, what they can't detect, and each risk that's left | walkthrough | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O28 | AC18 | The scan lists every input the work used, and none is real history | walkthrough | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O29 | Procedure, step 7 | A preference needs one explicit, dated confirmation, and no text still asks for two | walkthrough | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O30 | AC6 | Work from the cutoff or later, or with no date, doesn't count. AI help with a project from before the cutoff, or doubt about it, leaves out the project whenever it's found | unit | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O31 | AC7 | A choice found not to count after the run deletes the report and the skill. During the run, only that choice is left out | unit | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O32 | AC8 | The skill holds only confirmed preferences and descriptions the developer approved for any model. It names no other person, client, or employer, and says nothing private about one or about a project | walkthrough | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O33 | Procedure, steps 4, 5, and 7 | A claim covers only what the developer wrote or contributed, and another explanation stops a choice from counting | unit | withdrawn (the maintainer changed the scope on 2026-12-29, and the rule it checks is gone) | — |
| O34 | AC1 | A mixed-author project is read, each decision is judged alone, and a Git identity settles nothing | walkthrough | planned | C27 |
| O35 | AC2 | Original decisions, reasoning about a suggestion, and work by others or agents get different results, and each decision has a period | walkthrough | planned | C27 |
| O36 | AC3 | A coding claim needs its change, one commit can hold two decisions, and copies, required conventions, and changes with no alternative don't count | walkthrough | planned | C27 |
| O37 | AC4 | Disputed, unsupported, and contradictory evidence is Unknown, and exceptions and changed preferences reach the developer | walkthrough | planned | C27 |
| O38 | AC5 | An independent reader gets the expected results, and a wrong attribution rule gives a wrong result | walkthrough | planned | C27, C28 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C27 | walkthrough: a fresh-context reader gets the rules and the first examples table, without the expected results, and works out every row, 28 since `a15516be` | O34, O35, O36, O37, O38 | |
| C28 | walkthrough: a second reader gets the same material with rule 2 changed so that a Git identity proves who decided. Example 3 has to come out as "counts" | O38 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | no: no code reads the text |
| P2 silence reads as success | C27: a row the reader leaves out is a difference |
| P3 presence stands in for the condition | C28: it shows that the check can fail |
| P4 two components disagree | no: the script that repeated the rules is gone |
| P5 gate trusts an input the actor can change | no: nothing gates on these rules |
| P6 fallback inherits another's state | no: no state |
| P7 shipped step can't be invoked | no: nothing ships |
| P8 second host behaves like the first | no: nothing runs |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: nothing parses the text |
| P11 instructions contradict the code | no: #1438's skill doesn't exist yet |

## Escalations

- E1  Whether to run C27 and C28. Decides: maintainer. Settled on 2026-12-29: approved in chat, and both ran.
- E2  Whether to correct the wording gaps W1 to W7 in `independent-check-8/result.md`. Decides: maintainer. Settled on 2026-12-29: approved in chat, with an eighth correction about saved guidance and one more check.

## Assumptions

- The examples cover the cases #1438 meets first. #1305 shows whether real history needs more.

## Completion criteria

- C27 is recorded with every difference, and C28 gives the wrong result on example 3.
- `wfctl verify` passes.

## Assessment

Verdict: gaps

- TR-001 (MAJOR) O20 and C13 don't cover a label the caller leaves out, so a missing permission could read as granted.
- TR-002 (MAJOR) No case checks the copy, excerpts, and notes of a private part one by one, or limit 13's correction.
- TR-003 (MAJOR) No case has a human coauthor beside a sign of an agent, or beside "an agent wrote it", before a loss.
- TR-004 (MAJOR) No case covers a sign whose source expired, and O6 doesn't name the kinds of loss.
- TR-005 (MAJOR) No case covers a settled conflict whose source is then lost.
- TR-006 (MAJOR) Example 6's inputs lack the answer O18 requires, so O5 and O18 disagree.
- TR-007 (MAJOR) C7 doesn't assert "not read", and F6-4 has the same labels as example 1a.
- TR-008 (MAJOR) C10 leaves out the three added examples and doesn't keep the expected results from the checker.
- TR-009 (MAJOR) No case reads the scan's list of inputs, which is AC10's evidence.
- TR-010 (MAJOR) The change to one dated confirmation has no obligation.
- TR-011 (MINOR) Two of C12's examples already pass on the draft rules, and C13 doesn't test a rule.
- TR-012 (MINOR) O6 leaves out the exceptions in known limits 10 and 11.
- TR-013 (MINOR) O20 cites a rule that gives Unknown, not a refusal.
- TR-014 (MINOR) P1 leaves out C8, and nothing shows that C8 can fail.
- TR-015 (MINOR) C3 doesn't list the rules it turns off.

Reviewed: test-plan.md (planned part) 04f876cc1f69069d2688f8928bb284686870d8f7 on 2026-12-28T15:54Z

## Open clarifications

None.

## Implementation

| Case | Test | Evidence |
| --- | --- | --- |
| C27 | walkthrough: `independent-check-8/report-reader-1.md` | ran at 6bd16d4e: all 20 rows match the expected results. The reader also found wording gaps, listed in `independent-check-8/result.md`. Decides: maintainer |
| C28 | walkthrough: `independent-check-8/report-reader-2.md` | ran at 6bd16d4e with the changed copy: example 3 came out as "counts", as it had to |
| C27 | walkthrough: `independent-check-9/result.md` | ran again at a15516be: all 28 rows match the expected results, and no criterion is broken |
