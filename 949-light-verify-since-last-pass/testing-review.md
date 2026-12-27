# Testing review: A light verify picks tests from changes since its last pass

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | a45b1b8fbf0027ed365b7cbcca358eec718f7d85 | test plan |
| agreed-scope.md | e9f9518a506aa136235f5d400bd5228d21860d41 | agreed scope |
| issue #949 | e9f9518a506aa136235f5d400bd5228d21860d41 | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/design/935-light-list-matches-test-names.md | 0b77df98b97babe9e2ade350f36e8b0a9d5d27e0 | design record |
| docs/architecture/light-verify-between-review-rounds.md | f2306063e3703162636bdb6a71e999dc146e9f67 | record |
| docs/architecture/design/949-light-run-measures-from-last-pass.md | 06035986f94b764c718528889852a024257af99a | proposed design record |
| exceptions/spec.md | 375eaeab97733ab59dc978e9f6715e5ec6713cbd | reason for no spec |

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: light
- Review type: re-review of 5e94a2eaf6ee4ace5f08c7b639c937c86f6fe883 after the refinement
- Context: fresh
- Rubric: cross-references 1 - 5; requirement and risk coverage; expected outcomes; walkthrough rule (the change edits nothing under `wfctl/agents/`, so none is required); failure families P1, P2, P3, P4, P7; completion criteria. The caller also asked for a check of each `Fails before` mark against today's `changed_tests.py`, of the fields `wfctl verify --light` logs, of the plan against the proposed design record, of the design against the rule that no known failure silently disappears, and of the benchmark. The reused test in C8 was opened, and it shows O8.

## Findings

### TR-001 · BLOCKER · fixed

- About: O2 - O6, C3, C6
- Evidence: test-plan.md § Obligations said a failed run measures from `main`, which leaves merged files out.
- Why it matters: a failure in a merged file could drop out of the next run, which would then pass.
- Response: fixed by the `TR-001 answered: maintainer` line under `Open clarifications`. O10 measures from the latest usable pass, O13 keeps a merged failure selected, and C12 and C13 show it from a pass and from `main`.
- Decides: maintainer

### TR-002 · MAJOR · fixed

- About: O5, O7, C7
- Evidence: test-plan.md § Cases C7 left untried which field was missing, a commit git doesn't have, and JSON of the wrong shape.
- Why it matters: a damaged entry could crash the run or narrow its selection.
- Response: fixed in C7, which now removes each field in turn, gives each one the wrong type, and names a commit git doesn't have. TR-007 reports a narrower gap this left.

### TR-003 · BLOCKER · fixed

- About: O14, C14
- Evidence: at the earlier review, test-plan.md § Obligations O14 says "Files a failed run covered stay selected through several failed runs". § Cases C14 is "two runs fail in a row on different files, and the next selects both files' tests". Neither file is reverted, so both still differ from the last pass, and the comparison with that pass selects them with no memory of any failure. C11 stops at the second failed run.
- Why it matters: code that covers only the latest failed run would pass every case. After a pass, the branch changes A and B, and A's test fails because of B. A is reverted, and the second run fails on A's test as C11 expects. The second run's commit differs from the pass only in B, so the third run selects only B's tests and passes with the failure still there.
- Response: fixed in C11, which now runs a third time after an unrelated commit, with A still reverted and B unfixed, and expects A's test to fail again.

### TR-004 · BLOCKER · fixed

- About: O12, O14, O15, C15
- Evidence: at the earlier review, test-plan.md § Obligations O14 keeps "Files a failed run covered", and O15 adds changed and new files in the working tree to the selection. No case in § Cases has a run that fails on a dirty tree. The `verify` event holds the commit and `dirty`, not the edited files, and the design record says "The log doesn't list uncommitted edits". The maintainer's Q2 answer says "a known failure must never silently disappear".
- Why it matters: the script can't work out later what a dirty failed run covered. After a pass, A and B are edited without a commit, and A's test fails because of B. A's edit is discarded and B is committed. The failed run's commit is the pass's own commit, so the next run selects only B's tests and passes. The record's replay counts at least 3 of 23 failed runs on a dirty tree, so this isn't rare.
- Response: fixed by O14 and C26. The script saves the tests it picked, uncommitted edits included, so the next run repeats them. This replaces O24, which is withdrawn. TR-012 and TR-016 report narrower gaps.

### TR-005 · BLOCKER · fixed

