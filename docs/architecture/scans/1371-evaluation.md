# Evaluation scan for #1371

#1304's procedure for collecting evidence of how a developer makes decisions had four problems that could keep private content or credit someone else's work to the developer. This issue corrected the procedure for #1305's first evaluation, using made-up examples only. The rows below are the issue's acceptance criteria, in order. They were agreed before the last correction and its check.

## Session 2026-12-29

- Verdict: satisfied
- Scope: steps 1 to 8 in `1304-evaluation.md`, the script and tests that repeat them on labels, and an independent check of the text, all at `ba5eee4a`.
- Detail: the script is `1371-evidence-rules/evidence_rules.py`, and its tests are in `tests/test_evidence_rules.py`. Both changed after `ba5eee4a` to fix what the reviews found (finding 5). In steps 1 to 8, only two lines in step 8 changed, about what was sent to a model (finding 7).

**The corrected procedure passed its independent check, and the maintainer approved it for #1305's first evaluation.** #1305 still must not read, list, or count any real history. That waits for the two open points in finding 4, for #1438's skill, and for the maintainer's approval of #1305's analysis.

### Coverage

| Row | What was checked | Evidence | Status |
| --- | --- | --- | --- |
| 1 | Only the developer's own complete projects are read, with no other person's writing and no AI help before 2023 | A test of every combination of a source's labels, and the independent check | Clear |
| 2 | Private content that nobody permitted is deleted when it's found, with everything else from the run | Examples 1a and 1b, and a test of the table in step 8 | Clear |
| 3 | Temporary evidence is deleted when a run finishes, and the next start does it after a crash | Tests on labels. #1305's rehearsal tests it on made-up files | Clear |
| 4 | A project that another person wrote in isn't read | Examples 2a and 2b | Clear |
| 5 | Work counts only if nothing says that someone else wrote it | A test of the table in step 3, and the independent check | Clear |
| 6 | Only work from before January 1, 2023 counts, and any AI help before then leaves out the project | Examples 4a to 4c, tests of help found before, during, and after a run, and the seven statements | Clear |
| 7 | A choice found not to count after the run deletes the report and the skill | A test that learns the same thing before and after the run ends | Clear |
| 8 | The skill holds only what the developer approved for any model, with no other person, client, or employer in it | The independent check. No test covers this wording | Clear |
| 9 | A coding claim needs the code itself, and losing the code discards the run | The test example where the message shows the choice and the code doesn't, and examples 3a and 3b for the loss | Clear |
| 10 | Nothing counts after a permission is withdrawn | Example 1b, and the second of the seven statements over every order of events. Examples 4a to 4c agree, but already give No before the withdrawal | Clear |
| 11 | The four rules give the listed results together | Examples 5 to 10, and the seven statements over every combination of the inputs | Clear |
| 12 | The check can fail | The draft's rules give the four wrong results, and turning off any one rule fails a test | Clear |
| 13 | Nothing that worked before broke, apart from what the maintainer gave up | #1304's results table and its six earlier problems, written again as tests | Clear |
| 14 | The text gives these results, not only the script | The independent check (finding 1) | Clear |
| 15 | The first evaluation's rules stay apart from the skill's long-term goal | "What the first evaluation leaves out" in `1304-evaluation.md` | Clear |
| 16 | The safeguards, what they can't detect, and the risks left are listed | "What protects private content before a model reads it" in `1304-evaluation.md` | Clear |
| 17 | Known limits 13 to 22 each have a decision and a reason | The table in "Known limits for #1305 to evaluate". None of the ten applies to the first evaluation | Clear |
| 18 | No real history was listed, counted, or read | The inputs below | Clear |
| 19 | The maintainer approved the procedure for the first evaluation | [The approval of `ba5eee4a`](https://github.com/aamarin/wfctl/issues/1371#issuecomment-8169843671) on 2026-12-29, recorded on #1371 in the maintainer's words. The two lines that changed in step 8 follow the maintainer's later decision, which #1371 records under "What was sent to a model" | Clear |

### Findings

#### 1. The seventh independent check passed

An agent that didn't write the rules worked out 56 cases from the text alone. Its main result matched the expected one in 55 of them. In the other case, a client's name found in the skill after the run, it gave two safe readings, and the expected result is one of them (finding 3). It then wrote 15 cases of its own. It found no broken requirement and no unclear rule that could cause harm, and it judged the seven problems from the check before it resolved. The six earlier checks each found problems that blocked the issue.

The check has three limits:

1. It wasn't fully blind. The agent could see recent commit subjects and the maintainer's decisions about AI and names, although it reports working from the text.
2. It covered the changed rules, how they work with the rest, and earlier cases. It didn't review the whole text again.
3. The checker is an AI, and one agent wrote the rules, the cases, and the expected results.

The maintainer read the result and decided that this version needs no further check.

#### 2. Asking about AI once replaced several rules

The check before this one found four unclear rules. Three came from asking about AI one piece of work at a time, although any AI help before the cutoff already left out the whole project. The developer now answers once for each project, and "not sure" leaves it out. We didn't add a rule for each case instead, because earlier corrections of that kind kept introducing new problems.

#### 3. Some limits remain, and none blocks

The checker reported 13 unclear rules where every reading is safe, and four optional or intended points. The maintainer accepted them on 2026-12-29, and the wording stays as it was checked. These four matter most to #1305 and #1438:

1. **A name found in the skill after the run.** Step 8 says that the skill names no other person, client, or employer, but its table doesn't say whether finding one deletes both files. Deleting both is the safer choice.
2. **A commit the developer wrote only part of.** Nobody asks who wrote the rest, so the run depends on the developer's answers in step 1.
3. **A later message about earlier AI help.** A script leaves out changes from 2023 or later before a model reads them. If one of them says that Copilot wrote something in 2022, the run may miss it. If the developer also answered wrongly in step 1, that work could count as theirs. Known limits 28 and 29 each cover part of this.
4. **A sentence the developer offers about an employer.** It stays out of the skill and the report, but the text doesn't say whether it also ends the run.

The code review found one more after that. **A bundled library's license header** can be read as another person's content on step 1's list, which discards the run, or as published code that was copied in, which leaves out only that piece. Both readings are safe, but the first can cost a whole run. The maintainer was told about this one on 2026-12-29, and kept the steps as approved.

#### 4. Two points are still open

The maintainer kept both as prerequisites for using real history:

1. **Private content could reach a model before anyone recognizes it.** The maintainer acknowledged this risk on 2026-12-28 and hasn't accepted it for a real history. The security review added two related risks, which are risks 4 and 5 in `1304-evaluation.md`.
2. **Nobody has rehearsed the preparation, the isolated environment, or the deletion on files.** That includes whether an agent's session records can be kept in the run's folder and deleted with it. #1305 has to show all of it on made-up projects before a run can start. Nobody has shown that existing tools can delete a run automatically, and it stays required.

#### 5. The reviews changed the script and the list of risks

Two security reviewers read the change on 2026-12-29. The script had two gaps, and both are fixed:

1. **A project's forks still counted after AI help was found in it.** Steps 1 and 6 leave them out together, so every source now has a label that links a project to its forks and copies.
2. **A caller could forget an earlier run or a failed deletion.** The script then went on as if nothing was left on the machine. Both now have to be given.

They also found four ways that following these steps could expose something the steps don't prevent. The maintainer kept the steps as approved on 2026-12-29 and first made all four acceptance criteria of #1438. Later that day, they narrowed #1438 to analyzing prepared material, so the four are now settled like this:

| Gap | In `1304-evaluation.md` | Where it stands |
| --- | --- | --- |
| The agent can open something the developer didn't approve | Risk 4 | An acceptance criterion of #1305, tested in its rehearsal |
| The developer's own password or key reaches the model | Risk 5 | An acceptance criterion of #1305, tested in its rehearsal |
| A discarded run doesn't show what was sent | Known limit 30 | Not required anymore. Everything supplied is assumed to have reached the model |
| The report is beside the skill | Known limit 31 | An acceptance criterion of #1438 |

None of the three criteria has been met yet.

The code review then found four more places where the script had a fact and ignored it: an AI sign on one change, a choice reported as wrong during a run, a failed deletion reported as text, and contributions that contradict each other. Each one is fixed, with a test that failed first. The review also found rules that no test covered, and references to steps that had changed. In all of these, the approved text was right.

A second security review found that the script still ignored a failed deletion in some cases. For example, if a run was already discarded and a later deletion failed, the script said that everything was deleted and let a new run start. Two earlier fixes had made the caller say how a deletion went, but neither checked what the script did with the answer. The maintainer approved one rework on 2026-12-29. A single function now holds the rule, and every call that reports a deletion asks it first. New tests report a failure in every state of a run and in every order of up to three events. The approved text was right here too.

The script can't see two related problems, so its notes tell the caller what to do. One is a failed deletion while projects are being copied. The other is a failed deletion from an earlier run that's found after a new one has started. All four reviewers in the last round found the second note incomplete, because following it could let a third run start too early. It now says to hold every new run until the earlier evidence is gone.

Nothing calls the script yet. Finding 8 lists what a caller has to handle.

#### 6. Two fixes were committed together with their tests

The testing policy asks for a failing test to be committed before the code that makes it pass. Two of the security fixes put both in one commit. The maintainer accepted this on 2026-12-29 for these two commits only, and it isn't a general exception to the policy.

We ran each commit's tests again with its fix taken out:

| Commit | What it fixes | Without the fix | With the fix |
| --- | --- | --- | --- |
| `e0ac5d2a` | A project's forks still counted after AI help was found in it | 5 of 99 tests fail | All 99 pass |
| `ee6778a7` | A caller could forget an earlier run or a failed deletion | 4 of 103 tests fail | All 103 pass |

For `e0ac5d2a`, we put the old rules back and kept the new `family` label, since its tests can't run without it. For `ee6778a7`, we used the script from the commit before it. Every later fix to the script's rules has its failing test in an earlier commit.

#### 7. What was sent is assumed, not tracked

On 2026-12-29, the maintainer decided that once analysis begins, everything supplied is assumed to have reached the authorized model. The developer states this before it begins. Nothing tracks, logs, reconstructs, or displays what was sent.

Two lines in step 8 and known limits 12 and 30 said otherwise, so they changed to match. The line kept about a discarded run now has only the date and the kind of reason. No rule about evidence, attribution, permission, or deletion changed. The seventh independent check read the old wording.

#### 8. Each open finding has an owner

#1305 prepares the evidence, isolates the agent, removes secrets, keeps the session records in the run's folder, and deletes the run. #1438's skill analyzes prepared, authorized material. The last reviews of the script left these findings, and none breaks a requirement today:

| Finding | Owner |
| --- | --- |
| No other run may start until a failed deletion has worked, including one found while projects are being copied or while another run is open | #1305 |
| Reporting a cleanup while the run is still open changes nothing, so the caller has to use `discard` | #1305 |
| An event that deletes nothing has to be reported with `deleted=True`, since `False` means that a deletion failed | Whichever issue calls `discard` |
| An AI commit from 2022 that was merged in 2023 has to be reported for the whole project, not only the change | #1305 while preparing, and #1438 for a sign that turns up during the analysis |
| `made_without_ai` checks one choice, so a sign on another choice from the project has to be reported with `ai_help_found` | #1438 |
| `not_specified` beside `proposed` is accepted, although the two contradict each other | #1438 |
| No test covers the recorded reason for a discard, `clean_up` on a finished run, or a new run after a finished one | #1305 |
| No test covers a left-out project after the run finishes, or a project that isn't on the list in a choice that wouldn't count | #1438 |

These matter only if the issue uses the script. One that applies the rules another way has to get the same results.

### Inputs

No real history was listed, counted, or read as evidence, in any repository. The work used:

1. #1304's report, and issues #1302, #1304, #1305, #1371, and #1438.
2. The maintainer's decisions in the working sessions of 2026-12-28 and 2026-12-29.
3. Made-up labels in the script and its tests, and made-up cases in the independent checks.
4. The public pages about ChatGPT and Copilot that step 6 links to.

Git and GitHub were used on this repository only to do and publish this work.
