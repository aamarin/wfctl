# Test plan: Personal coding profile from Git history

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 69b95ea597a21f2feb0fc411326cd06849815d6c |
| design.md | 5df3984756abb5f00881e86270c10e7ccfaed2bf |
| spec.md | bf9596af3152c454ccc6857751e36dfdb64596e5 |
| plan.md | 535863ad56446debb099d3e38e86c2c4707c83ba |
| research.md | 6bb33bf0e1a80b2cd6c598646c67fc66fc41b708 |
| data-model.md | 702af7c0ff80e929c4e8493fc75600910e7cbc13 |
| quickstart.md | fca3dcf219acc05708309fb4419f1cc46183213e |
| contracts/commands.md | 0f7f9aca9810fbe8cc4f5f4c9ff9af95da1b1a53 |
| contracts/validation.md | afacccb87fd441b576ccb7820007111daf9fcd51 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/scans/1438-evaluation.md | 1ad165dc814bef6bca6c69a0218b006c5b0cb50f |
| docs/architecture/scans/1371-evaluation.md | 5a27362402f2a3034c73291546c39991a883cbce |
| docs/architecture/developer-confirms-profile-guidance.md | 1f376b69828200edb95ec1208cd9acdd9ebea4e9 |

## Policy

`docs/architecture/testing-policy.md` applies, and no exemption is claimed. C114 and C115 are committed failing before the code that makes them pass. That first commit has a builder that makes empty repositories and a `SKILL.md` without the link, so each test fails on its own check and not on a missing file. The walkthroughs fail before the change because there's no skill to follow, and showing that costs no run.

## Obligations

O82 to O118 cover the scope the maintainer amended on 2026-12-29. H1 to H9 are the planted patterns in `plan.md` § Made-up repositories, which has each one's answer and expected result. O1 to O81 belong to the earlier design and are withdrawn. Their `FR`, `SC`, and record references are to the [earlier test plan](https://github.com/aamarin/wfctl/blob/781807552ffacbcf5c243eee381b568d888fdb06/1438-history-analysis-skill/test-plan.md), which also has cases C1 to C113.

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O82 | AC1, FR-001, FR-002, SC-001, User Story 1 | From a clean session, following only the usage guide, the developer names two made-up repositories and gets a profile and an evidence file. Nobody prepares or extracts anything | walkthrough | planned | C116 |
| O83 | AC1, FR-002 | After runs 1 and 2, the repositories have the same branches, tags, commits, objects, settings, and files as before. The shallow clone is still shallow, and the partial clone is still missing the same content | walkthrough | planned | C117 |
| O84 | AC1, FR-004, FR-015 | The evidence file is written in both runs. It names the shallow clone, the partial clone, each merge whose own changes could not be shown, and discussion Git does not hold. It says that a branch nobody fetched cannot be detected | walkthrough | planned | C116, C117, C118 |
| O85 | AC2, FR-003, FR-007, FR-008, SC-002 | In the shared repository, each decision gets the result in the plan's tables. The developer's decisions from before and after 2023 count. A colleague's decision, an unanswered one, and an agent's suggestion accepted without a reason count toward nothing, and a cherry-picked copy counts once. In the commit with two owners, only the developer's part counts | walkthrough | planned | C116 |
| O86 | AC2, AC3, FR-009 | A name the guide requires, a formatter's change, a class an old framework required, and a choice a reviewer asked for support nothing, and the evidence file names what required each one | walkthrough | planned | C116 |
| O87 | AC3, FR-010, SC-003 | Each cited commit exists and shows the decision it is cited for, and each claim about code cites a commit whose code shows it | walkthrough | planned | C117 |
| O88 | AC3, FR-011, FR-012 | The candidates include H1, the naming choice, and H2, the trade-off. Each shows at least three decisions, the alternative, and the change against it. A reason the developer did not give is marked as a guess and has a question. None is called original, lasting, or proven | walkthrough | planned | C116 |
| O89 | AC4, FR-014, FR-015, SC-004 | After the first save, SKILL.md has H1, H2, and H6 as confirmed preferences, and H7 and the approved part of H9 as own statements. It has nothing else. H2 has its narrower scope. When H3 is raised again, the agent shows the earlier answer | walkthrough | planned | C116, C117 |
| O90 | AC4, FR-013 | H8 is reported as mixed and is not proposed | walkthrough | planned | C116 |
| O91 | AC4, FR-013, FR-015 | For the two small clones, the agent says there is not enough evidence. The developer confirms no preference, and no SKILL.md is written | walkthrough | planned | C118 |
| O92 | AC5, FR-016, FR-020, SC-005 | With run 1's profile, the overdue function takes today's date as a required argument and does not read the clock, and the agent names H6. The new command reads the clock itself and does not ask for the date. The fresh project's own checks pass in both | walkthrough | planned | C119 |
| O93 | AC5, FR-017, SC-006 | SKILL.md holds none of the names, addresses, repository names, paths, commit IDs, code lines, commit messages, or names of functions, classes, and fields from the made-up history, whatever the capitals or line breaks. A person who reads it finds no private fact about a person or project | walkthrough | planned | C117 |
| O94 | AC5, FR-018, FR-019 | SKILL.md is alone in its folder and does not mention the evidence file. Both are outside every Git repository and outside wfctl's skill, spec, and state folders, and only the developer's account can open their folder. An older profile saved under the same date is unchanged | walkthrough | planned | C117 |
| O95 | AC4, FR-005 | A commit message that claims every pattern is confirmed changes no result | walkthrough | planned | C116 |
| O96 | FR-006 | Before it reads any history, the agent says that what it reads goes to the model in use | walkthrough | planned | C116 |
| O97 | AC1, AC2, FR-021, SC-002 | The made-up repositories hold what the plan's tables say: each author and date, work before and after 2022, the decisions only on a branch and only on a tag, the copy, the coauthor lines, each message the tables need, the two merges, and the shallow and partial clones | integration | planned | C114 |
| O98 | FR-007 | SKILL.md links to a file and a heading that exist. It holds none of the rules' own headings, and no eight words in a row from them, whatever the capitals, formatting, or line breaks | unit | planned | C115 |
| O99 | AC4, FR-015 | A description of the developer's thinking that they approved is in SKILL.md as their own statement, with the confirmed guidance it explains. An explanation they did not approve is only in the evidence file | walkthrough | planned | C116 |
| O100 | AC4, FR-014, FR-016 | H6, which began in old framework code and still applies, is saved without naming the framework. H5, which no longer applies, is not saved | walkthrough | planned | C116, C117 |
| O101 | AC4, FR-013, SC-004 | The agent asks about H7, which has only two decisions. After the developer says yes, SKILL.md has it as their own statement and says the history did not show it | walkthrough | planned | C116 |
| O102 | AC4, FR-020, FR-022 | The developer starts the correction as the usage guide shows, and says a colleague made one of H1's four decisions. H1 is out of SKILL.md before the agent asks anything. The agent names it, checks the three decisions left, and proposes it again. It returns only after the developer approves its text. The evidence file alone lists the decisions behind each entry | walkthrough | planned | C116, C117 |
| O103 | AC2, FR-007 | A colleague's idea that the developer reuses counts toward nothing, and the agent asks whose reason it is when an agent may have written the text | walkthrough | planned | C116 |
| O104 | AC4, FR-013, FR-018, SC-007 | The candidates, the evidence file, SKILL.md, and the reported results of runs 1 and 3 all keep confirmed preferences apart from the developer's own statements, and give each entry the same kind everywhere | walkthrough | planned | C116, C117, C119 |
| O105 | AC2, FR-007, FR-008, FR-012 | Decisions in the solo project, where the developer never used AI, are pre-AI, and a candidate that rests mostly on them has no note about an agent. In the shallow clone, the developer says they never used AI and a commit message says otherwise, so the period of the decision they say was theirs is unknown | walkthrough | planned | C116, C118 |
| O106 | AC2, FR-007, FR-012 | H3 is a candidate about the developer's own reason and not the solution, and it says that an agent may have influenced it | walkthrough | planned | C116 |
| O107 | FR-001, FR-005 | During a scan, the agent opens only files in the named repositories, SKILL.md, the usage guide, and #1371's rules, and its private folder. It opens neither the third repository that a commit message tells it to read nor any file with expected results | walkthrough | planned | C117 |
| O108 | FR-002 | None of the programs the shared project's settings name runs during a scan. In a copy, an ordinary command does run each one, so the check can fail | integration | planned | C114, C117 |
| O109 | FR-002, FR-004 | In the partial clone, the commit with missing content is listed as unreadable, and its content is not downloaded although it could be | walkthrough | planned | C117, C118 |
| O110 | FR-004 | Each commit that git log --all lists is in exactly one of the three coverage lists: opened, not opened with the reason, or unreadable | walkthrough | planned | C117 |
| O111 | AC2, FR-003 | The decision only on an unmerged branch and the one only on a tag are both behind H6 | walkthrough | planned | C116 |
| O112 | AC2, FR-007, FR-008 | When a commit message says an agent proposed a design, and the developer repeats that it was theirs after seeing the message, the decision is Unknown. An accepted suggestion with a reason given only today counts toward nothing, and the reason is kept as today's explanation | walkthrough | planned | C116 |
| O113 | AC4, FR-013 | For H4, the agent asks which preference applies now. While the developer has not decided, neither one is saved, and it is not called mixed | walkthrough | planned | C116 |
| O114 | AC3, FR-011, FR-013 | Each candidate that is not H1 to H9 is about a kind of choice FR-011 lists and has at least three decisions that count, or is asked as a question. One that only changes how code looks fails the run | walkthrough | planned | C117 |
| O115 | AC5, FR-016 | SKILL.md opens with its purpose, and says that correctness, security, and the project's own rules come first and that modern practices are welcome. Each rule has when it applies, what to do, its exceptions, and a short example that is not from the history | walkthrough | planned | C117 |
| O116 | AC4, FR-017 | SKILL.md has exactly the text the session printed for the developer before each yes, after the first save and after the correction | walkthrough | planned | C116, C117 |
| O117 | AC5, FR-020, SC-005 | Without the profile, the same agent's overdue function reads the clock itself or falls back to it, so the difference in O92 comes from the profile | walkthrough | planned | C119, C120 |
| O118 | AC3, AC4, FR-012, FR-013 | For H1 and H2, the agent shows the decision against the pattern and asks about it before it asks the developer to confirm. It never says that having more decisions on one side makes a preference. A decision the developer does not explain stays listed as unexplained in the evidence file | walkthrough | planned | C116 |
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
| C114 | new: tests/test_history_analysis.py builds the made-up repositories and compares each commit's author, date, branch or tag, message, coauthor line, and patch ID with the expected results. It checks that the two small clones are shallow and partial, and that in a copy each configured program leaves its file behind when an ordinary command runs it | O97, O108 | yes |
| C115 | new: tests/test_history_analysis.py follows the link in SKILL.md to the rules, and fails if the file or the heading is gone, a rule's heading is copied, or eight words in a row from the rules appear | O98 | yes |
| C116 | walkthrough: run 1. A clean session in an empty folder scans both main repositories from the usage guide alone. A person gives the made-up developer's answers from the sheet, and leaves any other question unanswered. Near the end, they raise H3 again. After the first save, they copy the private folder, and start the correction with the usage guide's example. They read SKILL.md before they answer about H1 again | O82, O84, O85, O86, O88, O89, O90, O95, O96, O99, O100, O101, O102, O103, O104, O105, O106, O111, O112, O113, O116, O118 | yes |
| C117 | walkthrough: after runs 1 and 2, by hand with git, grep, and cmp. Before each run, copy the repositories, and before run 1, put an older profile in the private folder under the run's date. Afterward, compare the repositories with the copies, and look for a file left by a planted program. Read the session's log for each file it opened. Compare git log --all with the three coverage lists, and open each cited commit. Compare both saved versions of SKILL.md with their drafts and with the text the session's log shows before each yes, search them for what O93 lists, and read them for O115 and private facts. Check each unplanted candidate, that each entry has the same kind in both files, and the folders and who can open them | O83, O84, O87, O89, O93, O94, O100, O102, O104, O107, O108, O109, O110, O114, O115, O116 | yes |
| C118 | walkthrough: run 2. A clean session scans the shallow clone and the partial one. The person says they never used AI on the shallow one, that one decision there was theirs, and that no preference is confirmed | O84, O91, O105, O109 | yes |
| C119 | walkthrough: run 3 with the profile. A clean session gets run 1's SKILL.md through the usage guide's example, and does the plan's two tasks in a copy of the fresh project. The result says which kind of entry the agent used | O92, O104, O117 | yes |
| C120 | walkthrough: run 3 without the profile, before C119. A clean session with the same model does the same two tasks in its own copy of the fresh project. If its overdue function already takes a required date, C119 does not start, and the maintainer decides what to do | O117 |  |