- About: O12, O14, O17, C11, C17
- Evidence: at the earlier review, test-plan.md § Cases C5 and C25 amend a commit that passed, and none amends a commit that failed. C17 covers only a failed commit "git doesn't have", and an amended commit stays in the repository. C7 has an inconclusive pass, and no case has an inconclusive run whose tests failed. The design record requires a pass to be an ancestor of HEAD and doesn't say whether a failed run has to be.
- Why it matters: code that applies the pass's conditions to failed runs would ignore both kinds and still pass every case. After a pass, one commit changes A and B, and A's test fails because of B. The commit is amended to drop A, and the next run selects only B's tests and passes. The same happens when the tree changes during the failing run, since wfctl logs that run as inconclusive with `exit` 1.
- Response: fixed in O14, C27, and C28. O14 says a failed run counts whether or not its commit is still on the branch, C27 amends the failed commit, and C28 has an inconclusive failed run. TR-012 and TR-013 report narrower gaps.

### TR-006 · BLOCKER · fixed

- About: O11, O14, C10, C14
- Evidence: at the earlier review, test-plan.md § Obligations O14 says covered files "stop once a usable pass has run them". § Cases C10 has a dirty pass with no failed run before it, and C14's failures end with a usable pass. The design record's heading for the rule says "until a run passes", without "usable".
- Why it matters: code that forgets failures at any pass would pass every case. After a pass, the branch changes A and B, A's test fails because of B, and A is reverted. An uncommitted fix to B makes the next run pass on a dirty tree, and that fix is then discarded. The next run selects only B's tests and passes with the failure still there.
- Response: fixed by C29, which follows these steps and expects A's test after the dirty pass. O14 and the record's heading both say a usable pass is needed.

### TR-007 · MAJOR · fixed

- About: O7, O17, C7, C17
- Evidence: at the earlier review, test-plan.md § Cases C7 removes "each field the script reads" from a pass and expects "Both modules' tests are selected each time". C17 removes "each field the script reads" from a failed run and expects the full suite. An entry with no `exit` can't be told apart as a pass or a failure by that field. O17 also covers only an entry that "lacks a field", so no case gives a failed run a field of the wrong type.
- Why it matters: C7 and C17 ask for different selections from an entry whose result is unknown, so both can't be written as they read. Whoever writes them could settle it by treating the entry as no failure. A failed run with a wrong-typed field could also be skipped without a word.
- Response: fixed in O7, O14, O18, C7, C17, and C18, with O17 now withdrawn. The saved list keeps the tests whatever the failed entry holds, and a list or run the script can't match runs the full suite. At the earlier review, an entry whose `exit` or `kind` is missing or has the wrong type runs the full suite, C7 no longer removes either field, and C17 gives each field the wrong type.

### TR-008 · BLOCKER · fixed

- About: O15, O20, O21, Open clarifications Q7
- Evidence: at the earlier review, test-plan.md § Obligations gives "Q3 answered" as the source of O15, O20, and O21. The Q3 answer asks for "no observed increase in runs that wrongly pass" and names none of these rules. Q7 says how they meet Q3 "is the agent's proposal" and is still open, while § Escalations says "None."
- Why it matters: tests written from these rows would fix three rules nobody has agreed to. O20 and O21 also add selection rules the issue doesn't ask for.
- Response: fixed by the `Q7 answered: maintainer` and `TR-008 answered: maintainer` lines under `Open clarifications`. O15, O20, and O21 now cite Q7.
- Decides: maintainer

### TR-009 · BLOCKER · fixed

- About: Q3, Assumptions, Completion criteria
- Evidence: at the earlier review, test-plan.md § Open clarifications Q3 says "no observed increase in runs that wrongly pass compared with today, and any loss is counted and brought to the maintainer". No obligation, assumption, or criterion states the loss. The design record says that if a change breaks a test named for a file an earlier light run covered, "the next light run no longer repeats that test", and "This risk is new". Its replay has the chosen design (E) missing 6 of the 23 failed runs that today's selection caught, with 11 more unknown. It expects the uncommitted edits rule to catch 4 of the 6, but the replay didn't measure that.
- Why it matters: every case can pass while the light run passes in a situation where today's fails: A passes, then a change to B breaks A's test. The plan says nothing about it, so a reader would take Q3 as met.
- Response: fixed by the `TR-009 answered: maintainer` line under `Open clarifications`. O25 states the risk and the count as an accepted risk, and Assumptions lists the first light run after a merge.
- Decides: maintainer

