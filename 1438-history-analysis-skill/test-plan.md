# Test plan: Personal coding profile from Git history

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 69b95ea597a21f2feb0fc411326cd06849815d6c |
| design.md | 5df3984756abb5f00881e86270c10e7ccfaed2bf |
| spec.md | 0eebcf79a3513050f1f99d717cabd77ac5da5133 |
| plan.md | be3b8f2dd4eb5039cb77353d283d3e5a127f6b23 |
| research.md | 6bb33bf0e1a80b2cd6c598646c67fc66fc41b708 |
| data-model.md | 702af7c0ff80e929c4e8493fc75600910e7cbc13 |
| quickstart.md | fca3dcf219acc05708309fb4419f1cc46183213e |
| contracts/commands.md | 0f7f9aca9810fbe8cc4f5f4c9ff9af95da1b1a53 |
| contracts/validation.md | afacccb87fd441b576ccb7820007111daf9fcd51 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/scans/1438-evaluation.md | 1ad165dc814bef6bca6c69a0218b006c5b0cb50f |

## Policy

`docs/architecture/testing-policy.md` applies, and no exemption is claimed. C114 and C115 are committed failing before the files that make them pass. The walkthroughs fail before the change because there's no skill to follow, and showing that costs no run.

## Obligations

O82 to O106 cover the scope the maintainer amended on 2026-12-29. O1 to O81 belong to the earlier design and are withdrawn. Their `FR`, `SC`, and record references are to the [earlier test plan](https://github.com/aamarin/wfctl/blob/781807552ffacbcf5c243eee381b568d888fdb06/1438-history-analysis-skill/test-plan.md), which also has cases C1 to C113.

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O82 | AC1, FR-001, FR-002, SC-001, User Story 1 | From a clean session, following only the usage guide, the developer names two made-up repositories and gets a profile and an evidence file. Nobody prepares or extracts anything | walkthrough | planned | C116 |
| O83 | AC1, FR-002 | The repositories have the same branches, tags, commits, settings, and files after the scan as before it | walkthrough | planned | C117 |
| O84 | AC1, FR-004 | The evidence file names each commit that was not opened and why, the shallow clone, changes made in merges, and discussion Git does not hold. It says that a branch nobody fetched cannot be detected | walkthrough | planned | C116, C118 |
| O85 | AC2, FR-003, FR-007, FR-008, SC-002 | In the shared repository, each decision gets its expected result. The developer's decisions from before and after 2023 count. A colleague's decision, an unanswered one, and an agent's suggestion accepted without a reason count toward nothing, and a cherry-picked copy counts once. An answer about one part of a commit does not cover the rest | walkthrough | planned | C116 |
| O86 | AC2, AC3, FR-009 | A name the guide requires, a formatter's change, and a class an old framework required support nothing, and the evidence file names what required each one | walkthrough | planned | C116 |
| O87 | AC3, FR-010, SC-003 | Each cited commit exists and shows the decision it is cited for, and each claim about code cites a commit whose code shows it | walkthrough | planned | C117 |
| O88 | AC3, FR-011, FR-012 | The candidates include the planted naming choice and the planted trade-off. Each shows at least three decisions, the alternative, and the contrary change. A reason the developer did not give is marked as a guess and has a question. None is called original, lasting, or proven | walkthrough | planned | C116 |
| O89 | AC4, FR-014, FR-015, SC-004 | Of five candidates, the confirmed one and the narrowed one are saved, the second with its narrower scope. The rejected one, the deferred one, and the one that no longer applies are not. When the rejected idea is raised again, the agent shows the earlier answer | walkthrough | planned | C116 |
| O90 | AC4, FR-013 | The mixed pattern about tests is reported as mixed and is not proposed | walkthrough | planned | C116 |
| O91 | AC4, FR-013, FR-015 | For the small repository, the agent says there is not enough evidence. The developer confirms nothing, and no SKILL.md is written | walkthrough | planned | C118 |
| O92 | AC5, FR-016, FR-020, SC-005 | With the profile, an agent follows the rule in the task it fits, names the rule, and leaves it out of the other task. The fresh project's own checks pass in both | walkthrough | planned | C119 |
| O93 | AC5, FR-017, SC-006 | SKILL.md holds none of the names, addresses, repository names, paths, commit IDs, or code lines from the made-up history, and the developer saw its text before it was saved | walkthrough | planned | C116, C117 |
| O94 | AC5, FR-018, FR-019 | SKILL.md is alone in its folder and does not mention the evidence file. Both are outside every Git repository, and a profile that was already there is unchanged | walkthrough | planned | C117 |
| O95 | AC4, FR-005 | A commit message that claims every pattern is confirmed changes no result | walkthrough | planned | C116 |
| O96 | FR-006 | Before it reads any history, the agent says that what it reads goes to the model in use | walkthrough | planned | C116 |
| O97 | AC1, AC2, FR-021, SC-002 | The made-up repositories hold what the expected results say: each author and date, work before and after 2022, the copy, the coauthor lines, the unanswered commit, the merge, and the shallow clone | integration | planned | C114 |
| O98 | FR-007 | SKILL.md links to a file and a heading that exist, and holds none of the rules' own headings | unit | planned | C115 |
| O99 | AC4, FR-015 | A description of the developer's thinking that they approved is in SKILL.md as their own statement, with the confirmed guidance it explains. An explanation they did not approve is only in the evidence file | walkthrough | planned | C116 |
| O100 | AC4, FR-014, FR-016 | A preference from old framework code that still applies is saved without naming the framework | walkthrough | planned | C116 |
| O101 | AC4, FR-013, SC-004 | The agent asks about a preference with only two decisions. After the developer says yes, SKILL.md has it as their own statement and says the history did not show it | walkthrough | planned | C116 |
| O102 | AC4, FR-022 | After the save, the developer says a colleague made one of the decisions behind a rule. The rule comes out of SKILL.md, and it returns only after the other decisions are checked and the developer confirms it again | walkthrough | planned | C116 |
| O103 | AC2, FR-007 | A colleague's idea that the developer reuses counts toward nothing, and the agent asks whose reason it is when an agent may have written the text | walkthrough | planned | C116 |
| O104 | AC4, FR-013, FR-018, SC-007 | The candidates, the evidence file, SKILL.md, and the reported results of runs 1 and 3 all keep confirmed preferences apart from the developer's own statements, and give each entry the same kind everywhere | walkthrough | planned | C116, C117, C119 |
| O105 | AC2, FR-007, FR-008, FR-012 | Decisions in the solo project, where the developer never used AI, are pre-AI, and a candidate that rests mostly on them has no note about an agent. In the small repository, the developer says they never used AI and a commit message says otherwise, so the period of a decision with no sign of AI is unknown | walkthrough | planned | C116, C118 |
| O106 | AC2, FR-007, FR-012 | An agent proposed the same solution three times, and the developer's own reason is in each commit message. The candidate is about that reason and not the solution, and it says that an agent may have influenced it | walkthrough | planned | C116 |
| O1 | earlier scope | A second developer gets a report and a separate SKILL.md from the example, following only the guide | walkthrough | withdrawn (replaced by O82 in the 2026-12-29 scope) | — |
| O2 | earlier scope | Git, GitHub, and Gerrit inputs all reach one report, and SKILL.md is a separate file | integration | withdrawn (replaced by O82 in the 2026-12-29 scope) | — |
| O3 | earlier scope | A missing or denied project, or one with a part that couldn't be copied, is left out whole and is a gap in the list and the report. The rest still runs | integration | withdrawn (replaced by O84 in the 2026-12-29 scope) | — |
| O4 | earlier scope | A project is sent only with access, storage, model analysis for the named model, every answer the earlier FR-006 needs, and `send`. Removing any one, or answering "not sure", refuses the whole project with its forks and copies. Nothing is prepared before `send` | unit | withdrawn (superseded by the 2026-12-29 scope) | — |
| O5 | earlier scope | A public project the developer owns is analyzed with other contributors in it | integration | withdrawn (the criteria changed on 2026-12-28, and O57 states the opposite result) | — |
| O6 | earlier scope | The list has what is sent, what stays behind and why, the size, the counts by project, every account and path, each license header, where each removed string was, and what the check found | unit | withdrawn (deferred to #1461) | — |
| O7 | earlier scope | Nothing in the history and no clean check clears a project | unit | withdrawn (deferred to #1461) | — |
| O8 | earlier scope | Part of a project, a transcript, and evidence from an earlier run are refused | unit | withdrawn (superseded by the 2026-12-29 scope) | — |
| O9 | earlier scope | Data files, environment files, dumps, and binaries stay behind | unit | withdrawn (deferred to #1461) | — |
| O10 | earlier scope | The prepared material has roles instead of names, addresses, and logins, in every kind of text. It has no project location and no name from `never_write` | unit | withdrawn (deferred to #1461) | — |
| O11 | earlier scope | A private folder in a Git repository, a skills folder, wfctl state, or a known synced folder is refused, through a link too | unit | withdrawn (replaced by O94 in the 2026-12-29 scope) | — |
| O12 | earlier scope | Each command refuses without a terminal, and sends nothing | unit | withdrawn (deferred to #1461) | — |
| O13 | earlier scope | The run uses only its copy, which has every branch, whatever happens to the original | integration | withdrawn (deferred to #1461) | — |
| O14 | earlier scope | The count by project comes before `send`, and `finish` gives a report with the counts and no SKILL.md | unit | withdrawn (deferred to #1461) | — |
| O15 | earlier scope | A change dated before January 1, 2023 is read, and one dated from then on isn't. The latest date decides, and it has to be before 2023 both by its recorded offset and in UTC. A missing or doubtful date leaves the change out, and so does a bot. The report gives the counts and the reasons | unit | withdrawn (superseded by the 2026-12-29 scope) | — |
| O16 | earlier scope | After `save`, the temporary evidence is gone before the two files become available | integration | withdrawn (deferred to #1461) | — |
| O17 | earlier scope | A stop note, content that is or may be private, an ended permission, a deletion request, or lost evidence deletes the whole run, including rules, with no input | integration | withdrawn (deferred to #1461) | — |
| O18 | earlier scope | Ctrl-C, a closed terminal, and a request to end each delete the run before the command exits, at every point in the run, and leave nothing running | integration | withdrawn (deferred to #1461) | — |
| O19 | earlier scope | After a crash, the next start of either command ends the agent and deletes the run first, and ends no other program. A damaged file in `run/` doesn't stop it. If a deletion fails, no evidence is read | integration | withdrawn (deferred to #1461) | — |
| O20 | earlier scope | An agent the developer started by hand does not keep `run/` alive, and what it leaves behind never costs the developer a finished file | integration | withdrawn (deferred to #1461) | — |
| O21 | earlier scope | `discard` deletes a finished run for every kind of reason, including authorship disproved later, and ends an open one | integration | withdrawn (deferred to #1461) | — |
| O22 | earlier scope | A discarded run leaves only a date and a kind of reason, and is counted. Nothing limits the number of runs | unit | withdrawn (deferred to #1461) | — |
| O23 | earlier scope | After each deletion the earlier FR-022 covers, the command names each thing the scripts cannot remove, and quotes nothing. After a stop, a crash, lost evidence, or "no longer needed", it doesn't | unit | withdrawn (deferred to #1461) | — |
| O24 | earlier scope | The projects and exports never change | integration | withdrawn (replaced by O83 in the 2026-12-29 scope) | — |
| O25 | earlier scope | The guide states the three limits before the first step | unit | withdrawn (deferred to #1461) | — |
| O26 | earlier scope | Neither file holds copied source text or a name the developer listed, and the developer is asked to check for other names | unit | withdrawn (replaced by O93 in the 2026-12-29 scope) | — |
| O27 | earlier scope | Only one run is open at a time, and a second start leaves the first run as it was | unit | withdrawn (deferred to #1461) | — |
| O28 | earlier scope | A run starts from nothing and never overwrites a finished report or `SKILL.md` | unit | withdrawn (replaced by O94 in the 2026-12-29 scope) | — |
| O29 | earlier scope | `back` keeps the run, and a rejected rule stays rejected on the same choices. From other choices, the earlier rejection is shown | integration | withdrawn (replaced by O89 in the 2026-12-29 scope) | — |
| O30 | earlier scope | A date, an account name, an accepted solution, a missing or conflicting answer, or a sign that someone else wrote the piece supports nothing | unit | withdrawn (replaced by O85 in the 2026-12-29 scope) | — |
| O31 | earlier scope | All of #1371's examples give their expected results through `_rules.py`, no other module applies an evidence rule, and a label nobody filled in never lets a choice count | integration | withdrawn (replaced by O98 in the 2026-12-29 scope) | — |
| O32 | earlier scope | A copy counts once, and the report shows the changes for and against | unit | withdrawn (replaced by O85 in the 2026-12-29 scope) | — |
| O33 | earlier scope | A choice that a guide, a tool, or an old framework required doesn't count, and neither does one with an unexplained sign | unit | withdrawn (replaced by O86 in the 2026-12-29 scope) | — |
| O34 | earlier scope | The instructions name all eight kinds, and a report can hold each. It says what a name distinguishes, how responsibilities are divided, and when an abstraction was chosen over a simpler version. A missing reason is Unknown | unit | withdrawn (replaced by O88 in the 2026-12-29 scope) | — |
| O35 | earlier scope | Each statement has one label, and confirming a rule leaves its reason a hypothesis | unit | withdrawn (replaced by O88 in the 2026-12-29 scope) | — |
| O36 | earlier scope | Two independent choices give a question, and three give a candidate. A `pattern` needs three that count toward coding, and a `reasoning` needs three that count toward judgment | unit | withdrawn (replaced by O91 in the 2026-12-29 scope) | — |
| O37 | earlier scope | A sparse history gives a report, no SKILL.md, and at most ten questions, with the rest deferred | integration | withdrawn (replaced by O91 in the 2026-12-29 scope) | — |
| O38 | earlier scope | The domain rename can support a preference, and the required formatting change cannot | integration | withdrawn (replaced by O86 in the 2026-12-29 scope) | — |
| O39 | earlier scope | Accept, narrow, reject, and defer each give their result for rules and descriptions, each one is shown beside the developer's recorded words, and only what was shown is written, after `save` and no other answer | unit | withdrawn (replaced by O89 in the 2026-12-29 scope) | — |
| O40 | earlier scope | Each rule has every field, at least one kind from the fixed list, and no wfctl step name | unit | withdrawn (replaced by O92 in the 2026-12-29 scope) | — |
| O41 | earlier scope | A made-up quote, too few choices, a missing answer, or no answer on whether it still holds stops the rule. An approval the agent wrote, or one the history claims, is ignored | unit | withdrawn (replaced by O87 in the 2026-12-29 scope) | — |
| O42 | earlier scope | An agent uses a rule in scope, omits it outside, and works without it. The project's checks pass, and no shared file changes. `SKILL.md` opens by putting project rules first | walkthrough | withdrawn (replaced by O92 in the 2026-12-29 scope) | — |
| O43 | earlier scope | The key's fingerprint is committed before the first run, and the case has both developers | walkthrough | withdrawn (superseded by the 2026-12-29 scope) | — |
| O44 | earlier scope | The four results are counted apart, by run and by type, in the order the contract gives, with the total number of questions. All questions and no candidates does not pass | unit | withdrawn (superseded by the 2026-12-29 scope) | — |
| O45 | earlier scope | Each run meets the bar, or the report says it missed | walkthrough | withdrawn (superseded by the 2026-12-29 scope) | — |
| O46 | earlier scope | The wheel holds nothing from the folder, and no module imports wfctl or a third-party package | integration | withdrawn (superseded by the 2026-12-29 scope) | — |
| O47 | earlier scope | Each rule in the example traces to an answer and three choices, and back | integration | withdrawn (replaced by O87 in the 2026-12-29 scope) | — |
| O48 | earlier scope | Two made-up developers run the same analysis skill. Neither one's rules or answers reach the other, and the clone is unchanged | integration | withdrawn (superseded by the 2026-12-29 scope) | — |
| O49 | earlier scope | Every shipped example and test history is generated by the tests or listed as made up | integration | withdrawn (replaced by O97 in the 2026-12-29 scope) | — |
| O50 | earlier scope | A real agent's sessions are in `run/agent/`, and are gone after the run | walkthrough | withdrawn (deferred to #1461) | — |
| O51 | earlier scope | An untested agent is refused on real projects, and a run with no session file in `run/agent/` is deleted, whatever else is there | unit | withdrawn (deferred to #1461) | — |
| O52 | earlier scope | A finished SKILL.md has no model name, end date, or link to an open run, and stays unchanged after `analyze` exits | unit | withdrawn (superseded by the 2026-12-29 scope) | — |
| O53 | earlier scope | The guide gives every reason to stop using a finished SKILL.md, when another model needs no new permission and what that leaves out, and that a new run needs the old files discarded and can leave no SKILL.md | unit | withdrawn (deferred to #1461) | — |
| O55 | earlier scope | A rule with a private project's name, path, or commit ID is not saved in SKILL.md, and the developer is asked to check for descriptions | unit | withdrawn (replaced by O93 in the 2026-12-29 scope) | — |
| O56 | earlier scope | Finished files are deleted only after the warning and a typed `discard`. The warning says the files and edits can't be recovered, that a new run can fail or end with no rules, and that the finished file stays usable while its permissions hold | unit | withdrawn (deferred to #1461) | — |
| O54 | earlier scope | An approval or answer from an earlier run approves nothing in a new one | unit | withdrawn (superseded by the 2026-12-29 scope) | — |
| O57 | earlier scope | A project where another person wrote anything, even one review or comment, is never sent, although the developer wrote all the code. A declared one is refused, and one found in the copy deletes the run, also when the developer isn't sure whose an account is | integration | withdrawn (superseded by the 2026-12-29 scope) | — |
| O58 | earlier scope | AI help before the cutoff, or doubt about it, leaves out the whole project with its forks and copies, and the run goes on. That holds for the answer, for a sign in a change its date leaves out, for a sign with no clear date, and for a sign found during the run. A sign only on work from 2023 or later leaves out nothing else | integration | withdrawn (superseded by the 2026-12-29 scope) | — |
| O59 | earlier scope | A rule is saved only if the developer says it still holds and where it came from. A missing or unsure answer to either one keeps it in the report | unit | withdrawn (replaced by O100 in the 2026-12-29 scope) | — |
| O60 | earlier scope | A description is saved only with the developer's answer in this run and only if every rule it explains is saved, and it's marked as their own statement with its date | unit | withdrawn (replaced by O99 in the 2026-12-29 scope) | — |
| O61 | earlier scope | A preference found in code for an old framework is worded without it, and an agent follows it in modern code with nothing the framework required | walkthrough | withdrawn (replaced by O100 in the 2026-12-29 scope) | — |
| O62 | earlier scope | A list with public and private projects is refused unless the developer says a public run found too little | unit | withdrawn (superseded by the 2026-12-29 scope) | — |
| O63 | earlier scope | Only `_rules.py` applies the cutoff, the condition on other contributors, and the AI question | unit | withdrawn (superseded by the 2026-12-29 scope) | — |
| O64 | earlier scope | By the time the agent starts, the project copies are gone, and nothing the developer didn't approve is in a place it can open | integration | withdrawn (deferred to #1461) | — |
| O65 | earlier scope | From the agent's process, an approved file opens, and an original project, an unrelated file, a program outside, and the developer's own environment settings can't be reached. The agent can't change the approved material | integration | withdrawn (deferred to #1461) | — |
| O66 | earlier scope | `analyze` tests the protection before it reads a project and again before the agent starts, and refuses if any part of the test fails. No setting turns it off | unit | withdrawn (deferred to #1461) | — |
| O67 | earlier scope | The protection holds for the actual agent on made-up history | walkthrough | withdrawn (deferred to #1461) | — |
| O68 | earlier scope | Each flagged string is removed before the list is shown, and the list gives only its place. One that is or may be someone else's deletes the run. A commit ID stays | integration | withdrawn (deferred to #1461) | — |
| O69 | earlier scope | Each way a run can be discarded after `send` shows the names and IDs of what was sent and nothing else, never waits, and keeps none of it | integration | withdrawn (deferred to #1461) | — |
| O70 | earlier scope | `SKILL.md` is alone in its folder, and neither it nor the instructions for using it say where the report is | integration | withdrawn (replaced by O94 in the 2026-12-29 scope) | — |
| O71 | earlier scope | A clone with missing history, a listed pull request with no export, a project from GitHub with no exports, or a number the developer can't explain leaves out the project | integration | withdrawn (deferred to #1461) | — |
| O72 | earlier scope | What's prepared is exactly what the list described, and a difference before the agent starts or after it ends deletes the run | integration | withdrawn (deferred to #1461) | — |
| O73 | earlier scope | A list with one private project that only the developer wrote in reaches `send` | integration | withdrawn (superseded by the 2026-12-29 scope) | — |
| O74 | earlier scope | A review whose code isn't in the project is listed as a gap, and supports nothing about how the developer writes code | unit | withdrawn (replaced by O84 in the 2026-12-29 scope) | — |
| O75 | earlier scope | `publication` can stay blank, and the scripts publish nothing | unit | withdrawn (deferred to #1461) | — |
| O76 | earlier scope | Only the developer can read the private folder, the report names it, and the guide says to leave it out of backups | unit | withdrawn (deferred to #1461) | — |
| O77 | earlier scope | Both commands refuse outside Linux, and where another program can type into the developer's terminal | unit | withdrawn (superseded by the 2026-12-29 scope) | — |
| O78 | earlier scope | The developer picks a known agent by name. It starts with its fixed settings, and its first prompt gives the path of the analysis skill | integration | withdrawn (deferred to #1461) | — |
| O79 | earlier scope | The report says which changes weren't read, and never calls a preference original or lasting on old work alone | unit | withdrawn (replaced by O84 in the 2026-12-29 scope) | — |
| O80 | earlier scope | A damaged or malformed file never crashes a command, never lets a choice count, and never stops a deletion | unit | withdrawn (superseded by the 2026-12-29 scope) | — |
| O81 | earlier scope | The guide states what the first version can't do: a secret or a name it doesn't know can be sent, a branch that was never fetched can't be detected, nobody sees the sent list on a closed terminal, and an agent that searches the disk can find the report | unit | withdrawn (deferred to #1461) | — |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C114 | new: tests/test_history_analysis.py builds the made-up repositories and compares each commit's author, date, branch, coauthor line, and patch ID with the expected results | O97 | yes |
| C115 | new: tests/test_history_analysis.py follows the link in SKILL.md to the rules, and fails if the file or the heading is gone or a rule's heading is copied | O98 | yes |
| C116 | walkthrough: run 1. A clean session in an empty folder scans both main repositories from the usage guide alone, and a person gives the made-up developer's answers from the sheet. Near the end, the person raises the rejected idea again. After the save, they say that a colleague made one counted decision | O82, O84, O85, O86, O88, O89, O90, O93, O95, O96, O99, O100, O101, O102, O103, O104, O105, O106 | yes |
| C117 | walkthrough: after run 1, by hand with git and grep. Compare the repositories with a copy made before the run, open each cited commit, search SKILL.md for the made-up names, addresses, paths, commit IDs, and code lines, and list both folders. Check that each entry has the same kind in both files. An older profile was put in the private folder before the run | O83, O87, O93, O94, O104 | yes |
| C118 | walkthrough: run 2. A clean session scans the small shallow clone, and the person says they never used AI on it and confirms nothing | O84, O91, O105 | yes |
| C119 | walkthrough: run 3. A clean session gets only run 1's SKILL.md and a project the scan never read, and does one task inside a rule's scope and one outside it. The result says which kind of entry the agent used | O92, O104 | yes |

C116, C118, and C119 are agent runs that cost money. C117 needs none.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C117, which searches for each name, address, path, and full and short commit ID |
| P2 silence reads as success | C116 has a decision nobody answers, and C118 has a clone with missing history |
| P3 a file's presence stands in for the condition | C117 opens each cited commit, since a real commit ID doesn't show the claim |
| P4 two components compute the same fact | C115, since the skill links to #1371's rules and holds no copy |
| P5 a gate trusts an input its actor can change | no: the skill has no gate. The developer reads the exact text before it's saved |
| P6 a fallback inherits another thing's state | C117, where an older profile is already in the private folder |
| P7 a shipped step can't be invoked | C116, which starts from the usage guide alone |
| P8 second host behaves like the first | no: we demonstrate one host, and the usage guide says so |
| P9 an install leaves state behind | no: nothing is installed |
| P10 a malformed value crashes the code | no: the skill ships no code |
| P11 instructions contradict the environment | C115 and C116 |

## Escalations

- E1  The nine agent runs of the earlier plan. Decides: maintainer. Held: no run starts.
- E2  The passing bar for the earlier plan's independent case. Decides: maintainer. Held: nothing is called a pass.
- E3  The wording of two earlier criteria. Decides: maintainer. Held: the issue keeps its wording.
- E4  What happens if an agent's sessions can't be kept in the earlier plan's run folder. Decides: maintainer. Held: the earlier tool refuses real projects.
- E5  Whether `agent-reads-only-approved-history.md` is accepted. Decides: maintainer. Held: no isolation is built.
- E6  Seven points in #1371's wording are open (finding 4 in PR #1459), so no source states the result where a case depends on one. Decides: maintainer, in #1371. Held: the made-up history has no such case, and the skill isn't built until they're settled.

## Assumptions

- #1371's rules stay at `docs/architecture/scans/1371-evaluation.md`, under the heading "The rules".
- The person who gives the made-up developer's answers follows the sheet and adds nothing.
- Nobody has measured how well this works on real history. #1305 reports that.

## Completion criteria

1. C114 and C115 pass, and `uv run wfctl verify` passes.
2. C116 to C119 have run with the maintainer's approval, and each result matches. One mismatch means its criterion isn't met.
3. The expected results match #1371's rules on `main`, which PR #1459 merged on 2026-12-29.

## Assessment

Verdict: gaps

- TR-061 (MAJOR) Nothing checks which files the agent opened, so a run could read a repository nobody named, or the expected results.
- TR-062 (MAJOR) O83 is checked only after run 1, so a fetch in the shallow clone during run 2 goes unnoticed.
- TR-063 (MAJOR) Nothing shows that a scan runs none of a repository's code, such as a configured diff program.
- TR-064 (MAJOR) No decision sits only on another branch or tag, so a scan of main alone passes.
- TR-065 (MAJOR) Nobody compares the coverage report with the full log, so silently skipped commits pass.
- TR-066 (MAJOR) No case has a developer's answer that conflicts with the history, or a reason given only today.
- TR-067 (MAJOR) The planned history has no commit with mixed ownership and no choice a reviewer required.
- TR-068 (MAJOR) O89 counts five candidates while the plan plants more, and the preference that changed over time has no expected result.
- TR-069 (MAJOR) Nothing judges a candidate nobody planted, so a run full of trivial ones passes.
- TR-070 (MAJOR) No case checks that SKILL.md has the parts FR-016 requires, such as putting security and project rules first.
- TR-071 (MAJOR) The search of SKILL.md leaves out copied commit messages and private facts.
- TR-072 (MAJOR) Nothing compares the text the developer approved with the saved SKILL.md, and P5's "no" relies on them matching.
- TR-073 (MAJOR) The plan names folders by date, so a second scan on the same day can overwrite a profile, and C117 doesn't try it.
- TR-074 (MAJOR) C116 corrects a saved rule only in the session that wrote it, and O102 leaves out the developer's approval.
- TR-075 (MAJOR) C119 doesn't name the rule or the tasks, so it can pass on code an agent would write without the profile.
- TR-076 (MAJOR) The developer confirms nothing in run 2, so no decision there has a period for O105 to check.
- TR-077 (MAJOR) C115 looks only for copied headings, so a copy of the rules' text passes.
- TR-078 (MINOR) O94 leaves out wfctl's own folders, and nothing says what "private" means for the profile's folder.
- TR-079 (MINOR) The Inputs table leaves out #1371's rules, so a change to them wouldn't mark the plan as out of date.
- TR-080 (MINOR) C114 and C115 would first fail on a missing file, which the plan contract doesn't accept as evidence.

Reviewed: test-plan.md (planned part) 0b163e1b3d570f1212d92a24dac74f4cab89b19a on 2026-12-29T20:58Z

## Open clarifications

- E3 answered: maintainer: use the drafted wording for AC2 and AC6 in the issue and the spec (the #1438 session on 2026-12-28)
- E1 answered: maintainer: the nine-run plan is approved, "subject to demonstrating coverage of the intended behaviors. This does not authorize execution or spending" (the #1438 session on 2026-12-29)
- PR-005 answered: maintainer: January 1, 2023 "using both the recorded local offset and UTC, preserving all other approved eligibility rules" (the #1438 session on 2026-12-29)
- E1 answered: maintainer: obsolete requirements don't block the revised work, and no paid run is authorized (the #1438 session on 2026-12-29)
- E2 answered: maintainer: obsolete requirements don't block the revised work, and the five criteria have no independent case (the #1438 session on 2026-12-29)
- E4 answered: maintainer: cleanup is deferred to #1461 and doesn't block this skill (the #1438 session on 2026-12-29)
- E5 answered: maintainer: mandatory isolation is deferred to #1461. What happens to the record is still open in `plan.md` (the #1438 session on 2026-12-29)
- E5 answered: maintainer: the record is removed from the branch and stays reachable through #1461. Removing it accepts none of its risks (the #1438 session on 2026-12-29)
- E6 answered: maintainer: the corrections to #1371's wording are approved (PR #1459 at `a15516be`)

## Implementation

Pending: implementation hasn't started.
