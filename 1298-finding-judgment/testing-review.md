# Testing review: Agents judge review findings soundly and report them briefly

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 3c260eea34845e5cbd999508ff4c4da06941efed | test plan |
| design.md | 352c563150be7bb8da71c801b514818029fc046a | design |
| spec.md | f6fa6bafa71608a21805aaa025ceb68aa4318ce1 | requirements |
| plan.md | 33725a83b2effdc037696063f75e2ea8e89e8c1c | plan |
| research.md | 10cf07f5bed6873c684cb63811a4595290b0f934 | research |
| data-model.md | 57f9bece529f637e4fc3979e72f6cfa7f20fdf77 | data model |
| quickstart.md | 5dc391cfe4e420d6115f6337cdd585f8e704f10b | quickstart |
| contracts/finding-table.md | 205b2a4ca85a4730b1b6f42a777d48f6b158d658 | contract |
| contracts/scope-save.md | 38ca3d66ee420a4daeb89b633e4e898c4280a1c1 | contract |
| contracts/status-checks.md | fe883db455548e58e58bf59f28e66de076e2c036 | contract |
| agreed-scope.md | 3b9c955ac20c5aff880738bbdde12263bfcf0c80 | agreed scope |
| ../1183-acceptance-driven-scope/test-plan.md | 27467f9cf7ddd2cf5052aff47bb0109b83cba01c | source of the rerun cases' expected results |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/finding-records-beside-reports.md | 7a6c1b894a5b9c6a3fe1905e3a309c7e4d159d27 | record the change amends, so it has no `Inputs` row (plan-contract.md); read for W17 |

Every identity the plan's `Inputs` table lists matches the file on disk.