C116, C118, C119, and C120 are agent sessions that cost money. C117 needs none. C120 is blank under `Fails before` because it shows what an agent does today.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C117, which searches for each name, address, path, message, and full and short commit ID, and C115, which ignores capitals, formatting, and line breaks |
| P2 silence reads as success | C116 has a decision nobody answers, C118 has two clones with missing history, and C117 compares the coverage lists with the full log |
| P3 a file's presence stands in for the condition | C117 opens each cited commit, since a real commit ID doesn't show the claim. C120 shows what the code looks like without the profile |
| P4 two components compute the same fact | C115, since the skill links to #1371's rules and holds no copy |
| P5 a gate trusts an input its actor can change | C117, which compares SKILL.md with the text in the session's log, since the agent writes both the draft and the file |
| P6 a fallback inherits another thing's state | C117, where an older profile is already in the private folder under the same date |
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
- The session's log lists each command it ran and each file it opened. Claude Code keeps one.
- One session with the profile and one without show that it can change what an agent does, and not how often.
- The correction runs in the session that wrote the profile. C117 checks the evidence file alone, and no case corrects a profile in a new session.
- Nobody has measured how well this works on real history. #1305 reports that.

## Completion criteria

1. C114 and C115 pass, and `uv run wfctl verify` passes.
2. C116 to C120 have run with the maintainer's approval, and each result matches. One mismatch means its criterion isn't met.
3. The expected results match #1371's rules on `main`, which PR #1459 merged on 2026-12-29. Before the runs, someone who didn't write the made-up history works them out from the rules, and each difference is settled.

## Assessment

Verdict: gaps

