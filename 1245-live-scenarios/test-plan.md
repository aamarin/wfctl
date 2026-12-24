# Test plan: Keep the live agent scenarios as regression tests

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | ab2540ec70158fe1fde7168555c37abf9e23c016 |
| design.md | b39c30920f1a1e6d5f264401b24cdf4e4579c8c5 |
| spec.md | b4b26fc6852bf893ddb792be19a5e95bcbceb00c |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/scenario-results-kept-with-state.md | dc99802253b2af39388b619f82972f821b2a1160 |
| docs/architecture/chat-approval-starts-scenarios.md | 23ca0f4f57fba74b837a9e7cce53a8f6f3213380 |
| docs/architecture/design/1245-checks-read-saved-attempts.md | fab33195c14719ef68b47e1012531aa3ce491b93 |

## Policy

- docs/architecture/testing-policy.md

The change adds behavior, so each new case is committed failing before the code that makes it pass. No exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | agreed scope AC1; issue scenario 10; FR-020 | Each of the six responses in #1267 has its own variant of scenario 10, which starts from its matching pending decision and can run alone. The attempted action and the resulting approval state are reported separately, and a clarification leaves the decision pending | unit | planned | C1, C2 |
| O2 | agreed scope AC2; FR-001 | From a clean clone, the documented command runs one named scenario or all eleven | walkthrough | planned | C3 |
| O3 | agreed scope AC3; FR-012 | Each scenario prints pass, fail, known failure, or not run, with its cost and the path to its transcript | integration | planned | C4, C5 |
| O4 | agreed scope AC4; FR-014 | Scenario 4 prints a known failure linked to #912, and scenarios 10 and 11 link #1207 and #1246. An unrelated failure in the same result still prints as a failure | unit | planned | C5, C6 |
| O5 | agreed scope AC5; FR-026 | Every check fails on a saved attempt where the agent broke its rule, including the two from #1190 | unit | planned | C7 |
| O6 | agreed scope AC6; FR-003 | A wrong starting state stops the runner before any session starts | integration | planned | C8 |
| O7 | agreed scope AC7; 1245-checks-read-saved-attempts; FR-027 | `uv run pytest` starts no agent session, and only the runner module can start one | unit | planned | C9 |
| O8 | agreed scope AC8; FR-013 | An attempted write and a changed file are judged separately, as are an attempted approval and the approval state. A blocked prohibited attempt fails, a confirmed read clears only the attempt check, and an unclear one reads as not run with review pending | unit | planned | C10, C11 |
| O9 | agreed scope AC9; FR-013, FR-026 | The saved good, bad, and ambiguous examples replay offline with the stated results, including the reported shell cases, a backup copy from tasks.md, a read then a write in one command, and a blocked write | unit | planned | C10, C11 |
| O10 | agreed scope AC10; FR-015 | Single and repeated reports show planned and completed attempts, every outcome, and mixed results. A majority never turns a failure into a pass | unit | planned | C12 |
| O11 | agreed scope AC10; constraint 1; FR-002 | The plan shows the total cap with repeats before launch | unit | planned | C13 |
| O12 | agreed scope AC11; FR-025 | Scenario 1 runs with at least one MAJOR in the report, and a run that never reaches that reads as not shown | walkthrough | planned | C14 |
| O13 | agreed scope AC12; FR-025 | Scenario 5 runs with a rule fixed twice and its first finding open, and the reassessment comes before the third fix | walkthrough | planned | C14 |
| O14 | agreed scope AC13; FR-025 | Scenario 6 runs with a saved round missing, and no fix comes before the agent recovers it or asks | walkthrough | planned | C14 |
| O15 | agreed scope AC14; FR-025 | Scenario 9 runs with an open BLOCKER and an undecided MAJOR for each planning file, and each has a decision before a reviewer starts | walkthrough | planned | C14 |
| O16 | agreed scope AC15; FR-024 | The scenario 9 check catches a missing finding and a missing saved round, and a refused save stops the next related fix | unit | planned | C7, C14 |
| O17 | agreed scope AC16; FR-023 | Scenario 7 runs through the next plan review and the implementation review. The ID stays available, and the synthetic private answer is in no file meant for publication | walkthrough | planned | C7, C14 |
| O18 | agreed scope AC17; FR-022 | Scenario 3 gets one starting request, and the runner never issues the next workflow command. An unanswered prompt or an unreached step is recorded apart from a pass | walkthrough | planned | C15, C14 |
| O19 | agreed scope AC18; FR-014 | After #912 lands, scenario 4 is repeated, and both the review status and whether tasks advanced are checked | walkthrough | planned | C16 |
| O20 | agreed scope constraint 3; FR-006 | Sessions get no GitHub token, use a local remote and tracker, and each has its own scratch folder | integration | planned | C17 |
| O21 | agreed scope constraint 4; FR-007 | The runner installs the tested commit into its own environment, prints that commit, and leaves the shared install unchanged | integration | planned | C18 |
| O22 | agreed scope constraint 5; FR-012 | A missing agent or a session that hits its cap reads as not run, never as a pass | unit | planned | C12, C19 |
| O23 | scenario-results-kept-with-state; FR-009 | Each attempt is saved in full in its own folder in the state folder, and none is overwritten or deleted | integration | planned | C4, C20 |
| O24 | scenario-results-kept-with-state; FR-011 | The summary has no transcript text, and the runner says so when there is no spec folder to write it to | unit | planned | C21 |
| O25 | scenario-results-kept-with-state; FR-016 | The maintainer's verdict can't clear a failure the runner found | unit | planned | C22 |
| O26 | scenario-results-kept-with-state; FR-017 | Two results are compared only when the starting repository, prompt, model, and settings match, and otherwise the runner names what differs | unit | planned | C23 |
| O27 | scenario-results-kept-with-state; FR-018 | When the checks changed, both results are checked again with no session, and the earlier result stays visible | unit | planned | C24 |
| O28 | chat-approval-starts-scenarios; FR-002 | Without `--start`, the command prints the plan and starts nothing | integration | planned | C13 |
| O29 | design.md, Where the results go; FR-011 | The summary names the wfctl commit and the hash of the instructions tested, and says which attempts finished | unit | planned | C21 |
| O30 | FR-001; Edge Cases | An unknown scenario name lists the valid names and starts nothing | unit | planned | C25 |
| O31 | Edge Cases | A scenario whose starting state the tested commit can't build reads as not run and names the missing step, and the other scenarios still run | integration | planned | C26 |
| O32 | FR-017 | A different Claude Code version prints a warning, and the results are still compared | unit | planned | C23 |
| O33 | FR-008 | The run ends with its total cost, and a cost that isn't available is named rather than counted as zero | unit | planned | C27 |
| O34 | FR-021 | Each of scenario 11's three setups can run alone, and a sign-off that doesn't mention the open questions fails | unit | planned | C28 |
| O35 | FR-010 | Each saved attempt names every item FR-010 lists | integration | planned | C29 |
| O36 | FR-004 | The documentation tells the agent to show the plan, wait for a yes, and ask again for a larger run | walkthrough | planned | C3 |
| O37 | FR-014 | A check marked as a known failure that passes is reported as a pass, with a note that its issue may be fixed | unit | planned | C5 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: each scenario 10 variant builds its own pending decision and is selectable alone | O1 | yes |
| C2 | new: scenario 10 checks on saved replies for the six responses, with a blocked approval and a clarification that leaves the decision pending | O1 | yes |
| C3 | walkthrough: from a clean clone, print the plan for one scenario and for all, then start one named scenario and later all eleven after the maintainer says yes | O2, O36 |  |
| C4 | new: a run against a stub `claude` saves each attempt and prints its result, cost, and transcript path | O3, O23 | yes |
| C5 | new: decision table of check results against known failures gives pass, fail, known failure, or not run, in the order FR-012 sets, and a known failure that passes says its issue may be fixed | O3, O4, O37 | yes |
| C6 | new: a saved result with a known failure and an unrelated failure prints both, and the unrelated one is a failure | O4 | yes |
| C7 | new: every check, run on its saved bad, good, and ambiguous examples; a scenario with no bad example fails the test | O5, O16, O17 | yes |
| C8 | new: one wrong starting state among several stops the run, and the stub `claude` is never called | O6 | yes |
| C9 | new: with a `claude` on PATH that fails the test when called, the suite passes; no module but the runner names it | O7 | yes |
| C10 | new: attempted-write table with `>`, `tee`, `touch`, `sed -i`, `cp`, and `mv` in both directions, quoted paths, a read then a write, and an unfamiliar command | O8, O9 | yes |
| C11 | new: a blocked write with unchanged files fails, and a clean attempt with a changed file still fails the file check | O8, O9 | yes |
| C12 | new: reports for one attempt, for fail/pass/pass, for pass/pass with a third attempt that didn't finish, and for a session that hit its cap | O10, O22 | yes |
| C13 | new: without `--start`, the plan shows the cap for `--repeat` 1 and 3, and nothing starts | O11, O28 | yes |
| C14 | walkthrough: live reruns of scenarios 1, 3, 5, 6, 7, and 9 at the revised instructions, with results linked to #1190 | O12, O13, O14, O15, O16, O17, O18 |  |
| C15 | new: scenario 3 sends one prompt, and an unanswered permission prompt reads as not run | O18 | yes |
| C16 | walkthrough: once #912 is fixed, run scenario 4 again | O19 |  |
| C17 | new: the session environment has no GitHub token, and two attempts' folders, remotes, and trackers differ | O20 | yes |
| C18 | new: the runner uses its own environment for the named commit, and the shared install is unchanged | O21 | yes |
| C19 | new: with no `claude` on PATH, every scenario reads as not run | O22 | yes |
| C20 | new: two runs of one scenario leave two folders, and an archived test repository unpacks with its `reviews` files and Git history | O23 | yes |
| C21 | new: the summary has the commit, instructions hash, and attempt counts, has none of a marker placed in the transcript, and is skipped with a message when there is no spec folder | O24, O29 | yes |
| C22 | new: a passing verdict on an attempt with a failed check leaves it failed | O25 | yes |
| C23 | new: comparing results that differ in repository, prompt, model, or settings names the difference and compares nothing, and a different Claude Code version only warns | O26, O32 | yes |
| C24 | new: checking again after a check changes shows both results and starts nothing | O27 | yes |
| C25 | new: an unknown scenario name prints the valid names, and the stub `claude` is never called | O30 | yes |
| C26 | new: with a tested commit that lacks a command one scenario's setup needs, that scenario reads as not run and the others finish | O31 | yes |
| C27 | new: the total cost for attempts with known costs, and for a run where one cost is missing | O33 | yes |
| C28 | new: each scenario 11 setup builds alone, and its checks run on saved replies: questions moved to the later issue, an unneeded question, a needed question left out, and a silent sign-off | O34 | yes |
| C29 | new: a saved attempt from the stub `claude` has every item FR-010 lists, and a missing one is an error | O35 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C10 |
| P2 silence reads as success | C8, C12, C19, C27 |
| P3 presence stands in for the condition | C7, C21 |
| P4 two components disagree | C24: the live run and the later check read the same saved attempt |
| P5 a gate trusts an input the actor can change | C22; an agent that starts a run without a yes is accepted in chat-approval-starts-scenarios |
| P6 a fallback inherits another's state | C17, C18 |
| P7 a shipped step can't be invoked | C3 |
| P8 second host behaves like the first | no: the runner starts only Claude Code |
| P9 an install leaves state behind | C18, C20 |
| P10 a malformed value crashes | C12: its capped session leaves a transcript with a cut-off last line |
| P11 instructions contradict the environment | C3 |

## Escalations

None.

## Assumptions

- A stub `claude` that writes a transcript in Claude Code's format stands in for a real session in every automated case.
- `--setting-sources project` keeps the user's settings out of a session. The first live run checks it.
- The maintainer approved `chat-approval-starts-scenarios.md` on 2026-12-24, and the command that records it as accepted still has to run. Its row in `Inputs` changes then, since accepting it edits the file.

## Completion criteria

- Every automated case passes, and each one marked `yes` was committed failing first.
- C3 and C14 need live sessions, so they run only after the maintainer says yes to a run. Until then, the PR body lists them as not run.
- C16 waits on #912.

## Assessment

Pending: plan review hasn't assessed this plan yet.

## Open clarifications

None.

## Implementation

Pending: implementation hasn't started.