The reviewer also read, as evidence for the cases that name them: `wfctl/evidence/_plan_tables.py` `closes` (and ran it on C53's parameters and a few more), `wfctl/evidence/_walkthrough.py` `_unrun`, `wfctl/_evidence.py` `plan_review` lines 2530 - 2546, `plan-review.md` PR-029 - PR-047, and `probes/round006-results.md`, `probes/test_probe_round006_1298.py`, and the `C42/` - `C51/` rows of `probes/rows_1298.json` as evidence that C42 - C47 and C51 were run at fce83378. Nothing was written except this report and the plan's `Assessment`.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of d148b699ae1644588858872b33f7a5e42e2ceb94
- Context: fresh
- Rubric: the cross-references over the scope's rows, then every part over the maintainer's round 007 scope: the six round 006 design corrections (PR-029/TR-023 with FR-018's accepted-risk waiver, O34 and C53; PR-037; PR-039; PR-040; PR-041 with C51; PR-042), the PR-038 addition (FR-024, O43, C52), the C42 and C44 fixture wording, and their directly affected requirements and interactions. TR-001 - TR-021 were checked for status only. TR-022 - TR-029 were checked against today's plan.

## Findings

### TR-001 · BLOCKER · fixed

- About: FR-006, O16, C16 - C19
- Evidence: test-plan.md § Obligations had no obligation showing a complete consequential row accepted and its seven fields stored (spec.md FR-006).
- Why it matters: code that refused what the checks name and dropped the fields it accepted would have passed every case.
- Response: O25 and C26 record a complete deferred row and a complete maintainer row through `wfctl review findings` and a plan review round, and read each field back, and C30 does the same through a testing review round.

### TR-002 · MAJOR · fixed

- About: O15, C1 - C5, C20, Completion criteria
- Evidence: test-plan.md had no case fixing the rerun rubric before the runs (spec.md § Clarifications, agreed-scope.md condition 4).
- Why it matters: a case could have passed on a reading chosen after its runs.
- Response: O26 and C27 check `rerun-rubric.md` before the first rerun, and C20 runs against it first.

### TR-003 · MAJOR · fixed

- About: O1 - O5, O2, C1 - C5
- Evidence: test-plan.md took five expected results from #1183's test plan without listing it, and O2's "three findings" had no source.
- Why it matters: an edit to the recorded cases would have gone unseen.
- Response: `../1183-acceptance-driven-scope/test-plan.md` is an input with its identity, C1 - C5 cite their `Cases` rows, and O2 names the three findings #1183's C76 row names (its 045 to 047).

### TR-004 · MAJOR · fixed

- About: O12, C13
- Evidence: test-plan.md § Cases C13 named neither the command line nor `save_scope`, didn't vary the decision option, and left out whitespace and `<id>`.
- Why it matters: a check only in the wrapper, or only when all three options are given, would have passed.
- Response: C13 is parametrized over both entry points and the missing, empty, whitespace-only and `<id>` values, and asserts each message.

### TR-005 · MAJOR · fixed

- About: spec.md Edge Cases, User Story 2 scenario 3, C16
- Evidence: test-plan.md had no case for a pre-change record, a re-recorded security round, the testing review round, or US2 scenario 3.
- Why it matters: mandatory fields on read, or recomputed withholding, would have passed every case.
- Response: O27/C28, O28/C29, O29/C30 and O30/C31 add them, and C29 reaches both re-record paths (TR-018).

### TR-006 · MAJOR · fixed

- About: Inputs, O16, O17, C19
- Evidence: round 001 asked for `docs/architecture/finding-records-beside-reports.md` as an input, and plan-contract.md gives a file the change edits no row.
- Why it matters: a row for it would mismatch once the change is written.
- Response: withdrawn. The record is read above.

### TR-007 · MINOR · fixed

- About: O17, C19
- Evidence: round 002 found C19 saying the new fields are "refused or withheld as the record says".
- Why it matters: a test could have pinned either outcome for each field.
- Response: C19 gives each outcome its own row, matching data-model.md rule 5.

### TR-008 · MINOR · fixed

- About: O19, O23, O24, C21, C24, C25
- Evidence: round 004 found O23 with no closing alternative for an item that doesn't hold, and C21 checking text order only.
- Why it matters: if item 17 or 18 didn't hold, the plan had no outcome for it.
- Response: O23 ends "or, if item 17 or 18 doesn't hold, the issue records why", and C21 names the `install-skills` exercise as the behavior check.

### TR-009 · MINOR · fixed

- About: Completion criteria, Escalations, Failure families P8, O8
- Evidence: round 004 found the criteria leaving out five walkthrough cases and the policy's commands, the #1038/#1062 dependency with no owner, and P8 stated as `no`.
- Why it matters: the plan could be called done with walkthroughs unrun.
- Response: § Completion criteria names C6, C7, C12, C27, C31, and C49, `uv run wfctl verify`, and the `install-skills` exercise; § Assumptions names the maintainer for #1038/#1062; P8 reads "scope limit".

### TR-010 · MAJOR · fixed

- About: O16, O17, C16, C19
- Evidence: round 002 found no case for a withheld security row with filing off that leaves off `requirement`.
- Why it matters: code requiring `requirement` on every consequential row would have made every withheld security finding impossible to record.
- Response: O16 states the rule and C32 shows it.

### TR-011 · MAJOR · fixed

- About: plan.md § Where the investigation is kept, C26, P10
- Evidence: round 002 found no obligation or case for the `investigation` object's refusals.
- Why it matters: code storing any value under `investigation` would have passed every case.
- Response: O31 and C33.

### TR-012 · MAJOR · fixed

- About: O27, C28
- Evidence: round 002 found C28 reading pre-change records only through the plan review path.
- Why it matters: a required field checked when a code review's `findings.json` is read back would have passed C28.
- Response: C28 loads a pre-change `findings.json` through a same-run and a later-run recording, and through the brief, and its next-round table now gives materiality-only rows (TR-027).

### TR-013 · MINOR · fixed

- About: O17, C19
- Evidence: round 002 found O17 leaving `investigation` out.
- Why it matters: a test could have skipped `investigation` in the withholding.
- Response: O17 names `investigation`.

### TR-014 · MINOR · fixed

- About: O26, C20
- Evidence: round 003 found C20's `Shows` cell naming only O18.
- Why it matters: a reader working from C20 didn't see that it also checks the rubric O26 fixes.
- Response: C20's `Shows` cell reads "O18, O26".

### TR-015 · MAJOR · fixed

- About: Failure families P5, O17, C19
- Evidence: round 003 found C19 with no branch-only setting and no unreadable trunk (W9, W10).
- Why it matters: `judgment_problems` reading the branch's setting, or treating a failed trunk read as on, would have passed every C19 row.
- Response: C19 runs under three settings through both write paths.

### TR-016 · MAJOR · fixed

- About: O17, O25, O27, C26, C28, Failure families P4
- Evidence: round 003 found no case reading an entry written after the change back through the next round, the brief, or `wfctl measure`.
- Why it matters: a reader whose own list of allowed fields or withheld names stayed unchanged would have passed every case.
- Response: O32 and C35.

### TR-017 · MINOR · fixed

- About: O17, C32
- Evidence: round 003 found O17's `Cases` cell without C32.
- Why it matters: a reader working from O17 didn't see that C32 shows a security row's `requirement` refusal.
- Response: O17's `Cases` cell lists C32.

### TR-018 · BLOCKER · fixed

- About: O17, O28, C19, C29, C37, plan.md § Where each new field goes
- Evidence: round 004 found the round path's re-record mark missing from the table, C29 reaching one re-record path, and no case making a finding security by a `same_as` link or a security group.
- Why it matters: a `judgment_problems` computing its own security set from the row's mark would have passed every case.
- Response: plan.md § Where each new field goes has the Re-record and Classify rows, C29 runs through both paths, and C37 gives one parameter per source.

### TR-019 · MAJOR · fixed

- About: O16, O25, C26, C32
- Evidence: round 004 found C32's deferred security row and C26's escalated maintainer row refused by `rule_problems`.
- Why it matters: the accepted halves couldn't pass against correct code.
- Response: C32 uses `unverified` with kind `held` or `issue`, and C26's maintainer row is `unverified` with kind `none`.

### TR-020 · MAJOR · fixed

- About: O17, O16, C19, C32, contracts/finding-table.md § Rules every row still passes
- Evidence: round 005 found C19's and C32's filing-on rows with no `evidence.ref`, which `rule_problems` refuses once filing is on, and the contract's rule list missing the ref rule.
- Why it matters: C19's filing-on half couldn't pass against correct code.
- Response: C19's and C32's filing-on rows give an `evidence.ref` (rows `C19/security-filing-on`, `C32/held-filing-on-no-requirement`, `C32/issue-filing-on-no-requirement`), and the contract lists the ref rule.

### TR-021 · MINOR · fixed

- About: O17, C37, plan.md § Where each new field goes (Classify rows)
- Evidence: round 005 found no case for an unparseable trunk `wfctl.json` and the carried `same_as` `_links` keeps.
- Why it matters: the table claimed a case it didn't have.
- Response: C37 lists "a trunk `wfctl.json` that doesn't parse", and C36's third half covers the carried `same_as`.

### TR-022 · BLOCKER · fixed

- About: Cases (C38 - C53), Completion criteria, C49
- Evidence: round 006 found a blank line before the C38 row, which ended the `Cases` table for `plan_table`, and C49 missing from § Completion criteria.
- Why it matters: pre-open's walkthrough check and the new `checks` list would never have seen C49.
- Response: test-plan.md § Cases now runs C1 - C53 as one table with no blank line, and § Completion criteria reads "The walkthrough cases C6, C7, C12, C27, C31, and C49 have each been run".

### TR-023 · MAJOR · fixed

- About: O33, O34, O35, C38, C40, C41, plan.md § Verification readiness, contracts/status-checks.md
- Evidence: round 006 found no basis rule for spec-folder checks, no reason for a stale testing review, and no reading of an `accepted risk` walkthrough.
- Why it matters: C38 and C41 had no expected values for those entries.
- Response: plan.md § Verification readiness item 2 now says a spec-folder check whose evidence matches the current file reads `this-change` with `commit` null, item 3 gives "the test plan changed since its testing review", and the walkthrough row reads `waived` when every obligation `closes`. FR-018 counts `accepted risk (<who>, <where>)` as a waiver, read by `closes`. C38 gives each parameter its `basis` and `reason`, O35 and the contract example read `this-change`, and O34 and C53 cover the accepted-risk waiver. TR-030 - TR-033 report the narrower gaps left.

### TR-024 · MAJOR · fixed

- About: O38, C46
- Evidence: round 006 found C46's replay leaving PR-006 out and its `applied` doc rows failing the doc-ref rule.
- Why it matters: C46's second recording couldn't pass against correct code.
- Response: O38 and C46 name PR-006 and PR-007, the second table gives a materiality-only row for each, and the fixture gives PR-001 - PR-003 a `plan.md` identity the test writes. `probes/round006-results.md` records the C46 probe recorded today, with "C75's three `applied` rows pass today's doc-fix rule".

### TR-025 · MAJOR · fixed

- About: C42 - C47, C51, Cases preamble
- Evidence: round 006 found C42 - C47's rows not in `probes/rows_1298.json` and never run.
- Why it matters: a case could fail against correct code for an unrelated reason, or pass before the change on another refusal.
- Response: the rows are in `probes/rows_1298.json` under `C42/` - `C51/`, and `probes/round006-results.md` records 16 probes at fce83378, 13 failing on the defect each names and 3 passing as guards. C43 now asserts "the contract's message", and C42 and C44 now say the report names the `plan.md` identity it read, after the probe's first run failed on the doc-fix rule. TR-034 and TR-037 report the narrower gaps left.

### TR-026 · MAJOR · fixed

- About: O36, C42, contracts/finding-table.md § A materiality-only row
- Evidence: round 006 found no case for an `applied` row with no `material` and nothing to carry, and a refusal message saying a disposition was enough.
- Why it matters: a check that looked only at findings with no row would have passed.
- Response: C42 adds "an open MINOR's `applied` row that cites the plan's new identity and gives no `material` is refused naming it", the contract's rule 1 says "A disposition doesn't stand in for materiality", and its message reads "give each one material, alone or beside its disposition".

### TR-027 · MAJOR · fixed

- About: O16, C16, O27, C28, plan.md § Risks
- Evidence: round 006 found O16 and C16 expecting a round that leaves out a MAJOR to be recorded.
- Why it matters: C16 and C42 couldn't both pass.
- Response: O16 and C16 now leave out only an open BLOCKER and give the MAJOR and MINOR materiality-only rows, C28's next round gives materiality-only rows, and plan.md § Risks names the affected test files and cases, with T068 listing the tests it changed.

### TR-028 · MAJOR · fixed

- About: O42, C50, FR-025, Completion criteria
- Evidence: round 006 found C50 shown only by a read until #1343 merged, and FR-025's PR body sentence with no obligation.
- Why it matters: AC18 would have rested on an unrecorded read.
- Response: C50's first half is a `tests/test_scope_callers.py` assertion on the installed path and the `../skills/...` fallback, marked `yes (first half)`; § Completion criteria names both halves; O42 carries "If this branch merges before #1343, the PR body says that #1343 drops the line instead".

### TR-029 · MINOR · open

- About: O37, C44, C45, FR-021
- Evidence: test-plan.md § Cases C44 still carries `material` from round 001 to round 002 only, and C45 still reads "new, filing off". spec.md FR-021: "It MUST carry nothing for a security finding", with no condition on filing.
- Why it matters: code that drops `material_of` on a carried entry asks again in round 003 for an unchanged MINOR, and code keyed on `withheld` rather than the security set carries for a filing-on security finding; both pass every case.
- Response: extend C44 to a round 003 with no row, recorded with `material` carried, and give C45 a filing-on parameter, or have the sources say the security rule applies only while details are withheld.

### TR-030 · MAJOR · open

- About: O34, C53, FR-018 ("still holds a placeholder isn't a waiver")
- Evidence: test-plan.md O34 says "a missing, malformed, pending, or placeholder disposition ... read `needs-run`". C53's negative parameters are `accepted risk (pending, issue #1298)`, `accepted risk (maintainer)`, `withdrawn ()`, and an empty cell, with no placeholder. Run today, `closes("accepted risk (<who>, issue #1298)")` is `True`, since `_UNSETTLED` lists `<person>` and `<where>` and not `<who>`, while FR-018 and contracts/status-checks.md spell the form `accepted risk (<who>, <where>)`. `closes("accepted risk (<person>, issue #1298)")` is `False`.
- Why it matters: the placeholder clause the maintainer named has no case, so a second parser that accepts any placeholder passes C53's agreement check, and the spec's own spelling of the person placeholder reads as a valid waiver today in `_unrun`, the coverage check, and the new list alike.
- Response: add C53 parameters `accepted risk (<person>, <where>)`, `accepted risk (<person>, issue #1298)`, and `withdrawn (<reason>)`, each `needs-run`. Then either state that FR-018's `<who>` is notation for the plan contract's `<person>`, or add `<who>` to `closes`' placeholders, which changes all three readers together, and give it a C53 parameter.
- Decides: the plan's author

### TR-031 · MAJOR · open

- About: O34, C53, FR-018, contracts/status-checks.md ("A `waived` entry's `reason` starts with its authority")
- Evidence: C53's mixed case has "one of each on one case", and its assertion is "each reason starting `accepted risk` or `withdrawn` and holding the cell's text". FR-018: "the entry's reason keeps the disposition's own text, so a withdrawal and an accepted risk stay distinct, each with its reason and who gave it". The contract gives one authority per reason. C53 gives no expected `basis` or `commit` for any waived entry, while C38 says each entry's five fields match.
- Why it matters: code that writes only the first closing cell into the mixed case's reason passes C53 and loses the other obligation's reason and who gave it, which is the provenance the maintainer asked to keep. An unrun waived case could read `this-change` and pass.
- Response: have C53's mixed case assert that the reason holds both cells' texts, each under its own authority, and state that form in contracts/status-checks.md. Give each waived parameter its `basis` (`no-history` for an unrun case) and `commit`.

### TR-032 · MAJOR · open

- About: O34, C53, C38, plan.md § Verification readiness walkthrough row ("an accepted risk never reads `current`"), FR-018
- Evidence: FR-018: "An accepted risk waives the obligation but doesn't show it verified, so its case reads `waived` and never `current`." Every C53 parameter is an unrun case. No case gives a walkthrough with a `ran at` row whose obligations all close, either with no code change since, which today's reader reads `current`, or with code changed since, which `stale_walkthroughs` reads stale. `_unrun` skips a case with a `ran at` row before it calls `closes`.
- Why it matters: code that reads the run first, as `_unrun` does, reports a waived case as `current`, against the stated rule, and C53 passes, since `checks()` and `_unrun` agree it isn't outstanding.
- Response: add C53 parameters for an accepted-risk case `ran at` a branch commit with no change since, and one with code changed since, each with the state the sources give (`waived` by FR-018's "never `current`"), and say in plan.md's walkthrough row that the waiver is read before the run.

### TR-033 · MAJOR · open

- About: O34, C40, plan.md § Verification readiness rule 6 and the plan review and review group rows
- Evidence: rule 6 says "a plan identity in `sign_offs` reads `waived`", and the plan review row says "for the current `plan.md` identity". `plan_review` (`_evidence.py` line 2537) checks the current identity is in `sign_offs`. Rule 6 also says a group "reads `waived` when at least one of its commits at HEAD is covered only by a sign-off note, even if a complete run covers the rest", while the group row says "A review sign-off note that covers HEAD". C40's parameters are a signed-off plan review, a signed-off group, and a group split between a complete run and a sign-off note. No parameter has a sign-off for an older `plan.md` identity, or a group with one commit covered by a sign-off and one covered by nothing.
- Why it matters: code that reads any entry in `sign_offs`, or any sign-off note, as a waiver passes C40, so a plan changed after its sign-off reads `waived` with no review, and a group with an unreviewed commit reads `waived`. That is the presence-for-condition family (P3) on the waiver gate, and the group case is the same rule as a walkthrough with one open obligation.
- Response: add C40 parameters for a plan review signed off at an older `plan.md` identity (with the current review `done`, reading `current`; with none, reading `needs-run`) and for a group with a sign-off-covered commit and an unreviewed one, reading `needs-run`. Say in rule 6 that an unreviewed commit outranks a sign-off.
- Decides: the plan's author, since the group row's "covers HEAD" and rule 6's "at least one" read differently for the mixed group

### TR-034 · MAJOR · open

- About: O36, C43, plan.md § Materiality across rounds rule 2 items 1 - 5, contracts/finding-table.md § A materiality-only row rules 4 and 5 and § Refusals
- Evidence: plan.md rule 2 item 1: "`_rows` treats a row whose keys are exactly `id` and `material` as a materiality-only row". Items 2 - 5 check its `material` value, refuse any other key with today's `shape_problems` message, and refuse the row for an open BLOCKER and for a finding not `open`. The contract gives both refusal messages. C43 has only the accepted row for an open MINOR and MAJOR and the code review refusal. No case gives `{id, material, requirement}`, `{id, material: "maybe"}`, a materiality-only row for an open BLOCKER, or one for a `fixed` finding, and `probes/round006-results.md` ran none of them.
- Why it matters: a recognizer that accepts any row without a disposition, or that stores `material` for a BLOCKER or a closed finding, passes C43. Today each of these rows is refused for its missing disposition, so a case asserting any refusal would pass before the change, which is the class TR-025 closed for the other rows.
- Response: add C43 parameters for an extra key (refused with today's `needs disposition as text`, and storing nothing), an unknown `material` value, an open BLOCKER, and a `fixed` finding, each asserting the contract's message, and add the rows to `probes/rows_1298.json` and run them.

### TR-035 · MINOR · open

- About: O17, C51, plan.md § Round 006 change 2 ("`withheld` lists only the `WITHHELD` names")
- Evidence: C51 asserts that each key is kept or gone and "`material` stays and `material_of` doesn't". It doesn't assert the stripped entry's `withheld` value. plan.md: "`withheld` lists only the `WITHHELD` names, so older readers still read the entry", and plan.md § Risks names `round_problem` and `_run_findings` refusing an entry whose `withheld` names a field they don't know.
- Why it matters: code that strips `material_of` by adding it to the `withheld` list passes C51, and the earlier entry is then refused by `round_problem` on the next read.
- Response: have C51's `withhold` half assert that `withheld` lists exactly the eight `WITHHELD` names.

### TR-036 · MINOR · open

- About: O40, C48, plan.md § The information contract items 1 and 2 (PR-037)
- Evidence: plan.md item 1 now says "the agent marks that itself ... and labels it as its own" for whether a `decides: maintainer` row is answered, and item 2 says the agent writes a settled finding's missing materiality, requirement, and who decided "and labels them as its own". C48 checks "the four facts in order, their sources" with no mention of these two agent-labeled facts.
- Why it matters: a reference that still attributes the answered state and a fixed finding's requirement to wfctl's records passes C48, and #1351 would print them from records that don't hold them.
- Response: have C48 assert the two agent-labeled facts by their text.

### TR-037 · MINOR · open

- About: C42 - C51 rows, Completion criteria ("that file matches `probes/rows_1298.json`")
- Evidence: `probes/rows_1298.json`'s `about` says "A row with needs_source is a security finding only through one of C37's sources, so it runs only in C37's own probes". The `C42/`, `C43/`, `C44/`, `C45/`, `C46/`, and `C51/` rows all carry `"needs_source": true`, and `probes/round006-results.md` says the flag is there so `test_rows_1298.py` skips them. `tests/test_findings_judgment.py` line 134 selects rows by the same flag.
- Why it matters: once the rows are copied into `tests/fixtures/finding-rows.json`, a reader taking the file's own definition treats the materiality rows as C37 security rows, and a later C37 probe that selects by the flag runs them as such.
- Response: give these rows their own flag, or reword `about` to say what `needs_source` now means.

### TR-038 · MINOR · open

- About: O34, C53, FR-018 ("wfctl checks only the disposition's form, and the reviewer still checks that the person it names made the decision")
- Evidence: O34 lists what reads `needs-run` and says nothing about an `accepted risk` that names someone with no authority. Run today, `closes("accepted risk (the agent, auto-approve)")` is `True`. The testing review skill's disposition table and the post-code mapping are where a non-person is caught.
- Why it matters: the maintainer asked that unauthorized decisions never silently become waivers and that structural validation not imply authorization. The plan doesn't say what the list shows for that row or which existing check catches it, so a reader of `waived` could take it as authorized.
- Response: add to O34 that wfctl reads such a row `waived` by form only, with the reason quoting the cell, and that the testing review's existing disposition check is the authority check, and give C53 that parameter.

## Disagreements

None.