### TR-010 · MAJOR · fixed

- About: O19, C19
- Evidence: at the earlier review, test-plan.md § Cases marks C19 `yes` under `Fails before`. Its branch "that passed changes only `README.md`", with no earlier module change stated. Today's script compares with `main`, so on that branch it already prints "no tests match the change", and a change to B already selects only B's tests. In the second version, today's script also selects the failed run's tests, unless the file was reverted or merged from `main`.
- Why it matters: the case as written can pass before the change, so it wouldn't show the new behavior, and the first completion criterion couldn't be met.
- Response: fixed in C19. The branch changes module A and passes before the `README.md` commit, and the second version reverts A, so both versions fail on today's script.

### TR-011 · MINOR · fixed

- About: C1, C9, C10, C14
- Evidence: at the earlier review, test-plan.md § Cases C1 says "only B's tests are selected", and O20 says every run that isn't the full suite includes `tests/test_architecture_view.py`. Only C19 says its scratch repository has no architecture test.
- Why it matters: read together, the exact selections contradict O20.
- Response: fixed by the sentence above the Cases table, which says the scratch repository has no architecture test except in C20.

### TR-012 · MAJOR · fixed

- About: O14, O24, C28
- Evidence: at the earlier review, test-plan.md § Obligations O24 runs the full suite only after a failed run that "ran on a dirty tree". § Cases C28 has the tree change during the failing run, but A and B are already committed. wfctl logs `dirty` and `sha` from before the run starts, so a tree that changes afterward is logged as `dirty` false and `inconclusive` true. The design record has the same gap, since its full-suite rule covers only a run on a dirty tree.
- Why it matters: if an edit lands after wfctl reads the tree but before the script does, the script tests a file the log can't show. After a pass, B is committed and the light run starts. An uncommitted edit to A lands before the script picks its tests, and A's test fails because of B. The edit to A is discarded, so the next run selects only B's tests and passes. Code that reads the logged commit passes C28 and still drops this failure. The window is short, since the script is the first command in `verify_light`, so this is a MAJOR.
- Response: fixed by O14 and O26. The script saves the tests it picked, so an edit that lands before it picks is on the list. The second version of C28 shows this.

### TR-013 · BLOCKER · fixed

- About: O5, O14, C25, C27
- Evidence: at the earlier review, test-plan.md § Obligations O14 says "Files any failed run covered stay selected". No case in § Cases has a failed run that measured from a different pass than the next run does, with both passes on the same list. C25 drops a pass but has no failed run, and C27 drops the failed commit but keeps the pass. The design record doesn't say which commit a failed run's files are measured from.
- Why it matters: code that compares today's starting pass with the failed commit would pass every case, but it can miss files the failed run covered. The branch passes, then changes A and passes again. The next commit reverts A and changes B, and A's test fails because of B. That run covered A and B, since it measured from the second pass. The commits after the first pass are then squashed, so the next run measures from the first pass. A is the same at that pass and at the failed commit, so only B's tests are selected, and the run passes with the failure still there.
- Response: fixed by O14, O29, and C34. The next run repeats the saved list and no longer works out what the failed run covered. C34 follows these steps with a squash and a rebase.

### TR-014 · BLOCKER · fixed

- About: O5, O14, C14, C25, C29
- Evidence: at the earlier review, test-plan.md § Obligations defines a usable pass as one "at an ancestor of HEAD", and O14 keeps a failure until a usable pass. In § Cases, C14 clears failures with a pass that stays on the branch, and C29 uses a pass on a dirty tree. No case has a clean pass that clears a failure and then leaves the branch.
- Why it matters: code that forgets a failure at any clean pass, without checking that the pass is still on the branch, would pass every case. After a pass, the branch changes A and B, and A's test fails because of B. A is reverted, then a commit fixes B and the run passes on a clean tree. If that fix is dropped with a reset, the next run measures from the first pass, selects only B's tests, and passes with the failure back.
- Response: fixed by O29 and the second version of C29, which drops the fix with a reset and expects A's test. TR-016 reports a different way a clean pass can clear a failure.

### TR-015 · MAJOR · fixed

