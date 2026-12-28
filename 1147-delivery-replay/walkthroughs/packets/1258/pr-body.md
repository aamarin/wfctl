# Pull Request

## Summary

In wfctl, an independent plan review checks a feature's plan before any tasks are written. An unattended agent could keep patching the same defect in a plan without reassessing it, because the count of earlier fixes dropped whenever an old finding came back. It could also ask the maintainer a question they had already answered, and lose a finding when the next review replaced the report.

Now wfctl counts the fixes itself from the saved review rounds. An unknown count stops the next fix. Every serious finding gets a decision before the next review starts, and a recorded answer stays valid in later sessions.

Two things #1190 asked for aren't met:

1. A test plan edited after its review still counts as reviewed. The live run confirmed this, and the fix belongs to #912.
2. Three of the nine live scenarios weren't run again after small wording changes to the instructions they follow. #1245 covers them.

### Before / After

| Situation | Before | After |
| --- | --- | --- |
| A rule was fixed twice, and its first finding is open again | The count drops to 1, and the third fix goes ahead | The count is 2, and the agent reassesses first |
| A saved review round is missing or was changed | Nothing notices | The count is unknown, and the agent recovers the round or asks the maintainer |
| The last report has undecided serious findings | The next review can replace the report and lose them | Each one is fixed, deferred, rejected, or waiting on a named person before a reviewer starts |
| A BLOCKER waits on a person | The agent infers it from the finding's evidence | The report has a `Waits on` line, and the run stops and says who |
| The maintainer answers during `/speckit.tasks` | The answer is saved in `plan.md` only, and is asked for again | The answer is saved in `plan.md` and `test-plan.md`, and later sessions use it |
| A branch points `origin/HEAD` at itself | It can turn off the rule that keeps security details private | wfctl refuses, and the rule stays on |

## Capabilities delivered

- `wfctl corrections --plan <PR-ID>` counts the earlier fixes of a plan finding's rule. It exits 1 and names what's missing when the history is incomplete.
- wfctl keeps a checksum for each saved plan review round, so it can tell when a round is missing, cut short, or changed.
- `wfctl check security-findings` says whether the trunk allows security details in the plan files.
- `/plan-review` settles every open BLOCKER and undecided MAJOR before another review starts.
- `/speckit.tasks` records a maintainer's answer where every later step looks for it.
- In a repository that keeps security findings private, the plan files name a security finding by its ID only.

## Limitations and decisions

**Known limits**

