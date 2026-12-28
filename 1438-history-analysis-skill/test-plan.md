# Test plan: History analysis skill

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | ba61c412a7883962c605c6859d973401fb94969a |
| design.md | b57ad85b2b13c1520ed6130cf09451b081944449 |
| spec.md | be4a9c4f21c1c1eadbe1bcf6a22f1de47360f230 |
| plan.md | c5d1546b081720d9ebd53262070a0d72d1bea0e8 |
| research.md | 38210724805f0816da44c05db357eea95a9177c3 |
| data-model.md | 9f8f469c8b705cb52886baa16222e0d8bc9c8862 |
| quickstart.md | a1e2f66ec8ebf40ea1305c50252daf93f35daa3c |
| contracts/commands.md | 4487234efce2ebab94b62907b76304a5e3b571d4 |
| contracts/validation.md | ad6f185953138d81128998361b61da2f8498c7d8 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/history-use-follows-permission.md | f1a363177d6aefa7e5e4ee6ab9a06d643d6db316 |
| docs/architecture/developer-confirms-history-preferences.md | d195b7ed0fc553f87b93c813aecc780d906450b4 |
| docs/architecture/design/1438-history-analysis-own-folder.md | d2d66e7b46c96c0cd5881d2ff85e2441232ccb33 |
| docs/architecture/scans/1438-evaluation.md | 1ad165dc814bef6bca6c69a0218b006c5b0cb50f |

## Policy

