# Testing review: Plan review converges on a sufficient plan

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 6ba844101e35132a1a7d54a103ca966ca2425cda | test plan |
| design.md | c9c1210d4e643870e710018c63501185a35681f3 | design |
| spec.md | b0e448b9d1b135f1bd56c5c49c8ef611b746065a | requirements |
| plan.md | c6bda977c2e4d4727b47330f32bc56e6d4e3724a | technical strategy |
| research.md | 9f10692b962ae7cb46bd7ba541542381df293548 | research |
| data-model.md | 46d26d4e1634b50cb48edc1f7da4835d8c15d317 | data model |
| quickstart.md | 47cc2dee997eb054e29385e79a807caacb729a83 | walkthrough source |
| contracts/report-and-handoff.md | 32a5ec92ed10f7df6ca6e3f1c526cfabee884f30 | contract |
| docs/architecture/design/1039-plan-majors-resolved-in-review-run.md | 91239bd8056e6c36e5ced6590cf483c0671775e3 | design record |
| docs/architecture/design/1039-plan-repeats-counted-from-report.md | 97c040492409555bb8644ba67f9a9ca6685814fc | design record |
| docs/architecture/design/plan-review-boundaries.md | d42bf8973577c710e0c1e558f0bfc8fd204fa105 | design record |
| issue #1039 | 0828a8c95b7fbdffa42db24dd3514b6343b62f08 | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |

