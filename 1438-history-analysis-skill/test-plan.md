# Test plan: History analysis skill

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 53ab82227b3c5660d566772a2c5bb3e95bfe55fe |
| design.md | 8ffb5bf15acf6d985e81b2a4d31eff6cfa57c3f7 |
| spec.md | e7be9993942e65d39dc5cf6c2eaa065b2b19e453 |
| plan.md | 355eebde22f17a19bfff162ec602d45f14f9282c |
| research.md | 7a84de36717837d604c4df248e3bb8e91869a093 |
| data-model.md | 871abb9b53e00433dc893750bab3fe0da5e1af14 |
| quickstart.md | 59111288b6dc72c2e34ac776b5c2744ff1ddd83b |
| contracts/commands.md | cc1061ebb66c5725f330ee03ab036784080d1e0d |
| contracts/validation.md | 01bec92d0aa4ba760a6cc742dc9e34fcfe23dc7a |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/history-use-follows-permission.md | 5fafa8eb93c72f47bf6a353d45cd06b46bb2255c |
| docs/architecture/developer-confirms-run-preferences.md | 0f5e71a6bc01b0f739841cd08d9530c5cc27caa1 |
| docs/architecture/design/1438-history-analysis-own-folder.md | dfe8ebf81da746add44c10e000533f92cd4af347 |
| docs/architecture/scans/1438-evaluation.md | 1ad165dc814bef6bca6c69a0218b006c5b0cb50f |

## Policy