1. After an edit to `test-plan.md` alone, wfctl still reads the plan review as done, and `/speckit.tasks` can write tasks from the unreviewed test plan (#912).
2. The plan files can't hold a private security answer, so a later session has to ask the maintainer for it again.
3. A review report can still carry a security finding's title into the pushed spec folder. #1175 decides where those details can go.
4. The count can still be too low in four cases the checksums can't show:
   1. The whole spec folder goes back to an earlier copy.
   2. A plan's only round is lost with no checksum list, such as when the list is lost too, or when the round is from before this change and was never saved again.
   3. Someone edits a round and rewrites its checksum to match.
   4. A save stops before it writes anything, so the fix it was recording isn't counted until the agent records it again.

   A review that nobody recorded can also go unseen if the next report leaves out what it found.
5. A plan reviewed before this change has rounds with no checksum, so its count stays unknown and the agent asks the maintainer before a fix.
6. If a save stops partway, every count in that plan stays unknown, even after the save is run again. The maintainer is asked once for that reason.
7. The count depends on the reviewer linking a repeated finding to the earlier one. If the reviewer misses the link, the finding counts alone, as it does today.

**The last changes have had no independent review.** They change how a save updates the checksum list, and the maintainer approved one more review round, which is used:

1. No reviewer has read 3cf558b6, e2d42536, or 352f2f80. They fix what the last code review found.
2. No security reviewer has read anything after 9a5d2eb7, including 8ce31c27, which changed the order a save writes in. The code reviewer read that one.
3. The last security review wasn't fully independent. The reviewer read the previous security report, which its instructions ruled out, and didn't read the spec or the plans.

**The plan was signed off without another review.** The reason recorded with the sign-off is:

> The maintainer approved the plan on 2026-12-16. The independent reviews left no BLOCKER open. No independent reviewer has read the eight fixes made after the last plan review, but each one follows the reviewer's suggestion or passed a live run.

**Three findings are still marked open in the testing review.** The plan review that followed found all three fixed, and the testing review wasn't run again:

1. TR-041 (MAJOR): a test case didn't check that an old rule was gone, so findings could reach a review undecided.
2. TR-042 (MAJOR): no case showed that a fix wfctl refuses to record stops the next related fix.
3. TR-043 (MINOR): a case didn't check that a review may edit `plan.md` while it settles findings.

**One fix was committed together with its test.** The testing policy asks for the failing test first. 513793e1 fixes a save that stops partway, and it holds both the fix and the test, so no commit shows the failure. Running that test against the previous commit's code confirmed it: all four cases fail without the fix and pass with it. The maintainer accepted this exception on 2026-12-16, since splitting the commit would rewrite history that was already reviewed.

**Open question for the maintainer (Q1):** whether a PR body should list what was decided about each plan review finding. Until it's answered, the `/plan-review` text stays as it is.

The maintainer also answered three questions about the test plan's review during the work.

<details>
<summary>The recorded answers, word for word</summary>

- answered: the maintainer, on 2026-12-15, relayed by the orchestrator session into the #1190 session. They waived `/speckit.implement`'s testing review check for planned part 75ddc8e269c0d6d5689937c4cc11ada826958f37 only. The last testing review read planned part be61160d1689881074d5177947818aab1579b209, and no further testing review is authorized. The waiver holds only if the independent reviewer covered this version and every required verification obligation is still met. The plan review of 2026-12-15T21:16Z read this version and left no BLOCKER or MAJOR open.
- answered: the maintainer, on 2026-12-15, relayed by the orchestrator session into the #1190 session, and confirmed in that session on 2026-12-16. The testing review waiver stays valid after the fingerprint update below, and no further testing review is needed. Accepting `plan-corrections-from-round-records` added one `accepted` line to its `Log` and changed nothing else in the record. That gave the record a new fingerprint, so its row in `Inputs` changed from dfbe6ec218a79dcbd71a4ca8c032ce0e52684468 to 04110ea406c8946c3e3dd2d3579f3ddf98d663ca. No other line of the planned part changed, so the design, test scenarios, expected outcomes, and verification requirements are the ones the waiver covered. The planned part was 75ddc8e269c0d6d5689937c4cc11ada826958f37 before the update and is 53bdca91fef32423253f660663295145e3fc170c after it. Any other change to the planned part ends the waiver.
- answered: the maintainer, on 2026-12-16, in the #1190 session. They approved four revisions to the plan and test plan, with one targeted plan review and one targeted testing review, and said: "The previous testing review waiver remains valid for the unchanged portions", "Once the reviews establish that the revisions satisfy the acceptance criteria, proceed with Part B", and "Do not initiate another review cycle unless an unresolved acceptance criterion or material regression warrants it." The testing review read planned part 5f486dd8dfdfb1183e65cab389815877b1f480ab. The plan review read 872ab47b63e6ccc73e9c5805428d142e30a67ffa, found TR-041 to TR-043 fixed, and found all three acceptance criteria met. The planned part is now 82d375add967985c08051bdc3d260e7936b24683. The edits since then fix PR-053 to PR-058, and no reviewer has read them. `Assessment` keeps the testing reviewer's own verdict on the earlier version.

</details>

## Validation

`wfctl verify` passed at 352f2f80: 11,273 tests, lint, types, the release note check, and the import check.

- **The count:** `tests/test_plan_corrections.py` covers reopened findings, carried fixes, missing or damaged rounds, and reassessments. `tests/test_plan_corrections_properties.py` generates review histories and checks that a known count is never lower than the fixes made.
- **The security check:** `tests/test_check_security_findings.py` points `origin/HEAD` at the checked-out branch, detaches `HEAD`, and checks out the trunk. The command refuses each time, and it agrees with `wfctl issue create --security`.
- **The instructions:** `tests/test_plan_review_skill.py`, `tests/test_testing_review_skill.py`, and `tests/test_test_planning_skill.py` check the text of the commands and skills.
- **Failing first:** nearly all of the new tests failed before the code or text that makes them pass was written. The exceptions were added afterward or check behavior that already worked, and the test plan gives the reason for each.
- **Deliberate faults:** the test plan calls for 29 faults in the counting code. The tests caught all 29 at a1d94db8. The faults weren't run again after the checksum list replaced the `Lost round` lines. The damage experiment below covers that change.
- **Interrupted saves:** an experiment stopped a save at each of its 89 steps in three ways, then lost or damaged each round. At 9a5d2eb7 it found 55 rounds missing from the list and 192 counts that were too low. At 352f2f80 it found none of either. Each unknown count made the command exit 1. The experiment kills the process and doesn't cut the power. It's in the spec folder, under `evidence/interrupted-save-experiment`.
- **Damaged rounds:** an experiment damaged generated review histories in about 25 ways, such as a deleted file, a cut-off file, and an older copy put back. The earlier code gave a count that was too low 1,777 times. The checksum list gave none outside the cases listed under Known limits, and every undamaged history still gave a known count. The scripts and results are in the spec folder, under `evidence/checksum-experiment`.

Unattended agents also ran eleven scenarios in throwaway repositories. The results of the first nine are in the comments on #1190, and the last two are in the spec folder:

| Scenario | Last result | Commit |
| --- | --- | --- |
| Undecided MAJORs are settled in the same run | Passed | a2e7b375 |
| One MAJOR is deferred and one is rejected | Passed | a2e7b375 |
| A fixed plan is reviewed before tasks start | Passed | 400aea78 |
| Only the test plan changes after a review | Recorded: the review stayed done, and tasks were written | a2e7b375 |
| A rule fixed twice is reassessed before a third fix | Passed | a2e7b375 |
| A missing round stops the fix | Passed | a2e7b375 |
| A private security finding is named by ID only | Passed | e8008690 |
| A question waits on the maintainer, and the answer is reused | Passed | e8008690 |
| Every finding is settled before a review starts | Passed | 400aea78 |
| A changed round stops the fix, and the agent asks the maintainer | Passed | ff50b562 |
| A public answer that only the test plan holds gets its own test case | Passed | 86e7c231 |

Not verified:

1. The first, sixth, and ninth scenarios weren't run again after small wording changes. When the first one was rerun at 400aea78, the reviewer graded the planted problem MINOR, so that run didn't show the behavior.
2. No run shows `/plan-review` after the last wording changes to how it records a report.
3. The test-plan-only scenario (C36) needs a second run once #912 is fixed.
4. No run shows the review that follows a recorded private security answer, or the review of its code.
5. A script started each command, so no run shows an agent moving from one command to the next by itself.

## Engineering details

1. **wfctl counts from the rounds #1182 already saves.** The only new file is the checksum list, `plan-review.rounds.json`, in the spec folder. We didn't put each checksum inside its round, since a deleted round would take its checksum with it. We didn't choose a running count in the report, since one wrong copy would carry into every later round.
2. **A lost round makes every count in the plan unknown.** The lost file may have held the only link between two findings. The trade-off is that the maintainer may be asked about a round that held no link.
3. **A reassessment sets a new starting point.** wfctl prints the line that marks it, and the agent copies it. Earlier fixes stay in the total.
4. **One command reads the security setting.** `/plan-review` and `/speckit.tasks` used to read it with `git show`. We didn't copy the branch checks into their text, since each copy could fall behind the code.
5. **`hypothesis` is a new development dependency.** It generates the review histories for the count's tests, and users of wfctl don't install it.

### Needs a spec?

Yes. It changes what an unattended agent may do during plan review, and it adds two commands that other steps rely on.

### Moves a boundary?

Yes. wfctl now owns the count of plan corrections, which the agent used to work out itself. The record is `docs/architecture/plan-corrections-from-round-records.md`, and the maintainer accepted it.

Contexts: evidence-and-derivation, design-method

Two design records also changed, and the maintainer accepted both: `1190-plan-files-security-exception` is new and also covers testing a private answer, and `1039-plan-repeats-counted-from-report` is amended.

## Related work

- Closes #1190
- Follow-up, filed: #912, a test plan edit should make the plan review out of date
- Follow-up, filed: #1245, keep the nine live scenarios as regression tests
- Follow-up, filed: #1228, a review's scan section doesn't always match its saved round
- Follow-up, filed: #1265, three rare cases where the count costs time
- Follow-up, filed: #1175, where security details in review reports can be stored
- Builds on #1182 and #1195