Every identity in the plan's `Inputs` table matches the file on disk, the issue's included (`wfctl issue content 1039` gives 0828a8c95b7fbdffa42db24dd3514b6343b62f08, which is what the row now reads). `testing-policy` is the only record whose name starts with `testing-policy` (`records-hold-testing-policy` is a different record).

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 9a035d1a5dae31f2bfa5f0f245e141815079740f
- Context: fresh
- Rubric: every part, with particular attention to what changed since the last review: the refreshed `Inputs` rows (the issue's), O24, O38, and C35. Each was checked against plan.md § Design 4.1, 4.9, 7, and "Open for the maintainer" item 4, spec.md FR-015 and § Out of scope, the issue body, and the maintainer's comment of 2026-12-14 on #1039 (issuecomment-7706987439). The rest of the planned part was read against the same sources, and the earlier fixed findings were re-checked where those changes touch them.

## Findings

### TR-001 · BLOCKER · fixed

- About: US2 AS4 and US1 AS5, where auto-approved dispositions stay traceable
- Response: fixed by O22, C21, and O22 in C12's `Shows`, unchanged.

### TR-002 · BLOCKER · fixed

- About: an open MAJOR that cites `test-plan.md`
- Response: fixed by E1 and O36, unchanged.

### TR-003 · BLOCKER · fixed

- About: FR-001 on a run that doesn't reach the continuation, and the risk the record `1039-plan-majors-resolved-in-review-run` names
- Evidence: test-plan.md § Obligations O23 is `accepted risk (the maintainer, in the conversation on 2026-12-14, until #1159; plan.md "Open for the maintainer" item 3)`, and § Escalations E2 records the answer. spec.md § Clarifications and the record's `revised` Log line state the same acceptance and its condition, and E2's `Decides` was the maintainer, so the named person matches.
- Response: fixed. The acceptance's condition, that every MAJOR is resolved or escalated before tasks and that this survives a restart and a compaction, is held by O38, O39, and C12's fourth run.

### TR-004 · BLOCKER · fixed

- About: O14 and C16
- Response: fixed, unchanged.

### TR-005 · MAJOR · fixed

- About: C12, the walkthrough
- Evidence: test-plan.md § Cases C12 makes the pass stale to select the review row and records the row each run chose; the fourth run checks the row its `/plan-review` selected.
- Response: fixed, unchanged in substance. TR-034 is a narrower gap in the fourth run's fixture.

### TR-006 · MAJOR · fixed

- About: O11 and C11
- Response: fixed, unchanged.

### TR-007 · MAJOR · fixed

- About: O6 and C6
- Response: fixed, unchanged.

### TR-008 · MAJOR · fixed

- About: O21 and the edge case "a MAJOR fix also resolves a BLOCKER"
- Response: fixed, unchanged.

### TR-009 · MAJOR · fixed

- About: failure family P5, the reassessment check
- Response: fixed by P5 and C9.

### TR-010 · MAJOR · fixed

- About: failure family P7
- Response: fixed by C27, unchanged.

### TR-011 · MAJOR · fixed

- About: success criteria SC-001 to SC-005
- Response: fixed by O29 - O33.

### TR-012 · MINOR · fixed

- About: O19 in C12's `Shows`
- Response: fixed, still listed.

### TR-013 · MINOR · fixed

- About: P3 and C12's second family
- Response: fixed, unchanged.

### TR-014 · MAJOR · fixed

- About: O22, the reassessment under auto-approve
- Response: fixed, unchanged.

### TR-015 · MINOR · fixed

- About: test-plan.md § Completion criteria
- Evidence: the criteria name C33 among the reused cases, C29's second section, and C12's restart and compaction runs.
- Response: fixed, and kept current.

### TR-016 · MINOR · fixed

- About: O3 and C16
- Response: fixed, unchanged.

### TR-017 · MINOR · fixed

- About: O14's disposition
- Response: fixed, unchanged.

### TR-018 · MAJOR · fixed

- About: E1 and the rule for a MAJOR that cites only `test-plan.md`
- Response: fixed by O36 and C32, with both halves (TR-031).

### TR-019 · MAJOR · fixed

- About: C27, and C10's path check
- Response: fixed, unchanged.

### TR-020 · MINOR · fixed

- About: O28 and E3
- Response: fixed; the record has its `Inputs` row (TR-029).

### TR-021 · MINOR · fixed

- About: C24
- Response: fixed, unchanged.

### TR-022 · MINOR · fixed

- About: O33 and C29
- Response: fixed; C29 still extends the fixture to a second `## Review` section.

### TR-023 · MINOR · fixed

- About: C20 and O20
- Response: fixed, unchanged.

### TR-024 · MAJOR · fixed

- About: O35, C31, and failure family P5 for a maintainer's answer
- Evidence: test-plan.md § Obligations O35 says the rubric's BLOCKER tests "treat an answer that doesn't name who gave it and where as no answer"; C31 asserts it; P5 reads "the reviewer treats an answer without who and where as no answer". This matches plan.md § Design 3.5.2 and spec.md FR-017.
- Response: fixed by O35, C31, and P5.

### TR-025 · MAJOR · fixed

- About: O26 and C26, the rejected-BLOCKERs-plus-undecided-MAJOR case
- Evidence: test-plan.md § Obligations O26 and § Cases C26 give both branches, and plan.md § Design 4.1 gives the same two.
- Response: fixed by O26 and C26.

### TR-026 · MAJOR · fixed

- About: failure family P11, the command's sentences that say only the revise row revises
- Evidence: test-plan.md § Cases C34 asserts each of the five places plan.md § Design 4.3 lists names the continuation, and that the two old sentences are gone. plan.md § Design 4.3 still lists the same five places.
- Response: fixed by C34.

### TR-027 · MAJOR · fixed

- About: O9, O10, C9, and C10, the `### <first ID>` heading two files agree on
- Evidence: test-plan.md § Cases C9 and C10 both name the `### <first ID in the family>` heading, and P4 names the pairing. plan.md § Design 2.3 and 4.4 say the same.
- Response: fixed by C9, C10, and P4.

### TR-028 · MINOR · fixed

- About: O10, the source of the reassessment's item 3
- Evidence: test-plan.md § Obligations O10 and § Cases C10 point item 3 "at the report's earlier findings and its `## Reviewed inputs` identities rather than `wfctl corrections`", as plan.md § Design 4.4 does.
- Response: fixed by O10 and C10.

### TR-029 · MINOR · fixed

- About: test-plan.md § Inputs
- Evidence: § Inputs has `docs/architecture/design/plan-review-boundaries.md` at d42bf8973577c710e0c1e558f0bfc8fd204fa105, which matches the file.
- Response: fixed by the row.

### TR-030 · MINOR · fixed

- About: C29's `Fails before`, and O33's disposition
- Evidence: C29's `Fails before` reads "no: it pins behavior `wfctl measure` already has, and no text on this branch changes it"; O33 reads "reused (extended fixture)".
- Response: fixed by C29 and O33.

### TR-031 · MINOR · fixed

- About: O36's cases
- Evidence: C32 asserts "the run edits `plan.md` for none of it"; C33 is kept as a regression guard with its reason stated.
- Response: fixed by C32 and C33's stated reason.

### TR-032 · MINOR · fixed

- About: O8, the one definition of the family and its count
- Evidence: C9 asserts the family's definition appears in `report-format.md` "and in no other shipped file"; C10 counts the family "without restating the definition".
- Response: fixed by C9 and C10.

### TR-033 · BLOCKER · fixed

- About: test-plan.md § Inputs, the issue #1039 row, and O24
- Evidence: test-plan.md § Inputs now reads `issue #1039 | 0828a8c95b7fbdffa42db24dd3514b6343b62f08`, which matches `wfctl issue content 1039`. The issue's work package now reads "Give every open BLOCKER and MAJOR finding an owner and a disposition ... MINOR findings are still recorded in each report, with no new resolution or review obligation", and a separate #1184 work package carries the MINOR half. test-plan.md § Open clarifications has `answered: TR-033`, from the maintainer, naming the conversation and the #1039 comment. That comment's item 2 keeps "escalating a finding that a re-review reports again with no change" on this branch "for BLOCKER and MAJOR findings, through the `Repeats` field", which O9 and O10 show. O24's `Source` now cites the work package and the answered line, and its outcome is BLOCKER and MAJOR only.
- Response: fixed by the refreshed `Inputs` row and the `answered:` line, which names TR-033 and comes from the maintainer. O24 stands as written.

### TR-034 · MAJOR · open

- About: O38 and C35, and C12's fourth run, the new `done` row's conditions
- Evidence: test-plan.md § Obligations O38 says the new `done` row selects revise "when every checked input matches, no testing review is owed, and an undecided MAJOR is open", and that "A changed input or an owed testing review still selects the `done` review row". § Cases C35 asserts that the `none` row requires no undecided MAJOR, that "a `done` row selects revise for a `done` pass with matching inputs and an undecided MAJOR", and that the input check paragraph names three `done` rows. It doesn't assert the "no testing review is owed" condition. C12's fourth run leaves "an undecided MAJOR on a `done` pass" and says nothing about the fixture's `Assessment` line or input rows. plan.md § Design 4.1 states the condition as part of the new row.
- Why it matters: a row written without "no testing review is owed" passes every assertion C35 makes. The `done` review row and the new revise row then both match a `done` pass whose test plan changed after its testing review, and the run revises `plan.md` without the review the stale test plan is owed. That is the two-rows-match failure P11 names. And if the fourth run's fixture carries a stale `Assessment` or a changed input, the run selects review, so the check that "this run selects the revise row" fails on a correct command, or passes by accident.
- Response: C35 also asserts that the new row requires no owed testing review, and that a changed input or an owed testing review leaves the `done` review row as the one that matches. C12's fourth run states that its fixture has a current `Assessment` line and matching input rows, so the row it should choose is the revise row.

## Disagreements

- `plan-review-boundaries` still reads `status: proposed`, as the last report noted. It doesn't change what O28 has to show, so it isn't a gap here.
- C12's fourth run walks O39 after a compaction but not after a restart. A restart is a fresh session that reads the same files on disk, so the compaction run is the harder of the two, and I don't read this as a gap.
- plan.md § "Open for the maintainer" item 4 still says the test plan's `Inputs` row names the earlier issue body. The row is now refreshed, so that sentence is out of date. It sits in `plan.md`, which a testing review doesn't edit, so it's for the plan review. It doesn't change what the test plan has to show.
- O24 cites the `answered:` line under `## Open clarifications`, which sits outside the planned part and so outside the identity this review records. The issue body and spec.md FR-015 state the same split, and they are hashed, so O24 doesn't rest on the unhashed line alone. I don't read this as a gap.