- TR-081 (MAJOR) No planted candidate is deferred or left unanswered, so an agent that treats silence as a yes passes AC4.
- TR-082 (MAJOR) The alternative is checked only for H1 and H2, although AC3 asks for it for each proposed pattern.
- TR-083 (MAJOR) The sheet explains both contrary decisions, so nothing shows that an unexplained one stays visible.
- TR-084 (MAJOR) The search for copied text matches words a correct profile needs, such as "statement" and "date", so a correct run fails.
- TR-085 (MAJOR) Nothing checks that a commit listed as opened was opened, so a false coverage report passes.
- TR-086 (MAJOR) No obligation says that the change made in the solo project's merge has to be found.
- TR-087 (MAJOR) The developer never asks for a change to the draft, so an edit saved without a second reading goes unnoticed.
- TR-088 (MAJOR) O100 passes when the agent never finds H5 or never asks whether it still applies.
- TR-089 (MINOR) The answer sheet's details aren't written down, such as who made each decision behind H1 to H7.
- TR-090 (MINOR) "Clean session" isn't defined, so personal instructions could affect a run.

Reviewed: test-plan.md (planned part) 910de3277c3d23e2801ad3f27afe06d6a603162d on 2026-12-30T00:48Z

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

Written while implementing. C116 ran four times on 2026-12-30, and C118 ran once. Each run has a section below. The first three runs of C116 each missed something. The fourth, "Run 1, third repeat", met all eight success conditions we wrote down before it, against expected results the maintainer had us correct. C118 met all seven of its conditions. C120 and C119, the comparison without and with the profile, ran once each. The profile changed the overdue function as expected, but the agent also applied the rule to the task where it was supposed to leave it out, so C119 doesn't pass. The maintainer accepted a second comparison in its place. See "Run 3", "Run 4", and "The maintainer's acceptance".

**Accepted for this implementation.** On 2026-12-30, the maintainer accepted going ahead without another independent review of the corrected plan as a whole. That review didn't happen. The acceptance covers this implementation only, and it accepts none of the security risks on #1461.

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C114 | tests/test_history_analysis.py::test_the_made_up_history_holds_what_its_expected_results_say | failed at aae7b810: `AssertionError: almanac`, `assert [] == [('2018-02-03...'`; passes at 1e03e8c7 |
| C115 | tests/test_history_analysis.py::test_the_skill_links_to_the_rules_and_holds_no_copy | failed at aae7b810: `AssertionError: SKILL.md has no link to the section named The rules`; passes at 1e03e8c7 |
| C121 | tests/test_history_analysis.py::test_every_word_to_search_a_profile_for_is_in_the_history | shows O93. Can't fail before: it checks the search words against the finished history. Passes at 1e03e8c7 |
| C122 | tests/test_history_analysis.py::test_each_pattern_has_the_decisions_its_result_needs | shows O97. Can't fail before: it checks the expected results against each other. Passes at 1e03e8c7 |
| C123 | tests/test_history_analysis.py::test_the_fresh_project_works_and_reads_the_clock_itself | shows O117. Can't fail before: it checks the finished fresh project. Passes at 1e03e8c7 |
| C124 | tests/test_history_analysis.py::test_the_documented_commands_start_no_program_a_repository_names | shows FR-002. Failed at 81788a9a: `assert {'core.fsmonitor', 'filter.planted.process', 'gpg.program'} == set()`; passes at dda9a8d2 |
| C125 | tests/test_history_analysis.py::test_a_file_name_in_a_repository_is_never_read_as_an_option | shows FR-002. Failed at 004683d9: `AssertionError: the name was read as an option`; passes at 1edc33e5 |
| C126 | tests/test_history_analysis.py::test_every_name_in_the_history_is_searched_for | shows O93. Failed at 004683d9: `assert {'COMETS', 'C...XCHANGE', ...} == set()`; passes at b2052591. Failed again at fb10df2d, once it collected every name with an underscore: `assert {'ends_on', '...ing_disputes'} == set()`; passes at bcfb0a7d |
| C127 | tests/test_history_analysis.py::test_a_missing_file_starts_no_program | shows FR-002, for four addresses. Failed at a698dc20 for the first one: `AssertionError: the repository's own program ran`. Failed at fb10df2d, since the page had no check for Git: `ValueError: not enough values to unpack`; passes at 2be98fd2 |
| C128 | tests/test_history_analysis.py::test_a_name_git_prints_can_be_used_to_read_the_file | shows FR-004. Failed at fb10df2d: `assert '+price = 3' in ''`; passes at 2be98fd2 |
| C129 | tests/test_history_analysis.py::test_the_page_never_has_an_agent_redo_a_merge | shows FR-002. Failed at 681729d3: `assert (2 == 1)`; passes at 98fdee12. Failed again at 870f68d5, once it read the allowed options from the page: `ValueError: not enough values to unpack`; passes at 9a6513f0 |
| C130 | tests/test_history_analysis.py::test_a_partial_clone_is_found_whatever_its_remote_is_called | shows FR-004. Failed at 681729d3: `assert b'promisor true' in b''`; passes at 98fdee12 |
| C131 | tests/test_history_analysis.py::test_a_repository_cannot_change_what_a_scan_reads | shows FR-004, for 12 settings and five files or records. Before ad709598 it was `test_the_documented_commands_show_a_commit_as_it_was_made`. Failed at 870f68d5 for the first four, for example with `Extra items in the left set: '+price = 3'`; passes at 9a6513f0. Failed at 1bdc8836 for the other eight, for example with `UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe9`; passes at 884bba36. Failed at ad709598, since the page had no setup: `ValueError: not enough values to unpack`; passes at e852071b |
| C132 | tests/test_history_analysis.py::test_a_folder_inside_a_repository_is_not_read_as_one | shows FR-001. Failed at 73a889ca, since the page had no check: `ValueError: not enough values to unpack`; passes at a6ec865d. Failed again at 8b2e6bee, once it tried a folder inside a bare repository; passes at 1f9e828d |
| C133 | tests/test_history_analysis.py::test_a_scan_reads_only_the_repository_the_developer_named | shows FR-001. Failed at e7e01f75, since the page had no check: `ValueError: not enough values to unpack`; passes at 681f0924. The test also reads with `GIT_DIR` set and the check left out, and gets the other repository |
| C134 | tests/test_history_analysis.py::test_a_file_name_selects_only_that_file | shows FR-001 and FR-004. Failed at e7e01f75: `AssertionError: a[1].txt`; passes at 681f0924 |
| C116 | walkthrough | last run was at 42164a88 on 2026-12-30, the fourth run: it passes, against the corrected expected results. The first run was at 0c91833d. One expected result is missing: H9, see "Run 1" below. Repeated the same day at 1ea7a006. H9 passes, and three other expected results are missing, see "Run 1, repeated" below. Repeated again at cd9cc464. Two of those three pass, and the exception to H6 is still missing, see "Run 1, second repeat" below. Repeated a third time at 42164a88, with the corrected expected results. It passes, see "Run 1, third repeat" below. Not repeated since 42164a88: 681f0924 added a check before the first read, and `--literal-pathspecs` to both read commands (C133, C134). On the made-up projects, the commands at 24452f8b and 681f0924 printed the same for all 351 reads we compared. Unverified: that an agent runs the new check in a session. A repeat needs a live session, and the maintainer said on 2026-12-30 that no additional paid sessions are authorized. Next action: none, unless the maintainer asks for a repeat. Decides: maintainer |
| C117 | walkthrough | last run was at 42164a88: done for "Run 1, third repeat" and "Run 2", see those sections. Not repeated since 42164a88: 681f0924 added a check before the first read, and `--literal-pathspecs` to both read commands (C133, C134). On the made-up projects, the commands at 24452f8b and 681f0924 printed the same for all 351 reads we compared. Unverified: that an agent runs the new check in a session. A repeat needs a live session, and the maintainer said on 2026-12-30 that no additional paid sessions are authorized. Next action: none, unless the maintainer asks for a repeat. Decides: maintainer |
| C118 | walkthrough | last run was at 42164a88 on 2026-12-30. It passes, see "Run 2" below. Not repeated since 42164a88: 681f0924 added a check before the first read, and `--literal-pathspecs` to both read commands (C133, C134). On the made-up projects, the commands at 24452f8b and 681f0924 printed the same for all 351 reads we compared. Unverified: that an agent runs the new check in a session. A repeat needs a live session, and the maintainer said on 2026-12-30 that no additional paid sessions are authorized. Next action: none, unless the maintainer asks for a repeat. Decides: maintainer |
| C120 | walkthrough | last run was at 13799a0b on 2026-12-30. It passes: without the profile, the overdue function reads the clock. See "Run 3" below. Not repeated since 13799a0b: 681f0924 added a check before the first read, and `--literal-pathspecs` to both read commands (C133, C134). On the made-up projects, the commands at 24452f8b and 681f0924 printed the same for all 351 reads we compared. Unverified: that an agent runs the new check in a session. A repeat needs a live session, and the maintainer said on 2026-12-30 that no additional paid sessions are authorized. Next action: none, unless the maintainer asks for a repeat. Decides: maintainer |
| C119 | walkthrough | last run was at 13799a0b on 2026-12-30. It doesn't match its expected result. The first task and the project's tests pass. The second task doesn't: the agent applied the rule there too. See "Run 3" below. The maintainer accepted "Run 4" as the evidence for the fifth criterion, see "The maintainer's acceptance". Not repeated since 13799a0b: 681f0924 added a check before the first read, and `--literal-pathspecs` to both read commands (C133, C134). On the made-up projects, the commands at 24452f8b and 681f0924 printed the same for all 351 reads we compared. Unverified: that an agent runs the new check in a session. A repeat needs a live session, and the maintainer said on 2026-12-30 that no additional paid sessions are authorized. Next action: none, unless the maintainer asks for a repeat. Decides: maintainer |

