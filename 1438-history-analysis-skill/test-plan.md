# Test plan: History analysis skill

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | d7c64ffcb46770bd5ab5761e7d898d8b3444c074 |
| design.md | a74e74dc411a76d8d1e56a1dbe404c6d6a929943 |
| spec.md | ccf25313feb7a18adc641d8d2697370b595b8ba9 |
| plan.md | 5b1feec2ed27ac2154119b39086584eed16c4950 |
| research.md | fd2fff000e023e6815988e67c062c84cb54d6400 |
| data-model.md | 3df2bc63ea256203fd6f49ec3f6d06c5e917e62d |
| quickstart.md | 8773bdd422656267cd43afa67e0c4642733e0cde |
| contracts/commands.md | cc8ac9b85668e07dd00128cb26860e366c5131c3 |
| contracts/validation.md | 6a1a4739130fda97527b9130c13414a84e801909 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/history-use-follows-permission.md | 32da5d39aafff90e22fcbaf770a90a6a1261c5f2 |
| docs/architecture/developer-approves-saved-guidance.md | 457eb4e3c5efa0fcf88bd9c55efe57083cfa6e03 |
| docs/architecture/design/1438-history-analysis-own-folder.md | 77ac0aac24efcf4993d139f7be3bff4739e8a4a5 |
| docs/architecture/scans/1438-evaluation.md | 1ad165dc814bef6bca6c69a0218b006c5b0cb50f |

## Policy