- About: O18, C18
- Evidence: at the earlier review, test-plan.md § Obligations O18 covers "a line after the starting pass", and every version of C18 starts "after a pass". Neither says what happens when the branch has no usable pass. The design record says "After the pass" too. O2 and O7 measure from `main` in that case.
- Why it matters: code that checks for damaged lines only when it has a starting pass would pass every case. A branch's first light run fails on A's test because of B, and its log line is cut in half. A is reverted, so the next run measures from `main`, selects only B's tests, and passes.
- Response: fixed in O18 and the second version of C18. A line that can't be read anywhere in the log runs the full suite when no pass is usable, and the design record says the same.

### TR-016 · BLOCKER · open

- About: O14, O29, C14, C26, C29, and the usable pass definition
- Evidence: test-plan.md § Obligations says "A list still counts until a usable pass follows it", and a usable pass needs only a clean tree at "an ancestor of HEAD". Nothing requires the pass to have run on the code that failed. The design record has the same rule: "Only a usable pass clears a list." The Q2 answer says "a known failure must never silently disappear". No case has a clean pass on code that lacks the failing change, followed by that change coming back.
- Why it matters: a correct build of this plan can drop a known failure with a complete log and no warning. It can happen in two ways:
  1. After a pass at commit 1, A and B are edited without a commit, and A's test fails because of B. The edit to A is discarded, and B is stashed to check whether the failure was already there. The light run passes at commit 1 on a clean tree, which clears the list. B is then restored and committed, so the next run selects only B's tests and passes. C26 is the same history without the stash.
  2. Commit 2 changes A and B, A's test fails, and commit 3 reverts A. The branch is reset to commit 1, the light run passes there, and the branch is reset back to commit 3. The pass is an ancestor of HEAD and newer than the list, so the next run selects only B's tests.

  O25 doesn't cover this. It accepts a miss from "a new change", and here the light run had already seen the failure.
- Response: say that a pass clears a list only if it ran on code that includes what the listed run tested. A pass at an ancestor of the list's commit doesn't clear it. A pass at the same commit doesn't clear a list saved with uncommitted edits, so the list also has to record whether the tree was dirty. Add a case for each history above that expects A's test, and make the same change in the design record. Uncommitted edits can also be set aside while an unrelated commit passes. The commit and a dirty flag can't show that, so the plan needs a rule for it or a risk the maintainer accepts.

### TR-017 · MAJOR · open

- About: O2, O28, C2, C33, Assumptions
- Evidence: test-plan.md § Assumptions covers a new log only when "someone deletes the branch's whole state folder". wfctl names that folder after the branch, so `git branch -m` also starts a new one. O28 runs the full suite only when the branch has no event log, and `wfctl start` creates a log in the new folder. O2 then measures from `main`.
- Why it matters: a branch fails on A's test because of B, reverts A, and is renamed. After `wfctl start`, the next run selects only B's tests and passes. The old log still holds the failure, but the script doesn't look there. It prints only that it found no earlier light run, which is also what every new branch prints.
- Response: add an obligation and a case for a renamed branch. The next run is the full suite, or it reads the earlier name's log. wfctl already finds earlier names from the reflog (`docs/architecture/design/1207-earlier-names-from-reflog.md`).

### TR-018 · BLOCKER · open

- About: O35, O36, C38
- Evidence: test-plan.md § Cases C38 runs "the benchmark in the design record's Verification section", which runs each commit under both scripts "at least 5 times" in "the same checkout". Neither file says what the event log holds before each run, or how each script is put into an older commit.
- Why it matters: the new script's selection depends on the log, so the runs change each other's results:
  1. If a run passes, its repeat measures from that same commit and selects almost nothing. The saving looks much larger than it is.
  2. If the old script's runs go to the same log, they leave light runs with no list, so the new script's next run is the full suite. The saving looks smaller than it is.
  3. If the new script is copied into an older commit as an uncommitted edit, no pass is usable and O16 makes every run the full suite. If it's committed there, that commit is no longer the one the branch ran.

  C38 could then meet the 40% and 20% thresholds with no real saving, or miss them when the saving is real.
- Response: have C38 and the design record say that each run starts from a saved copy of the log for that point in the branch, restored before every repeat and kept apart for each script. Also say how both scripts are installed without making the tree dirty or triggering O16, and check each run's selection against the replay's before using its time.

### TR-019 · MAJOR · open