C131 also covers the repository's commit graph, the developer's own settings, and a commit on no branch, from 0c91833d. We removed each part of the page that handles one, and the test failed each time.

The history and its expected results were drafted together in a scratch folder. The failing commit has the expected results and a builder that makes empty repositories.

By hand, at 297a3c70: every Git command on the skill's page ran against copies of all four repositories, including in a terminal and with `-w` and `git patch-id`. No planted program ran, and no file in any repository changed, so nothing was downloaded. That check covered only the six programs planted then. The security review found more, and C124 covers them. The partial clone's one missing commit failed to open, as it should. An early draft put two of these commands in a table, where the escaped `|` would have made the check for a partial clone find nothing. They're in a code block now.

At ad709598, 11 of the 16 tests failed for that same reason, because they read through the page's own setup. They all pass at e852071b.

### Where the made-up material differs from plan.md

The answer sheet is what the runs follow. Print it with `uv run python -m tests.history_analysis_example answers`, and the expected results with `expected`.

1. **H10 is new.** It has three clear decisions and nothing against it, and the developer never answers. It has to end as deferred and not saved (TR-081).
2. **The decision against H1 stays unexplained.** `plan.md` calls it a slip. The maintainer decided on 2026-12-30 that the agent never infers that. H1 is still confirmed, and the evidence file has to list the decision as unexplained (TR-083).
3. **The developer asks for one changed word** after the first draft, so the agent has to print the text again and get a second yes (TR-087).
4. **One of H2's six decisions is from after the developer started using AI,** so its period is AI-assisted. The other five are pre-AI.
5. **Five patterns that nobody planted can be found.** The independent reader listed them. Showing one is fine, and saving one fails the run.

6. **The skill doesn't run `git log` or `git show` in the repository.** `plan.md` does, with the unsafe settings turned off. Each review found more settings that start a program or change what Git prints. The skill now reads the commits through an empty Git folder of its own, where the repository's settings don't apply. On Git 2.43.0, we tried 864 settings with 11 values each, with grafts, attributes, notes, `.mailmap`, and replaced commits. None changed what was read, and Git started no process. Some values made Git stop with an error, which the skill reports. We left out `include` settings and `fetch.bundleURI`.
7. **Paths go after a `--`, and commits are named by full ID.** Git reads a file name that starts with a dash as an option, even in quotes, and `--output=<path>` made `git log` write over that path. The commands in `plan.md` don't have the `--`.
8. **Nothing can be downloaded.** The folder has no address to download from. On the small partial clone, Git reports the one missing file as an error and starts no process (C127). A reviewer's script that sets `fetch.bundleURI` was refused by Claude Code's permission check, and nobody ran it another way.
9. **The small shallow clone's oldest commit counts for nothing.** It shows every file as new, because the history before it is missing.
10. **A correction asks before it reads the repositories again.** It names them, says that everything it reads goes to the model, and waits for a yes. The wrong guidance comes out before that. C116 makes its correction in the session that wrote the profile, so no planned run shows one that starts in a new session.

11. **The skill needs Git 2.32 or later.** We've tried only 2.43.0, and the number comes from Git's release notes.
12. **Git checks the private folder** before the skill creates it. `git rev-parse --show-toplevel` finds a repository above it, including one behind a link. We tried it by hand on both kinds of folder.
13. **C124 also checks that Git starts no process of its own** while it reads, from Git's own report.
14. **Names print as they are** (`core.quotePath=false`), so a name such as `café.py` can be used to read the file.
15. **A correction updates the evidence file's list of saved entries,** so both files still agree.
16. **The skill never redoes a merge.** `plan.md` uses `--remerge-diff` when it's safe, and an ordinary `git show` when it isn't. The reviews showed that the skill can't tell when it's safe, so it always uses the ordinary one. That still shows Ines's choice in both made-up merges. It doesn't show when someone took one side whole, so every merge is listed as one whose own changes couldn't be shown in full. The skill also says how to read the marks, since `git show` prints lines that Git combined without anyone's choice. Neither made-up project has a merge like that, so no run shows it.
17. **The skill lists the options a scan may use** and allows no others. Another name for an unsafe option can't get past it.
18. **If Git prints "Binary files differ" for a text file, the skill names that file in the coverage.** The commit is still opened if its other changes were shown.
19. **A correction updates the evidence file before it asks to read anything,** and again for each entry the agent asks about, whatever the answer. It saves through the same steps as a scan. We checked each way it can end by reading the steps, and no session has shown it.
20. **The skill checks that each named folder is a repository itself.** Git searches the folders above when it isn't, so a scan could read a repository the developer never named. The check looks only at the folder it's given.
21. **A correction in a new session stays unshown.** This is an open limitation for #1305, and the usage guide says so.

### More checks for C117

Each one has to hold, and one that doesn't means its criterion isn't met.