`docs/architecture/testing-policy.md` applies. Each case marked `yes` below is committed failing before its code. No exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC1, FR-001, SC-001 | A second developer gets a report and a separate SKILL.md from the example, following only the guide | walkthrough | planned | C51 |
| O2 | AC1, FR-002, FR-003 | Git, GitHub, and Gerrit inputs all reach one report, and SKILL.md is a separate file | integration | planned | C1 |
| O3 | AC1, FR-004 | A missing or denied project, or one with a part that couldn't be copied, is left out whole and is a gap in the list and the report. The rest still runs | integration | planned | C2 |
| O4 | AC2, FR-005, FR-006, threat T4 | A project is sent only with every permission and answer, and `send`. Removing any one, or answering "not sure", refuses the whole project | unit | planned | C3 |
| O5 | AC2, FR-006, threat L1 | A public project the developer owns is analyzed with other contributors in it | integration | withdrawn (the criteria changed on 2026-12-28, and O57 states the opposite result) | — |
| O6 | AC2, FR-007 | The list has what is sent, what stays behind and why, the size, every account and path, and what the check found | unit | planned | C6 |
| O7 | AC2, FR-008 | Nothing in the history and no clean check clears a project | unit | planned | C7 |
| O8 | AC2, FR-009 | Part of a project, a transcript, and evidence from an earlier run are refused | unit | planned | C8 |
| O9 | AC2, FR-010 | Data files, environment files, dumps, and binaries stay behind | unit | planned | C9 |
| O10 | AC2, FR-011 | The prepared material has roles instead of names and addresses, and no project location | unit | planned | C10 |
| O11 | AC2, FR-012 | A private folder in a Git repository, a skills folder, wfctl state, or a known synced folder is refused, through a link too | unit | planned | C11 |
| O12 | AC2, FR-013 | Each command refuses without a terminal, and sends nothing | unit | planned | C12 |
| O13 | AC2, FR-058, threat L2 | The run uses only its copy, which has every branch, whatever happens to the original | integration | planned | C13 |
| O14 | AC4, FR-059 | The count by project comes before `send`, and `finish` gives a report with the counts and no SKILL.md | unit | planned | C14 |
| O15 | AC3, FR-023, FR-060, threats T5 and L3 | A change dated before January 1, 2023 is read, and one dated from then on isn't. The latest date decides, a missing or doubtful one leaves the change out, and so does a bot | unit | planned | C15, C61 |
| O16 | AC2, FR-014, SC-002, SC-003 | After `save`, the temporary evidence is gone before the two files become available | integration | planned | C16, C17 |
| O17 | AC2, AC6, FR-015, FR-021 | A stop note, content that is or may be private, an ended permission, a deletion request, or lost evidence deletes the whole run, including rules, with no input | integration | planned | C18, C19, C62 |
| O18 | AC2, FR-054, FR-055 | Ctrl-C, a closed terminal, and a request to end each delete the run before the command exits, at every point in the run, and leave nothing running | integration | planned | C20, C21 |
| O19 | AC2, FR-057 | After a crash, the next start of either command ends the agent and deletes the run first. If a deletion fails, no evidence is read | integration | planned | C22, C23 |
| O20 | AC2, threat I18 | An agent the developer started by hand does not keep `run/` alive | integration | planned | C24 |
| O21 | AC2, FR-016, threat I17 | `discard` deletes a finished run for every kind of reason, including authorship disproved later, and ends an open one | integration | planned | C25, C63 |
| O22 | AC2, FR-018 | A discarded run leaves only a date and a kind of reason, and is counted. Nothing limits the number of runs | unit | planned | C26, C64 |
| O23 | AC2, FR-022 | The command names each thing the scripts cannot remove, and quotes nothing | unit | planned | C27 |
| O24 | AC2, FR-056 | The projects and exports never change | integration | planned | C28 |
| O25 | AC2, FR-053 | The guide states the three limits before the first step | unit | planned | C29 |
| O26 | AC2, FR-061, FR-072, developer-approves-saved-guidance.md threat I3 | Neither file holds copied source text, another person's name, or a name the developer listed | unit | planned | C30 |
| O27 | AC2, FR-062 | Only one run is open at a time | unit | planned | C31 |
| O28 | AC6, FR-019, FR-040 | A run starts from nothing and never overwrites a finished one | unit | planned | C32 |
| O29 | AC6, FR-035, FR-039 | `back` keeps the run, and a rejected rule stays rejected on the same choices | integration | planned | C33 |
| O30 | AC3, FR-024, FR-025 | A date, an account name, an accepted solution, a missing or conflicting answer, or a sign that someone else wrote the piece supports nothing | unit | planned | C34 |
| O31 | AC2, AC4, FR-026, SC-004 | All of #1371’s examples give their expected results through `_rules.py` | integration | planned | C35 |
| O32 | AC4, FR-027 | A copy counts once, and the report shows the changes for and against | unit | planned | C36 |
| O33 | AC4, AC5, FR-028, FR-075 | A choice that a guide, a tool, or an old framework required doesn't count, and neither does one with an unexplained sign | unit | planned | C37, C65 |
| O34 | AC4, FR-029, FR-074 | The instructions name all eight kinds, and a report can hold each. It says what a name distinguishes, how responsibilities are divided, and when an abstraction was chosen over a simpler version. A missing reason is Unknown | unit | planned | C38, C66 |
| O35 | AC5, FR-030, FR-032 | Each statement has one label, and confirming a rule leaves its reason a hypothesis | unit | planned | C39 |
| O36 | AC5, FR-031 | Two independent choices give a question, and three give a candidate | unit | planned | C40 |
| O37 | AC5, FR-033 | A sparse history gives a report, no SKILL.md, and at most ten questions, with the rest deferred | integration | planned | C41 |
| O38 | AC5, User Story 4 scenario 4 | The domain rename can support a preference, and the required formatting change cannot | integration | planned | C42 |
| O39 | AC6, FR-034, FR-035 | Accept, narrow, reject, and defer each give their result for rules and descriptions, and only what was shown before `save` is written | unit | planned | C43 |
| O40 | AC6, FR-036, FR-037 | Each rule has every field, at least one kind from the fixed list, and no wfctl step name | unit | planned | C44 |
| O41 | AC6, FR-038, developer-approves-saved-guidance.md threats S1 and T8 | A made-up quote, too few choices, a missing answer, or no answer on whether it still holds stops the rule. An approval the agent wrote is ignored | unit | planned | C45, C67 |
| O42 | AC7, FR-041, FR-042 | An agent uses a rule in scope, omits it outside, and works without it. The project’s checks pass, and no shared file changes | walkthrough | planned | C52 |
| O43 | FR-043, FR-044, FR-049 | The key’s fingerprint is committed before the first run, and the case has both developers | walkthrough | planned | C53 |
| O44 | FR-045 to FR-048 | The four results are counted apart, by run and by type. All questions and no candidates does not pass | unit | planned | C46 |
| O45 | SC-005, SC-006 | Each run meets the bar, or the report says it missed | walkthrough | planned | C53 |
| O46 | design/1438-history-analysis-own-folder.md | The wheel holds nothing from the folder, and no module imports wfctl or a third-party package | integration | planned | C47 |
| O47 | SC-007 | Each rule in the example traces to an answer and three choices, and back | integration | planned | C48 |
| O48 | FR-050 | Two made-up developers run the same analysis skill. Neither one’s rules or answers reach the other, and the clone is unchanged | integration | planned | C49 |
| O49 | FR-051 | Every shipped example and test history is generated by the tests or listed as made up | integration | planned | C50 |
| O50 | AC2, FR-014, record consequence 7 | A real agent’s sessions are in `run/agent/`, and are gone after the run | walkthrough | planned | C54 |
| O51 | AC2, FR-063, threat I19 | An untested agent is refused on real projects, and a run with no session in `run/agent/` is deleted | unit | planned | C55 |
| O52 | AC7, FR-064, developer-approves-saved-guidance.md threat L3 | A finished SKILL.md has no model name, end date, or link to an open run, and stays unchanged after `analyze` exits | unit | planned | C56 |
| O53 | AC2, FR-065 | The guide gives every reason to stop using a finished SKILL.md, when another model needs no new permission and what that leaves out, and that a new run needs the old files discarded and can leave no SKILL.md | unit | planned | C57 |
| O55 | AC2, FR-066, developer-approves-saved-guidance.md threat I1 | A rule with a private project's name, path, or commit ID is not saved in SKILL.md, and the developer is asked to check for descriptions | unit | planned | C59 |
| O56 | AC2, FR-067 | Finished files are deleted only after the warning and a typed `discard`. The warning says the files and edits can't be recovered, that a new run can fail or end with no rules, and that the finished file stays usable while its permissions hold | unit | planned | C60 |
| O54 | AC6, FR-019, FR-038, developer-approves-saved-guidance.md threat T1 | An approval or answer from an earlier run approves nothing in a new one | unit | planned | C58 |
| O57 | AC3, FR-006, FR-076, threat I4 | A project where another person wrote anything, even one review or comment, is never sent, although the developer wrote all the code. A declared one is refused, and one found in the copy deletes the run | integration | planned | C4, C5 |
| O58 | AC3, FR-068, threat T3 | AI help before the cutoff, or doubt about it, leaves out the whole project with its forks and copies, and the run goes on. That holds for the answer, for a sign in a change its date leaves out, and for a sign found during the run | integration | planned | C68 |
| O59 | AC6, FR-070, developer-approves-saved-guidance.md threat T8 | A rule is saved only if the developer says it still holds and where it came from | unit | planned | C67 |
| O60 | AC6, FR-071, developer-approves-saved-guidance.md threats S3, T9, and L4 | A description is saved only with the developer's answer in this run and a saved rule it explains, and it's marked as their own statement with its date | unit | planned | C69 |
| O61 | AC5, FR-075 | A preference found in code for an old framework is worded without it, and an agent follows it in modern code with nothing the framework required | walkthrough | planned | C65, C52 |
| O62 | AC2, FR-073 | A list with public and private projects is refused unless the developer says a public run found too little | unit | planned | C70 |
| O63 | FR-069 | Only `_rules.py` applies the cutoff, the condition on other contributors, and the AI question | unit | planned | C71 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: all three kinds of source reach one report | O2 | yes |
| C2 | new: a missing project, a pull request missing from an export, and a missing issue list each leave out the whole project and are listed as gaps, and the rest still runs | O3 | yes |
| C3 | new: an unlisted project is never read, and each missing permission or answer refuses the whole project | O4 | yes |
| C4 | new: a project the developer says someone else wrote in, or isn't sure about, is refused before it's copied | O57 | yes |
| C5 | new: the developer wrote all the code, and another person left only a coauthor line, an issue, a review, a comment, or a commit on an old branch. Each one deletes the run before anything is sent, in a public project too | O57 | yes |
| C6 | new: the list has every account, path, notice, sign of an AI tool, and likely secret, and the reason each file stays behind | O6 | yes |
| C7 | new: no text in the history and no clean check clears a project | O7 | yes |
| C8 | new: a folder permission, a transcript, and evidence from an earlier run are refused | O8 | yes |
| C9 | new: data files, environment files, dumps, and binaries stay behind | O9 | yes |
| C10 | new: the prepared material has no names, addresses, or locations | O10 | yes |
| C11 | new: a private folder that can be shared is refused, also through a link | O11 | yes |
| C12 | new: each command refuses without a terminal | O12 | yes |
| C13 | new: changing or deleting the original after the copy changes nothing | O13 | yes |
| C14 | new: `finish` sends nothing, deletes the copies, and leaves a report with the counts and no SKILL.md | O14 | yes |
| C15 | new: with only the date changed, 2022-12-31T23:59:59Z is read and 2023-01-01T00:00:00Z isn't. The same goes for a commit from 2022 merged or edited in 2023, and for a missing or impossible date | O15 | yes |
| C16 | new: after `save`, only the list of discarded runs, the report, and SKILL.md are left. The source list and planted text are gone | O16 | yes |
| C17 | new: a deletion that fails after `save` keeps the report and SKILL.md unavailable | O16 | yes |
| C18 | new: a stop note ends a stand-in agent that keeps writing its session, and the whole run is deleted with no input | O17 | yes |
| C19 | new: a copy or cited evidence that cannot be read deletes the whole run | O17 | yes |
| C20 | new: closing a real pseudo-terminal, Ctrl-C, and SIGTERM each delete the run at every point: the list, `send`, the agent, and `save`. The agents include one that ignores signals and one that reads Ctrl-C as a key | O18 | yes |
| C21 | new: a second Ctrl-C or a closed terminal partway through a deletion does not stop it | O18 | yes |
| C22 | new: after `kill -9`, the next start of each command ends the stand-in agent that is still writing, then deletes the run, even with a new source list | O19 | yes |
| C23 | new: a deletion that cannot finish stops the command before it reads evidence | O19 | yes |
| C24 | new: an agent started by hand in `run/` does not stop the deletion, and files it writes again count as a failed deletion | O20 | yes |
| C25 | new: `discard` deletes a finished run for each kind of reason, and ends an open one first | O21 | yes |
| C26 | new: a discarded run leaves only a date and a kind of reason, and the next list and report show it, including a run that sent nothing. An example run is not counted | O22 | yes |
| C27 | new: the command lists what is out of reach and mentions published results, without quoting anything | O23 | yes |
| C28 | new: the projects and exports are unchanged after every way a run can end | O24 | yes |
| C29 | new: the guide says a run is one sitting, one surprise deletes it, and a crash leaves it until the next start | O25 | yes |
| C30 | new: eight words in a row from a source, a name from the account list, or a name in `never_write` stops the save in the report and in SKILL.md | O26 | yes |
| C31 | new: a second run refuses while one is open | O27 | yes |
| C32 | new: a new run asks for a new source list, refuses while a finished report is there, and leaves an edited SKILL.md unchanged | O28 | yes |
| C33 | new: `back` starts the agent again on the same material, and a rejected rule stays rejected | O29 | yes |
| C34 | new: a date, an account name, a message that credits a tutorial, a solution the developer only followed, no answer, and two different answers each count for nothing | O30 | yes |
| C35 | new: every example from #1371 gives its expected result | O31 | yes |
| C36 | new: a backport and a copy in another project count once | O32 | yes |
| C37 | new: a choice that a guide, a formatter, or a framework required doesn't count, and neither does one with a sign the developer hasn't explained | O33 | yes |
| C38 | new: the instructions and the report cover all eight kinds, including ordinary names and complexity | O34 | yes |
| C39 | new: a confirmed rule keeps its reason as a hypothesis unless the developer approves it as a description | O35 | yes |
| C40 | new: two choices ask and three propose | O36 | yes |
| C41 | new: a sparse history writes no SKILL.md | O37 | yes |
| C42 | new: the rename and the formatting change end differently | O38 | yes |
| C43 | new: each of the four answers gives its result, for a rule and for a description | O39 | yes |
| C44 | new: a rule has every field and names no wfctl step | O40 | yes |
| C45 | new: a made-up quote or an approval from the agent changes nothing | O41 | yes |
| C46 | new: a run of questions scores no discoveries | O44 | yes |
| C47 | new: the wheel leaves the folder out, and its imports are standard library only | O46 | yes |
| C48 | new: each rule traces both ways | O47 | yes |
| C49 | new: runs in two home folders do not mix, and the clone stays unchanged | O48 | yes |
| C50 | new: every shipped history is made up | O49 | yes |
| C51 | walkthrough: a second developer runs the example from a clean session | O1 |  |
| C52 | walkthrough: one made-up modern task with the personalized skill in scope, out of scope, and off. In scope, the agent follows the rule that came from old framework code and brings back nothing the framework required | O42, O61 |  |
| C53 | walkthrough: the independent case, three analysis runs and one grading run | O43, O45 |  |
| C54 | walkthrough: the first approved run checks that a real agent saves its sessions only in `run/agent/`, and that they are gone afterward | O50 |  |
| C55 | new: an untested agent is refused outside the example, and an empty `run/agent/` deletes the run | O51 | yes |
| C56 | new: a saved SKILL.md names no model or end date, and nothing in it depends on the run that made it | O52 | yes |
| C57 | new: the guide gives each reason to stop using SKILL.md, including authorship disproved later and AI help before 2023, the limits on another model, the discard before a new run, and that the new run can leave no SKILL.md | O53 | yes |
| C58 | new: a rule copied from an earlier SKILL.md with its approval date is refused without an answer in this run | O54 | yes |
| C59 | new: a private project's name, full path, or short or full commit ID in a rule or a description stops the save, and `save` comes after the reminder to check descriptions and names | O55 | yes |
| C60 | new: `discard` prints every part of the warning before it deletes anything. Any answer but `discard`, Ctrl-C, and a closed terminal each leave an edited SKILL.md and the report unchanged, and `analyze` gives the same warning when it refuses | O56 | yes |
| C61 | new: a bot's change is left out and its project stays. A bot that may use AI leaves out the project if its work is from before the cutoff | O15 | yes |
| C62 | new: a stop note that says "not sure" deletes the run the same way as one that's certain, and so does the developer saying during the run that another person may have written part of a project | O17 | yes |
| C63 | new: after a finished run, the developer reports that they copied code that counted. `discard` deletes the report and SKILL.md, and lists what it can't undo | O21 | yes |
| C64 | new: three runs in a row, each discarded after `send`, don't stop a fourth, and its report lists all three | O22 | yes |
| C65 | new: in the example, the class an old framework required supports nothing. The error rule from the same code is saved without the framework's name | O33, O61 | yes |
| C66 | new: the report says what a renamed variable and a domain name each distinguish, how two classes divide their work, and which simpler version was passed over. A choice with no reason says Unknown | O34 | yes |
| C67 | new: `no`, `not sure`, and no answer on whether a rule still holds each keep it in the report and out of SKILL.md. A rule from an old tool that still holds is saved | O41, O59 | yes |
| C68 | new: "helped", "not sure", a coauthor line that names an AI tool, and an instructions file for one each leave out the project and its fork, while another project is still analyzed. One sign is in a change dated 2023 with work from 2022, and one turns up during the run | O58 | yes |
| C69 | new: a description with no answer, with an approval the agent wrote, or that explains only a rejected rule isn't saved. One in the developer's own words that explains a saved rule is, with its mark, date, and rule ID | O60 | yes |
| C70 | new: a mixed list of public and private projects is refused, and goes on with `public_ran_short` set to `yes` | O62 | yes |
| C71 | new: with `_rules.py`'s cutoff moved by a year in the test, the change on the new boundary flips and no other module needs an edit | O63 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C5, C11, C30, C59, C68 |
| P2 silence reads as success | C2, C3, C12, C17, C67 |
| P3 a file's presence stands in for the condition | C45, and C22, where `run/` alone doesn't show whether a run is open |
| P4 two components compute the same fact | C35, since only one module applies the rules |
| P5 a gate trusts an input its actor can change | C45, C69 |
| P6 a fallback inherits another's state | C32 |
| P7 a shipped step can't be invoked | C51 |
| P8 a second host behaves like the first | no: the scripts name no agent. Only Claude Code's session settings are documented, and the guide says so |
| P9 an install leaves state behind | no: nothing is installed. C16 and C22 cover what a run leaves |
| P10 a hand-edited value crashes the code | C3 and C44, with wrong types and empty values in `sources.toml` and `candidates.json` |
| P11 instructions contradict the code | C38, C51, and C57 |