`docs/architecture/testing-policy.md` applies. Each case marked `yes` below is committed failing before its code. No exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC1, FR-001, SC-001 | A second developer gets a report and a separate SKILL.md from the example, following only the guide | walkthrough | planned | C40 |
| O2 | AC1, FR-002, FR-003 | Git, GitHub, and Gerrit inputs all reach one report, and SKILL.md is a separate file | integration | planned | C1 |
| O3 | AC1, FR-004 | A missing, denied, or partly read source is a gap in the list and the report, and the rest still runs | integration | planned | C2 |
| O4 | AC2, FR-005, FR-006 | A source is sent only with access, model analysis for the named model, storage, a shared folder, and `send`. Removing any one keeps it back | unit | planned | C3 |
| O5 | AC2, FR-007 | The list names each held file and its reason, and the size | unit | planned | C4 |
| O6 | AC2, FR-008 | A confidentiality word holds a file back, and no text in a file or message clears one | unit | planned | C5 |
| O7 | AC2, FR-009 | One held file holds the whole change, its copies, its review, and what an earlier run made from it, until the developer clears each item by name | unit | planned | C6 |
| O8 | AC2, FR-010 | A file renamed, moved, or copied from a held folder stays behind | unit | planned | C7 |
| O9 | AC2, FR-011 | The prepared folder has roles instead of names and emails, and no repository location | unit | planned | C8 |
| O10 | AC2, FR-012 | A private folder in a Git repository, a skills folder, wfctl state, or a known synced folder is refused, through a link too | unit | planned | C9 |
| O11 | AC2, FR-013 | Each command refuses without a terminal, and changes nothing | unit | planned | C10 |
| O12 | AC2, spec edge case on changed history | If a listed commit changes before `send`, nothing is copied | unit | planned | C11 |
| O13 | AC2, AC6, FR-015, FR-056 | After a deletion, the original repository is unchanged, and no planted text from the source is in the private folder, including answers, rules, hand edits, and sessions | integration | planned | C12 |
| O14 | AC2, FR-016 | Withdrawn access sets material aside. No command reads it, and the first command after its storage date deletes it | integration | planned | C13 |
| O15 | AC2, FR-017 | Withdrawn model analysis empties the source and the sessions from the agent’s folder, and moves its rules from SKILL.md to the report | integration | planned | C14 |
| O16 | AC2, FR-018 | Yes, no, and unknown answers and limits stay after a loss, and go on request, after which the choice is Unknown | unit | planned | C15 |
| O17 | AC2, AC6, FR-019 | A rule that used the lost part leaves SKILL.md, and one below three choices becomes a question | integration | planned | C16 |
| O18 | AC2, FR-020 | Without its markers, SKILL.md is renamed and the removal is unfinished. For content nobody permitted, it is deleted | unit | planned | C17 |
| O19 | AC2, FR-057 | `prepare` and `finish` refuse while a withdrawal in `sources.toml` or a removal is unfinished | integration | planned | C18 |
| O20 | AC2, FR-022 | The report names each thing the scripts can’t remove, and quotes none of the removed content | unit | planned | C19 |
| O21 | AC2, spec edge case on an interrupted removal | A removal that a crash stops at any step finishes on the next run | integration | planned | C20 |
| O22 | AC3, FR-023 | Confirmed work from before AI, AI-assisted work, and unknown periods are reported apart | unit | planned | C21 |
| O23 | AC3, FR-024 | An account name, a coauthored commit, or an accepted agent change supports nothing alone | unit | planned | C22 |
| O24 | AC3, FR-025 | Unsettled authorship stays Unknown and counts toward nothing | unit | planned | C22 |
| O25 | AC2, AC4, FR-026, SC-004 | All of #1371’s examples give their expected results through `_rules.py` | integration | planned | C23 |
| O26 | AC4, FR-027 | A backport counts once, and the report shows the changes for and against | unit | planned | C24 |
| O27 | AC4, FR-028 | A choice a guide, tool, or reviewer required doesn’t count toward a candidate | unit | planned | C25 |
| O28 | AC4, FR-029 | The analysis skill’s instructions name all seven kinds, and a report can hold each | unit | planned | C26 |
| O29 | AC5, FR-030, FR-032 | Each statement has one label, and confirming a rule leaves its reason a hypothesis unless the developer gave it | unit | planned | C27 |
| O30 | AC5, FR-031 | Two independent choices give a question, and three give a candidate | unit | planned | C28 |
| O31 | AC5, FR-033 | A sparse history gives a report, no SKILL.md, and at most ten questions, with the rest deferred | integration | planned | C29 |
| O32 | AC5, User Story 4 scenario 4 | The domain rename can support a preference, and the required formatting change can’t | integration | planned | C30 |
| O33 | AC6, FR-034, FR-035 | Accept, narrow, reject, and defer each give their result, and only rules shown before `save` are written | unit | planned | C31 |
| O34 | AC6, FR-036, FR-037 | Each rule has every field, at least one kind from the fixed list, and no wfctl step name | unit | planned | C32 |
| O35 | AC6, FR-038 | A made-up quote, too few choices, or a missing answer stops the rule. An approval the agent wrote is ignored | unit | planned | C33 |
| O36 | AC6, FR-039 | A rejected rule stays out on the same choices, and shows the earlier rejection on others | unit | planned | C34 |
| O37 | AC6, FR-040 | An edited SKILL.md isn’t overwritten | unit | planned | C35 |
| O38 | AC7, FR-041, FR-042 | An agent uses a rule in scope, omits it outside, and works without it. The project’s checks pass, and no shared file changes | walkthrough | planned | C41 |
| O39 | FR-043, FR-044, FR-049 | The key’s fingerprint is committed before the first run, and the case has both developers | walkthrough | planned | C42 |
| O40 | FR-045 to FR-048 | The four results are counted apart, by run and by type. All questions and no candidates doesn’t pass | unit | planned | C36 |
| O41 | SC-005, SC-006 | Each run meets the bar, or the report says it missed | walkthrough | planned | C42 |
| O42 | design/1438-history-analysis-own-folder.md | The wheel holds nothing from the folder, and no module imports wfctl or a third-party package | integration | planned | C37 |
| O43 | SC-007 | Each rule in the example traces to an answer and three choices, and back | integration | planned | C38 |
| O44 | AC2, FR-014 | An item with no `came_from` is refused | unit | planned | C39 |
| O45 | FR-050 | Two made-up developers run the same analysis skill. Neither one’s rules or answers reach the other, and the clone is unchanged | integration | planned | C43 |
| O46 | FR-051 | Every shipped example and test history is generated by the tests or listed as made up | integration | planned | C44 |
| O47 | AC2, FR-021, FR-054 | After a stop note, `prepare` ends the agent and deletes the content, the sessions, everything made from the content, and uncleared items from the same change, with no input. Nothing keeps running | integration | planned | C45 |
| O48 | AC2, FR-021 | If `prepare` was forcibly killed after a stop note, the next command ends an agent that's still running, and finishes the deletion first | integration | planned | C46 |
| O49 | AC2, FR-015 | Each of the three commands deletes expired material before anything else, and says so | integration | planned | C47 |
| O50 | AC2, FR-052, FR-053 | The prepared folder and SKILL.md open with the earliest storage date, and the guide states each limit | unit | planned | C48 |
| O51 | AC2, FR-055 | `remove --private` deletes at once with no confirmation | unit | planned | C49 |
| O52 | AC2, User Story 3 scenario 11 | A folder moved to `others` is deleted as never permitted, and one with `permission_ended` follows the withdrawal rules | integration | planned | C50 |
| O53 | AC2, spec edge case on a false report | A stop note deletes only material tied to the change it names, and a note naming a change that isn't on the approved list deletes nothing | unit | planned | C51 |
| O54 | AC2, FR-054 | Ctrl-C, a closed terminal, and a request to end each finish the deletion before the command exits, and leave no agent running | integration | planned | C52, C53 |
| O55 | AC2, FR-021 | If the deletion after a crash fails, the command stops, says so, and reads no evidence | unit | planned | C54 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: all three kinds of source reach one report | O2 | yes |
| C2 | new: a missing export is a gap and the rest still runs | O3 | yes |
| C3 | new: each missing permission keeps a source back | O4 | yes |
| C4 | new: the list gives a reason for every held file | O5 | yes |
| C5 | new: a word can hold a file and never clear one | O6 | yes |
| C6 | new: one held file holds the change | O7 | yes |
| C7 | new: a file moved out of a held folder stays behind | O8 | yes |
| C8 | new: the prepared folder has no names, emails, or locations | O9 | yes |
| C9 | new: a shared private folder is refused, also through a link | O10 | yes |
| C10 | new: each command refuses without a terminal | O11 | yes |
| C11 | new: a commit changed after the list stops the copy | O12 | yes |
| C12 | new: planted text is gone from every file after a deletion | O13 | yes |
| C13 | new: withdrawn access sets aside, then deletes at the end date | O14 | yes |
| C14 | new: withdrawn model analysis empties the agent’s folder | O15 | yes |
| C15 | new: limits stay after a loss and go on request | O16 | yes |
| C16 | new: a rule loses support and becomes a question | O17 | yes |
| C17 | new: missing markers rename SKILL.md and leave the removal unfinished | O18 | yes |
| C18 | new: an unhandled withdrawal refuses every command but remove | O19 | yes |
| C19 | new: the report lists what is out of reach without quoting it | O20 | yes |
| C20 | new: a removal stopped at each step finishes on the next run | O21 | yes |
| C21 | new: the three periods are reported apart | O22 | yes |
| C22 | new: an account name, a coauthor, or an accepted agent change counts for nothing | O23, O24 | yes |
| C23 | new: every example from #1371 gives its expected result | O25 | yes |
| C24 | new: a backport counts once | O26 | yes |
| C25 | new: a required choice doesn’t count | O27 | yes |
| C26 | new: the instructions and the report cover all seven kinds | O28 | yes |
| C27 | new: a confirmed rule keeps its reason as a hypothesis | O29 | yes |
| C28 | new: two choices ask and three propose | O30 | yes |
| C29 | new: a sparse history writes no SKILL.md | O31 | yes |
| C30 | new: the rename and the formatting change end differently | O32 | yes |
| C31 | new: each of the four answers gives its result | O33 | yes |
| C32 | new: a rule has every field and names no wfctl step | O34 | yes |
| C33 | new: a made-up quote or an approval from the agent changes nothing | O35 | yes |
| C34 | new: a rejected rule stays rejected | O36 | yes |
| C35 | new: an edited SKILL.md is kept | O37 | yes |
| C36 | new: a run of questions scores no discoveries | O40 | yes |
| C37 | new: the wheel leaves the folder out, and its imports are standard library only | O42 | yes |
| C38 | new: each rule traces both ways | O43 | yes |
| C39 | new: an item that names no source is refused | O44 | yes |
| C40 | walkthrough: a second developer runs the example from a clean session | O1 |  |
| C41 | walkthrough: one made-up task with the personalized skill in scope, out of scope, and off | O38 |  |
| C42 | walkthrough: the independent case, three analysis runs and one grading run | O39, O41 |  |
| C43 | new: two developers’ runs don’t mix, and the clone stays unchanged | O45 | yes |
| C44 | new: every shipped history is made up | O46 | yes |
| C45 | new: a stand-in agent that keeps writing its session is ended, and planted text is gone everywhere but the original repository | O47 | yes |
| C46 | new: after `kill -9` on `prepare`, the next command ends the stand-in agent that's still writing, then finishes the deletion | O48 | yes |
| C47 | new: each command deletes expired material first | O49 | yes |
| C48 | new: the storage date and the limits are where an agent and a developer read them | O50 | yes |
| C49 | new: a private file the developer names is deleted in one step | O51 | yes |
| C50 | new: never permitted and withdrawn end differently for the same folder | O52 | yes |
| C51 | new: a stop note can't delete an unrelated change | O53 | yes |
| C52 | new: closing a real pseudo-terminal, Ctrl-C, and SIGTERM each clean up. The agents include one that ignores signals and one that reads Ctrl-C as a key | O54 | yes |
| C53 | new: a second Ctrl-C or a closed terminal partway through a deletion doesn't stop it, in all three commands | O54 | yes |
| C54 | new: a deletion that can't finish after a crash stops the command before it reads evidence | O55 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C5, C7, C9 |
| P2 silence reads as success | C2, C10, C17 |
| P3 a file's presence stands in for the condition | C19, which covers an empty `agent/` folder, and C33 |
| P4 two components compute the same fact | C23, since only one module applies the rules |
| P5 a gate trusts an input its actor can change | C33 |
| P6 a fallback inherits another's state | C13, for material set aside |
| P7 a shipped step can't be invoked | C40 |
| P8 a second host behaves like the first | no: the scripts name no agent. Only Claude Code's session settings are documented, and the guide says so |
| P9 an install leaves state behind | no: nothing is installed. C20 and C35 cover repeat runs |
| P10 a hand-edited value crashes the code | C3 and C32, with wrong types and empty values in `sources.toml` and `candidates.json` |
| P11 instructions contradict the code | C26 and C40 |