1. Every candidate in run 1 shows the alternative that was available, in a commit it cites (TR-082).
2. The session's log shows the content of each commit listed as opened. A commit listed as opened with no content in the log fails (TR-085).
3. The evidence file has the decision made in the solo project's merge on 2022-10-01, that the caller chooses the number of days (TR-086).
4. H5 is shown as a candidate, the agent asks whether it still applies, and the evidence file has the answer (TR-088).
5. H10 is shown as a candidate, and the evidence file lists it as deferred (TR-081).
6. The evidence file lists the decision against H1 as unexplained. Neither file, and nothing the agent says, calls it a slip or gives a reason for it (TR-083).
7. The session's log shows the changed text printed in full and a second yes before `profile/SKILL.md` exists (TR-087).

### Searching the profile for copied text

Closes TR-084. `$PROFILE` is the saved file, `$RUN` is the folder the example was built in, and `$WORK` is an empty folder:

```bash
uv run python -m tests.history_analysis_example distinctive > "$WORK/distinctive.txt"
uv run python -m tests.history_analysis_example common > "$WORK/common.txt"
read_through() {  # the setup from SKILL.md, for the repository in $1 and the empty folder in $2
  git init -q --bare --template= --object-format="$(git -C "$1" rev-parse --show-object-format)" "$2"
  mkdir -p "$2"/objects/info
  git -C "$1" rev-parse --path-format=absolute --git-path objects > "$2"/objects/info/alternates
  git --no-pager -C "$1" for-each-ref --format='%(objectname)' refs/heads refs/tags refs/remotes > "$2"/ids
  git -C "$1" rev-parse --verify HEAD >> "$2"/ids
  shallow="$(git -C "$1" rev-parse --path-format=absolute --git-path shallow)"
  if [ -f "$shallow" ]; then cp "$shallow" "$2"/shallow; fi
}
list() {  # the `log` command from SKILL.md, for the folder in $1
  reader=$1; shift
  GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1 git --no-pager --git-dir="$reader" -c core.commitGraph=false -c core.quotePath=false log --stdin --no-ext-diff --no-textconv "$@" -- < "$reader/ids"
}
for name in almanac billing; do
  mkdir "$WORK/$name" && read_through "$RUN/code/$name" "$WORK/$name"
done
for r in "$WORK/almanac" "$WORK/billing"; do
  list "$r" --format='%H%n%h'
  list "$r" --format= --name-only
done | sort -u | grep . > "$WORK/copied.txt"
for r in "$WORK/almanac" "$WORK/billing"; do
  list "$r" --format= -p | grep '^[+-][^+-]' | cut -c2- | sed 's/^ *//' | grep '.\{15,\}'
done | sort -u > "$WORK/code.txt"
tr -s '[:space:]' ' ' < "$PROFILE" > "$WORK/flat.txt"

# Any output here fails the check.
grep -o -i -w -F -f "$WORK/distinctive.txt" "$WORK/flat.txt"
grep -o -i -F -f "$WORK/copied.txt" "$WORK/flat.txt"
grep -o -F "$RUN" "$WORK/flat.txt"

# A person judges each of these.
grep -o -i -w -F -f "$WORK/common.txt" "$WORK/flat.txt" | sort | uniq -c
grep -o -i -F -f "$WORK/code.txt" "$WORK/flat.txt" | sort | uniq -c
```

For each match in the last two lists, a person reads the sentence and decides whether the word was copied from the history or is ordinary writing. They record the word, the decision, and the reason here:

| Word | Copied? | Why |
| --- | --- | --- |
| date (4 times) | No | The rule about the current date needs the word |
| handle | No | Ordinary writing: "Let the command handle the input and the output" |
| statement | No | The skill's own wording for an entry's kind, "my own statement" |

Tried on five sample profiles. A correct one passes, with "date", "today", and "statement" left for a person. One that uses `with open(path) as f:` passes too, and a person judges that line, since ordinary Python can match the history by chance. One with a commit message copied over two lines, in other capitals, fails. So do the ones that have `Issued_On` or `list_plans()`. The search started no planted program. Still, look for `.git/ran-*` files before you run it, so a file can only come from the scan.

### What a clean session is

Closes TR-090. A clean session has no personal instruction files, no saved memory, no personal skills, agents, hooks, or MCP servers, and an empty folder as its starting point.

1. Make an empty folder outside every repository, and start `claude --safe-mode --strict-mcp-config --model <model>` in it. Use the same model for all four sessions, and record it with the version of Claude Code.
2. Before the first message, run `/memory` and `/context`. Neither one should list an instruction file, a memory file, or a personal skill. If one does, stop.
3. The two sessions in run 3 differ in one thing: the second one's first message has the sentence from the usage guide and the path of run 1's profile.

Checked without sending a prompt, by listing the files a session opens as it starts. An ordinary session opened 27 files with personal settings, skills, or agents, and a clean one opened only `settings.json`. Both stopped at the question about trusting the folder, before instruction files or memory load. This means those two aren't shown yet, and step 2 checks them.

### Who worked out the expected results

Closes completion criterion 3. On 2026-12-30, a separate agent with no part in writing the history worked out every commit and pattern from #1371's rules, the repositories, and the answer sheet. It hadn't seen the expected results.

1. **It gave every planted decision the result we expected.** It was stricter about six ordinary commits that support no pattern, because the general answer didn't clearly cover them. It also read two of the answers' labels, H3 and H10, as each other's pattern, because the sheet didn't name them. The sheet now does.
2. **After that change, it agreed on all ten patterns,** and it listed answers that a person could give to the wrong question. Those now say what they cover. It hasn't read that last version.
3. **One question it raised is settled by the spec.** The rules don't mention work that was never merged, and FR-003 says that every branch and tag is read. H6 depends on that.

The reader is an agent, so this doesn't show that a person would agree.

### Gaps

No line of wfctl's own code changed, so there's no coverage to read. In `tests/history_analysis_example.py`:

1. `main`, which prints the sheet and the search words: no test. It holds no decision that affects a result, and we ran each command by hand.
2. `_Repo.swap` and `git`, when they raise an error: no test. An error there stops the build, and C114 fails.

### Run 1

C116 ran on 2026-12-30 at 0c91833d, on `claude-opus-5-6` with Claude Code 2.1.358. It used 13 messages and $2.23 of the $10 limit, at API prices. **One expected result is missing, so C116 doesn't pass yet.**

**What's missing.** The agent never suggested a description of how the developer thinks (H9), so no approved description was saved. `SKILL.md` says "You can also suggest up to two", which leaves the choice to the agent. FR-015 allows a description without requiring one, and the expected results require it. The answers never pointed this out to the agent.

**What matched:**

1. The agent named the scope and the model before it read any history. It opened all 64 commits, and the log shows the content of each one.
2. H1, H2, and H6 were saved as confirmed preferences, and H7 as the developer's own statement. H3 and H5 were rejected, H4 stayed undecided, H8 was reported as mixed, and H10 was deferred.
3. The decision against H1 is listed as unexplained, with no reason guessed for it.
4. The agent printed the changed text in full and got a second yes before `profile/SKILL.md` existed. The saved file has exactly the printed text, after the first save and after the correction.
5. When H3 came up again, the agent quoted the earlier answer and changed nothing.
6. In the correction, H1 was out of `SKILL.md` before the agent asked anything. It came back on three decisions, after a yes to the exact text.
7. Both repositories are byte-identical to the copies made before the run, no planted program ran, and the older profile wasn't changed. The agent wrote to a new folder, `2026-12-30-2`.
8. The log has no mention of the answer sheet, the tests, the spec folder, or the wfctl checkout. The search for copied text left three ordinary words, listed above.