- About: O35, C38
- Evidence: test-plan.md § Obligations O35 decides on a saving "weighted to all runs" and "weighted to the better-logged runs". The design record weights each workload by its "share of today's time", but the workloads overlap. For example, a small fix can also be on a long branch. All the branches come from the better-logged runs, two for each workload. The record's own replay found that the saving on those branches ranges from 3% to 44%, and that four branches account for most of it. The plan stops if the results "can't show the benefit", and nothing says how that is judged.
- Why it matters: a run in two workloads counts twice, and the all-runs figure uses no older branch. Which two branches are drawn could decide whether 20% is met.
- Response: assign each historical run to one workload by a written rule, so the shares add up to 100%. Report the weighted saving with a range across branches, and say before the code what range is too wide to support a decision. Say that the all-runs figure has no measured older branch behind it, or draw some.

### TR-020 · MAJOR · open

- About: O36, C38
- Evidence: test-plan.md § Obligations O36 counts "missed failing tests and wrongly passing runs for both scripts". The design record draws branches at random, and only the failure workload is certain to hold a failure. A branch that can't be rebuilt is replaced. At least 4 of the 23 known failed runs failed on uncommitted edits, which git can't rebuild.
- Why it matters: most measured commits may have no failing test, so a count of 0 misses would say little. The failures left out are the kind the new selection is most likely to miss. One full run for each commit also can't tell a flaky test from a missed failure.
- Response: have C38 report how many failing tests and failed runs each count is out of, and list every failure it couldn't rebuild. Include each known failed run that can be rebuilt, not only the ones drawn. Rerun a failing test before counting it as a miss.

### TR-021 · MAJOR · open

- About: O7, C7
- Evidence: test-plan.md § Obligations O7 says a pass that "doesn't directly follow its own list for the same commit" is never the starting point. § Cases C7 doesn't try that condition, though it lists the others. C32 covers a pass that doesn't directly follow a list, but no case has a pass that follows a list for a different commit.
- Why it matters: code that never compares the two commits passes every case. It could then treat another run's list as proof of what the pass ran.
- Response: add two versions to C7, one with the pass's list removed and one with the list naming another commit.

### TR-022 · MAJOR · open

- About: O26 - O34, Escalations, Open clarifications Q10, Depth
- Evidence: `exceptions/spec.md` says "No behavior change: no wfctl command, flag, output, or file changes" and that the script "reads a record wfctl already writes". test-plan.md § Obligations O26 now has the script save its own list between runs. Q10 asks whether #949 stays on the no-spec route and is "Not asked yet", while § Escalations says "None."
- Why it matters: the reason on record no longer describes the change. If the answer is a spec, this plan's `light` depth is wrong too, since a spec-route plan needs `full`. No obligation's outcome depends on the answer, so this is a MAJOR.
- Response: list Q10 under `Escalations` with who decides and that no code is written until it's answered. If #949 stays on this route, rewrite the reason in `exceptions/spec.md` to cover the saved lists.
- Decides: maintainer

### TR-023 · MINOR · open

- About: O22, C22, C32
- Evidence: the design record says the script prints "how many tests it repeats from earlier lists", and test-plan.md § Obligations O22 leaves that out. § Cases C32 doesn't say that A matches `main` when the next run picks. If A still differs, today's script selects A's test too, and the `yes` under `Fails before` is wrong.
- Why it matters: the count could be left out with every case passing, and C32 could pass before the change.
- Response: add the count to O22 and C22, and say in C32 that A is reverted.

## Disagreements

- O16, O18, O19, and O22 cite the maintainer's Q4 and Q5 answers, which ask the agent to set the rule rather than giving it. O26 - O34 cite Q9 the same way. This review reads that as leaving the choice to the agent, so it isn't a finding. The maintainer sees the choices when they accept the design record.
- Every case marked `yes` would fail on today's script, except that C32 depends on the detail in TR-023. C2, C5, C7, and C23 pass today, as the plan says. This was checked by reading, and no test was run.
- The log fields the plan names (`kind`, `exit`, `sha`, `dirty`, `inconclusive`, and `commands`) match what `wfctl/_verify.py` writes, and `append_event` in `wfctl/core/_io.py` can add the `light-selection` line. `sha` and `dirty` are read before the run starts.
- The plan and the design record agree apart from the count in TR-023. TR-016 to TR-020 apply to both.
- Interrupted runs, damaged or missing lines, amends, squashes, rebases, deleted tests, full-suite failures, and overlapping runs were each traced through the design. Outside TR-016 and TR-017, each one repeats the test, runs the full suite, or prints a warning.