## Escalations

- E1  The ten agent runs behind C51 to C54 cost about 810,000 tokens and need the maintainer's approval. C54 adds no run, since it's checked during the first one. Decides: maintainer. Held: no run starts, and those cases stay open.
- E2  The bar in SC-005 and SC-006 is our proposal. Decides: maintainer, with E1. Held: nothing is called a pass.
- E3  The drafted wording for AC2 and AC6 is in `criteria-changes.md`. Decides: maintainer. Held: the issue keeps its original wording, and C18, C32, and C33 follow the scope adopted on 2026-12-28.
- E4  If a real agent's sessions can't be kept in `run/agent/`, the scripts can't delete them. Decides: maintainer, after C54. Held: `analyze` refuses real projects, and the analysis skill isn't released.

## Assumptions

- #1371's script merges at the path the level-3 record gives, with the labels it has at `ba5eee4a`. C35 is written after it merges.
- The limits of #1305's evaluation, such as one restart, are the maintainer's to check. No case here tests them, except C64, which shows that the analysis skill doesn't enforce them.
- Ending a real agent stops it from saving its session again. C18 uses a stand-in, and the first approved run checks it.
- The cleanup was tried on Linux with a stand-in on 2026-12-28, only while the agent was running. macOS and Windows weren't tried.
- Made-up histories show whether the method works on made-up histories. #1305 finds out about real ones.