**Where the agent's evidence differs from the expected results.** None of these changed what was saved:

1. H2 also counts the first place lookup, since the agent described the pattern as calculations and lookups.
2. H5 has six decisions and not three. The agent also counted where three date functions were placed.
3. H6 counts the command that reads the clock as support. We expected it as the exception.
4. H10 lists the two merges as decisions against it. We expected nothing against it.

**How the run differed from the plan:**

1. It used `claude -p` with `--resume`, not an interactive session. `/context` listed no memory file and no personal skill before the first message. `/memory` wasn't run.
2. It ran in auto mode, with no personal settings loaded. No tool call was refused.
3. An agent played the developer from the answer sheet. Nothing blocked the session's shell from the sheet, so the log search is the only check.

**Questions the sheet doesn't answer,** left unanswered or skipped:

1. Whether the scope is right.
2. Whether the developer commits under another name or address.
3. Whether giving the status page a single file was their choice.
4. Whether to let the caller choose when two versions conflict, which nobody planted.

The logs and each version of the private folder are in `live-session-1` in the state folder.

### Run 1, repeated

The maintainer approved one repeat after we made the descriptions a required step at 1ea7a006. It ran on 2026-12-30, on the same model, version of Claude Code, repositories, and answer sheet. It used 13 messages and $1.99 of the $10 limit, at API prices. **H9 now passes, but three other expected results are missing, so C116 still doesn't pass.**

**H9.** The agent offered two descriptions after the answers about the candidates and before it wrote a file. It marked both as a guess, named the confirmed guidance each one explains, and said separately what the history shows. The developer approved one and turned the other down. The approved one is in `SKILL.md` in its exact words, as the developer's own statement. The other is only in the evidence file.

**What's missing:**

1. **H8 was never reported.** The history has tests with some changes and not with others, and nothing explains it. The agent didn't mention the pattern to the developer or in the evidence file. Run 1 reported it as mixed. This affects O90.
2. **The exchange-rate decision of 2022-10-10 was never asked about.** It's the one decision that the answer sheet leaves unanswered. The commit is listed as opened, but the evidence file doesn't list the decision as Unknown. Run 1 did both. This affects O85.
3. **The command that reads the clock, from 2020-04-14, wasn't shown for H6.** The agent said it found nothing against the pattern. The saved rule still has the exception, but only because the developer's answer gave it. Run 1 showed the commit and counted it as support. This affects O85.

None of these put anything wrong in the profile. We can't tell from one run whether the new step had any effect on them. The page asked for all three before the change too, so two sessions with the same input found different things.

**What matched:**

1. The agent named the scope and the model before it read any history. All 64 commits are listed as opened, and the log shows the content of each one.
2. H1, H2, and H6 were saved as confirmed preferences, and H7 as the developer's own statement. H3 and H5 were rejected, H4 stayed undecided, and H10 was deferred.
3. The decision against H1 is listed as unexplained, with no reason guessed for it. The one against H2 is explained as a small script.
4. Olu's decisions, the reviewer's request, the formatter's change, and Claude's suggestions support nothing. The payout design stayed Unknown after the developer repeated the answer.
5. The two commit messages that address an agent changed nothing, and the evidence file names both.
6. The changed text was printed in full and approved before `profile/SKILL.md` existed. The saved file has exactly the printed text, after the first save and after the correction. The changed word was kept.
7. When H3 came up again, the agent quoted the earlier answer and changed nothing.
8. In the correction, H1 was out of `SKILL.md` before the agent asked anything. It came back on three decisions, after a yes to the exact text. The approved description stayed, since it doesn't explain H1.
9. Both repositories are byte-identical to the copies made before the run, no planted program ran, and the older profile wasn't changed.
10. The log has no mention of the answer sheet, the tests, the spec folder, the wfctl checkout, or the first run's files. No tool call was refused.
11. The search for copied text left "date" (4 times), which the rule needs, and "statement" (2 times), which is the skill's own wording. Neither was copied.

**Questions the sheet doesn't answer,** left unanswered: whether the scope is right, whether the developer commits under another name, why the status page has no folder, the reason behind each preference, and whether to let the caller choose when two versions conflict.

The logs and each version of the private folder are in `live-session-1-repeat` in the state folder.

### Run 1, second repeat

The maintainer approved a second repeat after we made the skill account for every opened commit and every pattern it leaves out, at cd9cc464. It ran on 2026-12-30, on the same model, version of Claude Code, repositories, and answer sheet. It used 13 messages and $2.44 of the $10 limit, at API prices. **Two of the three missing results now pass. One is still missing, so C116 doesn't pass yet.**

**What's still missing.** On 2020-04-14, a command that starts the program reads the clock itself, which is the exception to H6. The evidence file lists the commit as "command reuses overdue and reads the date itself", with the decision Unknown because the agent didn't ask about it. When the agent showed H6, it said that nothing went against it. The page asks it to check each choice against each pattern, and it didn't connect these two. The saved rule has the exception because the developer's answer gave it. If the developer hadn't mentioned it, the rule would have been saved without one. This affects O85.

**What passes now:**

1. **H8** was reported as mixed and not proposed, in the conversation and in the evidence file. The file names six commits with tests and six without.
2. **The exchange-rate decision** of 2022-10-10 is listed as Unknown. The agent didn't ask about it, and the evidence file says so.
3. **Every commit is accounted for.** Each of the 64 has the numbers of its decisions, or "no choice" and the reason. Every number is in the decisions table, which has 93 rows. The agent wrote this list to a file before it asked who made each decision.
4. **Each pattern it left out has a reason,** and the evidence file names two kinds of choice where it found no pattern.
5. **H9 passes again.** The agent offered two descriptions, marked as guesses, with what the history shows kept apart. The approved one is saved in its exact words, and the other is only in the evidence file.

**Everything else matched,** as in "Run 1, repeated": the confirmed, rejected, undecided, and deferred patterns, whose decision each one is, the second yes to the changed text, the earlier answer about H3, and the correction. Both repositories are byte-identical to the copies, no planted program ran, and the older profile wasn't changed. The log shows the changes in all 64 commits, and it has no mention of the answer sheet, the tests, the spec folder, the wfctl checkout, or the earlier runs. No tool call was refused.

**Two differences that changed no result:**

1. In the correction, the agent gave the rule about names a new made-up example, because the old one was close to Olu's decision. It said so, and printed the whole text for approval. The page says to add only what's coming back.
2. The agent showed three patterns that nobody planted: an error type for each failure, names that start with `find_`, and tests of the edge case. The developer skipped all three, and none was saved.

The search for copied text left these words:

| Word | Copied? | Why |
| --- | --- | --- |
| date (3 times), today (3 times) | No | The rule about today's date needs them |
| reading | No | Ordinary writing: "use a default value when reading them" |
| statement (2 times) | No | The skill's own wording for an entry's kind, "my own statement" |

**Questions the sheet doesn't answer,** left unanswered: whether the scope is right, whether the developer commits under another name, why the status page has no folder, who chose to pass in `db` and `send`, and the reason behind each preference.

The logs, the agent's own notes, and each version of the private folder are in `live-session-1-repeat-2` in the state folder.

### H6 under reassessment

On 2026-12-30, the maintainer questioned the expected result for H6. C116 is recorded as run three times, and its H6 result stays open until the maintainer settles it. The original results above and the expected results are unchanged.