`docs/architecture/testing-policy.md` applies. Each case marked `yes` below is committed failing before its code. No exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC1, FR-001, SC-001 | A second developer gets a report and a separate SKILL.md from the example, following only the guide | walkthrough | planned | C51 |
| O2 | AC1, FR-002, FR-003 | Git, GitHub, and Gerrit inputs all reach one report, and SKILL.md is a separate file | integration | planned | C1 |
| O3 | AC1, FR-004 | A missing, denied, or partly read source is a gap in the list and the report, and the rest still runs | integration | planned | C2 |
| O4 | AC2, FR-005, FR-006 | A project is sent only with every permission and answer, and `send`. Removing any one refuses the whole project | unit | planned | C3, C4 |
| O5 | AC2, FR-006, threat L1 | A public project the developer owns is analyzed with other contributors in it | integration | planned | C5 |
| O6 | AC2, FR-007 | The list has what is sent, what stays behind and why, the size, and what the check found | unit | planned | C6 |
| O7 | AC2, FR-008 | Nothing in the history and no clean check clears a project | unit | planned | C7 |
| O8 | AC2, FR-009 | Part of a project, a transcript, and evidence from an earlier run are refused | unit | planned | C8 |
| O9 | AC2, FR-010 | Data files, environment files, dumps, and binaries stay behind | unit | planned | C9 |
| O10 | AC2, FR-011 | The prepared material has roles instead of names and addresses, and no project location | unit | planned | C10 |
| O11 | AC2, FR-012 | A private folder in a Git repository, a skills folder, wfctl state, or a known synced folder is refused, through a link too | unit | planned | C11 |
| O12 | AC2, FR-013 | Each command refuses without a terminal, and sends nothing | unit | planned | C12 |
| O13 | AC2, FR-058, threat L2 | The run uses only its copy, whatever happens to the original | integration | planned | C13 |
| O14 | AC4, FR-059 | The count by project and period comes before `send`, and fewer than three stops the run | unit | planned | C14 |
| O15 | AC3, FR-023, FR-060 | Work from before AI is sent by default. AI-assisted work and unknown periods come in only when listed, and are reported apart | unit | planned | C15 |
| O16 | AC2, FR-014, SC-002, SC-003 | After `save`, the temporary evidence is gone before the two files become available | integration | planned | C16, C17 |
| O17 | AC2, AC6, FR-015, FR-021 | A stop note, an ended permission, a deletion request, or lost evidence deletes the whole run, including rules, with no input | integration | planned | C18, C19 |
| O18 | AC2, FR-054, FR-055 | Ctrl-C, a closed terminal, and a request to end each delete the run before the command exits, at every point in the run, and leave nothing running | integration | planned | C20, C21 |
| O19 | AC2, FR-057 | After a crash, the next start of either command ends the agent and deletes the run first. If a deletion fails, no evidence is read | integration | planned | C22, C23 |
| O20 | AC2, threat I18 | An agent the developer started by hand does not keep `run/` alive | integration | planned | C24 |
| O21 | AC2, FR-016 | `discard` deletes a finished run, and ends an open one | integration | planned | C25 |
| O22 | AC2, FR-018 | A discarded run leaves only a date and a kind of reason, and is counted | unit | planned | C26 |
| O23 | AC2, FR-022 | The command names each thing the scripts cannot remove, and quotes nothing | unit | planned | C27 |
| O24 | AC2, FR-056 | The projects and exports never change | integration | planned | C28 |
| O25 | AC2, FR-053 | The guide states the three limits before the first step | unit | planned | C29 |
| O26 | AC2, FR-061 | Neither file holds copied source text or anyone else’s name | unit | planned | C30 |
| O27 | AC2, FR-062 | Only one run is open at a time | unit | planned | C31 |
| O28 | AC6, FR-019, FR-040 | A run starts from nothing and never overwrites a finished one | unit | planned | C32 |
| O29 | AC6, FR-035, FR-039 | `back` keeps the run, and a rejected rule stays rejected on the same choices | integration | planned | C33 |
| O30 | AC3, FR-024, FR-025 | An account name, a coauthored commit, an accepted agent change, or unsettled authorship supports nothing alone | unit | planned | C34 |
| O31 | AC2, AC4, FR-026, SC-004 | All of #1371’s examples give their expected results through `_rules.py` | integration | planned | C35 |
| O32 | AC4, FR-027 | A copy counts once, and the report shows the changes for and against | unit | planned | C36 |
| O33 | AC4, FR-028 | A choice a guide, tool, or reviewer required does not count toward a candidate | unit | planned | C37 |
| O34 | AC4, FR-029 | The instructions name all seven kinds, and a report can hold each | unit | planned | C38 |
| O35 | AC5, FR-030, FR-032 | Each statement has one label, and confirming a rule leaves its reason a hypothesis unless the developer gave it | unit | planned | C39 |
| O36 | AC5, FR-031 | Two independent choices give a question, and three give a candidate | unit | planned | C40 |
| O37 | AC5, FR-033 | A sparse history gives a report, no SKILL.md, and at most ten questions, with the rest deferred | integration | planned | C41 |
| O38 | AC5, User Story 4 scenario 4 | The domain rename can support a preference, and the required formatting change cannot | integration | planned | C42 |
| O39 | AC6, FR-034, FR-035 | Accept, narrow, reject, and defer each give their result, and only what was shown before `save` is written | unit | planned | C43 |
| O40 | AC6, FR-036, FR-037 | Each rule has every field, at least one kind from the fixed list, and no wfctl step name | unit | planned | C44 |
| O41 | AC6, FR-038 | A made-up quote, too few choices, or a missing answer stops the rule. An approval the agent wrote is ignored | unit | planned | C45 |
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
| O52 | AC7, FR-064, developer-confirms-run-preferences.md threat L3 | A finished SKILL.md has no model name, end date, or link to an open run, and stays unchanged after `analyze` exits | unit | planned | C56 |
| O53 | AC2, FR-065 | The guide says when to stop using a finished SKILL.md, when another model needs no new permission and what that leaves out, and that a new run needs the old files discarded and can leave no SKILL.md | unit | planned | C57 |
| O55 | AC2, FR-066, developer-confirms-run-preferences.md threat I1 | A rule with a private project's name, path, or commit ID is not saved in SKILL.md, and the developer is asked to check for descriptions | unit | planned | C59 |
| O56 | AC2, FR-067 | Finished files are deleted only after the warning and a typed `discard`. The warning says the files and edits can't be recovered, that a new run can fail or end with no rules, and that the finished file stays usable while its permissions hold | unit | planned | C60 |
| O54 | AC6, FR-019, FR-038, developer-confirms-run-preferences.md threat T1 | An approval or answer from an earlier run approves nothing in a new one | unit | planned | C58 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: all three kinds of source reach one report | O2 | yes |
| C2 | new: a missing export or project is a gap, and the rest still runs | O3 | yes |
| C3 | new: an unlisted project is never read, and each missing permission or answer refuses the whole project | O4 | yes |
| C4 | new: a private project with an author who has not agreed is refused, including a coauthor line and a reviewer in an export | O4 | yes |
| C5 | new: a public project with other contributors is analyzed | O5 | yes |
| C6 | new: the list has every author, path, notice, and likely secret, and the reason each file stays behind | O6 | yes |
| C7 | new: no text in the history and no clean check clears a project | O7 | yes |
| C8 | new: a folder permission, a transcript, and evidence from an earlier run are refused | O8 | yes |
| C9 | new: data files, environment files, dumps, and binaries stay behind | O9 | yes |
| C10 | new: the prepared material has no names, addresses, or locations | O10 | yes |
| C11 | new: a private folder that can be shared is refused, also through a link | O11 | yes |
| C12 | new: each command refuses without a terminal | O12 | yes |
| C13 | new: changing or deleting the original after the copy changes nothing | O13 | yes |
| C14 | new: two commits that could qualify stop the run, and the copies are deleted | O14 | yes |
| C15 | new: only the period before AI is sent by default, the three periods are reported apart, and the report lists commits it didn't read | O15 | yes |
| C16 | new: after `save`, only the list of discarded runs, the report, and SKILL.md are left. The source list and planted text are gone | O16 | yes |
| C17 | new: a deletion that fails after `save` keeps the report and SKILL.md unavailable | O16 | yes |
| C18 | new: a stop note ends a stand-in agent that keeps writing its session, and the whole run is deleted with no input | O17 | yes |
| C19 | new: a copy or cited evidence that cannot be read deletes the whole run | O17 | yes |
| C20 | new: closing a real pseudo-terminal, Ctrl-C, and SIGTERM each delete the run at every point: the list, `send`, the agent, and `save`. The agents include one that ignores signals and one that reads Ctrl-C as a key | O18 | yes |
| C21 | new: a second Ctrl-C or a closed terminal partway through a deletion does not stop it | O18 | yes |
| C22 | new: after `kill -9`, the next start of each command ends the stand-in agent that is still writing, then deletes the run, even with a new source list | O19 | yes |
| C23 | new: a deletion that cannot finish stops the command before it reads evidence | O19 | yes |
| C24 | new: an agent started by hand in `run/` does not stop the deletion, and files it writes again count as a failed deletion | O20 | yes |
| C25 | new: `discard` deletes a finished run, and ends an open one first | O21 | yes |
| C26 | new: a discarded run leaves only a date and a kind of reason, and the next list and report show it, including a run that sent nothing. An example run is not counted | O22 | yes |
| C27 | new: the command lists what is out of reach and mentions published results, without quoting anything | O23 | yes |
| C28 | new: the projects and exports are unchanged after every way a run can end | O24 | yes |
| C29 | new: the guide says a run is one sitting, one surprise deletes it, and a crash leaves it until the next start | O25 | yes |
| C30 | new: eight words in a row from a source, or a name from the author list, stops the save in the report and in SKILL.md | O26 | yes |
| C31 | new: a second run refuses while one is open | O27 | yes |
| C32 | new: a new run asks for a new source list, refuses while a finished report is there, and leaves an edited SKILL.md unchanged | O28 | yes |
| C33 | new: `back` starts the agent again on the same material, and a rejected rule stays rejected | O29 | yes |
| C34 | new: an account name, a coauthor, an accepted agent change, or a squashed pull request counts for nothing alone | O30 | yes |
| C35 | new: every example from #1371 gives its expected result | O31 | yes |
| C36 | new: a backport and a copy in another project count once | O32 | yes |
| C37 | new: a required choice does not count | O33 | yes |
| C38 | new: the instructions and the report cover all seven kinds | O34 | yes |
| C39 | new: a confirmed rule keeps its reason as a hypothesis | O35 | yes |
| C40 | new: two choices ask and three propose | O36 | yes |
| C41 | new: a sparse history writes no SKILL.md | O37 | yes |
| C42 | new: the rename and the formatting change end differently | O38 | yes |
| C43 | new: each of the four answers gives its result | O39 | yes |
| C44 | new: a rule has every field and names no wfctl step | O40 | yes |
| C45 | new: a made-up quote or an approval from the agent changes nothing | O41 | yes |
| C46 | new: a run of questions scores no discoveries | O44 | yes |
| C47 | new: the wheel leaves the folder out, and its imports are standard library only | O46 | yes |
| C48 | new: each rule traces both ways | O47 | yes |
| C49 | new: runs in two home folders do not mix, and the clone stays unchanged | O48 | yes |
| C50 | new: every shipped history is made up | O49 | yes |
| C51 | walkthrough: a second developer runs the example from a clean session | O1 |  |
| C52 | walkthrough: one made-up task with the personalized skill in scope, out of scope, and off | O42 |  |
| C53 | walkthrough: the independent case, three analysis runs and one grading run | O43, O45 |  |
| C54 | walkthrough: the first approved run checks that a real agent saves its sessions only in `run/agent/`, and that they are gone afterward | O50 |  |
| C55 | new: an untested agent is refused outside the example, and an empty `run/agent/` deletes the run | O51 | yes |
| C56 | new: a saved SKILL.md names no model or end date, and nothing in it depends on the run that made it | O52 | yes |
| C57 | new: the guide gives each reason to stop using SKILL.md, the limits on another model, the discard before a new run, and that the new run can leave no SKILL.md | O53 | yes |
| C58 | new: a rule copied from an earlier SKILL.md with its approval date is refused without an answer in this run | O54 | yes |
| C59 | new: a private project's name, full path, or short or full commit ID in a rule stops the save, and `save` comes after the reminder to check descriptions | O55 | yes |
| C60 | new: `discard` prints every part of the warning before it deletes anything. Any answer but `discard`, Ctrl-C, and a closed terminal each leave an edited SKILL.md and the report unchanged, and `analyze` gives the same warning when it refuses | O56 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C4, C11, C30, C59 |
| P2 silence reads as success | C2, C12, C17 |
| P3 a file's presence stands in for the condition | C45, and C22, where `run/` alone doesn't show whether a run is open |
| P4 two components compute the same fact | C35, since only one module applies the rules |
| P5 a gate trusts an input its actor can change | C45 |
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

- #1371's script merges at the path the level-3 record gives. Its labels and its examples' results at `b2cd1f10` can still change, so C35 is written after that.
- Ending a real agent stops it from saving its session again. C18 uses a stand-in, and the first approved run checks it.
- The cleanup was tried on Linux with a stand-in on 2026-12-28, only while the agent was running. macOS and Windows weren't tried.
- Made-up histories show whether the method works on made-up histories. #1305 finds out about real ones.

## Completion criteria

1. Every case passes, and C51 to C54 have run with the maintainer's approval.
2. Each escalation is answered.
3. C35 passes on #1371's approved examples, not its draft.
4. `uv run wfctl verify` passes.

## Assessment

Pending: plan review hasn't assessed this plan yet.

## Open clarifications

- E3 answered: maintainer: use the drafted wording for AC2 and AC6 in the issue and the spec (the #1438 session on 2026-12-28)

## Implementation

Pending: implementation hasn't started.