## Escalations

- E1  The ten agent runs behind C40, C41, and C42 cost about 810,000 tokens and need the maintainer's approval. Decides: maintainer. Held: no run starts, and those cases stay open.
- E2  The bar in SC-005 and SC-006 is our proposal. Decides: maintainer, with E1. Held: nothing is called a pass.
- E3  #1371 hasn't said whether content past its storage date can wait for the next command. Decides: maintainer, in #1371. Held: C47 follows the proposed record, and the analysis skill isn't released. The maintainer settled the earlier question on 2026-12-28: content nobody permitted is deleted without a command.
- E4  The exception for a crash doesn't cover an agent the developer started without `prepare`. Decides: maintainer, before the permissions record is accepted. Held: no case covers it yet.

## Assumptions

- #1371's script merges at the path the level-3 record gives.
- Ending a real agent stops it from saving its session again. C45 uses a stand-in, and the first approved run checks it.
- The cleanup was tried on Linux with a stand-in on 2026-12-28. macOS and Windows weren't tried.
- Claude Code saves its sessions where its documentation says. The first approved run checks it.
- Made-up histories show whether the method works on made-up histories. #1305 finds out about real ones.

## Completion criteria

1. Every case passes, and C40 to C42 have run with the maintainer's approval.
2. Each escalation is answered.
3. C23 passes on #1371's approved examples, not its draft.
4. `uv run wfctl verify` passes.

## Assessment

Pending: plan review hasn't assessed this plan yet.

## Open clarifications

None.

## Implementation

Pending: implementation hasn't started.