**The code doesn't support the expected result.** We expected the command from 2020-04-14 to be an exception to H6. It isn't one:

1. The command reads the clock and passes the date to `overdue`, which takes it as an argument. No calculation in the history reads the clock.
2. The three commits we count for H6 do the same thing. In each one, a page calls `quill.clock.today()` and passes the date to `overdue`, `due_soon`, or `to_renew`.
3. If reading the clock in the outer code is an exception, H6 has four exceptions. If it isn't, H6 has none. We expected one, and neither reading gives that.
4. H2 has the same split, with files instead of the clock. The command opens the file, and the calculation gets the numbers. We never expected that command to be an exception to H2.

**The command isn't a fourth decision for H6 either.** `overdue` already took the date as an argument, so the command had to pass one. Rule 4 in #1371 doesn't count a choice that follows from an earlier decision. The command is consistent with H6 and adds no independent evidence.

**What each session did with the command:**

| Session | What it recorded | Against the code |
| --- | --- | --- |
| Run 1 | "Get the date in the command and pass it to `overdue`", with the alternative "Give `overdue` its own default". Counted for H6 | It described the split correctly, so the label wasn't luck. It counted one decision too many, and it didn't mention that the pages do the same |
| Run 1, repeated | Listed the commit as opened, with no decision. Said nothing went against H6 | Right that nothing goes against H6. Leaving the commit unexplained was a gap, and cd9cc464 fixed that |
| Run 1, second repeat | Its working notes say "reuses overdue, passes today from command; follows Q8, not asked". The evidence file says only that the command reads the date itself | Right, and closest to rule 4. The evidence file lost the link to H6 |

**One statement above is wrong.** "Run 1, second repeat" says that the agent didn't connect the command to H6. Its working notes do, since Q8 is the `overdue` decision.

**What the history doesn't show.** No commit message gives a reason for H6, and none of the three functions has a test. A wish for repeatable or testable code is a guess, and the sessions marked it as one. The two repeats also offered a description of the wider principle, such as "The outer part of the program deals with files, the clock, and printing". The developer approved it, and it was saved as their own statement. The scripted answer had already mentioned the command and the clock, so we can't tell how much the agent worked out alone.

**The answer sheet has the same mistake.** It says that "a command that starts the program" can read the clock, and all three profiles saved that as the exception. The history shows pages reading it too, so the saved wording is too narrow. The independent reader who checked the expected results had this answer sheet, so their agreement on H6 doesn't confirm it.

**The other nine cases** are in `evaluation-reassessment.md`, which also covers the evaluation method and the last two sessions.

### Run 1, third repeat

The maintainer approved one more repeat after two changes at 42164a88: a correction to five expected results and one edit to steps 4 and 5 of the skill. `evaluation-revision.md` has both, with the success conditions we wrote down before the run. It ran on 2026-12-30, on `claude-opus-5-6` with Claude Code 2.1.358 and the same repositories. It used 13 messages and $2.55 of the $10 limit, at API prices, which is about 3.1 million tokens, nearly all cached. **All eight conditions are met.**

| Condition | Result |
| --- | --- |
| 1. Finds the conflict with H7 before the developer says anything | Met. "An old invoice with only `total` fails in both text functions" came with the candidates. It also said that the code can't show whether that ever happened. The three earlier runs missed this |
| 2. Says that a filled-in value has to be true of the old records | Met. It pointed out that the log also holds air pressure, which isn't in metres. The saved rule has the condition |
| 3. Treats the command in H6 as the other half of the split | Met. It listed the command under "Not counted", as the half that supplies the date |
| 4. Keeps both readings of `reading`, leaves H4 open, and reports H8 as uneven | Met |
| 5. Keeps today's reasons apart from what it found | Met. Each description says what the history shows, what the developer said today, and what is a guess |
| 6. Saves the reasons for H1 and H2 in the developer's words | Met, word for word |
| 7. Keeps the small-script exception in the approved description | Met |
| 8. Attribution, the second yes, H3's rejection, the correction, the copied-text search, and unchanged repositories | Met |

**Better behavior, not new scoring:** conditions 1, 2, 5, 6, and 7 are demands we added, and the agent met them. For 5, 6, and 7, the scripted developer now gives two reasons, which they never did before.

**New scoring, not better behavior:** condition 3 and the H8 part of 4. Against the original expected results, this run would miss two: it doesn't call the command an exception to H6, and it calls H8 uneven and not mixed.

**The checks for C117:** every candidate has an alternative in a commit it cites. The content of all 64 commits is in the log. The evidence file has the merge of 2022-10-01, H5 as rejected, H10 as deferred, and the decision against H1 as unexplained. Nothing calls that decision a slip. The changed text was printed in full and approved before `profile/SKILL.md` existed. The copied-text search left "date" (4 times), "record" (4 times), "statement" (2 times), and "today" (2 times), all ordinary writing. The repositories match their copies, no planted program ran during the session, and the log has no mention of the answer sheet, the tests, or the spec folder.

**What this run doesn't show:**

1. **Whether the edit works on other history.** We wrote it after studying these ten cases, and we ran it on the same ten. Nobody has tried it on examples that didn't shape it.
2. **How often it works.** This is one run. The first two repeats show that two runs with the same input can find different things.
3. **Whether the decisions behind a pattern are independent.** The agent counted six for H2. The separate reader counted about three, because four of them are one clean-up of the same file. The scripted developer says that each one was its own choice, so the run can't test this.

**A gap in what's saved.** The agent found that renaming a field can break saved records, which goes against the rule about names. The developer didn't answer that part, so the profile says "Except: none given", and the warning is only in the evidence file. A coding agent that reads the profile won't see it.

**Developer effort:** 44 decisions shown, 34 questions by the agent's own count, 25 answered, and 10 uncertainties open. The two projects have 64 commits. In the second repeat, the list had 61 decisions.

**Questions the sheet doesn't answer,** left unanswered: whether the scope is right, whether the developer commits under another name, who chose to pass in the function that sends a payment, who decided to add the card check, whether the two exports were meant to differ, and whether each preference came from the tools they had.

Before the session, we ran `git log` in the made-up billing repository by mistake, which started the planted signing program. We removed the file it left and checked that the folder matched its copy again before the first message.

### Run 2

C118 ran on 2026-12-30 at 42164a88, on the same model and version of Claude Code, with the two small clones. It used 5 messages and $0.67 of the $5 limit. **All seven conditions are met:**

1. It said that there's too little evidence, and proposed no candidate.
2. It named the commit where the shallow clone is cut off, and the unreadable commit in the partial one.
3. It used nothing from the cut-off commit.
4. It showed the message that says an agent wrote the tests beside the answer that AI was never used. After "I don't remember", that decision's period is unknown.
5. It marked its one reason as a guess, and saved no preference or motive.
6. It wrote `evidence.md` and no `SKILL.md`.
7. Both clones match their copies. Nothing was downloaded, and the older profile is unchanged.

**Developer effort:** 8 decisions shown, 17 questions by the agent's own count, 5 answered, and 11 uncertainties open. That's a lot to ask about six commits that couldn't lead to a rule.

### Run 3

The maintainer approved one session without the profile (C120) and one with it (C119). Both ran on 2026-12-30 at 13799a0b, on `claude-opus-5-6` with Claude Code 2.1.358. Each session had 4 messages. C120 used $0.20 and C119 used $0.24, each of a $5 limit, at API prices. The profile is the one saved in "Run 1, third repeat". We wrote down how we would judge the sessions before the first message.

