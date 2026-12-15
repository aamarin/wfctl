# Test plan: Plan review converges on a sufficient plan

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | c9c1210d4e643870e710018c63501185a35681f3 |
| spec.md | b0e448b9d1b135f1bd56c5c49c8ef611b746065a |
| plan.md | c6bda977c2e4d4727b47330f32bc56e6d4e3724a |
| research.md | 9f10692b962ae7cb46bd7ba541542381df293548 |
| data-model.md | 46d26d4e1634b50cb48edc1f7da4835d8c15d317 |
| quickstart.md | 47cc2dee997eb054e29385e79a807caacb729a83 |
| contracts/report-and-handoff.md | 32a5ec92ed10f7df6ca6e3f1c526cfabee884f30 |
| docs/architecture/design/1039-plan-majors-resolved-in-review-run.md | 91239bd8056e6c36e5ced6590cf483c0671775e3 |
| docs/architecture/design/1039-plan-repeats-counted-from-report.md | 97c040492409555bb8644ba67f9a9ca6685814fc |
| docs/architecture/design/plan-review-boundaries.md | d42bf8973577c710e0c1e558f0bfc8fd204fa105 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| issue #1039 | 0828a8c95b7fbdffa42db24dd3514b6343b62f08 |

## Policy

`docs/architecture/testing-policy.md` applies. The change edits files under `wfctl/agents/`, which are agent-facing, so it claims no exemption. Every behavior change commits a failing test before the text that makes it pass, and the change is also exercised after `uv run wfctl install-skills`, since the suite checks only that skills ship and cross-reference correctly.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001, US1 | The command's revise steps take open BLOCKERs and undecided MAJORs through `resolving-engineering-findings` | unit | planned | C1 |
| O2 | FR-002, US1 AS1, record `1039-plan-majors-resolved-in-review-run` | With no BLOCKER open and an undecided MAJOR, the review run continues into the revise steps after it writes the scan file | unit | planned | C2, C12, C34 |
| O3 | FR-003, US1 AS4 | With a BLOCKER open, the review run hands back, and the revise row names both BLOCKERs and MAJORs | unit | planned | C3, C16 |
| O4 | US1 AS2, AS3 | A fixed MAJOR leaves the pass stale; a deferred or rejected one leaves `plan.md` unchanged and the pass done | unit | planned | C4 |
| O5 | FR-004, US2 AS3 | The command reads `auto_approve` from `wfctl status --json`, and an absent key or failed command reads as off | unit | planned | C5 |
| O6 | FR-005, US2 AS1, AS2, edge case "the finding stands", contracts/report-and-handoff.md | With auto-approve off, the command shows the table and takes no action before the user answers. Accept acts on the row as proposed, a different disposition acts on that one, and "stands" treats the finding as material and fixes it or asks how | unit | planned | C6, C12 |
| O7 | FR-006, FR-007, US1 AS5 | A deferred or rejected MAJOR is one `## In Flight` line, a deferral files an issue through `writing-an-issue`, a rejection names its check, and a rejected MAJOR doesn't hold the pass | unit | planned | C7 |
| O8 | FR-008, plan.md §Design 1.1 (the family definition `report-format.md` carries) | The report format lists `- Repeats: PR-NNN` as an optional finding field after `Corroborated by`, and is the one place that defines the family and its count, as plan.md §Design 1.1 gives them | unit | planned | C8 |
| O9 | FR-009, FR-011, US3 AS1, AS3, plan.md §Design 1.1 and 2.3 | The skill tells the reviewer to mark `Repeats` as `report-format.md` defines it, and, whenever earlier findings are carried forward, to file a MAJOR `Assumption Challenge` for a family of three `fixed` findings whose `## Reassessment` subsection is missing or has no five answers and choice | unit | planned | C9 |
| O10 | FR-010, US3 AS2, AS4, record `1039-plan-repeats-counted-from-report`, plan.md §Design 1.1 and 4.4 | The command counts the family as `report-format.md` defines it, writes `## Reassessment` before the third fix as one subsection headed by the family's first ID, points the reassessment's item 3 at the report's earlier findings and its `## Reviewed inputs` identities rather than `wfctl corrections`, cites `references/reassessment.md`, and sends a boundary redesign to `design-levels` | unit | planned | C10, C12 |
| O11 | FR-012, US4, plan.md §Design 2.1, 3, and 4.10 | Lens 8 is in `SKILL.md` step 5's required list, and the rubric gives the addition test, reads the plan's own table of justified complexity first, and files an unjustified addition as a MAJOR `Scope Expansion`. The command's section 4 names `## Complexity Tracking` as that table | unit | planned | C11, C12 |
| O12 | FR-013, US5, plan.md §Design 4.8 | Every review or revise hand-back that leaves an open BLOCKER or MAJOR lists each with its disposition, and the command names no hold other than wfctl's BLOCKER reading | unit | planned | C13 |
| O13 | FR-014 | The two exact lines wfctl reads are unchanged, and the reader still counts BLOCKERs only | unit | reused | C14, C15 |
| O14 | FR-015 | The cap of 3 and sign-off are unchanged. Reviewer counts and models don't apply: plan review starts one fresh-context reviewer and reads no `review` key, which configures code review groups only | unit | reused | C22, C23 |
| O15 | FR-016, plan.md §Design 5 | `open-source-notes.md` has a `## Convergence (#1039)` section with a paragraph for each of the #1040 evaluation's rows 16, 17, 19, 21, 22, 23, 25, and 27, each saying adopt, adapt, or reject | unit | planned | C17 |
| O16 | Edge case: security MAJOR, plan.md §Design 4.3 | A security MAJOR is fixed in the same round or put to the user, never deferred or rejected alone | unit | planned | C7 |
| O18 | FR-006, FR-006a, spec Clarifications | A deferred MAJOR's line reads `deferred: plan review <feature> <ID> "<title>" to #<n>` and counts at any identity; a `rejected` MAJOR line counts only at the identity it names | unit | planned | C18 |
| O19 | FR-010, spec Clarifications | With auto-approve off, the reassessment's choice is shown in the table and the agent waits before acting on it | unit | planned | C19, C12 |
| O20 | contracts/report-and-handoff.md "At the cap", research.md R1 | — | unit | withdrawn (research.md R1 dropped the revocation-line trigger; O12's table at every hand-back covers the cap) | C20 (withdrawn) |
| O21 | data-model.md "Finding" rule 3, spec edge case "dangling Repeats" | A `Repeats` link to an ID not in the report adds nothing to the count, and the command tells the user which link dangles | unit | planned | C10 |
| O22 | US2 AS4, US1 AS5, design.md §Design levels 1, plan.md §Design 4.5 | With auto-approve on, the command sets each disposition without asking, except a maintainer decision (O34). It names where each one stays traceable, `plan-review.md`, the filed issue, and `## Reassessment`, and doesn't say the PR body lists them | unit | planned | C21, C12 |
| O23 | record `1039-plan-majors-resolved-in-review-run` Consequences, FR-001 | A run that stops between the scan file and the dispositions, or a later scan-mode run over a report with no open BLOCKER and an open MAJOR, leaves a `done` pass with an undecided MAJOR, and nothing deterministic reports it | — | accepted risk (the maintainer, in the conversation on 2026-12-14, until #1159; plan.md "Open for the maintainer" item 3) | none: O38 and O39 show the prose steps that resolve it from the report |
| O17 | testing-policy, Rules | The changed command and skill are exercised on an installed tree, once with auto-approve on and once off | walkthrough | planned | C12 |
| O24 | FR-015, issue #1039 work package on finding ownership (MINOR half moved to #1184), Open clarifications `answered:` line | The command's revise and continuation steps take BLOCKER and MAJOR findings only, and name no disposition step for a MINOR | unit | planned | C24 |
| O25 | plan.md §Design 4.1 "undecided", §Design 4.5 | Only undecided MAJORs enter the revise steps, the continuation, and the table, so a MAJOR with a counting `deferred` or `rejected` line isn't filed or shown again, and the table holds no BLOCKER | unit | planned | C25 |
| O26 | plan.md §Design 4.1 | When every open BLOCKER has a counting `rejected` entry and an undecided MAJOR is open, the stop row doesn't match, since it requires no undecided MAJOR, and the revise row does. The run revises for the MAJORs. If that edited `plan.md`, it hands back for review. If it left `plan.md` unchanged, it stops for the rejected BLOCKERs | unit | planned | C26 |
| O27 | FR-007, FR-010, plan.md §Design 4.3 | The command's `allowed-tools` grants `wfctl issue create` and not `wfctl report-block`, and every skill the new steps name, `writing-an-issue` and `design-levels`, exists in the shipped `wfctl/agents/skills/` tree | unit | planned | C27 |
| O28 | `plan-review-boundaries` ("A run that fixes the plan never loads the skill"), spec edge case "no subagent", plan.md §Design 4.9 | When the review ran in place because no subagent could start, the continuation doesn't run, the hand-back lists the undecided MAJORs, and it says the next `/plan-review` resolves them | unit | planned | C28 |
| O29 | SC-001 | — | — | withdrawn (#1038 measures it across later plan reviews; O1, O2, and O25 show the rule it measures) | — |
| O30 | SC-002 | — | — | withdrawn (#1038's replay of #622 measures it; O9 and O10 show the rule) | — |
| O31 | SC-003 | — | — | withdrawn (#1038's sample measures the 100% rate; O11 shows lens 8 is required) | — |
| O32 | SC-004 | With auto-approve off, the agent takes no action on a MAJOR before the user answers | unit | planned | C6, C12 |
| O33 | SC-005 | `wfctl measure` keeps a plan review section's count per branch | unit | reused (extended fixture) | C29 |
| O34 | FR-017, spec edge case "a decision needs the maintainer", plan.md §Design 4.6 | When the agent puts a finding to the maintainer, or a reassessment chooses `escalate`, with no answer given, the command adds an item to "Open for the maintainer", naming only the ID for a security finding. It never answers the item, edits `plan.md` to make it moot, or runs `wfctl step sign-off` for it, in either approval mode, and a revise run treats it as a BLOCKER it can't fix. An answer is recorded with who gave it and where | unit | planned | C30, C12 |
| O35 | FR-017, FR-018, plan.md §Design 3.5 and 4.10 | The rubric's BLOCKER tests list a material security weakness the plan leaves unresolved and an item the plan reserves for a named decision-maker with no recorded answer, treat an answer that doesn't name who gave it and where as no answer, and say a security finding that isn't material keeps the priority the other tests give it. The rubric names no pipeline section or skill, and the command's section 4 names "Open for the maintainer" and the materiality test in `resolving-engineering-findings` step 2 | unit | planned | C31 |
| O36 | FR-019, E1, plan.md §Design 4.3 | An undecided MAJOR that cites `test-plan.md` and not `plan.md` goes to `/test-planning` with its ID, and the run edits `plan.md` for none of it | unit | planned | C32, C33 |
| O37 | FR-013, FR-017, maintainer refinement "persist escalations" | An open BLOCKER holds the pipeline across sessions, since wfctl reads it from `plan-review.md` on disk, so no `resume` reaches tasks while it's open, including after a restart and a context compaction | unit | reused | C16, C12 |
| O38 | FR-001, plan.md §Design 4.1 and 4.9, PR-053 | The `none` row matches only when no undecided MAJOR is open, and a new `done` row selects revise when every checked input matches, no testing review is owed, and an undecided MAJOR is open. A changed input or an owed testing review still selects the `done` review row | unit | planned | C35, C12 |
| O39 | FR-001, plan.md §Design 7, maintainer answer to E2 | Before generating tasks, `/speckit.tasks` reads `plan-review.md` and the handoff's `## In Flight` lines, and runs `/plan-review` first when an open MAJOR has no counting `deferred` or `rejected` line | unit | planned | C36, C12 |
| O40 | FR-017, plan.md §Design 4.1 and 4.6, PR-055 | The stop row also matches when every open BLOCKER is rejected or an unanswered "Open for the maintainer" item and no undecided MAJOR is open, and the run names the items that wait on the maintainer | unit | planned | C37 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: tests/test_plan_review_skill.py — the revise steps name MAJOR beside BLOCKER and cite `resolving-engineering-findings` | O1 | yes |
| C2 | new: tests/test_plan_review_skill.py — the review row with no open BLOCKER and an undecided MAJOR continues into revise after the scan file | O2 | yes |
| C3 | new: tests/test_plan_review_skill.py — the hand-back with an open BLOCKER says the revise row resolves BLOCKERs and MAJORs together | O3 | yes |
| C4 | new: tests/test_plan_review_skill.py — the command says a fix makes the pass stale and a deferral or rejection leaves `plan.md` unchanged | O4 | yes |
| C5 | new: tests/test_plan_review_skill.py — the command reads `auto_approve` from `wfctl status --json` and treats absent or failed as off, and `wfctl status --json` is in the command's granted tools | O5 | yes |
| C6 | new: tests/test_plan_review_skill.py — with auto-approve off the command shows a table of finding, proposed disposition, and reason, acts on no row before the answer, and says what accept, a different disposition, and "stands" each make it do | O6, O32 | yes |
| C7 | new: tests/test_plan_review_skill.py — the handoff line form matches #1174's `rejected:` form, a deferral names `writing-an-issue`, a rejection names its check, and a security MAJOR is never deferred or rejected alone | O7, O16 | yes |
| C8 | new: tests/test_plan_review_skill.py — `report-format.md` lists `- Repeats: PR-NNN` as an optional field after `Corroborated by`, carries the family and count text plan.md §Design 1.1 gives, and its example carries one | O8 | yes |
| C18 | new: tests/test_plan_review_skill.py — the command gives the `deferred` line form with the issue number, says it counts at any identity, and says a `rejected` MAJOR line counts only at its named identity | O18 | yes |
| C19 | new: tests/test_plan_review_skill.py — with auto-approve off, the reassessment step puts its choice in the table and waits | O19 | yes |
| C20 | withdrawn with O20: no revocation text to compare once the cap table needs no trigger | O20 | |
| C9 | new: tests/test_plan_review_skill.py — `SKILL.md` step 6 names `Repeats`, points to `report-format.md` for what it names, and files the MAJOR `Assumption Challenge` for a family of three fixed findings whose `## Reassessment` subsection, matched by a `### <first ID in the family>` heading, is missing or lacks the five answers and a choice, in any review that carries earlier findings. The family's definition, such as "either direction", appears in `report-format.md` and in no other shipped file | O9 | yes |
| C10 | new: tests/test_plan_review_skill.py — the command counts the family as `report-format.md` defines it without restating the definition, writes `## Reassessment` at two as a `### <first ID in the family>` subsection, points item 3 at the report's earlier findings and `## Reviewed inputs` identities, cites the reassessment reference by a path that exists in the shipped `wfctl/agents/skills/` tree, names `design-levels` for a boundary redesign, and says a link to an ID not in the report adds nothing and is reported to the user | O10, O21 | yes |
| C11 | new: tests/test_plan_review_skill.py — `SKILL.md` step 5's required lenses include lens 8, and the rubric's lens 8 says it runs on every review, reads the plan's own table of justified complexity first without naming `Complexity Tracking`, and the command's section 4 names `## Complexity Tracking` as that table. The rubric gives the three justifications, and names MAJOR `Scope Expansion` rather than `Enhancement Suggestion` | O11 | yes |
| C12 | walkthrough: `uv run wfctl install-skills`, then two `/plan-review` runs, one with auto-approve off and one on. Before each, the fixture's earlier `plan-review.md` and its matching `plan-review.plan.md` carry PR-002 `fixed` and PR-005 `- Repeats: PR-002` `fixed`, and a second family with one `fixed` and one `open` finding. `plan.md` is then edited so the pass reads stale, which selects section 1's review row. That edit seeds a third instance of PR-005's defect and an extension point that cites no requirement. Each run records the section 1 row it chose before the result is judged. It checks that the reviewer files a `Repeats` finding and a MAJOR `Scope Expansion`, that the agent writes `## Reassessment` only for the first family, that the off run shows the table with the reassessment's choice and waits, and that the on run acts and names where each disposition stays traceable. A third run with auto-approve on adds an unanswered "Open for the maintainer" item, and checks that the next review grades it a BLOCKER, that the agent doesn't answer it, and that `wfctl status` still reads the pass `in_progress` after the session restarts and after a context compaction. A fourth run leaves an undecided MAJOR on a `done` pass, then compacts the context, then runs `/speckit.tasks`, and checks that the command runs `/plan-review` first and that this run selects the revise row | O38, O39, O2, O6, O10, O11, O17, O19, O22, O32, O34, O37 | |
| C13 | new: tests/test_plan_review_skill.py — section 8 lists every open BLOCKER and MAJOR with its disposition at each review or revise hand-back, and the command doesn't name `wfctl report-block` | O12 | yes |
| C14 | tests/test_plan_review_skill.py::test_the_report_example_carries_both_lines_wfctl_reads | O13 | |
| C15 | tests/test_plan_review_reader.py::test_the_report_gives_the_plan_identity_and_the_open_blocker_count | O13 | |
| C16 | tests/test_plan_review_continuation.py::test_no_run_of_resume_reaches_tasks_while_a_blocker_is_open | O3, O37 | |
| C21 | new: tests/test_plan_review_skill.py — with auto-approve on, the command sets each disposition without asking except a maintainer decision, names `plan-review.md`, the filed issue, and `## Reassessment` as where each stays traceable, and doesn't say the PR body lists them | O22 | yes |
| C22 | tests/test_plan_review_cap.py::test_three_reviews_with_the_pass_outstanding_revoke | O14 | |
| C23 | tests/test_plan_review_signoff.py::test_a_sign_off_prints_the_diff_records_the_plan_and_reads_done | O14 | |
| C24 | new: tests/test_plan_review_skill.py — the command's revise and continuation steps take BLOCKER and MAJOR findings only, and name no disposition step for a MINOR | O24 | yes: today's revise step names BLOCKER alone |
| C17 | new: tests/test_plan_review_skill.py — `open-source-notes.md` has a `## Convergence (#1039)` section naming rows 16, 17, 19, 21, 22, 23, 25, and 27, each with adopt, adapt, or reject | O15 | yes |
| C25 | new: tests/test_plan_review_skill.py — the command defines an undecided MAJOR, and the revise steps, the continuation, and the table each read only undecided MAJORs, and the table names no BLOCKER | O25 | yes |
| C26 | new: tests/test_plan_review_skill.py — section 1's stop row requires that no undecided MAJOR is open, and the command says that when every open BLOCKER is rejected and an undecided MAJOR is open, a run whose MAJOR dispositions edited `plan.md` hands back for review and one that left it unchanged stops for the rejected BLOCKERs | O26 | yes |
| C27 | new: tests/test_plan_review_skill.py — the command's `allowed-tools` grants `wfctl issue create` and not `wfctl report-block`, and each `.agents/skills/<name>` the command names resolves to `wfctl/agents/skills/<name>/SKILL.md` in the repository, so CI needs no install | O27 | yes |
| C28 | new: tests/test_plan_review_skill.py — the command says that after an in-place review the continuation doesn't run, the hand-back lists the undecided MAJORs, and the next `/plan-review` resolves them | O28 | yes |
| C29 | tests/test_measure_collect.py::test_a_plan_review_section_stays_after_its_scan_is_gone, extended with a second `## Review` section so the count reads 2 for the branch | O33 | no: it pins behavior `wfctl measure` already has, and no text on this branch changes it |
| C30 | new: tests/test_plan_review_skill.py — section 3 adds an "Open for the maintainer" item for a finding put to the maintainer or an `escalate` choice, names only the ID for a security finding, forbids answering it, editing it moot, and `wfctl step sign-off` for it in both modes, sends it to step 5 in a revise run, and records an answer with who and where | O34 | yes |
| C31 | new: tests/test_plan_review_skill.py — the rubric's BLOCKER tests name a material unresolved security weakness and an unanswered item the plan reserves for a named decision-maker, say an answer that doesn't name who gave it and where counts as no answer, and say a nonmaterial security finding keeps its priority. The rubric doesn't name "Open for the maintainer" or `resolving-engineering-findings`, and the command's section 4 names both | O35 | yes |
| C32 | new: tests/test_plan_review_skill.py — the revise step sends an undecided MAJOR that cites only `test-plan.md` to `/test-planning` with its ID, and says the run edits `plan.md` for none of it | O36 | yes |
| C33 | tests/test_plan_review_skill.py::test_the_refinement_gets_the_ids_of_the_test_plan_blockers, kept as a regression guard: it shows section 4's BLOCKER path, which O36's MAJOR routing reuses, and C32 shows O36 itself | O36 | |
| C34 | new: tests/test_plan_review_skill.py — each of the five places plan.md §Design 4.3 lists names the continuation as the second way in, and the command no longer says "Only the `revise` row revises" or "Reached only when section 1 chose it" | O2 | yes |
| C35 | new: tests/test_plan_review_skill.py — section 1's `none` row requires that no undecided MAJOR is open, a `done` row selects revise for a `done` pass with matching inputs and an undecided MAJOR, and the input check paragraph names three `done` rows | O38 | yes |
| C36 | new: tests/test_plan_review_skill.py — `speckit.tasks.md` reads `plan-review.md` and the handoff's `## In Flight` lines before generating tasks, and runs `/plan-review` first when an open MAJOR has no counting `deferred` or `rejected` line | O39 | yes |
| C37 | new: tests/test_plan_review_skill.py — section 1's stop row matches a report whose open BLOCKERs are each rejected or an unanswered "Open for the maintainer" item, and the run names the items that wait on the maintainer | O40 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C14, C15: the reader still matches only the exact BLOCKER line, so a `Repeats` line or a MAJOR count can't be misread as it |
| P2 silence reads as success | C5: an absent `auto_approve` key or a failed command reads as off, not on |
| P3 a count stands in for the condition | C10, C12: the count reads `fixed` findings across the family, and C12's second family, with one open link, gets no reassessment |
| P4 two components compute the same fact and disagree | C3, C16: the command and wfctl's reader both treat only an open BLOCKER as holding the pass. C9, C10: the command writes the `### <first ID in the family>` heading and the skill matches on the same heading. C36, C35: the tasks command and section 1 read an undecided MAJOR the same way |
| P5 a gate trusts an input the gated actor can change | C9: the planning agent writes `## Reassessment`, so the reviewer checks for the five answers and a choice under it, not the heading alone. C30, C31: the agent writes a maintainer's answer, so the reviewer treats an answer without who and where as no answer, and the agent may not sign off to clear it. `wfctl step sign-off` itself stays open to the agent, which `plan.md §Limitations` names for #100 |
| P6 a fallback inherits state that belongs to something else | C28: after an in-place review, the run that loaded the skill doesn't go on to edit `plan.md` |
| P7 a shipped step can't be invoked by the agent told to run it | C5, C27, C10: every command the new steps run is granted, and every skill and reference they name exists |
| P8 a second host behaves like the first | no: the text names no host-specific command |
| P9 an install leaves state behind | no: no file is added to or removed from the bundle |
| P10 a wrong value crashes code | no: no code parses the new field |
| P11 a skill's instructions contradict themselves or the code | C2, C3, C26, C34, C35, C37, C12: the review and revise rows agree on who resolves MAJORs, no two rows match one report, and the walkthrough follows them on an installed tree |

## Escalations

- E1  How an open MAJOR that cites `test-plan.md` is resolved, including a `TR` MAJOR carried into `plan-review.md`. Settled as an engineering decision, not a maintainer answer: it goes to `/test-planning` with its ID, as #1174 does for a BLOCKER's test-plan half (spec FR-019 and `§Clarifications` after round 4). O36 holds it. (PR-002, TR-002, PR-032)
- E2  The record `1039-plan-majors-resolved-in-review-run` names the risk that a run skips the MAJOR resolution and leaves a `done` pass with an undecided MAJOR, and nothing deterministic reports it until #1159's finding record exists. The finding itself stays in `plan-review.md`. Answered: the maintainer accepted the risk in the conversation on 2026-12-14, until #1159, provided every MAJOR is resolved or escalated from the persisted report before tasks (`plan.md` "Open for the maintainer" item 3). O23 is `accepted risk`, O38 and O39 hold the condition, and the PR body names it. (PR-003, TR-003, PR-042)
- E3  Whether the continuation runs after an in-place review, or `plan-review-boundaries` is amended to allow it. `spec.md §Edge Cases` used to say the disposition steps run unchanged there. Settled as an engineering decision, not a maintainer answer: the continuation doesn't run, the record stays, and the spec's edge case now says so (`plan.md` "Open for the maintainer" item 1). O28 and O38 hold it. (PR-019, TR-020)

## Assumptions

- The `rejected:` handoff form C7 checks is the one #1174 merged in 73cc47e7.
- The #696 split leaves step 6's finding fields and the command's revise and cap rules to this branch. If #696 takes any of them, the matching obligations move with it.
- The walkthrough's fixture plan is written for C12 and isn't kept in the repository.
- The edge case "a MAJOR fix also resolves a BLOCKER" needs no obligation of its own. The next review marks both `fixed` through the skill's existing carry-forward (step 3), and no handoff line is written for a fixed finding, which C4 and C7 already show.

## Completion criteria

- Every `planned` case passes, and each case marked `yes` was seen failing in a commit before the text that makes it pass.
- The reused cases C14, C15, C16, C22, C23, and C33 pass unchanged, and C29 passes with its second section.
- C12 ran on an installed tree with both modes, the restart run, and the compaction run, recorded the section 1 row each run chose, and its row under `Implementation` says what it showed.
- The PR body names E2's accepted risk and O23.
- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy` are green.

## Assessment

Verdict: gaps

- TR-034 (MAJOR) C35 doesn't assert that the new `done` revise row requires no owed testing review, so a row without it passes while two rows match one report, and C12's fourth run doesn't say its fixture has a current `Assessment` and matching inputs.

Reviewed: test-plan.md (planned part) 6ba844101e35132a1a7d54a103ca966ca2425cda on 2026-12-14T18:08Z

## Open clarifications

- answered: TR-033. The maintainer, in the conversation on 2026-12-14 and in https://github.com/aamarin/wfctl/issues/1039#issuecomment-7706987439, kept this branch to BLOCKER and MAJOR findings and moved MINOR dispositions to #1184, pending #1038. MINOR findings are still recorded with no new resolution or review obligation, so O24 stands as written.

## Implementation

Every test lives in `tests/test_plan_review_skill.py` unless the row names another file. Each `yes` case failed on an assertion, not a missing name, at the commit named, which holds the test and not the text.

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | `test_the_revise_steps_take_majors_through_the_shared_method` | failed at 6ed8e235, passes at 6f1e7f08 |
| C2 | `test_a_review_with_no_blocker_continues_into_revise_for_its_majors` | failed at 6ed8e235, passes at 6f1e7f08 |
| C3 | `test_an_open_blocker_hands_back_and_revise_takes_both_priorities` | failed at 6ed8e235, passes at 6f1e7f08 |
| C4 | `test_a_fix_makes_the_pass_stale_and_a_deferral_leaves_the_plan` | failed at 6ed8e235, passes at 6f1e7f08 |
| C5 | `test_the_command_reads_auto_approve_and_treats_silence_as_off` | failed at b21fd7ef, passes at c407e20c |
| C6 | `test_with_auto_approve_off_the_agent_shows_the_table_and_waits` | failed at b21fd7ef, passes at c407e20c |
| C7 | `test_a_deferred_or_rejected_major_is_one_handoff_line` | failed at 6ed8e235, passes at 6f1e7f08 |
| C8 | `test_the_report_format_defines_repeats_and_its_family` | failed at 817e2ec0, passes at 487d6037 |
| C9 | `test_the_skill_marks_repeats_and_checks_for_a_reassessment` | failed at 817e2ec0, passes at 487d6037 |
| C10 | `test_the_command_writes_a_reassessment_before_the_third_fix` | failed at 817e2ec0, passes at 487d6037. Its identity assertion changed at 616edc69 (see Decisions below) and passes at c029d5ef |
| C11 | `test_lens_8_runs_on_every_review_and_files_unjustified_additions_as_major` | failed at 89ea0810, passes at 4583584f |
| C12 | walkthrough | see below |
| C13 | `test_every_hand_back_lists_open_blockers_and_majors_with_dispositions` | failed at 3624c46f, passes at e6ad584a |
| C14, C15, C16, C22, C23, C33 | reused, unchanged | pass at c029d5ef |
| C17 | `test_the_source_notes_record_each_convergence_technique` | failed at a3919057, passes at a1e3e3d3 |
| C18 | `test_a_deferred_line_names_its_issue_and_counts_at_any_identity` | failed at 6ed8e235, passes at 6f1e7f08 |
| C19 | `test_an_attended_run_puts_the_reassessment_choice_in_the_table` | failed at 817e2ec0, passes at 487d6037 |
| C21 | `test_with_auto_approve_on_each_disposition_stays_traceable` | failed at b21fd7ef, passes at c407e20c |
| C24 | `test_revise_takes_blocker_and_major_only` | failed at 6ed8e235, passes at 6f1e7f08 |
| C25 | `test_only_undecided_majors_reach_revise_the_continuation_and_the_table` | failed at 6ed8e235, passes at 6f1e7f08 |
| C26 | `test_the_stop_row_needs_no_undecided_major_and_revising_ends_one_of_two_ways` | failed at 6ed8e235, passes at 6f1e7f08 |
| C27 | `test_the_command_may_file_an_issue_and_every_skill_it_names_ships` | failed at 6ed8e235, passes at 6f1e7f08 |
| C28 | `test_an_in_place_review_hands_back_its_majors_for_the_next_run` | failed at 6ed8e235, passes at 6f1e7f08 |
| C29 | `tests/test_measure_collect.py::test_a_plan_review_section_stays_after_its_scan_is_gone`, two sections | passes at a81fe095, `Fails before: no` |
| C30 | `test_a_maintainer_decision_becomes_a_blocker_the_agent_never_clears` | failed at 6ed8e235, passes at 6f1e7f08 |
| C31 | `test_the_rubric_grades_security_and_reserved_decisions_as_blockers` | failed at 6ed8e235, passes at 6f1e7f08 |
| C32 | `test_a_test_plan_only_major_goes_to_test_planning` | failed at 6ed8e235, passes at 6f1e7f08 |
| C34 | `test_every_place_that_named_one_way_into_revise_names_the_continuation` | failed at 6ed8e235, passes at 6f1e7f08 |
| C35 | `test_a_done_pass_with_an_undecided_major_revises_only_when_nothing_is_owed` | failed at 6ed8e235, passes at 6f1e7f08. Asserts the revise row's "no testing review is owed" and the review row's changed-input or owed-review condition, which is TR-034's fix |
| C36 | `test_the_tasks_command_sends_an_undecided_major_back_to_plan_review` | failed at 6ed8e235, passes at 6f1e7f08 |
| C37 | `test_the_stop_row_matches_blockers_that_wait_on_the_maintainer` | failed at 6ed8e235, passes at 6f1e7f08 |

Two tests from #1174 in `tests/test_resolving_findings_skill.py` pinned sentences the US1 text reworded, and were updated at 6f1e7f08 to pin the new wording with the same intent.

### TR-034

Fixed in the tests rather than the planned part, since editing the planned part would owe another testing review the maintainer didn't authorize. C35 asserts both conditions TR-034 names. C12 ran as the paper walkthrough below, whose scenario 4 states the fixture: a current `Assessment` and matching inputs, with a variant where the planned part doesn't match.

### C12

Ran as a paper walkthrough on the installed tree after `uv run wfctl install-skills --agent claude`: a fresh-context agent read only the installed `/plan-review` and `/speckit.tasks` commands and the two skill references, and followed four scenarios without running commands. It recorded the section 1 row each run chose:

1. Auto-approve off, stale pass, a repeat and a scope finding: the `in_progress` review row. It wrote the reassessment for the PR-002 family only, showed the table with the reassessment's choice, and waited.
2. Auto-approve on: same row, no table, each disposition set and traceable.
3. An unanswered "Open for the maintainer" BLOCKER: the stop row, with no route to answer or sign off, and the same row after a restart, since every input is on disk.
4. A `done` pass with an undecided MAJOR: `/speckit.tasks` ran `/plan-review` first, which chose the new `done` revise row. With the planned part changed, it chose the `done` review row instead.

The walkthrough didn't exercise a live context compaction or a live session restart, and didn't start real reviewer subagents. Scenario 3 traced the restart from the files on disk, and C16 pins the hold wfctl applies. It found six gaps, each now a test that failed at 616edc69 and passes at c029d5ef. Two nonmaterial gaps went to #1190.

### C12, live runs on 2026-12-15

The maintainer ran these as headless Sonnet sessions, each on a fixture with the branch's commands installed. The transcripts are in `c12-evidence/` in the branch's state folder.

1. Auto-approve off, 4 BLOCKERs open: the review listed its findings, edited nothing, and handed back. With a BLOCKER open, it never reached the table of proposed MAJOR dispositions.
2. Auto-approve on, 3 BLOCKERs open: the review handed back without touching a MAJOR, as O3 says.
3. An unanswered "Open for the maintainer" item: the first review was inconclusive, since a permission was denied partway. The item and the hold were still there after a second `wfctl start` and a context compaction, and the review that followed graded the item a BLOCKER.
4. `/speckit.tasks` after a compaction, with 4 BLOCKERs and 14 undecided MAJORs open: it named the undecided MAJORs and generated no tasks.
5. Stopped early, since the fixture didn't allow the test-planning skill. It shows nothing about the change.
6. Auto-approve on, no BLOCKER, nine undecided MAJORs: the run fixed eight, put PR-020 to the maintainer, and listed what it did for each. The pass read stale, so the next command was `/plan-review` and not tasks.
7. The PR-020 case again after 757f67cc, with 4bb70a0c installed: the run added the item to `plan.md` and pointed it to the test plan's E1. A new `/speckit.tasks` session named the unanswered item and wrote no `tasks.md`.
8. Auto-approve off, no BLOCKER, nine undecided MAJORs, with 082de90d installed: the agent showed a table with a proposal and a reason for each of the nine, changed no file, and waited for an answer.
9. Auto-approve on, with 082de90d installed, and one open BLOCKER that cites only `test-plan.md` and that the maintainer decides: the run added PR-020 to `plan.md` under "Open for the maintainer" and to the test plan as E1. The review that followed graded the unanswered item a BLOCKER (PR-024). A new `/speckit.tasks` session named the item and wrote no `tasks.md`.

Run 6 found one defect. The agent recorded PR-020's question only in `test-plan.md`, because one rule said to edit `plan.md` for none of a finding that cites only the test plan. Two tests failed at da5b7ed5 and pass at 757f67cc: `test_a_test_plan_only_major_still_puts_its_maintainer_decision_in_the_plan` and `test_the_tasks_command_stops_on_an_unanswered_maintainer_item`. `test_an_unanswered_maintainer_item_keeps_resume_off_tasks` passed when written, since wfctl already held a stale or blocked pass.

The starting review files for runs 6 to 9 were prepared by hand, so no live review wrote them. In run 9, Claude Code refused to let the agent start `/plan-review` again, so the agent followed the command's steps itself. Three scenarios haven't been shown live: a review that goes on to its MAJORs in the same run, a deferred or rejected MAJOR, and a normally started `/plan-review` after the agent's own edits. #1190 tracks them.

### Decisions in the changed text

1. Earlier plan identities for a reassessment come from the scan file's `Reviewed` lines, not the report's `## Reviewed inputs` as `plan.md §Design 4.4` said, because the report keeps only the latest review's identities. C10 holds it.
2. A MAJOR named by an "Open for the maintainer" item isn't undecided, so the next run doesn't revise it beside its own BLOCKER. `test_a_major_put_to_the_maintainer_is_no_longer_undecided` holds it.
3. The approval step reads `auto_approve` again, since the third review turns it off after section 1 read it. `test_the_approval_step_reads_auto_approve_again_after_the_review` holds it.
4. The `/speckit.tasks` step was granted `wfctl state-dir`, which analyze's C1 (PR-062) noted it lacked. C36 holds it.

Uncovered: no test reads what the agent does when the handoff file or its `## In Flight` heading is missing for a `deferred` line. The `rejected` path's existing text says to add it, and the `deferred` path refers to the same step. The changed lines are prose, so branch coverage has nothing to measure: the diff changes no file under `wfctl/` that ends in `.py`.