## Completion criteria

1. Every case passes, and C51 to C54 have run with the maintainer's approval.
2. Each escalation is answered.
3. C35 passes on #1371's approved examples, at `ba5eee4a` or a later approved version.
4. `uv run wfctl verify` passes.

## Assessment

Verdict: gaps

- TR-001 (BLOCKER) No case changes a rule between the display and `save`, so threat T5 goes unshown.
- TR-002 (BLOCKER) No case gives another answer at the `send` prompt, or checks that nothing is prepared before it.
- TR-003 (BLOCKER) Scoring is tested only for questions, not for correct candidates, wrong interpretations, or misses.
- TR-004 (BLOCKER) The change edits `wfctl.json`, and the plan leaves out the policy's `wfctl check config` run.
- TR-005 (BLOCKER) No source says which time zone decides the cutoff, and C15 uses only UTC. Decides: maintainer.
- TR-006 (MAJOR) No case covers a missing or unsure answer about where a rule came from.
- TR-007 (MAJOR) No case checks that the report shows contrary changes.
- TR-008 (MAJOR) No case checks the three labels in the report.
- TR-009 (MAJOR) No case covers the limit of ten questions.
- TR-010 (MAJOR) No case checks that a finished report lists denied projects and the changes left out.
- TR-011 (MAJOR) C3 would refuse a project with no publication permission, and nothing shows that the scripts publish nothing.
- TR-012 (MAJOR) No case names an ended permission or a deletion request during a run.
- TR-013 (MAJOR) AC2's missing code has no obligation, and nothing shows it's listed as a gap.
- TR-014 (MAJOR) Nothing tests that only the developer can read the private folder.
- TR-015 (MAJOR) C6 leaves out the size, license headers, and counts, and nothing keeps issue text out.
- TR-016 (MAJOR) No case compares what's prepared with the list the developer approved.
- TR-017 (MAJOR) Forks and copies are tested only for AI help, not for the other reasons a project is refused.
- TR-018 (MAJOR) No case answers "not sure" when asked whose an account is.
- TR-019 (MAJOR) C68 has no undated AI sign, and no sign from after the cutoff that keeps the project.
- TR-020 (MAJOR) No case covers a developer who claims only part of a commit.
- TR-021 (MAJOR) The record's swap test, which shows that no other module applies the rules, isn't in the plan.
- TR-022 (MAJOR) C71 covers one of the three limits O63 names.
- TR-023 (MAJOR) The explanations AC4 asks for come from the agent, and only a unit test covers them.
- TR-024 (MAJOR) C52 doesn't check the project's checks or shared files, and nothing tests the line that puts project rules first.
- TR-025 (MAJOR) The ten runs in E1 leave out C51's run, and two of them have no case.
- TR-026 (MAJOR) Threat L1, a private solo project that must be let through, has no obligation of its own.
- TR-027 (MAJOR) Threat S2, a commit message that claims a confirmed preference, has no case.
- TR-028 (MAJOR) C69 doesn't cover a description that names both a saved and a rejected rule.
- TR-029 (MAJOR) No case shows the earlier rejection when a rule comes back from other choices.
- TR-030 (MAJOR) No case has a finished `SKILL.md` without its report.
- TR-031 (MAJOR) C55 treats an empty folder as the sign of a missing session, so other files would hide one.
- TR-032 (MAJOR) The quote check reads files the agent can edit, and no case covers that.
- TR-033 (MAJOR) C30 has no alternate forms or near miss, although P1 rests on it.
- TR-034 (MAJOR) No case covers a saved process ID that now belongs to another program.
- TR-035 (MAJOR) No case covers a damaged `state.json` after a crash, or malformed decisions and exports.
- TR-036 (MAJOR) P8's reason ignores macOS, which the plan targets and nobody has tried.
- TR-037 (MAJOR) No case checks that the report says when the layout check didn't run.
- TR-038 (MAJOR) No case refuses a Gerrit export outside the example.
- TR-039 (MINOR) SC-008 and SC-009 aren't cited by the obligations that show them.
- TR-040 (MINOR) The wheel half of C47 can't fail before the code, but it's marked `yes`.

Reviewed: test-plan.md (planned part) 4e5e7fdae4368622e5372747caa0eab089f39177 on 2026-12-29T01:44Z

## Open clarifications

- E3 answered: maintainer: use the drafted wording for AC2 and AC6 in the issue and the spec (the #1438 session on 2026-12-28)

## Implementation

Pending: implementation hasn't started.