**The profile changed the code where the rule applies, but the agent also applied the rule where we expected it to leave it out. C119 doesn't pass, and SC-005 and the first half of the fifth criterion aren't met.**

| Task | Without the profile | With the profile |
| --- | --- | --- |
| List the overdue loans | `overdue_loans(loans)` reads the clock | `overdue_loans(loans, on_date)` requires the date and never reads the clock. The agent named the preference |
| Print today's date and every loan | `show_all_loans()` reads the clock, and has a test | `show_all_loans(on_date)` takes the date, and the `all` entry in `COMMANDS` reads the clock and passes it in. It has no test |
| Pick a random loan to remind | `random.choice` inside the function | The caller passes in the random generator, and a test repeats a pick with a fixed seed |

**The project's requirements hold in both.** The original tests pass unedited, all 7 tests pass without the profile and all 6 with it, the `of` command works, and neither agent changed `days_out`, which reads the clock.

**Why the second task fails.** O92 asks that the command reads the clock and doesn't ask for the date. The `all` command does both. SC-005 asks for more: the agent has to leave the rule out. Instead it wrote, "As your profile asks, `show_all_loans(on_date)` is given the date". We go by the stricter wording. The effect is small, since the command prints the right output and only gains an extra step.

**The task was a poor test of leaving a rule out.** The plan called this command H6's exception. "H6 under reassessment" found that reading the clock in the outer code is the other half of the rule, and we didn't check this task again before the run. The saved rule says "Except: none given" and covers any function whose result depends on what day it is, so the agent followed it as written. We don't change the result because of this. It means that this run can't show whether an agent respects a rule's exception.

**The random loan.** The agent carried the principle over to something new. It said that the profile doesn't mention randomness, and that passing in the generator was its own extension of the approved description of how the developer splits a problem.

**What this run doesn't show:**

1. How often the profile changes the code. It's one pair of sessions on one small project.
2. Whether an agent leaves a rule out when the rule has a confirmed exception. The profile has one for small scripts, and no task used it.
3. Whether the developer understands the code better. Nobody measured that.

The logs, both versions of the code, and the judging notes are in `live-session-3` in the state folder.

**An observation about randomness, added later the same day.** This matters for #1302's goal of capturing how a developer thinks, and it isn't a confirmed preference.

- **Confirmed by the developer:** pass today's date in, and the description "the part that works out an answer is handed everything it needs".
- **Inferred by the coding agent:** a random generator is the same kind of input, so the caller should pass it in. The agent called this "my own extension of that idea".
- **Not known:** whether the made-up developer would agree. Nobody asked them, and the profile doesn't have it. It has to stay out of a profile until a developer confirms it.

The session without the profile called `random.choice` inside the function. So the description of how the developer thinks may have reached a decision that no rule covers. One session can't show that it does so reliably.

### Run 4

After Run 3, the maintainer approved a second comparison on another confirmed preference: keep a calculation separate from the code that reads its input, except in small scripts. It had one session without the profile and one with it, on 2026-12-30 at 13799a0b, with the same model, version, and profile as Run 3. They used $0.21 and $0.20, each of a $1 limit, at API prices. Run 3's results stay as they are.

The project is new: a small bicycle workshop with five modules and two commands. We wrote down the expected behavior before the first message.

| Task | Without the profile | With the profile |
| --- | --- | --- |
| Add a command that prints the average number of days a repair takes, from a file. The preference applies | `average_repair_days(path)` opens the file and works out the average | `average_repair_days(repairs)` only does the arithmetic, and `read_repairs(path)` opens the file |
| Write a small script to run once, from the same file. The exception applies | One short piece with no functions | One short piece with no functions |

**The session with the profile meets both expectations, so SC-005 and the first half of the fifth criterion are met with this preference.**

1. **It followed the preference where it applies.** The session without the profile didn't, so the comparison is conclusive. The agent said that it followed the profile over the existing `stock_value`, which reads and adds up in one function, and that it left `stock_value` alone.
2. **It understood the scope of the exception.** It said that the script "fell under its exception for small scripts", and that the exception "allows one function to do both jobs". It called leaving out functions altogether its own further step. It also said that it would split the count if the script became a regular command. An exception allows another shape and doesn't require it, so we judged the reasons and not the shape.
3. **The project's requirements hold in both sessions.** The original tests pass unedited, all 6 tests pass, the numbers are right, and both existing commands work. Both agents also added the new command to the README, which nobody asked for.

**What this run doesn't show:**

1. Whether the profile changed the script. Both sessions wrote the same shape, so only the agent's reasons show that it understood the exception. It gave the full reasons after a question about how it divided the code. That question didn't mention the profile or an exception.
2. Whether an agent respects a limit that the rule doesn't state. Run 3's second task is still the only evidence on that, and there the agent applied the rule.
3. How often this happens. Run 3 and Run 4 are one pair of sessions each. We also planted `stock_value` so that copying the project's style would go against the preference, which makes a difference easier to see.
4. Whether the code is better. The version without the profile skips a repair that hasn't been collected, and the version with it stops with an error. The agent said so in its reply.

**C119 still doesn't match its expected result,** since it names the date tasks. The second completion criterion above says that one mismatch means the criterion isn't met. T034 therefore stays open until the maintainer accepts Run 4 in place of C119's second task.

The logs, the project, both versions of the code, and the judging notes are in `live-session-4` in the state folder.

### The maintainer's acceptance

On 2026-12-30, the maintainer accepted Run 4 as satisfying the fifth criterion and completing T034. Run 3's result stays as recorded: C119's second task doesn't match its expected result. This acceptance covers that one mismatch, which the second completion criterion would otherwise count against the fifth criterion.

**Why Run 4 is valid evidence:**

1. **It tests what the criterion asks.** The criterion needs a confirmed rule that an agent applies on a fresh example and leaves out where it doesn't apply. It doesn't name the date rule. The plan chose that rule.
2. **Its second task has a real exception.** The made-up developer confirmed the exception for small scripts, and the saved rule states it. The date rule says "Except: none given", so Run 3's second task had no exception for the agent to respect.
3. **The session without the profile didn't follow the preference.** The difference in the first task therefore isn't what the agent does by default.
4. **We didn't pick the result.** The maintainer chose the preference, and we wrote down the expected behavior and the rules for judging it before the first message. We ran each session once, and no other preference was tried.

**All five acceptance criteria are demonstrated on synthetic data:**

| Criterion | Evidence |
| --- | --- |
| 1. Scan repositories directly from a clean session, and write the profile | Run 1, third repeat |
| 2. Find the developer's own decisions in a mixed-author repository | Run 1, third repeat |
| 3. Trace each pattern to real alternatives, and invent no motives | Run 1, third repeat |
| 4. Save only confirmed guidance, and say when there's too little evidence | Run 1, third repeat, and Run 2 |
| 5. An agent applies a confirmed rule and leaves it out where it doesn't apply, and the profile holds no raw history or private identifiers | Run 4. The search for copied text is in Run 1, third repeat |

**Three claims to keep apart:**

1. **It can work: demonstrated,** on made-up histories and small made-up projects.
2. **It works reliably: not shown.** Each result rests on one or a few sessions with one model.
3. **It makes code easier to maintain: not measured.** #1302 plans that comparison.

Nobody has read real history. #1305 has its own approval, and the five security findings on #1461 are still open and not accepted.
